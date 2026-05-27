const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A retro American department store Christmas window poster, 3:4 vertical, bold 90s pop-art comic style. CENTER: a cute chibi rabbit character standing proudly like a mannequin in a store display window, facing forward with a confident warm smile. The rabbit has: bright orange upper face hood, white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears on top, thick even black outlines, flat coloring. The rabbit wears a festive red puffy down jacket with thick white faux-fur trim on the collar and cuffs, zipped up, covering the body. This jacket is clearly visible and prominent — the body is fully dressed, not bare white. Behind the rabbit: bold neon tube signs in red and green forming words "JOY" "MERRY" "NEW" with retro glow. Surrounding: vintage Christmas tinsel, neon snowflakes, wrapped gifts. Bold red-green-white color scheme, retro Americana, comic energy. TOP: "Merry Christmas" in bold vintage serif gold.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\xmas_style_b_v2.png';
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
