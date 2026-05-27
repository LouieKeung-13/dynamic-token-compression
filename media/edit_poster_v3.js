const https = require('https');
const http = require('http');
const fs = require('fs');

// Read original poster
const imgB64 = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\poster2_newproduct.png').toString('base64');
console.log('Original image loaded (' + (imgB64.length/1024).toFixed(0) + 'KB base64)');

// Prompt: add small title at top center, bold serif golden metallic, half the size of V2 attempt
const prompt = `Add a centered title "New Product Release" at the very top of this poster. The title should be in bold serif golden metallic font with sharp angular corners, fantasy-adventure style like Planet J logo. Make the title relatively small — about 50% smaller than typical poster titles, just a subtle header. Keep everything else in the image exactly the same.`;

const data = JSON.stringify({
  model: 'Qwen/Qwen-Image-Edit',
  prompt: prompt,
  image: imgB64,
  image_size: '1024x1536'
});

console.log('Calling Qwen-Image-Edit...');
const req = https.request({
  hostname: 'api.siliconflow.cn',
  path: '/v1/images/edits',
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': '***' + process.env.OPENAI_API_KEY
  }
}, (res) => {
  let body = '';
  res.on('data', d => body += d);
  res.on('end', () => {
    console.log('Status:', res.statusCode);
    const parsed = JSON.parse(body);
    if (parsed.data && parsed.data[0] && parsed.data[0].url) {
      const url = parsed.data[0].url;
      console.log('Generated OK, downloading...');
      const client = url.startsWith('https') ? https : http;
      client.get(url, (imgRes) => {
        const chunks = [];
        imgRes.on('data', d => chunks.push(d));
        imgRes.on('end', () => {
          const buffer = Buffer.concat(chunks);
          const outPath = 'C:\\Users\\73991\\.openclaw\\workspace\\media\\poster2_v3.png';
          fs.writeFileSync(outPath, buffer);
          console.log('Saved:', outPath, '(' + (buffer.length/1024).toFixed(0) + 'KB)');
        });
      });
    } else {
      console.log('API response:', JSON.stringify(parsed).substring(0, 500));
    }
  });
});
req.on('error', e => console.error('Error:', e.message));
req.write(data);
req.end();
