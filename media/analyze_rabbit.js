const https = require('https');
const fs = require('fs');

const API_KEY = process.env.OPENAI_API_KEY;
const BASE = 'api.siliconflow.cn';

function callVL(imageB64, imageName, prompt) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({
      model: 'Qwen/Qwen3-VL-32B-Instruct',
      messages: [{
        role: 'user',
        content: [
          {
            type: 'image_url',
            image_url: { url: `data:image/png;base64,${imageB64}` }
          },
          {
            type: 'text',
            text: prompt
          }
        ]
      }],
      max_tokens: 2000,
      temperature: 0.3
    });

    const req = https.request({
      hostname: BASE,
      path: '/v1/chat/completions',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + API_KEY
      }
    }, (res) => {
      let body = '';
      res.on('data', d => body += d);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(body);
          if (parsed.choices && parsed.choices[0]) {
            resolve({ name: imageName, text: parsed.choices[0].message.content });
          } else {
            resolve({ name: imageName, error: body.substring(0, 500) });
          }
        } catch(e) {
          resolve({ name: imageName, error: 'parse error' });
        }
      });
    });
    req.on('error', e => reject(e));
    req.write(data);
    req.end();
  });
}

async function main() {
  const workspaceMedia = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\橙皮兔素材';
  const files = ['1.png', '2.png', '3.png'];

  const prompt = `请非常详细地描述这张图片中的角色视觉特征，这是用于之后AI图像生成的角色参考文档。请按以下格式输出：

【角色名称】橙皮兔

【整体比例】
- 头身比
- 体型特征

【头部】
- 头部上的装饰物（香橙皮头套）：颜色、纹理、形状、覆盖范围
- 耳朵：颜色、形状、长度、位置、内外耳的颜色差异
- 眼睛：形状、颜色、风格、眼镜框的形状和颜色
- 鼻子：颜色、形状、位置
- 嘴巴：可见吗？什么表情？

【身体】
- 身体颜色
- 手臂/前爪：颜色、形状
- 腿部/脚：颜色、形状
- 身体上的标志性物品：绿色魔石的位置、颜色、形状

【姿势与角度】
- 这张图中角色的具体姿势
- 拍摄角度

【配色方案】
- 列出所有颜色及其具体位置（尽可能精确，如"暖橙色 #FF8C00"）

【背景】
- 背景是什么颜色？透明吗？

【关键视觉锚点】
- 列出3-5个让人一眼认出这是橙皮兔的关键特征

请用中文输出，尽可能详尽。`;

  console.log('Starting VL analysis of 3 images...\n');

  const results = [];
  for (const f of files) {
    const imgPath = `${workspaceMedia}\\${f}`;
    const imgB64 = fs.readFileSync(imgPath).toString('base64');
    console.log(`Analyzing ${f} (${Math.round(imgB64.length/1024)}KB base64)...`);
    const result = await callVL(imgB64, f, prompt);
    results.push(result);
    console.log(`  ✓ ${f} done\n`);
  }

  // Save results
  const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\橙皮兔_视觉特征文档.md';
  let md = '# 橙皮兔 · 视觉特征文档\n\n';
  md += `> 由 Qwen3-VL-32B 自动分析生成 | ${new Date().toISOString()}\n\n`;
  md += '---\n\n';

  for (const r of results) {
    md += `## 素材：${r.name}\n\n`;
    md += r.text + '\n\n---\n\n';
  }

  // Summary section
  md += `## 综合视觉特征总结\n\n`;
  md += `### 固定不变的元素（三张图共有的）\n`;
  md += `- 待手动整理\n\n`;
  md += `### 三张素材的不同之处\n`;
  md += `- 姿势不同：站立挥手 / 侧姿捂嘴 / 坐姿直视\n`;
  md += `- 表情不同：眨眼俏皮笑 / 害羞眨眼 / 呆萌直视\n\n`;

  fs.writeFileSync(outPath, md, 'utf8');
  console.log('Document saved to:', outPath);
  console.log('Total chars:', md.length);
}

main().catch(e => console.error('Fatal:', e));
