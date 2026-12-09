"""Portable playback state; no hardware or wall-clock dependencies."""
class Player:
    def __init__(self, entries, load):
        self.entries, self.load = entries, load
        self.index, self.brightness, self.automatic = 0, 0.35, True
        self.select(0)
    def select(self, index):
        self.index = index % len(self.entries)
        self.animation = self.load(self.entries[self.index]['file'])
        self.frame_index, self.cycles, self.elapsed = 0, 0, 0
    def step(self, delta_ms):
        self.elapsed += delta_ms
        changed = False
        while self.elapsed >= self.animation['duration_ms']:
            self.elapsed -= self.animation['duration_ms']
            self.frame_index += 1
            changed = True
            if self.frame_index == len(self.animation['frames']):
                self.frame_index = 0
                self.cycles += 1
                if self.automatic and self.cycles >= self.entries[self.index]['loops']:
                    remaining = self.elapsed
                    self.select(self.index + 1)
                    self.elapsed = remaining
        return changed
    def action(self, button):
        if button == 'A': self.select(self.index + 1)
        elif button == 'B': self.select(self.index - 1)
        elif button == 'X':
            levels = (0.1, 0.35, 0.65, 1.0)
            self.brightness = next((v for v in levels if v > self.brightness + 0.001), levels[0])
        elif button == 'Y':
            self.automatic = not self.automatic
            self.cycles = 0
    def pixels(self):
        palette = self.animation['palette']
        for value in self.animation['frames'][self.frame_index]:
            rgb = palette[int(value,16)]
            yield tuple(int(int(rgb[i:i+2],16)*self.brightness) for i in (0,2,4))

class Debouncer:
    def __init__(self):
        self.raw, self.stable, self.elapsed = False, False, 0
    def update(self, pressed, delta_ms):
        if pressed != self.raw:
            self.raw, self.elapsed = pressed, 0
        else: self.elapsed += delta_ms
        if self.raw != self.stable and self.elapsed >= 35:
            self.stable = self.raw
            return self.stable
        return False
