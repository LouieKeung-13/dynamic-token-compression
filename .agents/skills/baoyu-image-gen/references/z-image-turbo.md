# Z-Image-Turbo 出图 API 调用指南（Fallback）

> 用途：猴子主模型 Agnes 2.1 故障时，fallback 用硅基 Z-Image-Turbo 出图。
> 端点：`POST https://api.siliconflow.cn/v1/images/generations`

## 基本调用

```bash
curl -X POST https://api.siliconflow.cn/v1/images/generations \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Tongyi-MAI/Z-Image-Turbo",
    "prompt": "a white rabbit wearing an orange peel helmet, cel-shaded style",
    "image_size": "1024x1024"
  }'
```

## 返回格式

```json
{
  "data": [
    {
      "b64_json": "base64图片数据",
      "revised_prompt": "优化后的提示词"
    }
  ]
}
```

## 常用参数

| 参数 | 类型 | 说明 |
|------|------|------|
| `model` | string | 固定 `Tongyi-MAI/Z-Image-Turbo` |
| `prompt` | string | 正向提示词 |
| `negative_prompt` | string | 反向提示词 |
| `image_size` | string | 格式 `宽x高`，如 `1024x1024` |
| `batch_size` | int | 生成数量 1-4 |
| `seed` | int | 随机种子，复现用 |
| `num_inference_steps` | int | 推理步数 1-100，默认 20 |
| `guidance_scale` | number | 提示词遵循度，默认 7.5 |

## 尺寸推荐

| 比例 | 推荐尺寸 |
|------|---------|
| 1:1 | `1024x1024` |
| 9:16 | `720x1280` |
| 16:9 | `1280x720` |
| 3:4 | `960x1280` |

## 注意事项

- API key 从 `.agnes-api-key` 文件读取（如果不存在，尝试从 config 中读取硅基 API key）
- 生成速度约 30-60 秒/张
- b64_json 需要 base64 解码后保存为 .png
- 返回的 b64_json 可能较大，注意内存使用
- 如果请求超时（>120秒），视为失败，报部分结果

## 完整 Python 脚本模板

```python
import requests, base64, json, sys

API_KEY = open(".agnes-api-key").read().strip()
if not API_KEY:
    # Fallback: try siliconflow key from system env or config
    import os
    API_KEY = os.environ.get("SILICONFLOW_API_KEY", "")

prompt = sys.argv[1] if len(sys.argv) > 1 else "a cute rabbit"
output_path = sys.argv[2] if len(sys.argv) > 2 else "output.png"

resp = requests.post(
    "https://api.siliconflow.cn/v1/images/generations",
    headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
    json={
        "model": "Tongyi-MAI/Z-Image-Turbo",
        "prompt": prompt,
        "image_size": "1024x1024"
    },
    timeout=120
)
resp.raise_for_status()
result = resp.json()
image_bytes = base64.b64decode(result["data"][0]["b64_json"])
with open(output_path, "wb") as f:
    f.write(image_bytes)
print(output_path)
```
