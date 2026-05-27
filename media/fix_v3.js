const fs = require('fs');

const newPrompt = `A cinematic 3:4 vertical poster, extreme low-angle worm's-eye view. TOP: a small centered title "New Product Release" in bold serif golden metallic font, subtle size like a delicate header. CENTER: a massive mysterious metal cube with glowing golden question mark descending from dark sky, suspended mid-air, semi-transparent purple energy walls, faint silhouettes inside, bottom shoots intense light beams downward. BOTTOM RIGHT: a small cute chibi rabbit character looking up at the giant cube, seen from behind. The rabbit has: wide oval head with bright orange upper face like a hood, white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal three-leaf crown ornament between ears, tiny round white body no neck, teardrop stubby limbs rounded tips, thick even black outlines, flat coloring, winking expression. GROUND: cracked earth with glowing green magical energy veins. Dark atmospheric background, floating particles, cinematic lighting from below, purple and green color grading, epic mysterious feel. Do not add falling rabbits or extra characters.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v3.js', 'utf8');

c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');

c = c.replace(/poster2_newproduct\.png/g, 'poster2_v3.png');

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v3.js', c);
console.log('Done');
