# Crear nuevas animaciones

## Contrato v1

Un archivo JSON por escena:

```json
{
  "schema": 1,
  "width": 16,
  "height": 7,
  "palette": ["000000", "ff0000"],
  "duration_ms": 150,
  "frames": ["CADENA_DE_112_INDICES_HEXADECIMALES"]
}
```

El ejemplo explica la estructura; la cadena de marcador no es un fotograma válido. Índices `0` a `f`, máximo 16 colores; RGB de seis dígitos. El píxel `(x,y)` está en `frame[y*16+x]`. Negro debe incluirse explícitamente en la paleta; se recomienda índice 0. No hay transparencia. Dimensiones obligatorias 16 × 7, 20–10000 ms por fotograma y 1–512 fotogramas. Para contenido grande medir RAM de la Pico, no asumir que el máximo del validador cabe en cualquier firmware.

Ejemplo ejecutable desde la raíz para una escena de pulso:

```python
import json
from pathlib import Path
scene = dict(schema=1, width=16, height=7, palette=['000000','ff0000'],
             duration_ms=300, frames=['0'*112, '1'*112])
Path('content/pulse.json').write_text(json.dumps(scene))
```

Añadir al arreglo `animations` de `content/manifest.json`:

```json
{"id":"pulse","name":"Pulso rojo","file":"pulse.json","loops":4}
```

`loops` indica cuántos ciclos completos reproduce el modo automático antes de avanzar. El modo individual repite indefinidamente. El navegador crea la tarjeta automáticamente y el instalador copia los JSON. Ejecutar validador y pruebas; si cambia el catálogo, adaptar las expectativas de cantidad y reproducibilidad.

## Colección navideña generada

Editar las matrices de `tools/build_content.py` y ejecutar:

```sh
python3 tools/build_content.py
python3 tools/validate.py
```

Este comando **reconstruye el manifiesto navideño**. No ejecutarlo después de agregar manualmente otras escenas sin integrar primero esas entradas en el generador. Los JSON versionados son el artefacto común consumido por los reproductores; el generador sirve para mantener reproducibles los dibujos iniciales.

El mensaje usa una fuente de 5 filas con los glifos necesarios, incluidos ¡ y !, y se compila con entrada/salida en negro. Para otro mensaje, añadir los glifos faltantes al diccionario. No se incluye un motor universal de fuentes en la Pico.

Antes de aceptar una escena, verla a brillo bajo y alto, comprobar que se reconoce a escala 16 × 7, revisar el bucle y ejecutar la traza de paridad. Un futuro editor visual exportará este mismo formato.
