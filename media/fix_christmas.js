const fs = require('fs');

const newPrompt = `A cinematic 3:4 vertical poster, top-down bird's-eye view looking straight down. TOP: small centered title "Merry Christmas" in bold serif golden metallic font, subtle header size. CENTER: a cute chibi rabbit character lying flat on the back in a spread-eagle pose (arms and legs spread wide like a starfish), face looking up at the ceiling with a surprised expression (both eyes wide open as large solid black circles, mouth slightly open in a tiny O shape, pink blush marks). The rabbit has these EXACT features: wide oval head with bright orange upper face (like a hood or facial marking), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament on top of head between ears, tiny round white body no neck, teardrop stubby limbs rounded tips no fingers, thick even black outlines, flat coloring no gradients. SURROUNDING: torn open gift wrapping paper scattered around with patterns of green magical stones and chibi rabbit head silhouettes, torn ribbons, a half-eaten star-shaped cookie, corner of a decorated Christmas tree peeking into frame edge. LIGHTING: warm golden yellow light from upper right casting soft long shadows on the floor. GROUND: soft fluffy cream-colored carpet. COLOR PALETTE: Christmas warm gold, red, and green tones. Festive, cozy, whimsical Christmas morning feel.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas.js', 'utf8');

c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'poster1_christmas.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas.js', c);
console.log('Done');
