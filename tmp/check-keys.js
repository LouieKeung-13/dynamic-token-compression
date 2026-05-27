const fs = require('fs');
const config = JSON.parse(fs.readFileSync(require('os').homedir() + '/.openclaw/openclaw.json', 'utf8'));
const mask = s => s && s.length > 8 ? s.slice(0,6) + '...' + s.slice(-4) : s;

// Check models section
if (config.models) {
  console.log('=== models ===');
  const safeModels = {};
  for (const [k, v] of Object.entries(config.models)) {
    if (typeof v === 'object' && v.apiKey) {
      safeModels[k] = { ...v, apiKey: mask(v.apiKey) };
    } else if (typeof v === 'object') {
      safeModels[k] = v;
    }
  }
  console.log(JSON.stringify(safeModels, null, 2));
}

// Check providers
if (config.providers) {
  console.log('\n=== providers ===');
  console.log(Object.keys(config.providers));
}

// Check env for keys
if (config.env) {
  const keys = {};
  for (const [k,v] of Object.entries(config.env)) {
    if (k.includes('KEY') || k.includes('TOKEN') || k.includes('API') || k.includes('SECRET')) {
      keys[k] = mask(v);
    }
  }
  if (Object.keys(keys).length > 0) {
    console.log('\n=== env keys ===');
    console.log(JSON.stringify(keys, null, 2));
  }
}
