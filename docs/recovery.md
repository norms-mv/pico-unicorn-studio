# Recuperación

## Aplicación bloqueada

Mantener **A+B** mientras se conecta alimentación. El programa limpia la matriz y deja de reproducir, conservando acceso REPL. Este modo requiere que los módulos y el driver puedan importarse. No soluciona un firmware incompatible ni archivos de arranque corruptos.

Si la aplicación ya corre: `mpremote connect PUERTO repl`, Ctrl+C para interrumpir, Ctrl+X para salir. También las órdenes de archivo de mpremote interrumpen el programa. Cerrar primero cualquier otro monitor serie.

## Restaurar launcher anterior

Con la aplicación detenida, reemplazar PUERTO y RESPALDO por valores reales:

```sh
mpremote connect PUERTO fs cp RESPALDO/main.py :main.restore.py
mpremote connect PUERTO fs cat :main.restore.py
mpremote connect PUERTO exec "import os; os.rename('/main.restore.py','/main.py')"
mpremote connect PUERTO reset
```

Antes de renombrar, revisar que el directorio `/pus_...` que menciona el respaldo sigue existiendo en la Pico. El instalador no borra versiones anteriores. Si se trata de un launcher ajeno al proyecto, deben conservarse también sus archivos originales.

## Primera instalación interrumpida

Si no había `main.py` anterior, no existe un respaldo para restaurar. Volver a ejecutar `install.sh` con el puerto correcto. Un staging incompleto no se selecciona. Si un `main.py` defectuoso bloquea el arranque y el REPL responde, se puede renombrar a `main.disabled.py` desde mpremote y reiniciar, después de revisar que ese nombre no contiene otro respaldo.

## El puerto no aparece

Probar cable de datos, otro puerto USB y cerrar Thonny. BOOTSEL presenta un volumen de almacenamiento, no un REPL. Si el firmware no arranca, volver al procedimiento UF2 oficial de instalación **solo con autorización**. No ejecutar borrado total de flash como primer recurso: puede eliminar todos los archivos.

Los scripts nunca flashean, formatean ni borran versiones previas. Un fallo eléctrico en la sustitución del launcher sigue requiriendo revisión manual. Mantener los respaldos del Mac hasta aceptar físicamente la nueva versión.
