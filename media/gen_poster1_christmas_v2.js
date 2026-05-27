const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cinematic 3:4 vertical poster, warm Christmas atmosphere. SCENE: A beautifully decorated Christmas tree fills the center-right of the frame. At the very top of the tree, a glowing golden star shines brightly. In the foreground, viewed from behind, a cute chibi rabbit character stands facing the tree, reaching up with one stubby arm toward the star at the top, creating a sense of wonder and aspiration. The rabbit casts a large, dramatic shadow onto the Christmas tree from the warm golden top lighting. The rabbit has these EXACT features: wide oval head, bright orange upper face (like a hood), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears on top, tiny round white body no neck, teardrop stubby limbs rounded tips no fingers, thick even black outlines, flat coloring no gradients. TOP: small centered single-line title "Merry Christmas" in bold serif golden metallic font, subtle header size. Around the tree base: scattered gift boxes wrapped in paper with patterns of green magical stone symbols and chibi rabbit head silhouettes. COLOR PALETTE: Christmas warm gold, red ornaments on tree, deep green pine needles, warm yellow dome lighting from above. Cozy, magical, cinematic Christmas eve feeling.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster1_christmas_v2.png';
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
