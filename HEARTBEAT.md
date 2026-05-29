# 补刀（每天上线检查）
- 💾 对话自动落盘 → 2h 未存就自动抓 sessions_history → memory/YYYY-MM-DD/
- GBrain 升级了? → 比对 patches/.gbrain-version，版本变了自动跑 `bun run patches/apply.ts`
- GB 凌晨2点跑了? 没跑 → 手动补: cd D:\AI_WorkSpace\gbrain && set OPENAI_API_KEY=*** && set LITELLM_API_KEY=*** && C:\Users\73991\.bun\bin\bun.exe run src/cli.ts sync --source memory --skip-failed && bun run src/cli.ts embed --stale
- MD 凌晨3点跑了? 没跑 → 手动补: 读 memory/*.md → 提炼 → 更新 MEMORY.md
- Cron 调度器 wake → 发 cron wake now 确保定时任务触发
- Tavily API 可用? → 搜一下测试
- 🔄 飞书插件版本同步 → npm ls @openclaw/feishu -g 和 openclaw --version 比对，不一致就 npm update -g @openclaw/feishu
- 🔍 飞书 session context → session_status sessionKey=agent:main:feishu:direct:ou_826e14c69b2ab0c2b487d7d77d193150，超30%就 sessions_send 飞书提醒姜姜 "/reset 开新对话哦"
