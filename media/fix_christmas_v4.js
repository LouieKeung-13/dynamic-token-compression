const fs = require('fs');

const newPrompt = `A 3:4 vertical poster in low-angle worm's-eye view, looking up from near ground level. A towering beautifully decorated Christmas tree fills the center, stretching dramatically upward toward the top of the frame. At the very top, a glowing golden star shines. In the foreground at bottom-right, viewed from a 3/4 behind angle, a cute chibi rabbit character stands looking up at the tree, reaching one stubby arm toward the star. From this semi-profile back view, we can see: the side of the bright orange upper face (hood-like marking), one side of the oversized thick round pure black glasses (no temple arms), pink oval blush under glasses, short round ears (white outside pink inside), a teal blue-green three-leaf crown ornament on top of head between ears, tiny round white body with no neck. Thick even black outlines define the character silhouette. The rabbit's shadow is cast long across the ground and up the tree trunk. Warm golden dome light from tree top. Around tree base: gift boxes wrapped in patterns of green gem symbols and rabbit head silhouettes. TOP: small single-line title "Merry Christmas" in serif golden font, subtle size. STYLE: American animation IP aesthetic - warm, cinematic lighting like Pixar/Disney holiday illustrations, but rendered in 2D flat vector art with thick outlines (adventure kingdom brand style). Color palette: warm gold, deep red ornaments, forest green tree, cozy yellow glow. Storybook cinematic feel - nostalgic, magical, full of wonder.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v4.js', 'utf8');
c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + newPrompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'poster1_christmas_v4.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_poster1_christmas_v4.js', c);
console.log('Done');
