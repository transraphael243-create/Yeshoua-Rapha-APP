const fs=require('fs');
const required=['index.html','styles.css','app.js','manifest.webmanifest','data/anatomie.json','data/chants.json'];
const missing=required.filter(p=>!fs.existsSync(p));
if(missing.length){console.error('Fichiers mobiles manquants: '+missing.join(', '));process.exit(1)}
console.log('Mobile package prêt');
