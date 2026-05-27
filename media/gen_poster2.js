const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cinematic poster, extreme low-angle worm's-eye view, camera on ground shooting upward. In center: a massive mysterious metal cube with glowing golden question mark descending from dark sky, suspended mid-air. The cube has semi-transparent purple energy walls, faint silhouettes inside. Bottom of cube shoots intense light beams downward. In bottom-right corner: a small cute cartoon rabbit character (white body, orange peel hat on head, round black glasses, green gem on chest, long pink ears) stands looking up, only back of head and legs visible, tiny against the colossal cube. Ground cracked with glowing green magical energy veins. Dark atmospheric background, floating particles. Epic sci-fi fantasy cinematic feel, Japanese mysterious aesthetic, purple and green color grading. Vertical portrait 3:4, professional poster composition.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster2_newproduct.png';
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
