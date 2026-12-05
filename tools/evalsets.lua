-- usage: cd <pob>/src && luajit evalsets.lua <build.xml> <jobs.txt>
-- jobs.txt lines: label|add ids comma|remove ids comma   (ids may be empty)
-- attribute nodes in add lists may be suffixed with :s :d :i to pick the attribute
local SCR = os.getenv("POB_WORK") or ((os.getenv("HOME") or ".") .. "/.pobwork")
local XMLPATH, JOBS = arg[1], arg[2]
package.path = "../runtime/lua/?.lua;../runtime/lua/?/init.lua;" .. package.path
package.cpath = SCR .. "/luarocks_tree/lib/lua/5.1/?.so;" .. package.cpath
local zlib = require("zlib")
local realDofile = dofile
function dofile(f)
  local r = realDofile(f)
  if f == "_SimpleGraphic.def.lua" then
    function Inflate(data) local ok, out = pcall(function() return zlib.inflate()(data) end); if ok then return out end; return nil, tostring(out) end
    function Deflate(data) return zlib.deflate()(data, "finish") end
    function GetTime() return math.floor(os.clock() * 1000) end
  end
  return r
end
loadfile("HeadlessWrapper.lua")()
local f = assert(io.open(XMLPATH, "r")); local xmlText = f:read("*a"); f:close()
loadBuildFromXML(xmlText, "test")
local calcFunc, baseOut = build.calcsTab:GetMiscCalculator()
local function report(label, o)
  print(string.format("RES|%s|%.1f|%.1f|%.1f|%.1f|%.2f|%.2f|%.1f|%.1f|%.1f", label, o.TotalDPS or 0, o.FullDPS or 0, o.Life or 0, o.TotalEHP or 0,
    (o.MainHand and o.MainHand.CritChance) or o.CritChance or 0, o.Speed or 0, o.Str or 0, o.Dex or 0, o.Int or 0))
end
report("BASE", baseOut)
local spec = build.spec
for line in io.lines(JOBS) do
  local label, adds, rems = line:match("^([^|]*)|([^|]*)|([^|]*)$")
  if label then
    local ov = { addNodes = {}, removeNodes = {} }
    for tok in adds:gmatch("[^,]+") do
      local id, att = tok:match("^(%d+):?(%a?)$")
      local node = spec.nodes[tonumber(id)]
      if node then
        if node.isAttribute and att ~= "" then
          -- emulate attribute choice by temporarily switching the node's mods
          spec:SwitchAttributeNode(node.id, (att == "s" and 1) or (att == "d" and 2) or 3)
        end
        ov.addNodes[node] = true
      end
    end
    for tok in rems:gmatch("[^,]+") do
      local node = spec.nodes[tonumber(tok)]
      if node then ov.removeNodes[node] = true end
    end
    local ok, o = pcall(calcFunc, ov, true)
    if ok then report(label, o) else print("ERR|" .. label .. "|" .. tostring(o)) end
  end
end
