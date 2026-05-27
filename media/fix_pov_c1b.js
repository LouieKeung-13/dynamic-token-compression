const fs = require('fs');

const prompt = `An extreme macro perspective creative poster, 3:4 vertical. WE ARE THE GREEN MAGIC STONE — looking outward through the surface of a glowing teal green crystal. Through the crystal's refraction, we see a giant chibi rabbit's face from below — the rabbit is holding us (the stone) with two white stubby paws. The rabbit's face is distorted by crystal refraction: one oversized round black glasses lens appears larger than the other, the bright orange upper face (hood-like) curves around the crystal edges, the eyes are wide with wonder. The crystal surface has glowing green veins and specular highlights. In one reflection on the crystal surface, we see a tiny winking version of the rabbit. Extreme macro detail — fur texture barely visible at the paw edges, thick black outlines on the paws. Surreal, intimate, magical. Adventure kingdom brand colors: orange, white, teal green, black. Illustration style. NO text, NO titles, no typography, no words anywhere on the image.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_c_v1b.js', 'utf8');
c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + prompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'pov_gemstone_v1b.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_c_v1b.js', c);
console.log('Done');
