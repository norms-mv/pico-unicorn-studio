export class Player {
  constructor(entries, animations) {
    this.entries = entries; this.animations = animations;
    this.brightness = .35; this.automatic = true; this.select(0);
  }
  select(index) {
    this.index = (index + this.entries.length) % this.entries.length;
    this.animation = this.animations[this.entries[this.index].file];
    this.frameIndex = 0; this.cycles = 0; this.elapsed = 0;
  }
  step(delta) {
    this.elapsed += delta;
    while (this.elapsed >= this.animation.duration_ms) {
      this.elapsed -= this.animation.duration_ms;
      if (++this.frameIndex === this.animation.frames.length) {
        this.frameIndex = 0; this.cycles++;
        if (this.automatic && this.cycles >= this.entries[this.index].loops) {
          const remaining = this.elapsed; this.select(this.index + 1); this.elapsed = remaining;
        }
      }
    }
  }
  action(key) {
    if (key === 'A') this.select(this.index + 1);
    if (key === 'B') this.select(this.index - 1);
    if (key === 'X') this.brightness = [.1,.35,.65,1].find(v => v > this.brightness + .001) ?? .1;
    if (key === 'Y') { this.automatic = !this.automatic; this.cycles = 0; }
  }
  pixels() {
    return [...this.animation.frames[this.frameIndex]].map(v => {
      const rgb = this.animation.palette[parseInt(v,16)];
      return [0,2,4].map(i => Math.floor(parseInt(rgb.slice(i,i+2),16)*this.brightness));
    });
  }
}
