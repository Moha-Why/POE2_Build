-- usage: luajit tabskill.lua <xml> <stat...>   (tabulates on the main skill's modlist)
local SCR = os.getenv("POB_WORK") or ((os.getenv("HOME") or ".") .. "/.pobwork")
local XMLPATH = arg[1]
local STATS = {}
for i = 2, #arg do STATS[#STATS+1] = arg[i] end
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
local env = build.calcsTab.mainEnv
local sk = env.player.mainSkill
for _, st in ipairs(STATS) do
  for _, typ in ipairs({"BASE","INC","MORE","FLAG","OVERRIDE"}) do
    local t = sk.skillModList:Tabulate(typ, sk.skillCfg, st)
    for _, e in ipairs(t) do
      print(string.format("%-22s %-8s %10s  %s", st, typ, tostring(e.value), tostring(e.mod.source)))
    end
  end
end
