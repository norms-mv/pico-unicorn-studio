# Instalación desde cero en macOS

## 1. Preparar el proyecto sin hardware

Instala Python 3.9+ si no está disponible. Node.js 18+ es necesario solo para ejecutar las pruebas JS y la prueba de paridad. En la carpeta del proyecto:

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.js
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre <http://127.0.0.1:8000>. Ctrl+C detiene el servidor. El comando `npm test` es opcional y equivale a `node --test tests/*.test.js`; no se necesita npm para el proyecto.

## 2. Preparar mpremote

Cuando vayamos a conectar la Pico:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-tools.txt
mpremote --version
mpremote connect list
```

Registrar la versión instalada en el registro de prueba física. Elegir el puerto exacto `/dev/cu.usbmodem…` o `id:SERIAL`; los scripts nunca eligen un dispositivo automáticamente. Se requiere cable USB de datos y cerrar Thonny u otro monitor serie.

## 3. Firmware, solo después de autorización expresa

Este apartado es un procedimiento para una etapa posterior. No lo ejecuta ningún script del proyecto.

1. Respaldar los archivos existentes de la Pico si contiene otro proyecto.
2. Descargar de la [release oficial fijada](https://github.com/pimoroni/pimoroni-pico/releases/tag/v1.29.0-2) el archivo para la placa: **Pico W** → `picow-v1.29.0-2-pimoroni-micropython.uf2`; Pico original → `pico-v1.29.0-2-pimoroni-micropython.uf2`. No confundir Pico W con Pico 2 W.
3. Verificar `shasum -a 256 NOMBRE_DEL_ARCHIVO.uf2` contra [hardware.md](hardware.md).
4. Desconectar alimentación; mantener BOOTSEL y conectar USB. Soltar cuando aparezca `RPI-RP2`.
5. Copiar el UF2 a ese volumen. Esperar a que se desmonte y reinicie; no desconectar durante la escritura.
6. Ejecutar `mpremote connect list` otra vez. El volumen BOOTSEL no es el puerto serie.

Montar el Pack con la Pico sin alimentación y respetando la orientación y conectores de Pimoroni.

## 4. Instalar la aplicación

Sustituir el puerto de ejemplo por el real:

```sh
./install.sh --port /dev/cu.usbmodemEJEMPLO --dry-run
./install.sh --port /dev/cu.usbmodemEJEMPLO
```

La instalación comprueba `picounicorn` y 16 × 7, respalda `main.py` si existe, copia una versión a un directorio nuevo y compara cada archivo con una lectura posterior. Cambia el launcher únicamente después de verificarlo todo y solicita reinicio. La versión anterior se conserva. Un error antes del cambio del launcher deja la versión anterior seleccionada; reconectar alimentación permite reiniciarla. Un corte en el cambio requiere seguir recuperación; no se promete una transacción resistente a todo fallo eléctrico.

No ejecutar otros comandos mpremote en paralelo durante la instalación. Si la Pico tiene archivos de otro proyecto, además del respaldo automático del launcher, guardar manualmente los archivos que se necesiten conservar.

## 5. Aceptación física

Comprobar siete escenas, texto completo, A/B/X/Y, A+B al arranque y brillo. Desconectar del Mac y alimentar por USB desde una fuente adecuada: debe iniciar automáticamente la secuencia. No necesita Wi-Fi, ordenador, tarjeta externa ni archivos montados remotamente.

Registrar UF2, SHA, versión de mpremote, memoria libre, orientación y resultado en [validation.md](validation.md). Si falla, consultar [recuperación](recovery.md).
