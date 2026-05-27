const https = require('https');
const http = require('http');
const fs = require('fs');

const prompt = `A 3:4 vertical poster in low-angle worm's-eye view, looking up from near ground level. A towering beautifully decorated Christmas tree fills the center, stretching dramatically upward toward the top of the frame. At the very top, a glowing golden star shines. In the foreground at bottom-right, viewed from a 3/4 behind angle, a cute chibi rabbit character stands looking up at the tree, reaching one stubby arm toward the star. From this semi-profile back view, we can see: the side of the bright orange upper face (hood-like marking), one side of the oversized thick round pure black glasses (no temple arms), pink oval blush under glasses, short round ears (white outside pink inside), a teal blue-green three-leaf crown ornament on top of head between ears, tiny round white body with no neck. Thick even black outlines define the character silhouette. The rabbit's shadow is cast long across the ground and up the tree trunk. Warm golden dome light from tree top. Around tree base: gift boxes wrapped in patterns of green gem symbols and rabbit head silhouettes. TOP: small single-line title "Merry Christmas" in serif golden font, subtle size. STYLE: American animation IP aesthetic - warm, cinematic lighting like Pixar/Disney holiday illustrations, but rendered in 2D flat vector art with thick outlines (adventure kingdom brand style). Color palette: warm gold, deep red ornaments, forest green tree, cozy yellow glow. Storybook cinematic feel - nostalgic, magical, full of wonder.`;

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
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster1_christmas_v4.png';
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
