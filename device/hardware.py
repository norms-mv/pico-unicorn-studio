"""Pimoroni class API, with legacy module API fallback."""
class Display:
    def __init__(self, module=None):
        if module is None:
            import picounicorn as module
        if hasattr(module, 'PicoUnicorn'):
            self.driver = module.PicoUnicorn()
        else:
            module.init()
            self.driver = module
        if (self.driver.get_width(), self.driver.get_height()) != (16,7):
            raise ValueError('Pico Unicorn 16 x 7 required')
    def pressed(self, name):
        return self.driver.is_pressed(getattr(self.driver, 'BUTTON_' + name))
    def draw(self, pixels):
        for i, rgb in enumerate(pixels):
            self.driver.set_pixel(i % 16, i // 16, *rgb)
    def clear(self):
        self.draw(((0,0,0) for _ in range(112)))
