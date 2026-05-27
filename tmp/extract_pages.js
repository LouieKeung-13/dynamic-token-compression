const { getDocument } = require('pdfjs-dist/legacy/build/pdf.mjs');
const fs = require('fs');
const path = require('path');

const pdfPath = 'C:/Users/73991/冒险王国/Planet J -BRAND INTRODUCTION_260109.pdf';
const outDir = 'C:/Users/73991/.openclaw/workspace/media/planetj_pages';
if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

async function main() {
  const data = new Uint8Array(fs.readFileSync(pdfPath));
  const doc = await getDocument({ data }).promise;
  
  console.log('Pages:', doc.numPages);
  
  // Extract first 5 pages as sample
  for (let i = 1; i <= Math.min(5, doc.numPages); i++) {
    const page = await doc.getPage(i);
    const ops = await page.getOperatorList();
    
    // Look for image objects
    let imgFound = false;
    for (let j = 0; j < ops.fnArray.length; j++) {
      if (ops.fnArray[j] === 85) { // OPS.paintImageXObject
        const imgName = ops.argsArray[j][0];
        console.log(`Page ${i}: found image "${imgName}"`);
        
        try {
          // Get image data via commonObjs
          const opList = page._pageInfo;
          const xobjs = await page.objs.get(imgName);
          if (xobjs?.data) {
            const outPath = path.join(outDir, `page_${i}.jpg`);
            fs.writeFileSync(outPath, xobjs.data);
            console.log(`  Saved: ${outPath} (${(xobjs.data.length/1024).toFixed(0)}KB)`);
            imgFound = true;
          }
        } catch(e) {
          console.log(`  Get image error: ${e.message}`);
        }
        break;
      }
    }
    if (!imgFound) console.log(`Page ${i}: no direct image found`);
  }
}

main().catch(e => console.error(e));
