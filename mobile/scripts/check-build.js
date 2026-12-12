const fs=require('fs');
const path=require('path');
const webDir='www';
const required=['index.html','styles.css','app.js','manifest.webmanifest','logo.png','data/anatomie.json','data/chants.json'];
const missing=required.filter(p=>!fs.existsSync(path.join(webDir,p)));
if(missing.length){console.error('Fichiers mobiles manquants dans '+webDir+': '+missing.join(', '));process.exit(1)}
console.log('Mobile package prêt');
