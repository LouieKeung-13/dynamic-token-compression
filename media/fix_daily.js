const fs = require('fs');

const promptA = `A clean social media daily poster, 3:4 vertical, LINE Friends style layout. CENTER: a cute chibi rabbit character in a relaxed natural pose, 3/4 angle, warm gentle smile. The rabbit has: wide oval head, bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown between ears on top, tiny round white body no neck, teardrop stubby limbs, thick even black outlines, flat coloring. BACKGROUND: simple clean gradient background in warm cream to soft orange, minimalist. BOTTOM: handwritten-style text "今天也要橙意满满哦 🍊" in dark brown. OVERALL: cozy, warm, inviting, like a daily check-in post from a character you love. Adventure Kingdom brand style: thick outlines + flat coloring, cute but not overly sweet.`;

const promptB = `A POV first-person view poster, 3:4 vertical — we are seeing through the eyes of a cute chibi rabbit character. FOREGROUND: two white teardrop-shaped stubby paws enter from bottom-left and bottom-right edges. Left paw holds a slice of toast with jam in the shape of a green magic stone. Right paw holds a glass of orange juice. Warm morning sunlight streams diagonally across a wooden tabletop casting soft golden shadows. MIDGROUND: through a round window, we see a fantasy landscape — a magical forest with glowing green crystal formations, floating islands, and a distant castle silhouette — this is Adventure Kingdom (冒险王国). The window frame is rustic wood. ATMOSPHERE: peaceful morning, cozy domestic scene with epic fantasy world visible outside. Hand-drawn illustration style, flat coloring with thick outlines, adventure kingdom brand aesthetic. NO visible character face — pure POV.`;

function update(file, prompt, output) {
  let c = fs.readFileSync(file, 'utf8');
  c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + prompt + '`;');
  c = c.replace(/poster2_newproduct\.png/g, output);
  c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
  fs.writeFileSync(file, c);
}

update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_daily_a.js', promptA, 'daily_style_a.png');
update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_daily_b.js', promptB, 'daily_style_b.png');
console.log('Both ready');
