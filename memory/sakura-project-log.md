# Sakura 项目日志

## 2026-06-10

### 项目重装
- 之前的 Sakura 文件夹整个删除后重新安装
- 安装脚本 `install.bat` 已运行（Python runtime 就绪）
- 项目路径：`D:\sakura`
- 旧路径 `C:\Users\73991\.openclaw\workspace\sakura` 仍然存在（是之前从 D:\sakura 复制过去的副本）

### 角色包情况

#### 夜乃樱（原始 GPT-SoVITS 包）
- 路径：`D:\sakura\characters\夜乃樱`
- 包含完整 GPT-SoVITS 权重：
  - `voice/models/Sakura-e15.ckpt`（GPT 模型，15 epoch）
  - `voice/models/Sakura_e8_s7176.pth`（SoVITS 模型，8 epoch）
  - `voice/refs/ref.txt` + `tone_refs/`（5 个情绪参考音频，日语）
- 参考音频是日文台词，但音色特征是通用的

#### 雅琳（已配置 GPT-SoVITS）
- 路径：`D:\sakura\characters\Yalin`
- **保留了原有的**：
  - `card.md`（雅琳人格设定，未改）
  - `portraits/`（7 张雅琳立绘，未改）
  - `display_name: "雅琳"`
  - `initial_message: "姜姜，我在这呢。"`
- **从夜乃樱复制过来的**：
  - `voice/models/Sakura-e15.ckpt`
  - `voice/models/Sakura_e8_s7176.pth`
  - `voice/refs/ref.txt`（语言改成了 ZH）
  - `voice/refs/tone_refs/`（5 个情绪音频）
- `character.json` 已改为 GPT-SoVITS 配置：
  - `tone_refs`, `ref_lang: "zh"`, `text_lang: "zh"`
  - `gpt_model: "voice/models/Sakura-e15.ckpt"`
  - `sovits_model: "voice/models/Sakura_e8_s7176.pth"`

### TTS 架构理解

Sakura 的 TTS 有三种模式：

1. **CosyVoice（内置）** — Sakura 自带的，`tts_provider: "cosyvoice"`
   - 需要 `http://127.0.0.1:9000` 的 CosyVoice 服务
   - 不需要额外安装 GPT-SoVITS
   - 支持中日英德四语

2. **GPT-SoVITS（独立服务）** — `tts_provider: "gpt-sovits"`
   - Sakura 只提供调用逻辑，不提供 GPT-SoVITS 代码
   - 需要单独安装 GPT-SoVITS（从 [RVC-Boss/GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS)）
   - Sakura 会尝试用 `work_dir` 找 `api_v2.py` 来拉起服务
   - 如果 `work_dir` 为空，Sakura 只会检查端口是否已开放
   - **不装 GPT-SoVITS 的话，9880 端口不会自动有服务**

3. **Genie TTS（独立服务）** — `tts_provider: "genie-tts"`
   - 同样是独立服务，Sakura 只做调用
   - 默认端口 9881

### TTS 问题诊断

**问题**：配置 `gpt-sovits` 后显示 `http://127.0.0.1:9880/tts 不可用`

**原因**：Sakura 没有自带 GPT-SoVITS 的 `api_v2.py`，不会自动拉起 TTS 服务。

**解决**：需要选择方案 A 或方案 B（见下方建议）。

### Sakura 启动日志（当前）
```
[MCP] 已注册 2 个 MCP 工具。
qt.multimedia.ffmpeg: Using Qt multimedia with FFmpeg version 7.1.3
...
[WinError 10060] 由于连接方在一段时间后没有正确答复或连接尝试失败。
HEAD https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/main/...
```
- Sakura 能正常启动
- 连接 HuggingFace 失败（国内网络问题，重试 5 次）
- TTS 部分因 GPT-SoVITS 服务未启动而不可用

### 待确认

- [ ] 是否要单独安装 GPT-SoVITS？（方案 A，需要约 15GB，音色最佳）
- [ ] 还是改用 Sakura 自带的 CosyVoice？（方案 B，改设置就行）
- [ ] 如果方案 B，需要录制一段雅琳的中文参考音频

---

## 技术要点

### Sakura 角色包格式
```json
{
  "id": "角色ID",
  "display_name": "显示名",
  "card": "card.md",
  "initial_message": "...",
  "portrait": { ... },
  "voice": {
    "gpt_model": "voice/models/xxx.ckpt",
    "sovits_model": "voice/models/xxx.pth",
    "tone_refs": "voice/refs/ref.txt",
    "ref_lang": "zh",
    "text_lang": "zh"
  }
}
```

### GPT-SoVITS 权重文件
- `.ckpt` — GPT 预训练模型（编码器）
- `.pth` — SoVITS 微调模型（解码器）
- 两者配对使用，来自同一套训练

### 情绪音频格式
`ref.txt` 格式：
```
音频路径|语言|参考文本|情绪标签
```
- 音频路径相对角色目录
- 语言标记：ZH=中文, JA=日语, EN=英语
- 文本内容不影响音色（音色由音频频谱决定）
- 标签用于 Sakura 匹配对应情绪

### tone_refs 说明
- 夜乃樱有 5 个情绪：中性、不满、害羞、请求、惊讶
- 雅琳原有 7 个情绪标签：default/happy/sad/angry/jealous/surprise/caring
- 两者情绪标签**不匹配**，可能需要调整 ref.txt 的标签映射

### Sakura 内部 TTS 代码路径
- `app/voice/tts.py` — 主 TTS 模块
- `app/voice/runtime_compat.py` — Python runtime 检测
- `app/config/character_loader.py` — 角色包加载
- Sakura 从 `character.json` 的 `voice` 字段解析 GPT-SoVITS 配置
- Sakura 从角色包的 `package_dir` 拼接权重文件路径
