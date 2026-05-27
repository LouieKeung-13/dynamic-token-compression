const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `An extreme macro perspective creative poster, 3:4 vertical. WE ARE THE GREEN MAGIC STONE — looking outward through the surface of a glowing teal green crystal. Through the crystal's refraction, we see a giant chibi rabbit's face from below — the rabbit is holding us (the stone) with two white stubby paws. The rabbit's face is distorted by crystal refraction: one oversized round black glasses lens appears larger than the other, the bright orange upper face (hood-like) curves around the crystal edges, the eyes are wide with wonder. The crystal surface has glowing green veins and specular highlights. In one reflection on the crystal surface, we see a tiny winking version of the rabbit. Extreme macro detail — fur texture barely visible at the paw edges, thick black outlines on the paws. Surreal, intimate, magical. Adventure kingdom brand colors: orange, white, teal green, black. Illustration style. NO text, NO titles, no typography, no words anywhere on the image.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\pov_gemstone_v1b.png';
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
