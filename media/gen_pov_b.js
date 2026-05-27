const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A meta creative poster, 3:4 vertical, "painting in progress". The scene shows a cute chibi rabbit sitting at a desk, holding a paintbrush in one stubby white paw, painting on a canvas. But the poster ITSELF is half-finished: the RIGHT half is fully colored with flat coloring and thick black outlines (adventure kingdom style), the LEFT half is still pencil sketch linework in light gray, and between them is a jagged "coloring frontier" with splashes of teal green, bright orange, and white paint bridging the gap. The rabbit has: wide oval head, bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses, teal three-leaf crown ornament, thick outlines. On the desk: scattered paint tubes, color palette with bright orange and teal green paint blobs. Playful, whimsical, self-aware meta concept. Adventure kingdom flat color + thick outline style.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\pov_painting.png';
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
