const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A clean social media daily poster, 3:4 vertical, LINE Friends style layout. CENTER: a cute chibi rabbit character in a relaxed natural pose, 3/4 angle, warm gentle smile. The rabbit has: wide oval head, bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown between ears on top, tiny round white body no neck, teardrop stubby limbs, thick even black outlines, flat coloring. BACKGROUND: simple clean gradient background in warm cream to soft orange, minimalist. BOTTOM: handwritten-style text "今天也要橙意满满哦 🍊" in dark brown. OVERALL: cozy, warm, inviting, like a daily check-in post from a character you love. Adventure Kingdom brand style: thick outlines + flat coloring, cute but not overly sweet.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\daily_style_a.png';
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
