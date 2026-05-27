const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A POV first-person view poster, 3:4 vertical — we are seeing through the eyes of a cute chibi rabbit character. FOREGROUND: two white teardrop-shaped stubby paws enter from bottom-left and bottom-right edges. Left paw holds a slice of toast with jam in the shape of a green magic stone. Right paw holds a glass of orange juice. Warm morning sunlight streams diagonally across a wooden tabletop casting soft golden shadows. MIDGROUND: through a round window, we see a fantasy landscape — a magical forest with glowing green crystal formations, floating islands, and a distant castle silhouette — this is Adventure Kingdom (冒险王国). The window frame is rustic wood. ATMOSPHERE: peaceful morning, cozy domestic scene with epic fantasy world visible outside. Hand-drawn illustration style, flat coloring with thick outlines, adventure kingdom brand aesthetic. NO visible character face — pure POV.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\daily_style_b.png';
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
