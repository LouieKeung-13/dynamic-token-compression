const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cinematic 3:4 vertical poster. TOP: centered title "New Product Release" in bold serif golden metallic fantasy font with sharp angular corners, 3D projection effect. SKY AREA: several cute chibi cartoon rabbits falling dynamically from above through clouds. The rabbits have: wide oval head, bright orange upper face like a hood, white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal three-leaf crown ornament between ears, tiny round white body no neck, teardrop stubby limbs rounded tips, thick even black outlines, flat coloring. CENTER: massive metallic cube with glowing golden question mark descending from dark sky, semi-transparent purple energy walls, faint silhouettes inside, bottom shoots intense light beams downward. BOTTOM RIGHT: small chibi rabbit on cracked ground looking up at giant cube from behind. GROUND: cracked earth with glowing green magical energy veins. Dark atmospheric background, floating particles, cinematic lighting from below, purple and green color grading, epic mysterious feel.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster2_v2.png';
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
