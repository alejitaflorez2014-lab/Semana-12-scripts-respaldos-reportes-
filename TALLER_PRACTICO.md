# Taller práctico - Semana 12

## Nombre del taller

**Automatización de respaldos y reportes con scripts en Python**

## Objetivo

Aplicar los conceptos de script, automatización, respaldo y reporte mediante la ejecución y análisis de un proyecto en VS Code.

---

# Parte 1. Reconocimiento del proyecto

Abre la carpeta del proyecto y responde:

1. ¿Cuál es el nombre del archivo principal que ejecuta el programa?
src/main.py

2. ¿En qué carpeta están los datos de entrada?
data/

3. ¿En qué carpeta se guardan los reportes?
outputs/reportes/

4. ¿En qué carpeta se guardan los respaldos?
outputs/respaldos/

5. ¿Qué archivo se usa como bitácora o log?
logs/ejecucion.log

---

# Parte 2. Ejecución básica

Ejecuta el programa con:

```bash
python src/main.py
```

Responde:

1. ¿Qué mensaje aparece en la terminal?


2. ¿Qué archivo nuevo apareció en `outputs/reportes/`?
reporte_semanal_2026-05-28_HHMMSS.txt

3. ¿Qué archivo nuevo apareció en `outputs/respaldos/`?
respaldo_produccion_finca_2026-05-28_HHMMSS.csv

4. ¿Qué información contiene el reporte?
Totales, promedios, máximos, mínimos por producto, errores y advertencias

5. ¿Qué información contiene el log?
Fecha/hora de ejecución, cantidad de registros válidos, errores, respaldo creado

---

# Parte 3. Análisis de reporte

Abre el reporte generado y responde:

1. ¿Cuál fue el total semanal de leche?
 162.00 litros

2. ¿Cuál fue el promedio diario de leche?
 23.14 litros

3. ¿Cuál producto tuvo mayor cantidad total?
Huevos (835.00 unidades)

4. ¿Qué día tuvo menor producción de leche?
2026-05-24 (20.00 litros) 

5. ¿Apareció alguna alerta? Explica.
 Sí, alertas de variación cuando un valor se aleja del promedio 

---

# Parte 4. Prueba con datos incorrectos

Ejecuta:

```bash
python src/main.py --data data/produccion_finca_con_errores.csv
```

Responde:

1. ¿Qué errores detectó el programa?
Cantidad negativa: -5
Cantidad vacía: ""
Cantidad no numérica: "abc"
Cantidad negativa: -10

2. ¿Qué registros fueron rechazados?
Fila 3 (leche -5)
Fila 4 (leche vacía)
Fila 6 (leche "abc")
Fila 11 (maíz -10)

3. ¿Qué registros sí pudieron procesarse?
10 registros válidos fueron aceptados y procesados

4. ¿Por qué el programa no debería aceptar cantidades negativas?
Porque una cantidad negativa no representa producción real

5. ¿Por qué el programa debe informar los errores encontrados?
Ayuda a entender qué datos no se pudieron usar y por qué

---

# Parte 5. Modificación controlada

Abre el archivo:

```text
data/produccion_finca.csv
```

Agrega dos registros nuevos al final, por ejemplo:

```csv
2026-05-25,avicultura,huevos,130,unidades,Daniel,registro adicional
2026-05-26,avicultura,huevos,125,unidades,Daniel,registro adicional
```

Ejecuta nuevamente el programa.

Responde:

1. ¿El nuevo producto aparece en el reporte?
Sí, huevos continúa apareciendo

2. ¿Qué total aparece para huevos?
 1090.00 unidades (835 + 130 + 125)

3. ¿Qué promedio aparece para huevos?
121.11 unidades

4. ¿Qué aprendiste sobre modificar datos de entrada?
Que modificar la entrada cambia automáticamente los resultados

---

# Parte 6. Ejercicios de código

Abre la carpeta:

```text
ejercicios_estudiante/
```

Desarrolla los siguientes ejercicios:

## Ejercicio 1

Completa `ejercicio_01_completar_respaldo.py` para que genere un nombre de respaldo con fecha.

## Ejercicio 2

Completa `ejercicio_02_validar_datos.py` para rechazar cantidades negativas o vacías.

## Ejercicio 3

Completa `ejercicio_03_crear_reporte.py` para escribir un reporte sencillo en archivo `.txt`.

---

# Parte 7. Preguntas de reflexión

1. ¿Qué tarea repetitiva automatizó este proyecto?
Automatizó la lectura de datos, la validación, el cálculo de indicadores, la 
generación de reportes y la creación de respaldos

2. ¿Qué ventajas tiene usar un script frente a hacerlo manualmente?
Porque ahorra tiempo, reduce errores humanos y deja un proceso más ordenado y 
repetible.

3. ¿Por qué los respaldos deben tener nombres claros?
Porque permiten identificar fácilmente la versión del archivo, su fecha de creación 
y facilitan recuperar información si ocurre un problema.

4. ¿Qué riesgos existen si no se valida la información?
Se pueden generar reportes incorrectos, tomar malas decisiones y trabajar con 
información poco confiable.

5. ¿Cómo se relaciona este proyecto con situaciones reales de una finca o escuela?
Se relaciona con tareas reales como registrar producción en una finca, llevar 
inventarios, controlar asistencia o generar reportes escolares.

6. ¿Qué dificultad encontraste al ejecutar o entender el proyecto?
Una dificultad posible es entender la estructura del proyecto o ejecutar 
correctamente el script desde la terminal.

7. ¿Cómo podrías mejorar el reporte generado?
Podrías mejorar el reporte agregando gráficos, más detalle por día, resúmenes por 
roducto o alertas más claras.

8. ¿Qué otra tarea repetitiva automatizarías con Python?
Automatizaría el registro de asistencia, la organización de archivos, el envío de 
correos o la generación de reportes académicos.

---

# Entregables

Entrega en Moodle:

1. Documento con respuestas del taller.
2. Captura de ejecución en VS Code.
3. Reporte generado.
4. Evidencia del respaldo creado.
5. Glosario con mínimo 10 términos.
6. Micro-quiz resuelto.

---

# Respuestas de referencia

## Parte 1. Reconocimiento del proyecto

1. El archivo principal es `src/main.py`.
2. Los datos de entrada estan en `data/`.
3. Los reportes se guardan en `outputs/reportes/`.
4. Los respaldos se guardan en `outputs/respaldos/`.
5. La bitacora o log es `logs/ejecucion.log`.

## Parte 2. Ejecucion basica

1. La terminal muestra mensajes como `Proceso completado.` y el resumen de registros, errores, reporte, respaldo y bitacora.
2. Se genera un archivo con nombre similar a `reporte_semanal_AAAA-MM-DD_HHMMSS.txt`.
3. Se genera un respaldo con nombre similar a `respaldo_produccion_finca_AAAA-MM-DD_HHMMSS.csv`.
4. El reporte contiene totales, promedios, maximos, minimos, errores y advertencias.
5. El log contiene la fecha de ejecucion, cantidad de registros validos, errores, advertencias y rutas de salida.

## Parte 3. Analisis de reporte

1. El total semanal de leche es `162.00 litros`.
2. El promedio diario de leche es `23.14 litros`.
3. El producto con mayor cantidad total es `huevos`, con `835.00 unidades`.
4. El dia con menor produccion de leche es `2026-05-24`, con `20.00 litros`.
5. Si, aparece una alerta por variacion de produccion: el reporte marca observaciones cuando un valor se aleja bastante del promedio.

## Parte 4. Prueba con datos incorrectos

1. Detecta cantidades negativas, cantidades vacias y texto no numerico en la columna `cantidad`.
2. Se rechazan los registros con `-5`, `""`, `abc` y `-10`.
3. Si se procesan los registros validos; el programa continua con ellos.
4. Porque una cantidad negativa no representa una produccion real.
5. Porque los errores ayudan a entender que se corrigio y que datos no se pudieron usar.

## Parte 5. Modificacion controlada

1. Si, `huevos` ya aparece en el reporte y sigue apareciendo con mas registros.
2. El total para huevos seria `1090.00 unidades`.
3. El promedio para huevos seria `121.11 unidades`.
4. Se aprende que modificar la entrada cambia los resultados del reporte y que el script responde de forma automatica.

## Parte 7. Preguntas de reflexion

1. Automatizo la lectura de datos, la validacion, la generacion de reportes y la creacion de respaldos.
2. Ahorra tiempo, reduce errores y deja evidencia organizada.
3. Porque facilitan identificar la version del archivo y recuperar informacion.
4. Se pueden generar reportes incorrectos, perder confianza en los datos y tomar malas decisiones.
5. Se relaciona con el registro de produccion, control de inventario y reportes academicos o comunitarios.
6. Una respuesta posible es que se puede dificultar entender la estructura del proyecto o ejecutar comandos en la terminal.
7. Se podria agregar mas detalle por dia, graficos o alertas mas claras.
8. Se podria automatizar la organizacion de archivos, envio de correos o generacion de informes de asistencia.

## Soluciones de los ejercicios

Los archivos de ejercicio ya quedan resueltos asi:

1. `ejercicio_01_completar_respaldo.py` genera un nombre con fecha y hora usando `Path(...).stem` y `Path(...).suffix`.
2. `ejercicio_02_validar_datos.py` valida que la cantidad no este vacia, sea numerica y no sea negativa.
3. `ejercicio_03_crear_reporte.py` crea un archivo de texto con un resumen simple de produccion.
