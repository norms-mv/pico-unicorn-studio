import {readFileSync} from 'node:fs';
import {Player} from '../web/player.js';
const read=name=>JSON.parse(readFileSync(new URL('../content/'+name,import.meta.url)));
const manifest=read('manifest.json');
const p=new Player(manifest.animations,Object.fromEntries(manifest.animations.map(a=>[a.file,read(a.file)])));
const trace=[];
for(let i=0;i<400;i++){
 if(i%37===0)p.action('X'); if(i%71===0)p.action('Y'); if(i%53===0)p.action('B'); if(i%97===0)p.action('A');
 p.step(137);trace.push([p.index,p.frameIndex,p.cycles,p.elapsed,p.brightness,p.automatic,p.pixels()]);
}
console.log(JSON.stringify(trace));
