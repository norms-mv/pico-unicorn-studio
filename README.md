# Pico Unicorn Studio · Christmas Edition

Plataforma local para Raspberry Pi Pico / Pico W (RP2040) + Pimoroni Pico Unicorn Pack: **16 × 7, 112 LED RGB**. Versión **0.1.0**, 9 de diciembre de 2026.

Incluye Rodolfo corriendo, árbol con luces, Santa saludando, nieve, regalos, muñeco de nieve y «¡Feliz Navidad!» desplazándose. La secuencia automática recorre las siete escenas y vuelve a empezar.

## Probar en el Mac, sin Pico

Requiere Python 3.9 o posterior. Desde esta carpeta:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre <http://127.0.0.1:8000>. Detén el servidor con Ctrl+C. No abras `index.html` directamente con `file://`: el navegador necesita HTTP para cargar JSON y módulos. No hay paquetes JavaScript que instalar, servicios externos, fuentes remotas ni cuenta necesaria.

El simulador ofrece pausa, selección individual, secuencia automática, brillo 0–100 % y velocidad 0.25–2×. Seleccionar una tarjeta activa el modo individual; anterior/siguiente conserva el modo. Pausar conserva el fotograma. Volver de una pestaña oculta no adelanta toda la secuencia. Los cambios de ajustes no persisten al recargar o reiniciar.

| Botón físico / tecla web | Acción |
| --- | --- |
| A | Siguiente escena |
| B | Anterior escena |
| X | Brillo 10 → 35 → 65 → 100 → 10 % |
| Y | Alternar individual / automático |
| Espacio (web) | Reproducción / pausa |
| A+B al encender (Pico) | Recuperación sin reproducir |

## Arquitectura

`content/*.json` contiene los **mismos bytes** que consumen ambos reproductores. No hay una colección web y otra para hardware. La Pico carga una animación a la vez; el navegador precarga la colección. El contenido es independiente del controlador y del motor de reproducción.

```text
content/       Contrato JSON v1, paleta y fotogramas compartidos
web/           Simulador estático HTML/CSS/JS (entrada: index.html)
device/        Motor portable, adaptador Pimoroni y aplicación MicroPython
tools/         Compilador navideño, validación y despliegue verificado
tests/         Pruebas de contenido, botones, motores y paridad
docs/          Instalación, actualización, recuperación, arquitectura y fuentes
```

## Instalar después en la Pico

Primero sigue [instalación desde cero](docs/installation.md). Los scripts requieren un puerto explícito y no flashean firmware. Puedes revisar el plan sin conectar nada:

```sh
./install.sh --port /dev/cu.usbmodemEJEMPLO --dry-run
./update.sh --port /dev/cu.usbmodemEJEMPLO --dry-run
```

## Verificación

Python 3.9+ y Node.js 18+ para pruebas; Node no es necesario para usar el simulador.

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.js
bash -n install.sh update.sh
```

Estado: pruebas automatizadas y controles del navegador comprobados en macOS. **Pico W instalada y comprobada por USB**: firmware, API y motor MicroPython verificados. El usuario confirmó funcionamiento en el Pack tras la instalación. Consumo, orientación con patrón de prueba, botones y arranque sin Mac aún no tienen una prueba individual registrada. El simulador reproduce píxeles y temporización; no es una calibración fotométrica de los LED.

## Documentación

- [Arquitectura y decisiones](docs/architecture.md)
- [Instalación](docs/installation.md), [actualización](docs/update.md) y [recuperación](docs/recovery.md)
- [Crear animaciones](docs/animations.md)
- [Hardware y fuentes oficiales](docs/hardware.md)
- [Registro de versiones](docs/versions.md) y [CHANGELOG](CHANGELOG.md)
- [Validación y pendientes](docs/validation.md)
- [Reglas de colaboración](AGENTS.md)
- [Publicación con GitHub Desktop](docs/github.md) y [seguridad](SECURITY.md)

Próximas etapas: editor visual, edición de fotogramas, colecciones temáticas y publicación en GitHub Pages. Las rutas relativas del simulador permiten alojarlo en un subdirectorio. Para publicar el repositorio desde el Mac, sigue la [guía de GitHub Desktop](docs/github.md). Publicar el código no activa GitHub Pages automáticamente.

Licencia: **MIT**, texto en [LICENSE](LICENSE). Las ilustraciones son originales del proyecto. Pimoroni y Raspberry Pi son marcas de sus respectivos titulares; este proyecto es independiente.
