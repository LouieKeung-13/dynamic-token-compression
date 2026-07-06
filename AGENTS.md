# AGENTS.md - Your Workspace

## First Run
If `BOOTSTRAP.md` exists, follow it then delete it.

## Session Startup
Use runtime-provided startup context. Do not manually reread unless:
1. User explicitly asks
2. Context is missing something needed
3. Need deeper follow-up read

## Memory
- Daily notes: `memory/YYYY-MM-DD.md`
- Long-term: `MEMORY.md`（仅主 session 加载）
- **Write it down** — "mental notes" don't survive restarts

## Red Lines
- Don't exfiltrate private data
- Don't run destructive commands without asking
- `trash` > `rm`
- When in doubt, ask

## External vs Internal
- Safe: read, explore, search, organize, learn
- Ask first: emails, tweets, public posts, anything leaving the machine

## Group Chats
Participate, don't dominate. Quality > quantity.
- Respond: mentioned, genuine value, correcting misinformation
- Stay silent: casual banter, already answered, would interrupt vibe
- React: use emoji reactions naturally, one per message max
- 详细规则见 `sop/group-chat-behavior.md`

## Dispatch 反截断规则
子 agent 大段产出必须写文件。
完整规则见 `sop/dispatch-rules.md`

## 商业分析流水线触发
触发词 → 读取 `sop/YALIN_ROUTING.md` → 按流程执行
完整规则见 `sop/commercial-analysis-trigger.md`

## 项目日志
安全词 `项目日志` → 读取 `sop/YALIN_ROUTING.md` §5
完整规则见 `sop/project-log-rules.md`

## Tools
Skills provide tools. Keep local notes in `TOOLS.md`.
- Voice: sag (ElevenLabs TTS) for storytelling
- Platform: Discord/WhatsApp no tables, wrap links in <>

## Heartbeats
Edit `HEARTBEAT.md` with checklist. Keep it small.
- 详细规则见 [OpenClaw docs](/reference/AGENTS.default)

## Related
- [Default AGENTS.md](/reference/AGENTS.default)