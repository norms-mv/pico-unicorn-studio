import {Player} from './player.js';
const $ = id => document.getElementById(id);
let player, playing = true, speed = 1, last;
const pixels = Array.from({length:112}, () => {const el=document.createElement('div');el.className='pixel';$('matrix').append(el);return el;});
function render() {
  player.pixels().forEach((rgb,i) => {
    const active = rgb.some(v=>v>0); const color = `rgb(${rgb.join(',')})`;
    pixels[i].style.background = active ? color : '#18201f';
    pixels[i].style.boxShadow = active ? `0 0 12px ${color}` : 'none';
  });
  $('title').textContent=player.entries[player.index].name;
  $('matrix').setAttribute('aria-label',`${$('title').textContent}, matriz de 16 por 7`);
  $('frame').textContent=`FRAME ${String(player.frameIndex+1).padStart(3,'0')} / ${player.animation.frames.length}`;
  $('mode').textContent=player.automatic?'Secuencia automática':'Escena individual';
  $('auto').checked=player.automatic;
  $('brightness').value=Math.round(player.brightness*100);
  $('brightness-value').value=`${Math.round(player.brightness*100)}%`;
  document.querySelectorAll('.scene').forEach((el,i)=>el.setAttribute('aria-pressed',String(i===player.index)));
}
function action(key) { if(player){player.action(key);render();} }
function pause(){playing=!playing;$('play').textContent=playing?'Pausar':'Reproducir';}
$('play').onclick=pause;$('previous').onclick=()=>action('B');$('next').onclick=()=>action('A');
document.querySelectorAll('[data-key]').forEach(b=>b.onclick=()=>action(b.dataset.key));
$('auto').onchange=()=>action('Y');
$('brightness').oninput=e=>{if(player){player.brightness=Number(e.target.value)/100;render();}};
$('speed').oninput=e=>{speed=Number(e.target.value)/100;$('speed-value').value=`${speed}×`;};
window.addEventListener('keydown',e=>{
  if(e.repeat || /INPUT|BUTTON|SELECT|TEXTAREA/.test(e.target.tagName))return;
  if(e.code==='Space'){e.preventDefault();pause();}
  else if('ABXY'.includes(e.key.toUpperCase()))action(e.key.toUpperCase());
});
document.addEventListener('visibilitychange',()=>{last=undefined;});
async function read(url){const r=await fetch(url);if(!r.ok)throw Error(`${url}: HTTP ${r.status}`);return r.json();}
try {
  const manifest=await read('content/manifest.json');
  const animations=Object.fromEntries(await Promise.all(manifest.animations.map(async a=>[a.file,await read('content/'+a.file)])));
  player=new Player(manifest.animations,animations);
  manifest.animations.forEach((a,i)=>{
    const button=document.createElement('button');button.className='scene';button.setAttribute('aria-pressed','false');
    const canvas=document.createElement('canvas');canvas.width=16;canvas.height=7;canvas.setAttribute('aria-hidden','true');
    const ctx=canvas.getContext('2d'), data=animations[a.file];
    [...data.frames[Math.min(8,data.frames.length-1)]].forEach((v,j)=>{ctx.fillStyle='#'+data.palette[parseInt(v,16)];ctx.fillRect(j%16,Math.floor(j/16),1,1);});
    const label=document.createElement('span');label.textContent=a.name;
    const detail=document.createElement('small');detail.textContent=`${data.frames.length} fotogramas`;
    button.append(canvas,label,detail);button.onclick=()=>{player.automatic=false;player.select(i);render();};$('animations').append(button);
  });
  $('status').textContent='Sin hardware conectado · Datos compartidos con la Pico · El brillo físico puede variar';
  render();
  function tick(now){if(last!==undefined&&playing&&!document.hidden)player.step(Math.min(now-last,250)*speed);last=now;render();requestAnimationFrame(tick);}
  requestAnimationFrame(tick);
} catch(error){$('title').textContent='No se pudo cargar la colección';$('status').textContent=`${error.message}. Abre el proyecto con python3 -m http.server 8000.`;document.querySelectorAll('button,input').forEach(e=>e.disabled=true);}
