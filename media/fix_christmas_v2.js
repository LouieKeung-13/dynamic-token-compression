const fs = require('fs');

const newPrompt = `A cinematic 3:4 vertical poster, warm Christmas atmosphere. SCENE: A beautifully decorated Christmas tree fills the center-right of the frame. At the very top of the tree, a glowing golden star shines brightly. In the foreground, viewed from behind, a cute chibi rabbit character stands facing the tree, reaching up with one stubby arm toward the star at the top, creating a sense of wonder and aspiration. The rabbit casts a large, dramatic shadow onto the Christmas tree from the warm golden top lighting. The rabbit has these EXACT features: wide oval head, bright orange upper face (like a hood), white lower face, short round ears white outside light pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears on top, tiny round white body no neck, teardrop stubby limbs rounded tips no fingers, thick even black outlines, flat coloring no gradients. TOP: small centered single-line title "Merry Christmas" in bold serif golden metallic font, subtle header size. Around the tree base: scattered gift boxes wrapped in paper with patterns of green magical stone symbols and chibi rabbit head silhouettes. COLOR PALETTE: Christmas warm gold, red ornaments on tree, deep green pine needles, warm yellow dome lighting from above. Cozy, magical, cinematic Christmas eve feeling.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v2.js', 'utf8');

c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'poster1_christmas_v2.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v2.js', c);
console.log('Done');
