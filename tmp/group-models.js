const https = require('https');
const key = 'sk-ghz…crgv';

https.get({
  hostname: 'api.siliconflow.cn', path: '/v1/models',
  headers: {'Authorization': '***' + key}
}, r => { let d=''; r.on('data',c=>d+=c); r.on('end',()=>{
  const j = JSON.parse(d);
  const all = (j.data || []);
  
  // Show ALL models grouped by type/capability hints
  const groups = {};
  all.forEach(m => {
    // Check for multimodal hints
    let type = 'other';
    if (m.id.toLowerCase().includes('vl') || m.id.toLowerCase().includes('vision')) type = 'VL';
    else if (m.id.toLowerCase().includes('omni')) type = 'Omni';
    else if (m.id.toLowerCase().includes('ocr')) type = 'OCR';
    else if (m.id.toLowerCase().includes('embedding') || m.id.toLowerCase().includes('bge')) type = 'Embedding';
    else if (m.id.toLowerCase().includes('reranker')) type = 'Reranker';
    else if (m.id.toLowerCase().includes('image') || m.id.toLowerCase().includes('flux') || m.id.toLowerCase().includes('stable')) type = 'ImageGen';
    else if (m.id.toLowerCase().includes('audio') || m.id.toLowerCase().includes('speech') || m.id.toLowerCase().includes('tts') || m.id.toLowerCase().includes('whisper')) type = 'Audio';
    else type = 'Chat';
    if (!groups[type]) groups[type] = [];
    groups[type].push(m.id);
  });
  
  // Print grouped
  for (const [type, ids] of Object.entries(groups)) {
    console.log(`\n[${type}] (${ids.length})`);
    ids.forEach(id => console.log('  ' + id));
  }
})});
