-- usage: cd <pob>/src && luajit pob_headless.lua <build.xml> [mainSocketGroup] [mode]
local SCR = os.getenv("POB_WORK") or ((os.getenv("HOME") or ".") .. "/.pobwork")
package.path = "../runtime/lua/?.lua;../runtime/lua/?/init.lua;" .. package.path
package.cpath = SCR .. "/luarocks_tree/lib/lua/5.1/?.so;" .. package.cpath
local zlib = require("zlib")
local xmlPath = arg[1]
local groupOverride = tonumber(arg[2] or "")
if groupOverride == 0 then groupOverride = nil end
local mode = arg[3] or ""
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
local wrapperMain = loadfile("HeadlessWrapper.lua")
wrapperMain()
local f = assert(io.open(xmlPath, "r")); local xmlText = f:read("*a"); f:close()
loadBuildFromXML(xmlText, "test")
if groupOverride then
  build.mainSocketGroup = groupOverride
  build.buildFlag = true
  runCallback("OnFrame")
end
local out = build.calcsTab.mainOutput
local env = build.calcsTab.mainEnv
local function p(k, o) o = o or out; local v = o[k]; if type(v) == "number" then print(string.format("%-30s %.2f", k, v)) end end
local ms = env and env.player.mainSkill
print("== main skill:", build.mainSocketGroup, ms and ms.activeEffect.grantedEffect.name, ms and ms.activeEffect.srcInstance and ms.activeEffect.srcInstance.statSetIndex or "")
for _, k in ipairs({"TotalDPS","CombinedDPS","FullDPS","AverageHit","AverageDamage","TotalDot","IgniteDPS","Speed","HitChance","CritChance","CritMultiplier","LightningEffMult","FireEffMult","ColdEffMult","PhysicalEffMult","Life","EnergyShield","Mana","Spirit","SpiritUnreserved","Armour","Evasion","TotalEHP","PhysicalMaximumHitTaken","FireMaximumHitTaken","ColdMaximumHitTaken","LightningMaximumHitTaken","ChaosMaximumHitTaken","Str","Dex","Int","ReqStr","ReqDex","ReqInt","ManaCost","ManaUnreserved","ManaRegenRecovery","FireResist","ColdResist","LightningResist","ChaosResist","DeflectionRating","DeflectChance","EvadeChance","EffectiveMovementSpeedMod","ActiveTotemLimit","Accuracy","AccuracyHitChance","PhysicalHitAverage","LightningHitAverage","ColdHitAverage","FireHitAverage","ChaosHitAverage","PreEffectiveCritChance","EnemyLightningResist","FreezeBuildupAvg","ShockChanceOnHit","ShockChanceOnCrit","IgniteChanceOnHit","IgniteChanceOnCrit","EnemyAilmentThreshold","HeavyStunBuildupAvg","ElectrocuteBuildupAvg","ChillEffectMod","CurrentShock","ManaLeechRate","MaxManaLeechRate","ManaRegenRecovery","LifeLeechRate","LifeRegenRecovery","ManaPerSecondCost","ManaCost"}) do p(k) end
for _, k in ipairs({"ManaLeechRate","ManaLeech","ManaLeechInstances","LifeLeechRate","Accuracy","AccuracyHitChance","AccuracyHitChanceUncapped","CritChance","PreEffectiveCritChance","CritBifurcates","CritMultiplier","Speed","HitSpeed"}) do if out.MainHand and type(out.MainHand[k])=="number" then print(string.format("MH.%-27s %.2f", k, out.MainHand[k])) end end
local edb = env and env.enemyDB
if edb then print(string.format("%-30s %.2f", "EnemyEvasion", edb:Sum("BASE", nil, "Evasion") * (1 + edb:Sum("INC", nil, "Evasion")/100))) end
if out.SkillDPS then
  for _, s in ipairs(out.SkillDPS) do
    print(string.format("  FullDPS part: %-40s %14.1f x%d", s.name, s.dps or 0, s.count or 1))
  end
end
if mode == "groups" then
  -- evaluate each socket group as main skill
  local n = #build.skillsTab.socketGroupList
  for i = 1, n do
    build.mainSocketGroup = i
    build.buildFlag = true
    runCallback("OnFrame")
    local o = build.calcsTab.mainOutput
    local e = build.calcsTab.mainEnv
    local sk = e and e.player.mainSkill
    print(string.format("[group %d] %-28s TotalDPS=%12.1f AvgDmg=%11.1f Speed=%.2f Crit=%.1f Frz=%.1f Shk=%.1f/%.1f Ign=%.1f/%.1f", i, sk and sk.activeEffect.grantedEffect.name or "?", o.TotalDPS or 0, o.AverageDamage or 0, o.Speed or 0, o.CritChance or 0, o.FreezeBuildupAvg or 0, (o.MainHand and o.MainHand.ShockChanceOnHit or o.ShockChanceOnHit or 0), (o.MainHand and o.MainHand.ShockChanceOnCrit or 0), (o.MainHand and o.MainHand.IgniteChanceOnHit or o.IgniteChanceOnHit or 0), (o.MainHand and o.MainHand.IgniteChanceOnCrit or 0)))
  end
end
