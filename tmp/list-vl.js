const https = require('https');
const key = 'sk-ghzateogwtljwcuqexfejpbaezbjbemqqtiislhelbcvcrgv';

const req = https.request({
  hostname: 'api.siliconflow.cn',
  path: '/v1/models',
  method: 'GET',
  headers: {'Authorization': 'Bearer ' + key}
}, r => {
  let d = '';
  r.on('data', c => d += c);
  r.on('end', () => {
    try {
      const j = JSON.parse(d);
      const models = j.data || [];
      console.log('Total:', models.length);
      // Show VL/vision/multimodal models
      const vl = models.filter(m => 
        m.id.toLowerCase().includes('vl') || 
        m.id.toLowerCase().includes('vision') || 
        m.id.toLowerCase().includes('omni') ||
        m.id.toLowerCase().includes('ocr')
      );
      console.log('\nVision models:');
      vl.forEach(m => console.log(' -', m.id));
    } catch(e) {
      console.log('Raw:', d.slice(0,1000));
    }
  });
});
req.end();
