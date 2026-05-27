const { PDFParse } = require('pdf-parse');
const fs = require('fs');

const pdfPath = 'C:/Users/73991/冒险王国/Planet J -BRAND INTRODUCTION_260109.pdf';
const outPath = 'C:/Users/73991/.openclaw/workspace/media/planetj_brand.txt';

async function main() {
  const parser = new PDFParse(fs.readFileSync(pdfPath));
  await parser.load();
  const numPages = parser.getInfo().pages;
  
  let allText = '';
  const maxPages = Math.min(numPages, 30);
  
  for (let i = 1; i <= maxPages; i++) {
    const text = await parser.getText(i);
    allText += `\n--- PAGE ${i} ---\n${text}`;
  }
  
  console.log('Total pages:', numPages);
  console.log('Extracted:', allText.length, 'chars from', maxPages, 'pages');
  console.log(allText.substring(0, 6000));
  
  fs.writeFileSync(outPath, allText);
  console.log('\nSaved to planetj_brand.txt');
}

main().catch(e => console.error('Error:', e.message, e.stack));
