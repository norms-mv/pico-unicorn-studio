import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {Player} from '../web/player.js';
const read=name=>JSON.parse(readFileSync(new URL('../content/'+name,import.meta.url)));
const entries=read('manifest.json').animations;
const animations=Object.fromEntries(entries.map(a=>[a.file,read(a.file)]));
test('automatic sequence reaches every scene and wraps',()=>{
 const p=new Player(entries,animations);
 for(let i=0;i<entries.length;i++){
  assert.equal(p.index,i);p.step(p.animation.duration_ms*p.animation.frames.length*entries[i].loops);
 }
 assert.equal(p.index,0);assert.equal(p.frameIndex,0);
});
test('selection resets time and brightness scales channels',()=>{
 const p=new Player(entries,animations);p.step(200);p.select(2);
 assert.equal(p.elapsed,0);p.brightness=0;assert.ok(p.pixels().flat().every(v=>v===0));
});
