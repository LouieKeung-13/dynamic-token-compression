const { PDFParse } = require('C:/Users/73991/.openclaw/workspace/tmp/node_modules/pdf-parse');
const fs = require('fs');
const buf = fs.readFileSync('C:/Users/73991/.openclaw/media/inbound/OpenClaw_Hermes_企业场景可行性报告_1---9fc1ca03-46d9-4c3b-912f-02c6e02aae3e.pdf');
console.log('PDFParse type:', typeof PDFParse);
// Try each export
const mod = require('C:/Users/73991/.openclaw/workspace/tmp/node_modules/pdf-parse');
for (const key of Object.keys(mod)) {
  console.log(key, typeof mod[key]);
}
