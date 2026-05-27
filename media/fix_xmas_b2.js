const fs = require('fs');

const promptB2 = `A retro American department store Christmas window poster, 3:4 vertical, bold 90s pop-art comic style. CENTER: a cute chibi rabbit character standing proudly like a mannequin in a store display window, facing forward with a confident warm smile. The rabbit has: bright orange upper face hood, white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears on top, thick even black outlines, flat coloring. The rabbit wears a festive red puffy down jacket with thick white faux-fur trim on the collar and cuffs, zipped up, covering the body. This jacket is clearly visible and prominent — the body is fully dressed, not bare white. Behind the rabbit: bold neon tube signs in red and green forming words "JOY" "MERRY" "NEW" with retro glow. Surrounding: vintage Christmas tinsel, neon snowflakes, wrapped gifts. Bold red-green-white color scheme, retro Americana, comic energy. TOP: "Merry Christmas" in bold vintage serif gold.`;

let c = fs.readFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_xmas_b_v2.js', 'utf8');
c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + promptB2 + '`;');
c = c.replace(/poster2_newproduct\.png/g, 'xmas_style_b_v2.png');
c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
fs.writeFileSync('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_xmas_b_v2.js', c);
console.log('Done');
