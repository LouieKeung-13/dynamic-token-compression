# Sakura 项目状态记录

> 记录时间：2026-06-09 22:46 (Asia/Shanghai)
> 项目路径：D:\sakura
> 仓库：https://github.com/Rvosy/sakura
> 当前版本：v0.9.6-dev (commit 5eaf62d)

## 未提交代码
- `app/voice/cosyvoice_provider.py` — 新建文件（CosyVoice 集成）
- `app/voice/tts.py` — 已修改（集成 CosyVoice 入口）

## 当前状态清单（2026-06-09）

### ❌ 关键依赖缺失
- `runtime\python.exe` 不存在 → 需下载 runtime 或完整 release 包
- `runtime\hf-cache` 空目录 → 记忆模型未下载（sentence-transformers）
- `characters\Yalin\voice\reference` 为空 → 参考音频未放入
- 只有 Yalin 角色包 → 缺少原版 Sakura + N.A.V.I. 角色包

### ❌ 配置模板缺失
- `data/config/api.yaml` — 不存在
- `data/config/system_config.yaml` — 不存在
- `data/config/characters.yaml` — 不存在
- （注：配置实际走 `app/config/yaml_config.py` 加载，`data/config/` 下只有 `mcp.yaml` 和 `plugins.yaml`）

### ❌ 测试 & 文档
- pytest 无法运行（无 Python runtime）
- CosyVoice provider 无单元测试
- README 仍指向原版角色，未更新雅琳角色包指引
- 缺少 CosyVoice 集成说明
- 缺少 Windows MCP 工具使用说明

### ⚠️ 打包/Release
- 无 Windows release 包（sakura-v0.9.6-windows-x64.zip）
- 缺少雅琳角色包分发说明

## 下载清单

### runtime（必需）
- 完整包（推荐）：https://github.com/Rvosy/sakura/releases → `sakura-v0.9.6-windows-x64.zip`
- 仅 runtime：同一页面 → `runtime-windows-x64.zip`
- 解压覆盖到 `D:\sakura\`

### 角色包（百度网盘）
- 地址：https://pan.baidu.com/s/5ZXvAi6n6i7-OJAYeWDpprg
- 原版 Sakura + N.A.V.I. + 所有已发布角色
- 包含角色卡、立绘、参考音频、GPT-SoVITS 权重

### 记忆模型
- 首次启动自动从 HuggingFace 下载
- 目标目录：`runtime\hf-cache\`
- 模型：sentence-transformers/all-MiniLM-L6-v2

## 启动流程
1. 下载完整包 → 解压覆盖 `D:\sakura\`
2. 下载角色包 → 解压到 `characters\` 对应子目录
3. 双击 `install.bat`
4. 在 Sakura 设置里填 API Key
5. 双击 `start.bat`

## CosyVoice 集成
- 新建 `app/voice/cosyvoice_provider.py`，已 git add
- 修改 `app/voice/tts.py`，添加 CosyVoice 入口
- 模型权重需单独获取（voice/models/*.ckpt / *.pth）
