const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A cozy hand-drawn illustration 3:4 vertical Christmas poster, soft and warm storybook style with a white furry frame border. CENTER: a half-body portrait of a cute chibi rabbit character, facing forward with a huge happy joyful smile (eyes curved in happiness, mouth wide open in delighted laugh, pink blush on cheeks). The rabbit has these EXACT features but with seasonal twists: wide oval head covered in fuzzy soft orange fleece-textured hood (NOT flat coloring, NOT construction hat - plush velvety feel), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament on top of head between ears, thick even black outlines. The rabbit wears a cozy puffy down jacket (warm Christmas red with white fur trim collar). BESIDE the rabbit: wrapped gift boxes with patterns of green magical stone symbols and rabbit head silhouettes. BEHIND the rabbit: a Christmas tree made entirely of piled snow, decorated with small ornaments and glowing lights. Surrounding decorations: a hanging Christmas bell tied with ribbon (hand-drawn style), a tiny decorated mini Christmas tree (hand-drawn style). Gently falling snowflakes and scattered golden sparkle dots throughout. TOP: small single-line title "Merry Christmas" in serif golden font, subtle size. COLOR PALETTE: warm pink-gold glow, soft cream, festive red, forest green accents, cozy candlelit warmth. OVERALL: soft, sweet, plush, heartwarming Christmas card aesthetic - like a premium holiday greeting card illustration. White fluffy frame border around the entire image.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster1_christmas_v5.png';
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
