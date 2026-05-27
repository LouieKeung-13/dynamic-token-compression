const fs = require('fs');

const newPrompt = `A cinematic 3:4 vertical poster, pulled back wider angle showing a larger scene. TOP: small centered title "New Product Release" in bold serif golden metallic font, subtle header size. CENTER: a massive mysterious metal cube with glowing golden question mark descending from dark sky, suspended high in the air, semi-transparent purple energy walls, faint silhouettes inside, bottom shoots intense light beams downward, the cube appears even more distant and colossal due to wider angle. BOTTOM RIGHT: a very small cute chibi rabbit character stands on the cracked ground looking up, tiny and dwarfed by the giant cube. The rabbit character MUST have: wide oval head with bright orange upper face (like a hood or facial marking, NOT a construction hard hat), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses with no temple arms, teal blue-green three-leaf crown ornament on top of head between ears (NOT a helmet), tiny round white body with no neck, teardrop stubby limbs with rounded tips and no fingers, thick even black outlines, flat coloring with no gradients. GROUND: cracked earth with glowing green magical energy veins spreading. Dark atmospheric background, floating particles, cinematic lighting from below, purple and green color grading, epic mysterious feel.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v4.js', 'utf8');

c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'poster2_v4.png');

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v4.js', c);
console.log('Done');
