const https = require('https');
const key = 'sk-ghz…crgv';

const r = https.get({
  hostname: 'api.siliconflow.cn',
  path: '/v1/models',
  headers: {'Authorization': '***' + key}
}, res => {
  let d = '';
  res.on('data', c => d += c);
  res.on('end', () => {
    const j = JSON.parse(d);
    const all = j.data || [];
    console.log('=== All', all.length, 'models grouped ===\n');
    
    all.forEach(m => {
      let tag = '';
      const id = m.id.toLowerCase();
      if (id.includes('vl-') && !id.includes('embedding') && !id.includes('reranker')) tag = '[VL👁]';
      else if (id.includes('omni')) tag = '[OMNI👁🎵]';
      else if (id.includes('ocr')) tag = '[OCR👁]';
      else if (id.includes('kimi-k2')) tag = '[MULTIMODAL?]';
      else if (id.includes('kimi-k2')) tag = '[MULTI?]';
      else tag = '       ';
      if (tag.trim()) console.log(tag, m.id);
    });
  });
});
