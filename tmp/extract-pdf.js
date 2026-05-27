const pdf = require('pdf-parse');
const fs = require('fs');
const buf = fs.readFileSync('C:/Users/73991/.openclaw/media/inbound/OpenClaw_Hermes_企业场景可行性报告_1---9fc1ca03-46d9-4c3b-912f-02c6e02aae3e.pdf');
pdf(buf).then(d => {
  const lines = d.text.split('\n');
  const last40pct = lines.slice(Math.floor(lines.length * 0.6));
  console.log(last40pct.join('\n'));
}).catch(e => console.error(e.message));
