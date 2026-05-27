const fs = require('fs');

const prompts = {
A: `A bold graphic design Christmas poster, 3:4 vertical, album-cover minimalism. CENTER: a giant bright orange circle (representing the character's face marking), overlapped by two oversized thick round pure black glasses frames. Inside one lens, a tiny reflection of a decorated Christmas tree glows. Above the orange circle, a teal blue-green three-leaf crown ornament. On top of the orange circle, a red Santa hat sits tilted. Large white negative space around. BOTTOM: single line "Merry Christmas" in bold serif font, understated. COLOR: bright orange + pure black + teal + red Santa hat + small warm gold tree reflection. Minimalist, iconic, high-end graphic design. No photorealism, clean vector graphic style.`,

B: `A retro American department store Christmas window poster, 3:4 vertical, 90s pop-art comic style. CENTER: a cute chibi rabbit character standing proudly like a mannequin in a store display window. The rabbit has: bright orange upper face hood, white lower face, short round ears, oversized thick round black glasses, teal three-leaf crown, thick black outlines, flat coloring. Behind the rabbit: bold neon tube signs in red and green forming words like "JOY" "MERRY" "NEW" with a retro glow effect. Surrounding: vintage Christmas decorations, tinsel, neon snowflakes. Bold red-green-white color scheme, retro Americana pop-art aesthetic, comic book energy. TOP: "Merry Christmas" in bold vintage serif. FUN, LOUD, nostalgic American Christmas.`,

C: `A cinematic Christmas poster, 3:4 vertical, movie keyframe still. SCENE: snow-covered winter night under deep blue sky with scattered stars. In the lower third, viewed from profile/side, a cute chibi rabbit character stands looking back over the shoulder toward the viewer. The rabbit has: bright orange upper face hood, white lower face, short round ears, oversized thick round black glasses in profile view, teal three-leaf crown, thick black outlines, flat coloring. A single warm golden spotlight hits the rabbit from an unseen source. In the distant upper sky, Santa's sleigh with reindeer silhouettes traces a glowing arc across a full moon. Most of the frame is negative space — deep blue night sky. TOP: tiny "Merry Christmas" in subtle serif gold. MOOD: quiet, emotional, cinematic wonder, like the final shot of a Christmas movie. NOT busy, NOT cluttered, elegant and atmospheric.`
};

function update(file, prompt, output) {
  let c = fs.readFileSync(file, 'utf8');
  c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + prompt + '`;');
  c = c.replace(/poster2_newproduct\.png/g, output);
  c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
  fs.writeFileSync(file, c);
}

update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_xmas_a.js', prompts.A, 'xmas_style_a.png');
update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_xmas_b.js', prompts.B, 'xmas_style_b.png');
update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_xmas_c.js', prompts.C, 'xmas_style_c.png');
console.log('All 3 scripts ready');
