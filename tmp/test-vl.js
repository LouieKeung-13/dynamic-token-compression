const https = require('https');
const fs = require('fs');
const key = 'sk-ghzateogwtljwcuqexfejpbaezbjbemqqtiislhelbcvcrgv';

// Test VL model
const img = fs.readFileSync('C:/Users/73991/.openclaw/workspace/media/橙皮兔素材/1.png');
const imgBase64 = img.toString('base64');

const body = JSON.stringify({
  model: 'Qwen/Qwen2.5-VL-72B-Instruct',
  messages: [{
    role: 'user',
    content: [
      {type: 'image_url', image_url: {url: 'data:image/png;base64,' + imgBase64}},
      {type: 'text', text: '描述这张图片。用一句话说这是什么。'}
    ]
  }]
});

const req = https.request({
  hostname: 'api.siliconflow.cn',
  path: '/v1/chat/completions',
  method: 'POST',
  headers: {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'}
}, r => {
  let d = '';
  r.on('data', c => d += c);
  r.on('end', () => console.log('VL status:', r.statusCode, d.slice(0,500)));
});
req.write(body);
req.end();
