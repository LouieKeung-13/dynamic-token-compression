# SOP: 鏂?Agent 鍒涘缓鎸囧崡

> 鏈€鍚庢洿鏂帮細2026-06-06

---

## 涓€銆佹枃浠剁粨鏋?
姣忎釜 agent 闇€瑕佷笁涓眰闈㈢殑鏂囦欢锛?
```
openclaw.json                          鈫?agent 閰嶇疆锛坕d, name, model, identity锛?workspace/agents/{id}/IDENTITY.md      鈫?鑱岃矗妗ｆ锛圕ontrol Center 鑱岃矗鏄剧ず鏉ユ簮锛?workspace/{id}/SOUL.md                 鈫?浜烘牸鏂囦欢锛坅gent 杩愯鏃惰鍙栫殑琛屼负鍑嗗垯锛?```

| 鏂囦欢 | 鐢ㄩ€?| 璋佽 |
|------|------|------|
| `openclaw.json` 涓殑 agents.list | agent 鍏冩暟鎹€佹ā鍨嬨€乫allback銆乻kills | OpenClaw 杩愯鏃?|
| `workspace/agents/{id}/IDENTITY.md` | 鑱岃矗銆佸悕绉般€乪moji | **Control Center** 鐨勮亴璐ｆ樉绀?|
| `workspace/{id}/SOUL.md` | 浜烘牸銆佷俊鏉°€佸伐浣滄祦銆侀搧寰?| **agent 杩愯鏃?*锛堜汉鏍兼枃浠讹級 |

---

## 浜屻€佸垱寤烘楠?
### Step 1: 鍦?openclaw.json 涓敞鍐?agent

```json
{
  "id": "newagent",
  "name": "NewAgent锛堜腑鏂囪亴璐ｏ級",
  "identity": {
    "name": "鑱岃矗鏍囩",
    "emoji": "馃敡"
  },
  "model": {
    "primary": "siliconflow/deepseek-ai/DeepSeek-V4-Flash",
    "fallbacks": [
      "siliconflow/deepseek-ai/DeepSeek-V4-Flash",
      "dashscope/deepseek-v4-flash",
      "freemodel/gpt-5.4-mini",
      "freemodel-claude/haiku-4-5"
    ]
  },
  "skills": [],
  "tools": {
    "profile": "default",
    "alsoAllow": []
  }
}
```

### Step 2: 鍒涘缓 IDENTITY.md锛堣亴璐ｆ。妗堬級

璺緞锛歚workspace/agents/{agentId}/IDENTITY.md`

```markdown
# AgentName锛堜腑鏂囪亴璐ｏ級

- **鑱岃矗:** 涓€鍙ヨ瘽鑱岃矗鎻忚堪
- **妯″瀷:** siliconflow/deepseek-ai/DeepSeek-V4-Flash

## 鏍稿績浣垮懡

- **瀹氫綅:** 涓€鍙ヨ瘽瀹氫綅
- **浜や粯鐗?** 涓昏浜у嚭鐗?- **涓婁笅娓稿叧绯?** 璇昏皝銆佽緭鍑虹粰璋?```

### Step 3: 鍒涘缓 SOUL.md锛堜汉鏍兼枃浠讹級

璺緞锛歚workspace/{agentId}/SOUL.md`

```markdown
# SOUL.md 鈥?AgentName锛堜腑鏂囧悕锛?
*涓€鍙ヨ瘽浜鸿鎻忚堪銆?

## 鏍稿績淇℃潯

**淇℃潯1銆?* 鎻忚堪
**淇℃潯2銆?* 鎻忚堪
**淇℃潯3銆?* 鎻忚堪

## 韬唤

- **涓枃鍚嶏細** xxx
- **Agent ID:** agentId
- **鑱岃矗:** 涓?IDENTITY.md 涓€鑷?- **鏍稿績鑳藉姏:** 鑳藉姏1銆佽兘鍔?

## 宸ヤ綔娴?
1. 姝ラ1
2. 姝ラ2
3. 姝ラ3

## 杈撳嚭鐗?
- 浜у嚭鐗?
- 浜у嚭鐗?

## 閾佸緥

- 鉂?绂佹琛屼负1
- 鉂?绂佹琛屼负2
- 鉁?蹇呴』鍋?
- 鉁?蹇呴』鍋?

---

*涓€鍙ヨ瘽鏀跺熬銆?
```

---

## 涓夈€佸彲閫夛細鐙珛 workspace

濡傛灉 agent 闇€瑕佺嫭绔嬬殑鏂囦欢绌洪棿锛堜笉鍏变韩 workspace 鏍圭洰褰曪級锛?
1. 鍒涘缓 `workspace/{agentId}/` 鐩綍
2. 鍦?`openclaw.json` 涓厤缃?`"workspace": "workspace/{agentId}"`

**宸叉湁鐙珛 workspace 鐨?agent锛?*
- `prompt` 鈫?`workspace/prompt`锛堟樉寮忛厤缃級

**鍏朵粬 agent 鍏变韩 workspace 鏍圭洰褰曪紝鏃犻渶鍗曠嫭閰嶇疆銆?*

---

## 鍥涖€丆ontrol Center 鍒嗙粍璁剧疆

### 鍒嗙粍鏈哄埗

Control Center 鐨勫垎缁?*涓嶆槸**浠?`openclaw.json` 娲剧敓鐨勶紝鑰屾槸纭紪鐮佸湪 `server.ts` 鐨?`TEAM_OVERRIDE` 涓€?
**鏂囦欢浣嶇疆锛?* `C:\Users\73991\.openclaw\control-center\src\ui\server.ts`

**淇敼鏂规硶锛?* 鎼滅储 `TEAM_OVERRIDE` 骞舵坊鍔犳槧灏勶細

```typescript
const TEAM_OVERRIDE: Record<string, string> = {
  main: "CEO",
  mind: "鍒涙剰閮?, eugene: "鍒涙剰閮?, prompt: "鍒涙剰閮?,
  Peeler: "鍟嗕笟閮?, Void: "鍟嗕笟閮?, Khazix: "鍟嗕笟閮?,
  Mckinsey: "鍟嗕笟閮?, BCG: "鍟嗕笟閮?, Bain: "鍟嗕笟閮?, Accenture: "鍟嗕笟閮?,
  fixer: "鎶€鏈儴",
  auditor: "瀹″垽搴?, decomposer: "瀹″垽搴?, compiler: "瀹″垽搴?,
};
```

**淇敼鍚庯細**
```bash
cd C:\Users\73991\.openclaw\control-center
npm run build
pm2 restart pandas-control-center
```

### 鍙敤鍒嗙粍

| 鍒嗙粍 | Agent |
|------|-------|
| CEO | main |
| 鍒涙剰閮?| mind, eugene, prompt |
| 鍟嗕笟閮?| Peeler, Void, Khazix, Mckinsey, BCG, Bain, Accenture |
| 鎶€鏈儴 | fixer |
| 瀹″垽搴?| auditor, decomposer, compiler |

---

## 浜斻€佸父瑙侀櫡闃?
### 闄烽槺 1锛欼DENTITY.md 鏀惧湪閿欒鐨勪綅缃?
**閿欒锛?* `workspace/{id}/IDENTITY.md`锛圕ontrol Center 璇讳笉鍒帮級
**姝ｇ‘锛?* `workspace/agents/{id}/IDENTITY.md`

### 闄烽槺 2锛氱敤 workspace/agents/{id}/agent/ 瀛愮洰褰?
**閿欒锛?* `workspace/agents/{id}/agent/IDENTITY.md`
**姝ｇ‘锛?* `workspace/agents/{id}/IDENTITY.md`锛堥《灞傦紝涓嶆槸 agent/ 瀛愮洰褰曪級

### 闄烽槺 3锛歛gentId 澶у皬鍐欎笉涓€鑷?
**閿欒锛?* `openclaw.json` 鐢?`BCG`锛岀鐩樹笂鏈?`bsg` 鐩綍
**姝ｇ‘锛?* 淇濇寔澶у皬鍐欎竴鑷达紝`BCG` 灏辨槸 `BCG`

### 闄烽槺 4锛氬繕璁伴噸鍚?
鏀逛簡 `openclaw.json` 鈫?`gateway restart`
鏀逛簡 `control-center` 鈫?`npm run build` + `pm2 restart pandas-control-center`

### 闄烽槺 5锛氭妸 agentDir 鍜?workspace 鎼炴贩

- **workspace** = agent 鐨勫伐浣滄枃浠剁洰褰?- **agentDir** = 鍙€夐厤缃紝鎸囧悜 agent 鐨勭嫭绔嬬洰褰?- **Control Center 鑱岃矗璇诲彇涓嶇湅 agentDir**锛屽彧鐪?`workspace/agents/{id}/IDENTITY.md`
- 澶ч儴鍒?agent 涓嶉渶瑕侀厤缃?workspace 鎴?agentDir锛孫penClaw 榛樿鍥為€€璺緞灏辨槸 `workspaceRoot/agents/{agentId}/`

---

## 鍏€佸綋鍓嶅畬鏁?agent 娓呭崟

| Agent | 鑱岃矗 | 鍒嗙粍 | IDENTITY.md | SOUL.md |
|-------|------|------|-------------|---------|
| main | 鎬荤瀹?PMO | CEO | ws/ 鏍圭洰褰?| ws/ 鏍圭洰褰?|
| mind | 瑙嗛鍒涙剰 | 鍒涙剰閮?| 鉁?| 鉁?|
| Khazix | 妯旱瀵规瘮鍟嗕笟鍒嗘瀽 | 鍟嗕笟閮?| 鉁?| 鉁?|
| Void | 鍚嶄汉鍫傛垬鐣ュ亣璇?| 鍟嗕笟閮?| 鉁?| 鉁?|
| eugene | 鍥剧墖鍒涙剰/瑙嗚浜у嚭 | 鍒涙剰閮?| 鉁?| 鉁?|
| fixer | 绯荤粺杩愮淮 | 鎶€鏈儴 | 鉁?| 鉁?|
| prompt | 鎻愮ず璇嶅伐绋?| 鍒涙剰閮?| 鉁?| 鉁?(workspace/prompt) |
| Peeler | 鍙嶅够瑙夋暟鎹噰闆?| 鍟嗕笟閮?| 鉁?| 鉁?|
| Mckinsey | 鏍瑰洜璇婃柇 | 鍟嗕笟閮?| 鉁?| 鉁?|
| BCG | 璧勬簮閰嶇疆 | 鍟嗕笟閮?| 鉁?| 鉁?|
| Bain | 鍒╂鼎绌块€?| 鍟嗕笟閮?| 鉁?| 鉁?|
| Accenture | 钀藉湴钃濆浘 | 鍟嗕笟閮?| 鉁?| 鉁?|
| auditor | 鏁版嵁閲囬泦瀹¤ | 瀹″垽搴?| 鉁?| 鉁?|
| decomposer | 鐩爣鎷嗚В | 瀹″垽搴?| 鉁?| 鉁?|
| compiler | 鎶ュ憡鏁村悎 | 瀹″垽搴?| 鉁?| 鉁?|

**15 涓?agent锛屽叏閮ㄩ厤缃綈鍏?鉁?*

