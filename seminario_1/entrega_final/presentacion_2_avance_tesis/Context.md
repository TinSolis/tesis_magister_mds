# Presentación 2: contexto y estructura

Esta es una presentación de avance del Seminario de Tesis I. Quiero explicar qué voy a estudiar, por qué importa, cómo lo voy a hacer y qué he avanzado. La referencia para el orden es la pauta de la sesión 4. El manuscrito fija el alcance de la tesis.

## La idea que tiene que quedar

Quiero estudiar qué dicen los partidos franceses en sus distintos canales, cómo votan y cómo se relacionan ambas cosas. Para eso estoy construyendo una base que conecta las fuentes de los mismos diputados y partidos. Sobre ella analizaré temas, argumentos, posturas y valores. El avance de este semestre está principalmente en los datos y en la definición del trabajo que viene.

## Qué pide el curso

La exposición dura como máximo 7 minutos. Apunto a 6:20 para dejar margen, pero lo tengo que comprobar ensayando en voz alta.

La presentación debe incluir portada, antecedentes y contexto, relevancia y aporte desde ciencia de datos, objetivos con método y estado, metodología justificada, avances, próximos pasos y riesgos. La última diapositiva es el anexo de uso de IA y no se expone. La pauta pide explicar cómo se validan los resultados; lo mencionaré dentro de la metodología.

Los registros locales indican entrega hasta el 3 de diciembre de 2026 a las 23:59 y exposición entre el 7 y el 11 de diciembre. Las fechas del PDF de la sesión 4 son anteriores y no son el calendario actualizado.

## Datos de la portada

- Título: Análisis multidimensional del discurso político y las votaciones parlamentarias en la Asamblea Nacional francesa (XV legislatura, 2017-2022).
- Estudiante: Agustín Sebastián Solís Meza.
- Profesor guía: Valentin Barriere, Departamento de Ciencias de la Computación, Universidad de Chile.
- Profesora co-guía: Franziska Wagner, Centro Nacional de Inteligencia Artificial (CENIA).
- Origen: proyecto propio. El material audiovisual se obtiene mediante PAROLES ET ACTES, el proyecto de mi profesor guía con el INA. Lo explico cuando presento los datos.

## Orden y tiempos

| # | Diapositiva | Para qué está | Tiempo |
|---|---|---|---|
| 1 | Portada | Presentar la tesis y a sus guías | 0:15 |
| 2 | El problema | Plantear la pregunta y la dificultad de comparar las fuentes | 0:40 |
| 3 | Un ejemplo: el estado de emergencia | Mostrar por qué el tema por sí solo no alcanza | 0:45 |
| 4 | Antecedentes | Ubicar la propuesta respecto del trabajo existente | 0:45 |
| 5 | Relevancia del trabajo | Explicar qué permite estudiar y qué aporta desde ciencia de datos | 0:45 |
| 6 | Objetivos | Conectar los cinco objetivos con su método y estado | 0:50 |
| 7 | Metodología | Explicar el recorrido desde los datos hasta el análisis | 0:50 |
| 8 | Avances del semestre | Mostrar los datos obtenidos y lo escrito | 0:50 |
| 9 | Próximos pasos | Cerrar con el trabajo del próximo semestre y sus riesgos | 0:40 |
| Anexo | Uso de IA | Herramientas, usos y verificación | No se expone |

Total previsto: 6:20.

## Decisiones para el contenido

La evaluación de modelos forma parte del método, pero no organiza la presentación ni lleva una diapositiva propia. Evito presentar como cerrado un protocolo que todavía estoy definiendo. Los objetivos conservan su alcance y el discurso se concentra en el análisis que quiero realizar.

El ejemplo del estado de emergencia es breve. Muestra una apelación compartida a un Estado fuerte y votos opuestos. No afirmo que los discursos expresen exactamente el mismo valor de Schwartz o de fundamentos morales: eso requeriría una interpretación adicional.

En antecedentes selecciono trabajos por su relación con la propuesta. No uso la frase «ningún trabajo en francés». Los conteos de mi búsqueda en ACL solo se refieren a coincidencias en títulos y resúmenes, y las categorías pueden solaparse.

En avances distingo los datos disponibles de lo que aún hay que depurar. Las 244.244 publicaciones de Twitter son capturas atribuidas a diputados, con duplicados y fechas fuera de la legislatura. Las 1.962 explicaciones de voto pertenecen al subconjunto enlazado al voto del orador con el criterio descrito en el manuscrito.

El trabajo se presenta como parte de esta tesis de magíster. No menciono la memoria anterior ni uso sus resultados como avances de esta presentación.

## Qué se ve y qué digo

El guion completo está en `guion_presentacion_2.md`. En cada diapositiva dejo solo lo que ayuda a seguir la explicación.

### 1. Portada

Título de la tesis, nombre, guía, co-guía y origen del proyecto. Logos de la Universidad de Chile y del MDS.

### 2. El problema

Programas electorales, Twitter, hemiciclo y medios como fuentes de discurso. Leyes y enmiendas como fuentes de voto. Pregunta: ¿cómo se relaciona lo que dicen los partidos con lo que votan?

### 3. Un ejemplo: el estado de emergencia

Dos citas traducidas del 6 de julio de 2017, con nombre, partido y voto. Idea: un mismo tema puede sostener posturas distintas.

### 4. Antecedentes

Tres antecedentes breves: clasificación temática comparable, postura frente a una propuesta y valores detrás de los argumentos. La tesis los reúne sobre distintas fuentes del mismo caso.

### 5. Relevancia del trabajo

Qué permite estudiar: diferencias entre partidos y canales, comportamiento de voto y correspondencia entre ambos. A quién aporta: investigación política y organizaciones de transparencia. Línea del programa: Ciencia de Datos Aplicada.

### 6. Objetivos

Objetivo general resumido y cinco específicos con método y estado, conservando el alcance del manuscrito.

### 7. Metodología

Recorrido desde la base integrada hasta el análisis por partido y la correspondencia entre discurso y voto. La comprobación de las mediciones se menciona dentro del procesamiento, sin una diapositiva aparte.

### 8. Avances del semestre

Cohorte de 668 diputados y tabla breve con las fuentes y sus tamaños. Explicaciones de voto enlazadas y capítulos del manuscrito escritos. Twitter con depuración pendiente e INA pendiente.

### 9. Próximos pasos

Cronograma de marzo a julio de 2027 y riesgos con respuestas concretas. El INA se incorpora según la disponibilidad del material.

## Para las preguntas

**¿Cómo se comprobarán las mediciones?** Con conjuntos anotados existentes y referencias del caso, según la tarea. Los programas tienen códigos temáticos humanos y algunas explicaciones de voto se pueden enlazar a una votación. Para valores hay recursos anotados en francés, como ValueEval’24. La comparación con temas o posiciones de expertos es evidencia indirecta y no equivale a tener etiquetas correctas para cada texto. El protocolo detallado sigue por definir.

**¿La postura no se puede predecir solo con el grupo?** La disciplina de grupo es fuerte. En el subconjunto de explicaciones con voto conocido, el 95,6 % coincide con la mayoría del grupo. Por eso una referencia basada en el grupo es una comparación necesaria. El texto permite estudiar además cómo se justifica esa posición, pero no se asume de antemano que supere esa referencia.

**¿Por qué Schwartz y fundamentos morales?** Son marcos relacionados que describen aspectos distintos de las justificaciones. Se prioriza Schwartz porque hay datos anotados en francés; los fundamentos morales lo complementan y su aplicación requiere más cautela.

**¿Por qué MARPOR?** Entrega categorías definidas de antemano y anotaciones humanas en los programas. Ese espacio común permite comparar las fuentes. Su aplicación a otros canales debe contrastarse con las referencias disponibles.

**¿Qué ocurre si se retrasa el INA?** El trabajo puede avanzar con los programas, Twitter, el hemiciclo y el voto. Las tareas audiovisuales se ajustan al contenido y a la disponibilidad del material.

**¿Cuál es el aporte?** Conectar fuentes que estaban dispersas y construir una metodología reproducible para caracterizar el discurso y el voto de los mismos actores, estudiar sus diferencias y comparar ambos.

## Diseño

Tomo como referencia la presentación de defensa: márgenes amplios, títulos discretos, acentos azules y figuras o tablas que cumplan una función concreta. Uso los logos oficiales de la Universidad de Chile y del MDS. No agrego frases de cierre a todas las diapositivas ni repito la misma composición en toda la presentación.

## Fuentes de trabajo

- `../../material_curso/sesion_4_presentacion_final.pdf`, especialmente diapositivas 8-15.
- `../entrega_3_avance_manuscrito/tesis_magister_mds_manuscrito.pdf`.
- `Context.md` y las decisiones de este chat para el contenido de la exposición.
- La presentación y el discurso de la defensa de la memoria, como referencia de forma y de tono.
