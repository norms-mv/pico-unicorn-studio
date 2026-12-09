# Validación 0.1.0

Fecha: 2026-12-09. Entorno: macOS, Python 3.9.6, Node v24.22.3.

## Automatizada

- 14 pruebas Python (11 de aplicación y 3 de despliegue simulado): contrato válido/inválido, generación reproducible, límites de transición, modo individual, brillo y botones, antirrebote, render RGB, adaptador actual/heredado, dimensiones incorrectas, dry-run sin USB y paridad.
- La prueba de paridad compara estado y los 112 RGB durante 400 pasos de 137 ms, con acciones A/B/X/Y intercaladas.
- Los casos de despliegue simulan copia correcta, corrupción de lectura e interrupción de copia: solo el caso verificado cambia el launcher y reinicia; se comprueba el respaldo anterior.
- 2 pruebas Node: recorrido completo con regreso al inicio, selección/tiempo y brillo cero.
- Sintaxis Bash de install.sh/update.sh comprobada.
- Las pruebas automatizadas del host usan CPython; adicionalmente se realizó una instalación USB y una prueba del motor en MicroPython, registradas abajo. No validan timings eléctricos.

## Navegador

Comprobado en navegador integrado: carga de siete tarjetas, matriz, selección del árbol en modo individual, pausa, cambio a Santa, brillo 65 %, velocidad 1.5×, reanudación y avance automático a nieve. Inspección visual de la matriz y las tarjetas en distribución estrecha. No se ha certificado compatibilidad con todos los navegadores ni realizado una auditoría de accesibilidad completa.

## Pendiente de hardware

- Medir `gc.mem_free()` antes/después de cargar el mensaje y tras varios ciclos.
- Confirmar orientación con esquinas de colores y RGB primarios.
- Comprobar pulsaciones breves, prolongadas, rebote y cambios simultáneos.
- Encender con A+B; acceder al REPL; reinstalar y restaurar backup.
- Interrumpir una carga antes del cambio de launcher y comprobar arranque anterior.
- Alimentar sin Mac; comprobar arranque autónomo y estabilidad durante 30 minutos.
- Revisar brillo físico y consumo con la fuente elegida.

El firmware de la Pico W se actualizó después de autorización expresa (véase registro siguiente).

## Primera instalación en Pico W — 2026-12-09

- Respaldo previo: cuatro archivos verificados con SHA-256 calculado en el dispositivo y en el Mac; guardados en `backups/pico-w-before-pimoroni-2026-12-09/`, excluido de Git.
- Autorización expresa del usuario para sustituir firmware. UF2 `picow-v1.29.0-2-pimoroni-micropython.uf2`, SHA-256 coincidente con el oficial documentado.
- Firmware reportado: `cyw43-dynamic-pins, picow v1.29.0-2 on 2026-08-31`, Raspberry Pi Pico W RP2040.
- mpremote 1.29.0; puerto `/dev/cu.usbmodem101`.
- `PicoUnicorn()` funciona; dimensiones reportadas 16 × 7. RAM libre del preflight: 171712 bytes. El usuario confirmó después que la instalación funciona con el Pack.
- Aplicación copiada a `/pus_78e6926f9b19_155640762795`; todos los archivos y launcher leídos de vuelta y comparados antes de activar `/main.py`.
- Motor ejecutado en MicroPython: 70 transiciones de escena con render de píxeles y cambios de brillo sin error; RAM libre después de GC: 167232 bytes. No es una prueba de estabilidad durante 30 minutos.
- Reinicio solicitado al terminar para ejecutar la aplicación. El usuario confirmó «ya quedó» tras la instalación. No se deduce de esa confirmación una prueba individual de botones, orientación ni encendido sin Mac.
- Los cuatro archivos anteriores permanecen en la raíz; no fue necesario borrarlos y no se usan en el arranque de Studio.
