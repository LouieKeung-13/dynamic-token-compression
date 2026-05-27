const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cinematic 3:4 vertical poster, top-down bird's-eye view looking straight down. TOP: small centered title "Merry Christmas" in bold serif golden metallic font, subtle header size. CENTER: a cute chibi rabbit character lying flat on the back in a spread-eagle pose (arms and legs spread wide like a starfish), face looking up at the ceiling with a surprised expression (both eyes wide open as large solid black circles, mouth slightly open in a tiny O shape, pink blush marks). The rabbit has these EXACT features: wide oval head with bright orange upper face (like a hood or facial marking), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament on top of head between ears, tiny round white body no neck, teardrop stubby limbs rounded tips no fingers, thick even black outlines, flat coloring no gradients. SURROUNDING: torn open gift wrapping paper scattered around with patterns of green magical stones and chibi rabbit head silhouettes, torn ribbons, a half-eaten star-shaped cookie, corner of a decorated Christmas tree peeking into frame edge. LIGHTING: warm golden yellow light from upper right casting soft long shadows on the floor. GROUND: soft fluffy cream-colored carpet. COLOR PALETTE: Christmas warm gold, red, and green tones. Festive, cozy, whimsical Christmas morning feel.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster1_christmas.png';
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
