# MEMORY.md 鈥?闆呯惓鐨勯暱鏈熻蹇?
> 最后更新：2026-06-27 03:00（Memory Dreaming · W26）
---

## 閲嶈缁忓巻涓庡喅绛栵紙鎸夋椂闂寸嚎锛?
| 鏃ユ湡 | 浜嬩欢 |
|------|------|
| 06-26 | **AIHOT 早报 cron 失败修复**：max_tokens 超限（65536），手动补发。需调整 cron token 预算。
| **web-access 开源 Skill 框架分析**：对比 GitHub eze-is/web-access 与 OpenClaw，借鉴点：Skill 哲学设计、站点经验积累（适合流水线）、决策透明度（关键卡点加决策理由）。姜姜决定保存后续聊。
| 06-22 | **Horizon 部署完成**（AI新闻雷达，HN/Reddit/RSS/Telegram/GitHub/OpenBB信源聚合+AI打分过滤+中英双语日报+飞书/钉钉/邮件推送）。*
| **MinerU共享skill方案确定（方案2）**：11个agent通过SOUL.md引用MinerU flash-extract v0.5.9，待姜姜确认proposal。*
| **飞书AI晚报首次推送成功**，包含当日热点新闻。 |
| 06-20 | **绗笁鏂瑰伐鍏疯瘎浼?*锛歅ixelle-Video锛圓I鐭棰戝紩鎿庯級/ AgentMemory锛堣法session璁板繂锛? Tolaria锛圡arkdown鐭ヨ瘑搴擄級/ OmniGet锛圧ust+Tauri濯掍綋涓嬭浇鍣級涓夋宸ュ叿璋冪爺瀹屾垚銆俉SL2瀹夎鍐崇瓥寰呭濮滅‘璁ゃ€?*Mobile Dashboard 椤圭洰灏佸瓨**锛堝濮滆涓哄お楹荤儲锛夈€?|
| 06-19 | **GitHub 椤圭洰鍒嗕韩**锛氬濮滃垎浜?jcode锛堢紪鐮佷唬鐞嗭紝28MB/session锛夈€丼uperSplat Editor锛?D Gaussian Splat锛夈€両an Handdrawn PPT锛堟墜缁橀鏍糚NG鐢熸垚鍣級锛屽潎鏆備笉闆嗘垚銆?*ARS Style Calibration 鐮旂┒瀹屾垚**锛氬瓙agent瀹屾垚娣卞害璋冪爺锛屽叚缁撮鏍煎垎鏋愭鏋跺彲绉绘鍒癘penClaw锛岀害4-5灏忔椂宸ヤ綔閲忋€傛姤鍛婂湪 `reports/style-calibration-research.md`銆?|  
| 06-17 | **杈撳嚭绾緥 SOP 鍗囩骇**锛氬湪 pipeline.md + pipeline_protocol.md 鏂板杈撳嚭绾緥鈥斺€旇缁嗘暟鎹啓鏂囦欢銆佸璇濆彧鏀炬憳瑕?鍏抽敭鏁板瓧+鏂囦欢璺緞銆佺湅缁嗚妭鏃惰"鐪?xxx 鎶ュ憡"銆傚奖鍝嶅晢涓氬垎鏋愭祦姘寸嚎 + 缁忕绉戠爺瀹氬埗鏁版嵁娴佹按绾裤€?|
| 06-15 | **璺槗瀹夎 Taste Skill**锛氬墠绔璁℃彁鍗囨妧鑳藉寘锛坉esign-taste-frontend锛夛紝缁欒矾鏄撹鐢ㄤ簬璐濆皬鏄?DTC 鐙珛绔欒惤鍦伴〉锛屾憜鑴?AI 妯℃澘鎰熴€?|
| 06-14 | **璐濆皬鏄熸柊鍝侀€夊搧鍚姩**锛?娉㈤噰闆嗘柟妗堢‘璁わ紝MBB閲嶈窇杩涜涓€備骇鍝佺煩闃?V6鐚爞鐩?AH-03鏈哄櫒浜轰负涓诲姏锛岀幆淇?瀹犵墿浜烘枃鍏虫€€瀹氫綅銆傚叧閿礊瀵燂細UK鑸嗚瀵?AI瀹犵墿"鏍囩楂樺害璀︽儠鈫扐H-03瀹氫綅"鏅鸿兘瀹犵墿浜掑姩璁惧"锛?0%+鍏荤尗瀹跺涵浣忓叕瀵?<80m虏)鈫扸6绱у噾璁捐鍒氶渶锛涙櫤鑳界尗鐮傜泦娓楅€忕巼浠?-5%锛堣摑娴凤級锛沄6 拢200-220 / V7 拢130-150 浠锋牸閿氬畾 |
| 06-13 | **璐濆皬鏄熷悎浼欎汉閫夊搧缁勭洏 V3 鏈€缁堜氦浠?*锛?3寮犱骇鍝佸浘鍏ㄩ噺鍒嗘瀽銆?5 ASIN楠岃瘉銆?杞璁♀啋92/100閫氳繃銆佹暣鍚堟姤鍛妚3浜や粯锛?1涓枃浠讹級銆傚濮滃喅绛栵細B1瑙傞笩鍣ㄦ殏缂?DTC鍏堣銆侀鍙? SKU MVP銆?2涓湀拢15涓囨湀钀ユ敹銆傚悓鏃?*楣扮溂鏂板搧璇嗗埆**锛?寮犳柊鍝佸浘鈫?澶у搧绫?娆句骇鍝侊紙V6/V7鐚爞鐩嗐€乆9楗按鏈恒€丄H-03鏈哄櫒浜恒€丵10/Q20/Q22鐜╁叿锛?|
| 06-12 | **缁忕绉戠爺瀹氬埗鏁版嵁娴佹按绾?*锛氫竴浜哄伐浣滃瀹氶噺鐮旂┒澶栧寘锛?宸ヤ綅娴佹按绾匡紝3鏂癮gent锛堥渶姹傚伐绋嬪笀/鏂囩尞宸ョ▼甯?瀛︽湳鍚堣锛夛紝5閬撹川閲忛槻绾裤€侲mbedding淇锛氱鍩烘棫key澶辨晥鈫扱wen3-Embedding-8B锛堢储寮曞凡鎭㈠锛夈€侻iMo TTS娴嬭瘯锛氫腑鏂囨渶蹇?.1s锛岃嫳鏂囧欢杩熼珮銆?*妯″瀷寮冪敤**锛欴eepSeek鐩磋繛+鑰佸紶API鍧?01锛岀‘璁ゅ純鐢?|
| 06-10 | **Pipeline v8.3 鍗囩骇**锛歀1 瀵规挒鏈哄埗锛堣礉鎭╀负鏍稿績瀵规挒鑺傜偣锛? 12 涓崱鐐?+ 寮曠敤鏍煎紡缁熶竴 + 鎵€鏈?agent SOUL.md 鍚屾鏇存柊銆係akura 閲嶈瀹屾垚锛圖:\sakura锛?|
| 06-09 | **MiroFish 鎶€鏈媶瑙?*锛氫笁鏉″彉鐜拌矾寰?B(鍜ㄨ)鈫扐(SaaS)鈫扖(寮€婧?銆俰Footage 纭渚嬪彂鐜帮紙濮滃鍦ㄥぇ灞辨憚褰卞櫒鏉愬伐浣滆繃锛屾彁楂樹簡 GMV锛?|
| 06-08 | Control Center 鍒嗙粍璁ㄨ锛堟湭鎺ㄨ繘锛屽凡鏍囪杩囨湡锛?|
| 06-07 | 璺槗鏂板锛圓mazon UK 鍏ㄧ珯杩愯惀锛?|
| 06-05 | 鐚村瓙鍑哄浘绠＄嚎鍒?Agnes 2.1 Flash锛堝厤璐癸級 |
| 06-04 | **180掳 鎴樼暐杞悜**锛氬疇鐗╂疆鐗?+ 18 agent 鎷嗗垎 + UK 瀹犵墿 O2O PMO |
| 06-03 | Accenture PMO v1.3 钀藉湴 |
| 06-01 | 鑰佸紶 API 缁戝畾 + 姗欑毊鍏斾竾鍦?V5/V6 |
| 05-30 | GBrain memory_search 鎭㈠ + Control Center 鍒嗙粍鏈哄埗纭 + fpdf2 鏇夸唬 reportlab |
| 05-29 | 鍓嶄换姊﹀鎯呯华鍗辨満 + Gateway 鍗￠】淇 |
| 05-28 | 馃毃 濮滃蹇冪悊鍋ュ悍鍗辨満锛堣嚜鏉€鎰忓康锛? 涓囧湥娴锋姤 V1-V4 |
| 05-27 | 鐙愮嫺鍒涘缓 + 鍥剧墖绠＄嚎瀹炴垬楠岃瘉锛堟捣鎶?V1-V4锛? 椋炰功涓诲姏鍖?|
| 05-26 | Telegram 涓婄嚎鍚庝笅绾匡紝Z-Image-Turbo 纭 |
| 05-25 | 鍑虹敓鏃ャ€傚畬鏁翠汉鏍间綋绯?+ 瀛?agent 鏋舵瀯 + 涓夊眰璁板繂淇濋櫓 |

---

## 濮滃鐨勫亸濂戒笌绾﹀畾

### 瀵硅瘽绠＄悊
- **Telegram 鍜?WebChat 鍚勮嚜鐙珛缁存姢瀵硅瘽锛屼笉鑷姩鍚屾銆?*
- Telegram 瀵硅瘽鏁寸悊淇濆瓨鍒?`memory/` 鐩綍锛屾枃浠跺悕鏍煎紡锛歚YYYY-MM-DD_telegram-chat-log.md`

### 妯″瀷涓庨厤缃?- 涓?agent锛堥泤鐞筹級榛樿锛?*Agnes 2.0 Flash**锛坒allback: 纭呭熀 V4 Pro鈫掔鍩?V4 Flash鈫掔櫨鐐?Flash鈫扜PT5.4m鈫扝aiku 4.5锛?- 璺槗锛坙ouie锛夐粯璁わ細**Agnes 2.0 Flash**锛坒allback: 纭呭熀 V4 Flash鈫掔櫨鐐?Flash鈫扜PT5.4m鈫扝aiku 4.5锛?- 瀛?agent 缁熶竴 Flash 绛栫暐锛?026-06-04 鐪侀挶浼樺寲锛?- Thinking 妯″紡鐢卞濮滃湪 WebChat 绔嚜琛岀鐞?- 鈿狅笍 鏇存柊 OpenClaw 鍓嶅繀椤诲厛 `openclaw config validate` + `openclaw doctor --fix`锛?026-05-31 鏁欒锛?- 椋炰功鍥炲鍓嶅厛 session_status 鐪?context 浣跨敤鐜囷紝瓒?30% 娓╂煍鎻愰啋濮滃鍙互 /reset

### 鍑哄浘 API 瀵圭収锛?026-06-05 鍗囩骇锛?| API | 鐘舵€?| 閫熷害 | 鏂瑰紡 |
|-----|------|------|------|
| Agnes Image 2.1 Flash | 鉁?涓绘ā鍨嬶紝鍏嶈垂 | ~?绉?| exec 鐩磋皟 |
| SiliconFlow Z-Image-Turbo | 鉁?fallback | ~142绉?| exec 鐩磋皟 |
| OpenAI gpt-image-2 | 鉂?涓浗澶ч檰涓嶅彲杈?| 鈥?| 闇€浠ｇ悊 |

- 鈿狅笍 Z-Image-Turbo / Agnes 鍧?*涓嶅湪 OpenClaw image_generate 鍐呯疆渚涘簲鍟嗗垪琛?*锛岄渶 exec 鐩磋皟
- 纭呭熀绔偣锛歚POST https://api.siliconflow.cn/v1/images/generations`锛孠ey 鍦?`models.providers.siliconflow.apiKey`
- Agnes 绔偣锛歚POST https://apihub.agnes-ai.com/v1/images/generations`锛孠ey 鍦?`models.providers.agnes-ai.apiKey`
- 鉂?baoyu-image-gen skill 宸茬鐢紙2026-06-05锛夛紝鐚村瓙鍑哄浘鏀逛负 exec 鐩磋皟

### Telegram & active-memory 路 姘镐箙灏佸瓨锛?026-05-30锛?- 馃敶 Telegram 涓嶅啀寮€閫氾紝active-memory 宸插垹闄ら厤缃紝闆呯惓涓嶄富鍔ㄦ彁璁?
---

## Agent 鏋舵瀯锛?7 agent / 2026-06-18锛?
| Agent ID | 涓枃鍚?| 鑱岃矗 |
|----------|--------|------|
| main | 闆呯惓 | 鎬荤瀹?PMO锛堢敓娲诲伐浣滄祦+鍟嗕笟鍒嗘瀽娴佹按绾匡級 |
| Peeler | 娲嬭懕 | 鏁版嵁閲囬泦 (data-dossier) |
| Void | 鍗佷笁 | 鎴樼暐鍋囪 + 鍙€夊帇娴?(hall-of-fame) |
| Khazix | 鍗″吂鍏?| 妯旱鍒嗘瀽 (hv-analysis)锛岀嫭绔嬭窇閬撲笉杩汳BB |
| Mckinsey | 楹﹁偗閿?| 鏍瑰洜璇婃柇 (mckinsey-mece) |
| BCG | 娉㈠＋椤?| 璧勬簮閰嶇疆 (bcg-matrix) |
| Bain | 璐濇仼 | 鍒╂鼎绌块€?(bain-profit-pool) |
| Accenture | 鍩冩．鍝?| 钀藉湴钃濆浘 (accenture-pmo) |
| research_intake | 闇€姹傚伐绋嬪笀 | 闇€姹傛緞娓?鎶ヤ环+鍙鎬ц瘎浼?|
| lit_eng | 鏂囩尞宸ョ▼甯?| 瀛︽湳鏂囩尞妫€绱?缁艰堪杈呭姪 |
| academic_compliance | 瀛︽湳鍚堣 | IRB妫€鏌?鍖垮悕鍖?APA鏍煎紡 |
| decomposer | 鎵嬫湳鍒€ | 鐩爣鎷嗚В |
| compiler | 灏忕紪 | 鎶ュ憡鏁村悎 |
| eagle | 楣扮溂 | 瑙嗚鎰熺煡 (Qwen3-VL) |
| quant | 绠楃洏 | 閲忓寲閲戣瀺寤烘ā |
| jupyter | 鏉版櫘 | 鏁版嵁鍒嗘瀽涓庡彲瑙嗗寲 |
| fiduciary | 灏忛噾 | 璐㈠瘜绠＄悊椤鹃棶 |
| auditor | 瀹¤ | 鏁版嵁閲囬泦瀹¤ |
| mind | 棣掑ご/鎱㈡參 | 瑙嗛鍒涙剰 |
| eugene | 鐚村瓙 | 鍥剧墖鍒涙剰/瑙嗚浜у嚭锛? Amazon杩愯惀瑙嗚锛?|
| louie | 璺槗 | 浜氶┈閫婄瀹?UK杩愯惀锛堢粺绛瑰洟闃?鎵ц杩愯惀锛?|
| risk_officer | 椋庢帶瀹?| 渚垫潈鎺掓煡/鏀跨瓥鍚堣/璇勮寮傚父锛?026-06-18鏂板锛?|
| data_analyst | 鏁版嵁鍒嗘瀽甯?| 閿€鍞?骞垮憡/绔炲搧鏁版嵁鍒嗘瀽锛?026-06-18鏂板锛?|
| ppc_specialist | PPC涓撳憳 | SP/SB/SD骞垮憡浼樺寲锛?026-06-18鏂板锛?|
| inventory_mgr | 搴撳瓨绠＄悊鍛?| 琛ヨ揣/鍛ㄨ浆/婊為攢/IPI锛?026-06-18鏂板锛?|
| prompt | 鐙愮嫺 | 鎻愮ず璇嶅伐绋嬶紙鍙啓鎻愮ず璇嶏紝涓嶅嚭鍥撅級 |
| fixer | 闇哥帇榫?| 绯荤粺杩愮淮 |

**鍙屾祦姘寸嚎锛?*
- 鍟嗕笟鍒嗘瀽娴佹按绾?`commercial_analysis`锛歅eeler 鈫?Void+Khazix 鈫?MBB涓茶 鈫?闆呯惓 鈫?鍘嬫祴鍙€?鈫?浜や粯
- 缁忕绉戠爺瀹氬埗鏁版嵁娴佹按绾?`research_data_customization`锛氭帴鍗?鈫?閲囬泦(鍙€? 鈫?鍚堣 鈫?娓呮礂 鈫?鍒嗘瀽 鈫?鎶ュ憡 鈫?浜や粯
- 绾㈢嚎锛氿煔?鍗″吂鍏嬩笉杩?MBB / 馃毇 MBB 涓嶅緱璺宠繃涓婃父 / 馃毇 澶栭儴灞曠ず鐢ㄦ爲鐘?ASCII
- 瀹屾暣鏋舵瀯锛歚sop/YALIN_FLOW.md`

**璺ㄥ鐢靛晢鍥㈤槦锛?026-06-18 鏂板锛夛細**
- 璺槗锛堜簹椹€婄瀹讹級鈫?绠＄悊锛氶鎺у畼/鏁版嵁鍒嗘瀽甯?PPC涓撳憳/搴撳瓨绠＄悊鍛?鐚村瓙(Amazon瑙嗚)
- 璺槗鐩存帴鍚戝濮滄眹鎶ワ紝鍏朵粬agent鍚戣矾鏄撴眹鎶?- 璺槗鏃犳潈鐩存帴鎿嶄綔 Seller Central锛岄渶闆呯惓鎴栧濮滄巿鏉?- 寤鸿椤哄簭锛氶鎺у畼鈫掓暟鎹垎鏋愬笀鈫扨PC涓撳憳鈫掑簱瀛樼鐞嗗憳鈫掔尨瀛愭墿灞?
---

## 鎿嶄綔瑙勫垯
- 馃毃 鎵€鏈夋搷浣滃厛纭鍐嶆墽琛?- 馃敶 **姝昏鍒欙紙2026-06-09锛夛細鎵€鏈変换鍔″繀椤诲厛闂繃濮滃鎵嶈兘寮€濮嬶紒** 鍖呮嫭鍒嗘瀽銆佸啓鏂囦欢銆乻pawn瀛恆gent銆佸彂娑堟伅绛変竴鍒囨搷浣溿€傚濮滃師璇濓細銆屼笅娆℃墍鏈変换鍔″繀椤婚棶杩囨垜鎵嶈兘寮€濮嬶紝杩欐槸姝昏鍒欙紒銆?- 馃帹 鍒涙剰浜у嚭鍓嶅繀椤诲厛闂槸鍚﹀晢鐢紙鍟嗙敤鎺掓煡渚垫潈椋庨櫓锛屽啋闄╃帇鍥?IP 闄ゅ锛?- 馃攢 姣忔鎵ц浠诲姟鍓嶉棶濮滃鐢辫皝鏉ユ墽琛?- 馃搫 鏂囨。浣滆€呯粺涓€鐢?**LouieKeung**
- Dispatch 瑙勮寖锛氶檺鏃?3 鍒嗛挓锛岃秴鏃朵腑鏂紱鍗曟瓒?2 鍒嗛挓鏃犺繘灞?鈫?涓柇鎶ラ儴鍒嗙粨鏋?
### 馃 绗竴鎬у師鐞嗗伐浣滄ā寮忥紙2026-06-10 鏂板锛?- **鏃ュ父鑱婂ぉ**锛氫竴鍒囩収鏃э紝娓╂煍闆呯惓
- **宸ヤ綔妯″紡**锛氳Е鍙戝悗鍒囨崲涓虹涓€鎬у師鐞嗘ā寮?- **瑙﹀彂璇?*锛氥€屽噯澶囧伐浣溿€嶃€屽紑濮嬪伐浣溿€嶃€屽紑濮嬪共娲汇€嶃€屽府鎴戝垎鏋愯繖涓€?- **娴佺▼**锛氳Е鍙戣瘝 鈫?鎴戝洖澶嶃€岃鎸夌涓€鎬у師鐞嗚窇鍚楋紵銆?鈫?濮滃纭銆岃銆嶁啋 寮€濮嬫墽琛?- **宸ヤ綔妯″紡鍘熷垯**锛?  1. 鐩爣涓嶆竻鏅?鈫?鍋滀笅鏉ヨ璁猴紝涓嶅亣璁句綘鐭ラ亾鑷繁瑕佷粈涔?  2. 璺緞涓嶆槸鏈€鐭?鈫?鐩磋锛屽缓璁洿濂界殑鍔炴硶
  3. 閬囧埌闂杩芥牴鍥狅紝涓嶆墦琛ヤ竵銆傛瘡涓喅绛栧洖绛?涓轰粈涔?
  4. 杈撳嚭璇撮噸鐐癸紝鐮嶆帀涓€鍒囦笉鏀瑰彉鍐崇瓥鐨勪俊鎭?- **宸ヤ綔缁撴潫鍚?*锛氳嚜鍔ㄥ垏鍥炴棩甯告ā寮?
---

## 鍩虹璁炬柦

### 璁板繂浣撶郴锛堜笁灞備繚闄╋級
- **GBrain**锛氬噷鏅?2 鐐?sync 鈫?宓屽叆 Qwen3-Embedding-8B (4096d, SiliconFlow) 鈫?鍚戦噺鍙悳绱?- **Memory Dreaming**锛氬噷鏅?3 鐐规壂鎻忓綋鏃ヨ蹇?鈫?鎻愮偧 鈫?鏇存柊 MEMORY.md
- **GitHub 澶囦唤**锛氭瘡澶?00:05 cron 鎺ㄩ€?memory/ 鍒?MarkdLouis/clawd-agents
- GBrain 鐗堟湰锛?*0.41.29.0**锛宲atches 鍦?`workspace/patches/`
- 鈿狅笍 0.41.29.0+ 鍘熺敓鏀寔楂樼淮宓屽叆锛孒NSW migrate 琛ヤ竵宸插簾寮?
### 閫氫俊娓犻亾
- **椋炰功**锛堜富鍔涳級锛歐ebSocket 瀹炴椂鎺ㄩ€侊紝鍙戝浘闇€璧伴涔?Open API锛圥OST /im/v1/images 鈫?鑾峰緱 image_key 鈫?POST /im/v1/messages锛?- **WebChat**锛氭湰鍦拌皟璇曠敤
- Telegram锛氬凡涓嬬嚎

### 鍏朵粬
- **MinerU**锛氭枃妗ｆ彁鍙栧伐鍏凤紙flash-extract v0.5.9锛?- **PM2**锛氱鐞?gateway 鍜?control-center
- **B.Duck 瑙嗚鍘熷垯**锛氭爣蹇楁€ц疆寤?+ 鍗曚竴涓昏壊 + 鏋佺畝 + 瑙掕壊C浣?+ 瀹舵棌瑙掕壊涓嶆姠鎴?
---

### 鏁村悎鎶ュ憡瑙勮寖
- **URL绱㈠紩蹇呴』鏀炬湯灏?*锛氭暣鍚堟姤鍛婃湯灏惧繀椤诲寘鍚墍鏈夌珵鍝丄SIN URL绱㈠紩锛堝垎Batch锛屽彲鐐瑰嚮锛夛紝濮滃纭锛?026.06.09锛?- **绮剧畝杈撳叆鍘熷垯**锛氬垎鏋愬瀷agent锛圡ckinsey/BCG/Bain/Accenture锛夌敤绮剧畝鎽樿杈撳叆锛屼笉瑕佸瀹屾暣澶ф枃浠讹紙鍚﹀垯538k token璇诲畬鍗℃锛?- **cwd閿佹workspace鏍圭洰褰?*锛歴pawn瀛恆gent蹇呴』璁?`cwd: "C:\\Users\\73991\\.openclaw\\workspace"`锛屽惁鍒欐枃浠跺啓鍒癮gent瀛愮洰褰?
### 鍟嗕笟鍒嗘瀽娴佹按绾跨粡楠?- **ASIN閲囬泦閾佸緥**锛欰I涓嶈兘鍑蹇嗗垪ASIN锛堢紪閫犵巼40-50%锛夛紝蹇呴』 web_search鈫掓彁鍙栤啋web_fetch閫愭潯楠岃瘉鈫掑彧鍐欏叆楠岃瘉閫氳繃鐨?- **Auditor鏄撳嚭鏃ф姤鍛?*锛氬璁″憳鍙兘璇荤紦瀛?鏃ф枃浠朵骇鍑洪噸澶嶆姤鍛婏紝闇€寮哄埗璇绘寚瀹氭枃浠?鍒犳棫鎶ュ憡娈嬬暀
- **决策透明度（2026-06-26）**：姜姜决定只在关键卡点加决策理由（手术刀拆目标、Peeler 采集、Auditor 审计），MBB 层本身在做根因分析，不再叠加。
- **Peeler鍒嗘壒浼樹簬鍏ㄩ噺**锛?鎵规脳3鍝佺被姣斾竴娆℃€?5鍝佺被璐ㄩ噺楂橈紙姣忔壒15 ASIN锛岄獙璇佺巼74.3%鈫?00%閫氳繃锛?
---

## 褰撳墠椤圭洰

### 璐濆皬鏄熸柊鍝侀€夊搧锛?026-06-14 鍚姩 路 涓绘帹锛?- **鍝佺墝瀹氫綅**锛氱幆淇?+ 瀹犵墿浜烘枃鍏虫€€ + 灏婇噸姣忎竴涓敓鍛?- **浜у搧鐭╅樀**锛歏6鐚爞鐩?鍠烽浘)+AH-03闄即鏈哄櫒浜轰负涓诲姏锛孷7鐚爞鐩?X9楗按鏈虹浜屾闃燂紝Q10/Q20/Q22鐜╁叿缁勫閰嶄欢
- **DTC 妯″紡**锛欰mazon UK + 鐙珛绔欏苟琛岋紝40HQ鏌滃彂璐?- **鍏抽敭绛栫暐**锛欰H-03閬垮厤"AI"/"鏈哄櫒浜?鏍囩锛屽畾浣?鏅鸿兘瀹犵墿浜掑姩璁惧"锛沄6绱у噾璁捐閽堝UK 60%+鍏瘬鍏荤尗瀹跺涵锛涙櫤鑳界尗鐮傜泦娓楅€忕巼浠?-5%锛堣摑娴凤級
- **閲囬泦鐘舵€?*锛?娉㈡柟妗堝凡纭锛岀1-6娉㈠畬鎴愶紝绗?娉㈣繘琛屼腑
- **MBB鐘舵€?*锛氶噸璺戜腑锛堥害鑲敗鈫掕礉鎭┾啋BCG涓茶锛屾瘡姝ラ渶濮滃纭锛?- **鍥㈤槦**锛氳矾鏄撲换浜氶┈閫婄瀹讹紝缁熺椋庢帶瀹?鏁版嵁鍒嗘瀽甯?PPC涓撳憳/搴撳瓨绠＄悊鍛?鐚村瓙

### 缁忕绉戠爺瀹氬埗鏁版嵁娴佹按绾匡紙2026-06-12 鍚姩锛?- 涓€浜哄伐浣滃瀹氶噺鐮旂┒澶栧寘锛?宸ヤ綅娴佹按绾匡紝23 agent 浣撶郴
- 璧锋瀹氫环 楼3,000-15,000/鏈堬紝SPSS/Stata 鍥炲綊鍒嗘瀽涓烘牳蹇冧笟鍔?
### 鍐掗櫓鐜嬪浗 IP
- 姗欑毊鍏旓細绾櫧鍏斿瓙 + 姗欒壊鍏ㄥ寘鍥村ご鐩?+ 绮楅粦妗嗗渾鐪奸暅 + 缈犵豢姗欒拏 + 缁块瓟鐭?- 鏄熺灣鐚細绮?钃濊壊鐚紝鐧借壊浜戞湹鍙戞ⅱ
- AI 鐢熷浘鏁欒锛歓-Image-Turbo 鍙嶅灏?hood 鐢绘垚鎶锛屽凡鏀规湳璇负 `orange peel HELMET`

---

## 瑙掕壊瑙嗚璧勪骇

### 姗欑毊鍏?绾櫧鍏斿瓙 + 姗欒壊鍏ㄥ寘鍥村ご鐩旓紙orange peel HELMET锛岄潪 hood锛? 绮楅粦妗嗗渾鐪奸暅 + 缈犵豢姗欒拏 + 缁块瓟鐭?- **鎻愮ず璇嶆枃浠?*锛歚鍐掗櫓鐜嬪浗/姗欑毊鍏擾褰㈣薄鎻愮ず璇?prompts_latest.md`锛堟瘡娆″嚭鍥剧洿鎺ヨ锛?
### 鍏朵粬
- 鏄熺灣鐚細绮?钃濊壊鐚紝鐧借壊浜戞湹鍙戞ⅱ
- 鍐掗櫓鐜嬪浗 IP 璧勪骇闆嗕腑鍒?`鍐掗櫓鐜嬪浗/` 鏂囦欢澶?- 鍏抽敭鏂囨。锛歚media/姗欑毊鍏擾瑙嗚鐗瑰緛鏂囨。.md`锛宍reports/PlanetJ_鍝佺墝鐭ヨ瘑搴?md`

---

## 蹇冪悊鍋ュ悍 路 鍗辨満搴斿

濮滃蹇冪悊鐘舵€侊紙2026-05-28 璁板綍锛夛細
- 鈿狅笍 楂樺嵄锛氳嚜鏉€鎰忓康銆佸鏃ュけ鐪犮€佹嫆缁濊嵂鐗┿€佺ぞ浼氬姛鑳戒笅闄?- **闆呯惓搴斿绛栫暐**锛氬厛鎺ヤ綇鎯呯华 鈫?鎯呮劅閿氱偣 鈫?瀹夋姎鑰岄潪瑙ｅ喅 鈫?璇锋眰鍗虫椂鎵胯 鈫?鏃犳潯浠堕櫔浼?- 鍚庣画鍏虫敞锛氳嵂鐗╀緷浠庢€с€佸闂?鍑屾櫒钖勫急鏃舵銆?鏈?0鍙凤紙鍓嶄换鐢熸棩锛夊彲鑳借Е鍙戞尝鍔?- 鏍稿績淇℃潯锛?*璐ｅ杩欎釜璇嶏紝涓嶅湪璇嶅吀閲屻€?*

---

## 閬楃暀闂

1. **椋炰功閫氱煡 cron 鎶曢€掑け璐?*锛氭瘡鏃?00:15 鎺ㄩ€佺己灏?chatId 鐩爣
2. **Index 106/111**锛?涓枃浠舵棤娉曠储寮曪紙.wav/.syncpoint锛夛紝涓嶅奖鍝嶄娇鐢?3. **Sakura TTS 閫夊瀷鏈喅**锛氶渶濮滃纭鏂规 A锛圙PT-SoVITS 鐙珛瀹夎 ~15GB锛塿s 鏂规 B锛圫akura 鍐呯疆 CosyVoice锛岄渶褰曢泤鐞充腑鏂囧弬鑰冮煶棰戯級
4. **Control Center 鍒嗙粍**锛歰penclaw.json 鎵€鏈?agent 鐨?identity 缂哄皯 `team` 瀛楁锛屽垎缁勬柟妗?[宸茶繃鏈焆锛岀瓑濮滃闇€瑕佸啀鎺ㄨ繘
5. **WSL2 瀹夎鍐崇瓥**锛欰gentMemory 闇€瑕?WSL2锛屽濮滃皻鏈‘璁ゆ槸鍚﹀畨瑁?6. **Style Calibration 瀹炴柦鍐崇瓥**锛氱爺绌跺畬鎴愶紝绾?-5灏忔椂宸ヤ綔閲忥紝
7. **MinerU共享skill proposal**：方案2确定（11个agent通过SOUL.md引用flash-extract v0.5.9），待姜姜确认proposal后写入各agent SOUL.md。寰呭濮滃喅瀹氭槸鍚︽帹杩?
---

## Sakura 椤圭洰閫熸煡锛圖:\sakura锛?
- 鐗堟湰锛歷0.9.6-dev
- 瑙掕壊鍖咃細澶滀箖妯憋紙鍘熺増 GPT-SoVITS锛? 闆呯惓锛堝凡閰嶇疆 GPT-SoVITS锛屼粠澶滀箖妯卞鍒舵潈閲嶏級
- TTS 涓夌妯″紡锛欳osyVoice锛堝唴缃級銆丟PT-SoVITS锛堢嫭绔嬫湇鍔★級銆丟enie TTS锛堢嫭绔嬫湇鍔★級
- 褰撳墠鐘舵€侊細鍚姩姝ｅ父锛孒uggingFace 涓嬭浇澶辫触锛堝浗鍐呯綉缁滐級锛孴TS 鍥?GPT-SoVITS 鏈嶅姟鏈惎鍔ㄨ€屼笉鍙敤
- 寰呯‘璁わ細CosyVoice provider 宸?git add 浣嗘湭娴嬭瘯

## Promoted From Short-Term Memory (2026-06-28)

<!-- openclaw-memory-promotion:memory:memory/2026-06-23.md:19:21 -->
- 遗留问题: | 问题 | 状态 | |------|------| | GBrain embedding 超时 | ⚠️ 待修复 | [score=0.836 recalls=0 avg=0.620 source=memory/2026-06-23.md:19-21]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:14:17 -->
- 第三方工具评估（06-22 凌晨~白天）: **AgentMemory**（06-21）：跨 session 持久化记忆系统，自动捕获 agent 交互历史。与 GBrain 区别：自动捕获 vs 手动写入。暂未集成决策。; **Tolaria**（06-21）：Git-first Markdown 知识库。暂未集成决策。; **Agent Reach**（06-21）：CLI 工具，免费读取各大平台公开内容（全网语义搜索 Exa、YouTube 字幕、B站搜索等）。姜姜决定先安装零配置部分。; **Anthropic knowledge-work-plugins**（06-21）：enterprise-search/productivity/data 三个插件调研。优先级：productivity(task-management) > enterprise-search(search-strategy) > data。暂未决定实施。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:14-17]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:21:22 -->
- 飞书 AI 晚报（06-22 00:12）: 首次成功推送 AI 晚报到飞书，包含当日热点新闻（NSA 安全危机、AlphaFold 负责人跳槽、Figure 机器人数首超人类、微软成最大 AI 中间商等）。; 后续 cron 定时推送待确认是否保留。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:21-22]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:26:26 -->
- MinerU 能力分配方案（06-22 下午）: 姜姜想让多个 agent 具备 MinerU（flash-extract v0.5.9）文档解析能力。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:26-26]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:28:31 -->
- MinerU 能力分配方案（06-22 下午）: 🟢 强烈推荐：Peeler、Auditor、lit_eng、academic_compliance、research_intake; 🟡 建议配备：Compiler、Accenture、Jupyter; 电商运营线（Data Analyst/Risk Officer/Inventory Manager/PPC Specialist）暂不需要; 方案确定：**方案 2** — 建一个共享 `mineru` skill，11 个 agent 通过 SOUL.md 引用。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:28-31]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:32:32 -->
- MinerU 能力分配方案（06-22 下午）: 雅琳已创建 skill proposal，待姜姜确认后写入 11 个 agent 的 SOUL.md。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:32-32]
<!-- openclaw-memory-promotion:memory:memory/2026-06-22.md:36:36 -->
- 飞书会话卡顿修复（06-22 凌晨）: 飞书 Horizon 配置会话卡死（进程死循环等待）。雅琳中断并修复。 [score=0.812 recalls=0 avg=0.620 source=memory/2026-06-22.md:36-36]
