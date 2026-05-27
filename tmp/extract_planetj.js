const pdf = require('pdf-parse');
const fs = require('fs');
const path = require('path');

const pdfPath = 'C:/Users/73991/冒险王国/Planet J -BRAND INTRODUCTION_260109.pdf';
const outPath = 'C:/Users/73991/.openclaw/workspace/media/planetj_brand.txt';

console.log('Reading PDF...');
const buf = fs.readFileSync(pdfPath);
console.log('Buffer size:', (buf.length/1024/1024).toFixed(1), 'MB');

pdf(buf).then(d => {
  console.log('Pages:', d.numpages);
  console.log('Text length:', d.text.length);
  fs.writeFileSync(outPath, d.text);
  console.log('First 3000 chars:');
  console.log(d.text.substring(0, 3000));
  console.log('\n...saved to planetj_brand.txt');
}).catch(e => console.error('Error:', e.message));
