const app=document.querySelector('#app');
const nav=document.querySelector('#nav');
let anatomy=null;
const dbKey='yr_patients';
let patients=JSON.parse(localStorage.getItem(dbKey)||'[]');

const save=()=>localStorage.setItem(dbKey,JSON.stringify(patients));
async function loadAnatomy(){if(!anatomy) anatomy=await fetch('data/anatomie.json').then(r=>r.json());return anatomy}
function esc(s){const d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML}

async function anatomyView(){
 const data=await loadAnatomy();
 app.innerHTML=`<h2>Anatomie & Soins</h2><input id="search" class="search" placeholder="Rechercher maladie, symptôme ou zone"><div id="list" class="grid"></div>`;
 const list=document.querySelector('#list');
 function show(items){list.innerHTML=items.length?items.map((m,i)=>`<button class="card action" data-i="${i}">${esc(m.nom_maladie)}<br><small>${esc(m.chemin_anatomique)}</small></button>`).join(''):'<div class="card muted">Aucun résultat.</div>';list.querySelectorAll('button').forEach(b=>b.onclick=()=>{const m=items[Number(b.dataset.i)];document.querySelector('#search').blur();app.innerHTML=`<button class="action" id="back">← Retour</button><article class="card"><h2>${esc(m.nom_maladie)}</h2><p><b>Zone :</b> ${esc(m.chemin_anatomique)}</p><p><b>Symptômes :</b><br>${esc(m.symptomes)}</p><p><b>Soins :</b><br>${esc(m.traitement_ordonne)}</p><p><b>Précautions :</b><br>${esc(m.precautions)}</p><p><b>Signes d’alerte :</b><br>${esc(m.signes_alerte||'—')}</p><p><b>${esc(m.verset_reference)}</b> — ${esc(m.verset_texte)}</p><p class="detail"><b>Prière :</b><br>${esc(m.priere_texte)}</p></article>`;document.querySelector('#back').onclick=anatomyView})}
 document.querySelector('#search').oninput=e=>{const q=e.target.value.trim().toLowerCase();show(q?data.maladies.filter(m=>[m.nom_maladie,m.symptomes,m.chemin_anatomique].join(' ').toLowerCase().includes(q)).slice(0,50):[])}};

function patientsView(){
 app.innerHTML=`<h2>Patients & Ordonnances</h2><section class="card"><h3>Nouveau patient</h3><input id="nom" placeholder="Nom complet *"><input id="telephone" placeholder="Téléphone"><textarea id="antecedents" placeholder="Antécédents et allergies"></textarea><button class="action" id="add">Enregistrer le patient</button></section><section id="patients"></section>`;
 document.querySelector('#add').onclick=()=>{const nom=document.querySelector('#nom').value.trim();if(!nom)return alert('Le nom est requis.');patients.unshift({id:Date.now(),nom,telephone:document.querySelector('#telephone').value,antecedents:document.querySelector('#antecedents').value,consultations:[]});save();patientsView()};
 document.querySelector('#patients').innerHTML=patients.length?patients.map(p=>`<article class="card"><h3>${esc(p.nom)}</h3><p>${esc(p.telephone||'—')}<br>${esc(p.antecedents||'Aucun antécédent renseigné')}</p><button class="action consult" data-id="${p.id}">Ajouter une consultation</button></article>`).join(''):'<div class="card muted">Aucun patient enregistré.</div>';
 document.querySelectorAll('.consult').forEach(b=>b.onclick=()=>{const p=patients.find(x=>String(x.id)==b.dataset.id);const motif=prompt('Motif de consultation');if(motif){p.consultations.push({date:new Date().toLocaleString(),motif});save();patientsView()}})
}

async function bibleView(){app.innerHTML=`<h2>La Bible</h2><div class="card"><p>Les fiches bibliques sont disponibles dans la base complète Windows.</p><p>Cette version mobile couvre l’accès aux soins, aux patients et aux chants.</p></div>`}
async function chantsView(){const res=await fetch('data/chants.json');const data=await res.json();app.innerHTML=`<h2>Chants</h2><input id="chantSearch" class="search" placeholder="Rechercher un chant"><div id="chants"></div>`;const box=document.querySelector('#chants');function show(q=''){box.innerHTML=data.filter(c=>((c.titre||'')+' '+(c.numero||'')).toLowerCase().includes(q.toLowerCase())).map(c=>`<article class="card"><h3>${esc(c.numero?c.numero+' · ':'')}${esc(c.titre)}</h3><details><summary>Voir les paroles</summary><p class="detail">${esc(c.paroles)}</p></details></article>`).join('')}document.querySelector('#chantSearch').oninput=e=>show(e.target.value);show()}

function openView(name){nav.classList.remove('open');nav.querySelectorAll('button').forEach(b=>b.classList.toggle('active',b.dataset.view===name));({anatomie:anatomyView,patients:patientsView,bible:bibleView,chants:chantsView}[name]||anatomyView)()}
nav.querySelectorAll('button').forEach(b=>b.onclick=()=>openView(b.dataset.view));document.querySelector('#menu').onclick=()=>nav.classList.toggle('open');openView('anatomie');
