const https = require('https');
const key = 'sk-ghzateogwtljwcuqexfejpbaezbjbemqqtiislhelbcvcrgv';
const body = JSON.stringify({model:'Qwen/Qwen2.5-72B-Instruct',messages:[{role:'user',content:'hi'}]});
const req = https.request({
  hostname: 'api.siliconflow.cn',
  path: '/v1/chat/completions',
  method: 'POST',
  headers: {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'}
}, r => {
  let d = '';
  r.on('data', c => d += c);
  r.on('end', () => console.log('chat status:', r.statusCode, d.slice(0,200)));
});
req.write(body);
req.end();
