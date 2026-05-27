const https = require('https');
const key = 'sk-ghz…crgv';

// Helper to test if a model accepts images
function testModel(modelId) {
  return new Promise((resolve) => {
    const body = JSON.stringify({
      model: modelId,
      messages: [{role:'user',content:[
        {type:'image_url',image_url:{url:'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='}},
        {type:'text',text:'what color'}
      ]}]
    });
    const req = https.request({
      hostname: 'api.siliconflow.cn', path: '/v1/chat/completions', method: 'POST',
      headers: {'Authorization': '***' + key, 'Content-Type': 'application/json'},
      timeout: 8000
    }, r => { let d=''; r.on('data',c=>d+=c); r.on('end',()=>{ try { const j=JSON.parse(d); resolve({id:modelId,ok:!!j.choices,err:j.message||''}); } catch(e){ resolve({id:modelId,ok:false,err:d.slice(0,50)}); } }); });
    req.on('timeout',()=>{req.destroy();resolve({id:modelId,ok:false,err:'timeout'})});
    req.write(body); req.end();
  });
}

async function main() {
  // First get full model list
  const models = await new Promise((resolve) => {
    https.get({
      hostname: 'api.siliconflow.cn', path: '/v1/models',
      headers: {'Authorization': '***' + key}
    }, r => { let d=''; r.on('data',c=>d+=c); r.on('end',()=>resolve(JSON.parse(d))); });
  });

  const all = (models.data || []).map(m => m.id);
  console.log('Total models:', all.length);
  
  // Filter: chat models that might support vision (exclude embedding, reranker, audio-only, image-gen)
  const candidates = all.filter(id => 
    !id.includes('Embedding') && !id.includes('Reranker') &&
    !id.includes('audio') && !id.includes('speech') &&
    !id.includes('tts') && !id.includes('whisper') &&
    !id.includes('Image') && !id.includes('FLUX') &&
    !id.includes('stable') && !id.includes('BGE') &&
    !id.includes('bge')
  );
  console.log('Candidates:', candidates.length);
  
  // Test each candidate for image support
  console.log('\nTesting for image support...');
  const results = [];
  for (const id of candidates) {
    const r = await testModel(id);
    if (r.ok) results.push({id, err:r.err});
    if (results.length > 0) process.stdout.write('.');
  }
  
  console.log('\n\nModels that ACCEPT images:');
  results.forEach(r => console.log('  ✅', r.id));
  
  // Show all tested that failed
  const failed = [];
  console.log('\n(Only showing image-capable above. Full list of', candidates.length, 'tested)');
}

main().catch(e => console.error(e));
