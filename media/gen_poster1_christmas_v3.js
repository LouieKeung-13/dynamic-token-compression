const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A hand-drawn illustration style 3:4 vertical poster, 2D flat vector art, cartoon illustration with thick even black outlines, no photorealism, no 3D rendering. SCENE: A beautifully decorated Christmas tree fills center-right. At tree top, a glowing golden star. In foreground, viewed from BEHIND, a cute chibi rabbit character stands facing the tree, reaching one stubby arm up toward the star. From the back view, we can clearly see: short round ears (white outside, pink inside), a teal blue-green three-leaf crown ornament on top of head between ears, bright orange visible on the sides of the wide oval head, round body silhouette with thick black outlines, teardrop stubby limbs. The rabbit casts a large soft shadow onto the Christmas tree from warm golden top lighting. TOP: small single-line title "Merry Christmas" in hand-drawn serif golden font, subtle size. Around tree base: gift boxes wrapped in paper with patterns of green gem symbols and rabbit head silhouettes. COLOR PALETTE: warm gold, deep red ornaments, forest green tree, warm yellow lighting. Cozy, whimsical, storybook illustration feel. Flat coloring with subtle texture, like a children's book illustration.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster1_christmas_v3.png';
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
