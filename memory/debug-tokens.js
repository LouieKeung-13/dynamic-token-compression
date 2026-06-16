const fs = require('fs');
const buf = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\memory\\status-short.txt');
const text = buf.toString('utf8').replace(/^\uFEFF/, '');

// Split by \r\n (Windows line endings from cmd /c output)
const lines = text.split('\r\n');

let foundHeader = false;
for (let i = 0; i < lines.length; i++) {
  const l = lines[i];
  if (l.includes('| Key') && l.includes('Kind')) {
    foundHeader = true;
    console.log('=== Header at line', i, '===');
    console.log(JSON.stringify(l.substring(0, 100)));
    
    // Print next 20 lines
    for (let j = i + 1; j < Math.min(i + 22, lines.length); j++) {
      console.log('line ' + j + ': ' + JSON.stringify(lines[j].substring(0, 100)));
    }
    break;
  }
}

if (!foundHeader) {
  console.log('Header not found');
  // Try splitting by \n
  const lines2 = text.split('\n');
  for (let i = 0; i < lines2.length; i++) {
    if (lines2[i].includes('| Key') && lines2[i].includes('Kind')) {
      console.log('Found with \\n split at line', i);
      for (let j = i; j < Math.min(i + 10, lines2.length); j++) {
        console.log('line ' + j + ': ' + JSON.stringify(lines2[j].substring(0, 100)));
      }
      break;
    }
  }
}
