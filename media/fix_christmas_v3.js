const fs = require('fs');

const newPrompt = `A hand-drawn illustration style 3:4 vertical poster, 2D flat vector art, cartoon illustration with thick even black outlines, no photorealism, no 3D rendering. SCENE: A beautifully decorated Christmas tree fills center-right. At tree top, a glowing golden star. In foreground, viewed from BEHIND, a cute chibi rabbit character stands facing the tree, reaching one stubby arm up toward the star. From the back view, we can clearly see: short round ears (white outside, pink inside), a teal blue-green three-leaf crown ornament on top of head between ears, bright orange visible on the sides of the wide oval head, round body silhouette with thick black outlines, teardrop stubby limbs. The rabbit casts a large soft shadow onto the Christmas tree from warm golden top lighting. TOP: small single-line title "Merry Christmas" in hand-drawn serif golden font, subtle size. Around tree base: gift boxes wrapped in paper with patterns of green gem symbols and rabbit head silhouettes. COLOR PALETTE: warm gold, deep red ornaments, forest green tree, warm yellow lighting. Cozy, whimsical, storybook illustration feel. Flat coloring with subtle texture, like a children's book illustration.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v3.js', 'utf8');

c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'poster1_christmas_v3.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");

fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v3.js', c);
console.log('Done');
