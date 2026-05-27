const { getDocument } = require('pdfjs-dist/legacy/build/pdf.mjs');
const fs = require('fs');

const pdfPath = 'C:/Users/73991/冒险王国/Planet J -BRAND INTRODUCTION_260109.pdf';
const outPath = 'C:/Users/73991/.openclaw/workspace/media/planetj_brand.txt';

async function main() {
  const data = new Uint8Array(fs.readFileSync(pdfPath));
  const doc = await getDocument({ data }).promise;
  
  console.log('Total pages:', doc.numPages);
  let allText = '';
  
  for (let i = 1; i <= doc.numPages; i++) {
    const page = await doc.getPage(i);
    const content = await page.getTextContent();
    const pageText = content.items.map(item => item.str).join(' ');
    if (pageText.trim()) {
      allText += `\n--- Page ${i} ---\n${pageText}\n`;
    }
  }
  
  fs.writeFileSync(outPath, allText);
  console.log('Total chars:', allText.length);
  console.log(allText.substring(0, 5000));
}

main().catch(e => console.error(e));
