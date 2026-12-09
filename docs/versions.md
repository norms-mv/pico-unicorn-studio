# Registro de versiones

| Versión | Fecha | Estado | Firmware de referencia |
| --- | --- | --- | --- |
| 0.1.0 | 2026-12-09 | Funcional en Mac y Pico W; reproducción confirmada por el usuario | Pimoroni picow v1.29.0-2, RP2040 |

Contrato de animaciones: schema 1. Python host mínimo 3.9; Node mínimo 18 para pruebas. Versiones exactas del entorno de esta ejecución se registran en validation.md. `requirements-tools.txt` fija mpremote 1.29.0, release publicada en PyPI. Instalación ensayada por USB con mpremote 1.29.0; véase validation.md.

SemVer: PATCH para correcciones compatibles, MINOR para nuevas funciones compatibles, MAJOR para cambios incompatibles. Actualizar manifiesto, package.json, pie del simulador y CHANGELOG en cada entrega. Registrar el SHA del commit y el resultado físico al publicar una release.

Hoja de ruta: 0.2 editor pixel art; 0.3 editor de fotogramas; después colecciones y GitHub Pages. Es una orientación, no un calendario comprometido.
