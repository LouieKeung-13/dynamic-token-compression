const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cinematic Christmas poster, 3:4 vertical, movie keyframe still. SCENE: snow-covered winter night under deep blue sky with scattered stars. In the lower third, viewed from profile/side, a cute chibi rabbit character stands looking back over the shoulder toward the viewer. The rabbit has: bright orange upper face hood, white lower face, short round ears, oversized thick round black glasses in profile view, teal three-leaf crown, thick black outlines, flat coloring. A single warm golden spotlight hits the rabbit from an unseen source. In the distant upper sky, Santa's sleigh with reindeer silhouettes traces a glowing arc across a full moon. Most of the frame is negative space — deep blue night sky. TOP: tiny "Merry Christmas" in subtle serif gold. MOOD: quiet, emotional, cinematic wonder, like the final shot of a Christmas movie. NOT busy, NOT cluttered, elegant and atmospheric.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\xmas_style_c.png';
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
