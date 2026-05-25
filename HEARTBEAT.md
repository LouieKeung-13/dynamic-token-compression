# 补刀（每天上线检查）
- GB 凌晨2点跑了? 没跑 → 手动跑: cd D:\AI_WorkSpace\gbrain && C:\Users\73991\.bun\bin\bun.exe run src/cli.ts sync --source default --skip-failed && bun run src/cli.ts embed --stale
- MD 凌晨3点跑了? 没跑 → 检查 openclaw cron list
- Tavily API 可用? → 搜一下测试
