const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `An extreme macro perspective creative poster, 3:4 vertical. WE ARE LOOKING OUTWARD from inside a glowing green magical stone/crystal. Through the crystal's translucent surface with green veins and bright highlights, we see a giant chibi rabbit's face looking down at us from above. The rabbit is a white rabbit wearing an orange orange-peel headpiece (like a cut-open orange covering the top and back of the head, with orange peel texture). The rabbit's face is completely white. On top of the headpiece are small green leaves. The rabbit has oversized thick round pure black glasses no temple arms, wide curious eyes. Two white stubby paws hold the green crystal from both sides. The crystal surface refracts the rabbit's face: one glasses lens appears slightly larger. The rabbit wears a white researcher lab coat - clean white button-up shirt visible at the bottom of frame. NO text. NO characters or decorations on the crystal surface. Surreal intimate magical illustration, flat coloring with thick black outlines, adventure kingdom brand aesthetic. Orange, white, green, black color palette.`;

const data = JSON.stringify({
  model: 'Tongyi-MAI/Z-Image-Turbo',
  prompt: prompt,
  image_size: '1024x1536',
  batch_size: 1,
  num_inference_steps: 20,
  guidance_scale: 7.5
});

console.log('Generating poster...');
const req = https.request({
  hostname: 'api.siliconflow.cn',
  path: '/v1/images/generations',
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer ' + process.env.OPENAI_API_KEY
  }
}, (res) => {
  let body = '';
  res.on('data', d => body += d);
  res.on('end', () => {
    console.log('Status:', res.statusCode);
    const parsed = JSON.parse(body);
    if (parsed.data && parsed.data[0] && parsed.data[0].url) {
      const url = parsed.data[0].url;
      console.log('Image URL:', url);
      
      const client = url.startsWith('https') ? https : http;
      client.get(url, (imgRes) => {
        const chunks = [];
        imgRes.on('data', d => chunks.push(d));
        imgRes.on('end', () => {
          const buffer = Buffer.concat(chunks);
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\pov_gemstone_v2.png';
          fs.writeFileSync(outPath, buffer);
          console.log('Saved to:', outPath);
          console.log('Size:', buffer.length, 'bytes');
        });
      });
    } else {
      console.log(JSON.stringify(parsed).substring(0, 1000));
    }
  });
});
req.on('error', e => console.error('Error:', e.message));
req.write(data);
req.end();
