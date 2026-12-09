# Arquitectura

## Decisiones

1. **JSON con paleta y fotogramas completos**: editable y comprobable, sin compresión ni dependencias. Cada fotograma es una cadena de 112 índices hexadecimales, orden por filas. Un color ocupa seis dígitos RGB. La Pico evita expandir toda la colección a objetos RGB.
2. **Dos motores pequeños, un solo contenido**: Python para MicroPython y JS nativo para el navegador. La lógica temporal se verifica con una traza común de 400 pasos. Evitamos Pyodide/WASM y su coste de descarga/memoria. No se mantienen dos implementaciones del dibujo de cada personaje.
3. **Sitio estático sin build**: sirve cualquier servidor HTTP y queda preparado para GitHub Pages. Sin telemetría, CDN ni backend.
4. **Controlador aislado**: la aplicación no depende de los detalles GPIO. El adaptador usa constantes oficiales, no números de pines copiados.
5. **Despliegue por versiones**: los archivos se escriben en `/pus_<digest>_<hora>/`; solo al verificarlos se sustituye el launcher `/main.py`. No se toca el firmware ni se sobrescribe el directorio activo. Las versiones previas se conservan.

## Flujo

```mermaid
flowchart LR
  G[Generador en Mac] --> J[content JSON]
  J --> W[Motor JS]
  W --> S[Matriz DOM 16 × 7]
  J --> U[mpremote: staging y lectura posterior]
  U --> P[Motor MicroPython]
  B[Botones A B X Y] --> P
  P --> H[Adaptador picounicorn]
  H --> L[112 LED RGB]
```

`manifest.json` fija el orden y número de ciclos por escena. `duration_ms` es constante dentro de cada animación. Cada paso acumula tiempo; al completar un fotograma se descuenta su duración. El excedente pasa a la siguiente escena. A/B reinicia el tiempo de la nueva escena; Y reinicia el contador de ciclos sin reiniciar el fotograma.

La Pico sondea cada 5 ms. El antirrebote exige 35 ms estables y emite solo un evento por pulsación; sostener el botón no repite. `ticks_diff` tolera el rollover del reloj. No hay esperas de un fotograma completo que bloqueen los botones.

El brillo multiplica RGB y trunca a enteros antes de `set_pixel`. El driver aplica su propia corrección gamma; el navegador muestra esos valores en sRGB con un halo decorativo. Igualdad de datos no implica igualdad de luminancia física. No se presupone una API `show()` ni brillo global.

## Memoria y límites

Colección: 112 fotogramas; el mensaje es el archivo más grande (68 fotogramas). Un fotograma no se descomprime a una matriz permanente. La selección carga solo una escena; puede coincidir momentáneamente en memoria con la anterior. Se ejecuta GC antes de leer. El presupuesto real se medirá con `gc.mem_free()` en hardware; no se considera certificado todavía. El validador admite hasta 512 fotogramas por archivo, límite de formato y no garantía de RAM disponible.

La aplicación arranca con modo automático y brillo 35 %. La configuración es volátil. El instalador conserva versiones para rollback, por lo que el espacio en flash disminuye con cada actualización; limpiar versiones debe ser una acción posterior y explícita.

## Extensión prevista

Un editor futuro exportará el mismo contrato JSON. Para colecciones, se añadirán manifiestos seleccionables y versión del contrato si cambia la estructura. El editor de fotogramas podrá generar fotogramas completos sin modificar los drivers. Publicar el simulador no requiere cambiar sus rutas relativas.
