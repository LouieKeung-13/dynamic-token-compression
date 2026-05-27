const fs = require('fs');

const newPrompt = `A cinematic 3:4 vertical poster. TOP: centered title "New Product Release" in bold serif golden metallic fantasy font with sharp angular corners, 3D projection effect. SKY AREA: several cute chibi cartoon rabbits falling dynamically from above through clouds. The rabbits have: wide oval head, bright orange upper face like a hood, white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal three-leaf crown ornament between ears, tiny round white body no neck, teardrop stubby limbs rounded tips, thick even black outlines, flat coloring. CENTER: massive metallic cube with glowing golden question mark descending from dark sky, semi-transparent purple energy walls, faint silhouettes inside, bottom shoots intense light beams downward. BOTTOM RIGHT: small chibi rabbit on cracked ground looking up at giant cube from behind. GROUND: cracked earth with glowing green magical energy veins. Dark atmospheric background, floating particles, cinematic lighting from below, purple and green color grading, epic mysterious feel.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v2.js', 'utf8');

// Replace the prompt template literal
c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');

// Update output path
c = c.replace(/poster2_newproduct\.png/g, 'poster2_v2.png');

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster2_v2.js', c);
console.log('Script updated');
