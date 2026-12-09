import gc
import json
import time
from hardware import Display
from player import Player, Debouncer

def run():
    display = Display()
    # Recovery: hold A+B while powering up to leave the REPL accessible.
    if display.pressed('A') and display.pressed('B'):
        display.clear()
        print('Pico Unicorn Studio: recovery mode')
        return
    def load(name):
        gc.collect()
        with open('content/' + name) as source:
            return json.load(source)
    with open('content/manifest.json') as source:
        manifest = json.load(source)
    player = Player(manifest['animations'], load)
    buttons = {name: Debouncer() for name in 'ABXY'}
    last = time.ticks_ms()
    display.draw(player.pixels())
    try:
        while True:
            now = time.ticks_ms()
            delta = time.ticks_diff(now, last)
            last = now
            dirty = player.step(delta)
            for name in 'ABXY':
                if buttons[name].update(display.pressed(name), delta):
                    player.action(name)
                    dirty = True
            if dirty: display.draw(player.pixels())
            time.sleep_ms(5)
    finally:
        display.clear()
