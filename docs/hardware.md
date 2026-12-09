# Hardware y verificación de API

Revisado el 2026-12-09 para Raspberry Pi Pico / Pico W (RP2040) y Pico Unicorn Pack. No confundir con Galactic/Stellar/Cosmic Unicorn ni Pico 2.

## Fuentes oficiales

- [Producto: 16 × 7 RGB y cuatro botones](https://shop.pimoroni.com/products/pico-unicorn-pack?variant=32369501306963).
- [Cabecera del driver](https://github.com/pimoroni/pimoroni-pico/blob/main/libraries/pico_unicorn/pico_unicorn.hpp): WIDTH=16, HEIGHT=7.
- [Ejemplo MicroPython actual](https://github.com/pimoroni/pimoroni-pico/blob/main/micropython/examples/pico_unicorn/demo.py): `from picounicorn import PicoUnicorn` y construcción de instancia.
- [Bindings del módulo](https://github.com/pimoroni/pimoroni-pico/blob/main/micropython/modules/pico_unicorn/pico_unicorn.c): constantes BUTTON_A/B/X/Y y métodos.
- [Implementación de bindings](https://github.com/pimoroni/pimoroni-pico/blob/main/micropython/modules/pico_unicorn/pico_unicorn.cpp): límites RGB y coordenadas.
- [README heredado](https://github.com/pimoroni/pimoroni-pico/blob/main/micropython/modules/pico_unicorn/README.md): documenta `init()` de módulo y gamma; contiene una referencia incorrecta a 7×17. Se prioriza cabecera y código actual para dimensiones/API.
- [Firmware oficial v1.29.0-2](https://github.com/pimoroni/pimoroni-pico/releases/tag/v1.29.0-2).
- [mpremote en PyPI](https://pypi.org/project/mpremote/1.29.0/), versión fijada para el instalador.
- [mpremote oficial](https://docs.micropython.org/en/latest/reference/mpremote.html).

## Contrato usado

API actual: `PicoUnicorn()`, `get_width()`, `get_height()`, `set_pixel(x,y,r,g,b)`, `is_pressed(BUTTON_*)`. El constructor inicializa el dispositivo. Si la clase no existe, el adaptador llama al antiguo `picounicorn.init()` y usa el módulo. El runtime valida 16 × 7. No configura GPIO directamente ni usa PicoGraphics.

## Firmware de referencia, aún no probado físicamente

Artefacto oficial para **Pico RP2040**, no Pico 2 ni W:

`pico-v1.29.0-2-pimoroni-micropython.uf2`

SHA-256 publicado en la release:

```text
001e7781a776da124fd137ec5aa08ee3ce4f4914cd1e164493f7dbf117de7150
```

Fijar esta referencia permite repetir la preparación. No se ha descargado ni flasheado. El firmware estándar de MicroPython puede no incluir `picounicorn`; el preflight debe pasar antes de instalar. El código consultado en `main` puede evolucionar respecto a una release: la compatibilidad real queda sujeta al preflight y a la prueba física de esta versión.

Origen de coordenadas lógico: esquina superior izquierda. La orientación del Pack instalado se comprobará con un patrón de esquinas al conectar el equipo.

## Pico W del usuario

Para **Pico W RP2040**, seleccionar `picow-v1.29.0-2-pimoroni-micropython.uf2` de los [artefactos oficiales](https://github.com/pimoroni/pimoroni-pico/releases/expanded_assets/v1.29.0-2). No usar el UF2 `pico` ni `pico2_w`.

SHA-256 publicado:

```text
9c06967de0cd60c8be9774b081d6e5a1abff60d4ad25e5167ddf0b19a0527715
```

La aplicación no usa Wi-Fi. Primero conectar normalmente con cable de datos para identificar el firmware existente y respaldar archivos; entrar a BOOTSEL solo cuando se haya acordado flashear. El preflight debe confirmar que el firmware incluye `picounicorn` y reporta 16 × 7. Firmware Pico W instalado con autorización y API comprobada por USB el 2026-12-09; ver validation.md. Funcionamiento confirmado por el usuario; pruebas individuales de botones y alimentación independiente pendientes.
