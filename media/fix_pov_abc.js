const fs = require('fs');

const prompts = {
A: `A surreal creative poster, 3:4 vertical, THE WORLD IS UPSIDE DOWN. A cute chibi rabbit character hangs upside down from a thick twisted tree branch at the top of the frame, two white teardrop stubby paws dangling loosely downward. The rabbit has: wide oval head with bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses no temple arms, teal blue-green three-leaf crown ornament between ears, tiny round white body no neck, teardrop stubby limbs, thick even black outlines, flat coloring no gradients. A glowing green magical stone is slipping slightly out from the rabbit's chest area, held by gravity, emitting soft green glow. The entire world is inverted: clouds float at the bottom, green magical crystal trees point downward from the bottom toward the top, the sky is at the bottom of the frame. NO text. Surreal dreamlike adventure kingdom aesthetic,illustration style with flat colors and thick outlines.`,

B: `A meta creative poster, 3:4 vertical, "painting in progress". The scene shows a cute chibi rabbit sitting at a desk, holding a paintbrush in one stubby white paw, painting on a canvas. But the poster ITSELF is half-finished: the RIGHT half is fully colored with flat coloring and thick black outlines (adventure kingdom style), the LEFT half is still pencil sketch linework in light gray, and between them is a jagged "coloring frontier" with splashes of teal green, bright orange, and white paint bridging the gap. The rabbit has: wide oval head, bright orange upper face (hood-like), white lower face, short round ears white outside pink inside, oversized thick round pure black glasses, teal three-leaf crown ornament, thick outlines. On the desk: scattered paint tubes, color palette with bright orange and teal green paint blobs. Playful, whimsical, self-aware meta concept. Adventure kingdom flat color + thick outline style.`,

C: `An extreme macro perspective creative poster, 3:4 vertical. WE ARE THE GREEN MAGIC STONE — looking outward through the surface of a glowing teal green crystal. Through the crystal's refraction, we see a giant chibi rabbit's face from below — the rabbit is holding us (the stone) with two white stubby paws. The rabbit's face is distorted by crystal refraction: one oversized round black glasses lens appears larger than the other, the bright orange upper face (hood-like) curves around the crystal edges, the eyes are wide with wonder. The crystal surface has glowing green veins and specular highlights. In one reflection on the crystal surface, we see a tiny winking version of the rabbit. Extreme macro detail — fur texture barely visible at the paw edges, thick black outlines on the paws. Surreal, intimate, magical. Adventure kingdom brand colors: orange, white, teal green, black. Illustration style.`
};

function update(file, prompt, output) {
  let c = fs.readFileSync(file, 'utf8');
  c = c.replace(/const prompt = `[\s\S]*?`;/, 'const prompt = `' + prompt + '`;');
  c = c.replace(/poster2_newproduct\.png/g, output);
  c = c.replace(/image_size: '[^']*'/, "image_size: '1024x1536'");
  fs.writeFileSync(file, c);
}

update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_a.js', prompts.A, 'pov_upsidedown.png');
update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_b.js', prompts.B, 'pov_painting.png');
update('C:\\Users\\73991\\.openclaw\\workspace\\media\\gen_pov_c.js', prompts.C, 'pov_gemstone.png');
console.log('All 3 POV scripts ready');
