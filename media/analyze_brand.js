const https = require('https');
const fs = require('fs');

async function analyze(imgPath, label) {
  const imgB64 = fs.readFileSync(imgPath, 'base64');
  console.log(label + ': img ' + (imgB64.length/1024).toFixed(0) + 'KB');
  
  const data = JSON.stringify({
    model: 'Qwen/Qwen3-VL-32B-Instruct',
    messages: [{
      role: 'user',
      content: [
        { type: 'image_url', image_url: { url: 'data:image/jpeg;base64,' + imgB64 } },
        { type: 'text', text: '详细描述此图全部内容：所有文字（中英文）、角色名称、数据信息、配色方案、设计元素。逐条中文输出。' }
      ]
    }],
    max_tokens: 1500,
    temperature: 0.3
  });
  
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: 'api.siliconflow.cn',
      path: '/v1/chat/completions',
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Authorization': fs.readFileSync('C:/Users/73991/.openclaw/workspace/media/.sf_key','utf8').trim() }
    }, (res) => {
      let body = '';
      res.on('data', d => body += d);
      res.on('end', () => {
        if (res.statusCode !== 200) { resolve({ label, text: 'HTTP' + res.statusCode, error: body.substring(0,300) }); return; }
        try {
          const p = JSON.parse(body);
          resolve({ label, text: p.choices?.[0]?.message?.content || 'NO TEXT', tokens: p.usage?.total_tokens });
        } catch(e) {
          resolve({ label, text: 'PARSE', error: body.substring(0,300) });
        }
      });
    });
    req.on('error', e => reject(e));
    req.write(data);
    req.end();
  });
}

(async() => {
  const r1 = await analyze('C:/Users/73991/.openclaw/media/inbound/ffaca1b1-897d-464b-b52a-9b1a91d7a9a2.jpg', 'P1');
  console.log('\n=== PAGE 1 ===\n' + r1.text);
  
  const r2 = await analyze('C:/Users/73991/.openclaw/media/inbound/4c1097b9-8520-4323-b33f-0e2c9705e8d2.jpg', 'P2');
  console.log('\n=== PAGE 2 ===\n' + r2.text);
})().catch(e => console.error(e));
