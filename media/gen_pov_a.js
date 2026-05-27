const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A surreal creative poster, 3:4 vertical, THE WORLD IS UPSIDE DOWN. A cute chibi rabbit character hangs upside down from a thick twisted tree branch at the top of the frame, two white teardrop stubby paws dangling loosely downward. The rabbit has: wide oval head with bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears, tiny round white body no neck, teardrop stubby limbs, thick even black outlines, flat coloring no gradients. A glowing green magical stone is slipping slightly out from the rabbit's chest area, held by gravity, emitting soft green glow. The entire world is inverted: clouds float at the bottom, green magical crystal trees point downward from the bottom toward the top, the sky is at the bottom of the frame. NO text. Surreal dreamlike adventure kingdom aesthetic,illustration style with flat colors and thick outlines.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\pov_upsidedown.png';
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
