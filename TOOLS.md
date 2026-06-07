# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

## 🎨 图片生成 API 对照

### Agnes Image 2.1 Flash（推荐·免费·国内直连）
- **Base URL**: `https://apihub.agnes-ai.com`
- **端点**: `POST /v1/images/generations`
- **模型名**: `agnes-image-2.1-flash`
- **认证**: `Authorization: Bearer <API_KEY>`
- **API Key 位置**: `openclaw.json` → `models.providers.agnes-ai.apiKey`
- **支持**: 文生图 + 图生图
- **返回**: `data[0].url` 或 `data[0].b64_json`
- **Base64 输出**: 加参数 `"return_base64": true`
- **响应格式（URL）**: `"extra_body": { "response_format": "url" }`
- **⚠️ response_format 不能放顶层，必须放 extra_body**
- **⚠️ 图生图需要在 extra_body 中传 "image" 数组**
- **⚠️ Image_generate 工具不识别 agnes-ai provider，必须走 exec 直调**
- **文生图 curl 示例（Base64输出）:**
```
curl https://apihub.agnes-ai.com/v1/images/generations \
  -H "Authorization: Bearer <KEY>" \
  -H "Content-Type: application/json" \
  -d '{"model":"agnes-image-2.1-flash","prompt":"...","size":"1024x1536","return_base64":true}'
```
- **超时建议**: 60s-360s（视复杂度和负载）
- **定价**: 2026-06-01 起免费开放（无限期）

### 老张 API（备用·付费）
- **端点**: `POST https://api.laozhang.ai/v1/images/generations`
- **可用模型**: `gpt-image-1`, `gpt-image-2`, `gpt-image-2-vip`, `flux-kontext-pro`, `flux-kontext-max`
- **API Key 位置**: `openclaw.json` → `models.providers.laozhang.apiKey`
- **返回**: `data[0].b64_json` 或 `data[0].url`
- **⚠️ gpt-image-2-vip 2026-06-07 返回 503（通道满），已切换 gpt-image-2**
- **⚠️ 国内直连通畅，约80秒/张**

### SiliconFlow Z-Image-Turbo（备用·免费）
- **端点**: `POST https://api.siliconflow.cn/v1/images/generations`
- **模型名**: `Tongyi-MAI/Z-Image-Turbo`
- **⚠️ 仅支持 URL 输出，不支持 b64_json**
- **⚠️ 签名 URL 会过期，需立即下载**

---

Add whatever helps you do your job. This is your cheat sheet.

## Related

- [Agent workspace](/concepts/agent-workspace)
