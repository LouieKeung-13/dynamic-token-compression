const fs = require('fs');

const prompt = `An extreme macro perspective creative poster, 3:4 vertical. WE ARE LOOKING OUTWARD from inside a glowing green magical stone/crystal. Through the crystal's translucent surface with green veins and bright highlights, we see a giant chibi rabbit's face looking down at us from above. The rabbit is a white rabbit wearing an orange orange-peel headpiece (like a cut-open orange covering the top and back of the head, with orange peel texture). The rabbit's face is completely white. On top of the headpiece are small green leaves. The rabbit has oversized thick round pure black glasses no temple arms, wide curious eyes. Two white stubby paws hold the green crystal from both sides. The crystal surface refracts the rabbit's face: one glasses lens appears slightly larger. The rabbit wears a white researcher lab coat - clean white button-up shirt visible at the bottom of frame. NO text. NO characters or decorations on the crystal surface. Surreal intimate magical illustration, flat coloring with thick black outlines, adventure kingdom brand aesthetic. Orange, white, green, black color palette.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_c_v2.js', 'utf8');
c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + prompt + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'pov_gemstone_v2.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_c_v2.js', c);
console.log('Done');
