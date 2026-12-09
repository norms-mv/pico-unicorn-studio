# Reglas de Pico Unicorn Studio

- Mantener todo local salvo autorización explícita. No publicar ni flashear firmware sin autorización del usuario.
- Leer docs/architecture.md y docs/hardware.md antes de modificar el runtime.
- `content/` es la única colección consumida por web y Pico. No duplicar escenas en JavaScript o MicroPython.
- El generador navideño es determinista. Si se modifica una escena generada, modificar tools/build_content.py y regenerar; mantener actualizada la prueba de reproducibilidad si se amplía el catálogo.
- Runtime MicroPython sin dependencias de CPython, dataclasses, pathlib o typing. Hardware confinado a device/hardware.py.
- Mantener coordenadas x=0..15, y=0..6; RGB 0..255; usar ticks_diff para el reloj de MicroPython.
- Ejecutar validación, unittest y node --test al cambiar motores, contenido o instalación. No hace falta npm install.
- Cambios de contrato requieren migración explícita y pruebas de ambos consumidores.
- Actualizar README, CHANGELOG y manuales afectados junto al código. Registrar límites de verificación y no presentar mocks como pruebas físicas.
- Nunca autodetectar y escribir al primer puerto USB disponible. Exigir --port.
- No borrar versiones del dispositivo ni respaldos automáticamente. Conservar la posibilidad de volver al arranque anterior.
- Excluir secretos, respaldos, firmware descargado y artefactos temporales de Git.
