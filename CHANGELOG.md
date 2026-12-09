# Changelog

## Preparación de publicación

- Documentación para la Pico W del usuario: UF2 `picow` y SHA-256 oficiales; identificación y respaldo antes del flasheo. Sin cambios de runtime. Firmware instalado con autorización; API, copia y motor verificados por USB. Funcionamiento confirmado por el usuario.

- Revisión de privacidad: respaldos, credenciales y firmware excluidos de Git; documentación de publicación y seguridad.

## 0.1.0 — 2026-12-09

Primera versión local, Christmas Edition.

- Siete escenas y secuencia automática; 112 fotogramas en total.
- Simulador 16 × 7 con brillo, velocidad, pausa, tarjetas y botones virtuales.
- JSON común con paleta; generación navideña reproducible.
- Motor MicroPython, compatibilidad API Pimoroni actual/antigua, botones con antirrebote y recuperación A+B.
- Instalación por mpremote con puerto explícito, respaldo del launcher, staging y comparación de lectura posterior.
- Pruebas Python/Node, paridad entre motores y workflow CI preparado para GitHub.
- Manuales y licencia MIT.

Limitaciones: pruebas detalladas de botones y alimentación independiente pendientes; editor visual, colecciones seleccionables y GitHub Pages pendientes. El mensaje se genera en el Mac; no hay entrada dinámica de texto en esta versión.
