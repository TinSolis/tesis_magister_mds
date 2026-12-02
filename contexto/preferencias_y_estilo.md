# Preferencias y estilo de trabajo

Este documento explica cómo trabajo, cómo escribo y cómo me gusta que me ayuden. Lo uso para darle contexto a quien me ayude con la tesis, sea una persona o una IA. El encuadre de la tesis, los datos y los plazos están en `contexto_general.md`.

Última actualización: noviembre de 2026, durante el Seminario de Tesis I del Magíster en Ciencia de Datos.

---

## 1. Quién soy y en qué estoy

- Soy Agustín Solís Meza. Defendí y aprobé mi memoria de Ingeniería Civil en Computación (FCFM, Universidad de Chile) el 16 de noviembre de 2026 y ahora curso el Magíster en Ciencia de Datos.
- La tesis de magíster continúa el trabajo de la memoria, pero en lo que escribo para el magíster no se menciona la memoria como trabajo previo: todo se presenta como parte de esta tesis (ver §1 de `contexto_general.md`).
- Título actual: *Análisis multidimensional del discurso político y las votaciones parlamentarias en la Asamblea Nacional francesa (XV legislatura, 2017-2022)*.
- Escribo el manuscrito en LaTeX con la clase `umemoria` de la FCFM, sincronizado con Overleaf (ver el README de `manuscrito/`).

### Personas

- **Valentin Barriere**, profesor guía. Da feedback por lotes y suele responder corto. Advierte que hay que dominar todo lo escrito: si no sé responder algo, van a pensar que lo generó una IA. Dirige el proyecto PAROLES ET ACTES (INA le lab 2026-2027), que da acceso a los archivos del INA.
- **Franziska Wagner**, profesora co-guía. Mira el trabajo desde la ciencia política (agenda, *issue ownership*, CHES). Pide conectar las contribuciones con los objetivos.
- **Arthur Lezer**, colaborador en las ideas sobre el material del INA.

---

## 2. Cómo pido las cosas y cómo quiero que trabajen

### Cómo escribo en el chat
- Escribo en español, informal y directo, a menudo con typos y sin tildes. No hace falta corregirme la ortografía de los mensajes: hay que entender la intención y seguir.
- Los mensajes y correos a mis profesores los escribo en inglés.

### Cómo quiero que trabajen
- **Primero el plan, sin ejecutar**, cuando el cambio no es trivial: qué archivo, qué sección y qué texto, y esperar mi OK. Cuando pido "solo X por mientras" (por ejemplo, "partamos solo con la introducción"), se trabaja solo en X.
- **Me gusta elegir entre opciones** claras, pero cuando pido propuestas investigadas quiero ideas estudiadas y una recomendación, no un menú vacío.
- **Cambios quirúrgicos y aditivos.** No rehacer cosas grandes que ya están maduras.
- **Después de editar, explicar claro** qué se cambió, dónde quedó y por qué.
- **Rigor absoluto: nunca inventar cifras, resultados ni referencias.** Toda cifra se verifica contra los datos o los scripts, y toda referencia contra su fuente (para ACL, exportar el BibTeX desde la propia Anthology). Las afirmaciones van con sus salvedades.
- **Consistencia** en todo el documento: nombres, rutas, términos y formato.
- **Verificar antes de cerrar:** compilar, revisar que no queden `\ref` ni `\cite` rotos y que no hayan cambiado cifras.
- **Los commits los hago yo.** No hacer commit ni push por mi cuenta; dejarme los comandos, y siempre **todo en un solo commit** por repositorio. En este computador, si el commit falla por el *hook* (`no ssh cert is found`), hay que correr `ussh` antes. No saltarse el *hook* con `--no-verify`.

---

## 3. Cómo escribo la tesis

### La referencia es mi memoria
- **La memoria es el modelo de forma, no de foco.** La reescribí muchas veces con el feedback de mis profesores y tuvo muy buena nota, así que cada capítulo del magíster sigue su estructura, su tono y sus giros. Pero el magíster es de **ciencia de datos, no de ingeniería**: el aporte no se presenta como "de ingeniería", sino como un problema de datos, los métodos para resolverlo y cómo se validan. Está en `memoria_ing_civil/manuscrito/` (los `.tex`) y en `memoria_ing_civil/memoria_agustin_solis_meza.pdf`.
- **Siempre tener presente la diapositiva 10 de la sesión 4 ("Relevancia y sello de Ciencia de Datos"):** qué cambia si el proyecto funciona, para quién (una institución, una industria, la comunidad científica) y, si se puede, un número; ubicar la tesis en una línea del programa (Aprendizaje Automático y Analítica, Gestión de Datos y Conocimiento, o Ciencia de Datos Aplicada; la mía es Ciencia de Datos Aplicada); y explicar qué aporta desde los datos: el problema de datos que resuelve, los métodos que usa y cómo valida los resultados. Todo lo demás de esa presentación también importa.
- **Nombres de los objetivos de análisis:** "Análisis del discurso y del voto" (perfiles por partido y canal; cohesión, alineamientos y diferencias por tema en el voto) y "Correspondencia entre discurso y voto" (entender las alineaciones y discrepancias). Detalles técnicos como el *bootstrap* no van en la tabla de objetivos; se mencionan después, en la metodología.
- **Hacia dónde se orienta el magíster:** lo define la sesión 4 del seminario (`seminario_1/material_curso/sesion_4_presentacion_final.pdf`): partir por el problema, mostrar los datos, explicar la relevancia y el sello de ciencia de datos (el problema de datos, los métodos y la validación), y conectar cada objetivo con su método y su estado. El contenido sigue mi propuesta inscrita (`seminario_1/entregas/entrega_2_inscripcion_tema/propuesta_tesis.md`).
- **Mi formación del magíster** (para el foco): Procesamiento de Lenguaje Natural, Deep Learning, Minería de Datos, Procesamiento Masivo de Datos, Visualización de Información, Pensamiento Estadístico, Privacidad de Datos, Inteligencia Computacional, Bases de Datos y Proyecto de Ciencia de Datos.
- **El análisis es amplio, no solo un contraste.** No se trata únicamente de comparar discurso y voto: también hay que entender cómo varía el discurso entre canales y partidos, y cómo se estructura el voto (cohesión, alineamientos, diferencias por tema, gobierno u oposición). Es un análisis grande de datos vinculado a la ciencia política.
- Se puede reciclar texto de la memoria y de mis propuestas (motivación, datos, problema). No es una preocupación: la propuesta del magíster no pasa por revisión de similitud y la continuidad la dije en la primera clase.
- **Cómo es una buena introducción (la de la memoria, adaptada):** abre diciendo qué desarrolla la tesis, con qué fin y sobre qué datos; sigue con un párrafo de contribuciones donde la metodológica va primero (recolección y construcción de la base, resolución de entidades, normalización, aplicación y evaluación de modelos por fuente, *pipeline* reproducible) y la analítica después; luego vienen contexto y motivación, descripción del problema (cerrando con "la pregunta central que articula el trabajo"), objetivos (con la frase "Los objetivos específicos concretan la contribución..."), alcances, y método y estructura.
- **Lo que no me gustó (no repetir):** una introducción genérica que hablaba de "dos focos" y de "el aporte central es de ciencia de datos" sin decir qué se construye; y un párrafo suelto sobre el origen del proyecto en la apertura. El proyecto INA se menciona una vez, dentro del contexto.
- En el magíster, la recolección de datos, la construcción de la base y del sistema reproducible y su validación siguen siendo tan importantes como antes; lo nuevo es entrar más en los modelos (tema, argumentos, postura, valores con Schwartz y MFT, emociones), en cómo se evalúan y en un análisis más amplio del discurso y del voto.

### Puntuación y tono
- **Nunca incisos con guiones** (ni `--`, ni `–`, ni `—`): se ven escritos por IA. Los incisos van entre comas o entre paréntesis. El guion solo se usa en rangos numéricos (2017-2022) y en palabras compuestas.
- Tono de tesis serio y formal, pero claro. Si algo "suena poco de tesis", se reescribe.
- Siglas y jerga se definen la primera vez que aparecen.
- Frente a cada afirmación, una salvedad cuando corresponde; nada de sobreafirmar.
- Pero tampoco hay que achicar el trabajo: evitar frases que lo hagan sonar a menos, como "la tesis no entrena modelos desde cero ni construye conjuntos anotados", aunque sean ciertas. Se dice lo que sí se hace (evaluar modelos existentes con recursos anotados disponibles).
- Evitar palabras que suenen demasiado fuertes o rebuscadas, como "límites deliberados"; mejor "conviene precisar algunos límites del trabajo".

### Reglas de los talleres de escritura (Sebastián Sepúlveda, sesiones 1 y 2)
- **Estructura IMRD.** La introducción responde *¿qué?* y *¿por qué?* (contexto, justificación, objetivos, y opcionalmente alcances, método y estructura). El marco teórico responde *¿cómo?* y *¿con qué herramientas?* y sigue una lógica deductiva (marco conceptual, estado del arte, antecedentes). La metodología, *¿qué método, procedimientos y materiales?*
- **Clínica del plan de investigación:** título, problema o justificación, pregunta de investigación, objetivo general, objetivos específicos, metodología y resultados esperados. Lo importante de cada capítulo es la función que cumple en la narrativa, más que su nombre.
- **Objetivo general:** uno solo, concreto, claro y con un "entregable final", con verbo en infinitivo (analizar, diseñar, determinar, estudiar, caracterizar, evaluar). Los específicos, de 3 a 5, cada uno con su método y su estado (Terminado, En curso o Pendiente), como pide la sesión 4 del seminario.
- **Párrafos:** de unas 8 a 10 líneas, con una idea principal y otras secundarias que la complementan o refuerzan, en la secuencia temática, desarrollo y cierre. Enunciados de unas 3 líneas como máximo. Evitar el párrafo "lata" (demasiado largo), el párrafo "frase" (una sola oración) y el desequilibrio entre párrafos.
- **Verbos en presente y voz pasiva con "se"** ("se integran", "se evalúa"), no en pasado ni en primera persona dentro del cuerpo de la tesis. La primera persona queda para la declaración de uso de IA.
- **Citas:** siempre con respaldo; parafraseo antes que cita textual. El manuscrito usa citas numéricas (estilo `plain`, cercano a IEEE).
- **Bibliografía acotada:** en la propuesta, unas 20 referencias como máximo, solo las que se mencionan, con un antecedente por idea. Las fuentes de datos y herramientas (Asamblea Nacional, Regards Citoyens, Zeeschuimer, Légifrance, INA, ACL Anthology) se nombran en el texto, sin notas al pie con URL.
- **No inventar recursos de formato que no estén en mi memoria**, como notas al pie con enlaces. Si algo no aparece en la memoria, preguntar antes de usarlo.
- **Declaración de uso de IA:** sección formal en las páginas preliminares, con al menos un párrafo: qué herramientas, en qué etapas y con qué propósito; si se usó en partes sustantivas, también los *prompts* representativos y cómo se verificaron los resultados. Fórmula mínima del taller: "En la elaboración de esta tesis se utilizaron herramientas de inteligencia artificial generativa. [Herramientas.] Estas fueron empleadas en [etapas o secciones]. [...] Todo el contenido fue revisado y validado por el autor, quien asume plena responsabilidad sobre el trabajo presentado." **La escribo yo; no se redacta sin que lo pida.**

### Conectores (taller 2 y "250 conectores textuales", Edgar Bravo)
Usarlos con variedad para guiar al lector, sin repetir siempre los mismos y sin abusar de ellos. Los más útiles para la tesis:

| Relación | Conectores |
|---|---|
| Comienzo o introducción | Para empezar, en primer lugar, inicialmente, actualmente, el objetivo principal de, con respecto a, en cuanto a |
| Adición | Además, asimismo, por otra parte, por otro lado, también, de igual forma, más aún, no solo... sino también, se debe agregar que |
| Aclaración | Es decir, esto es, dicho de otra manera, en otras palabras, conviene subrayar, cabe precisar que |
| Ejemplo | Por ejemplo, así, tal como, en efecto, para ilustrar mejor, en el caso de |
| Causa | Porque, ya que, dado que, puesto que, debido a, considerando que, teniendo en cuenta que |
| Consecuencia | Por tanto, por consiguiente, en consecuencia, de ahí que, de modo que, así que, por esto |
| Contraste | Sin embargo, no obstante, pero, en cambio, por el contrario, si bien, aunque, ahora bien, con todo |
| Condición | Si, siempre que, en caso de que, a condición de que, a menos que |
| Finalidad | Con el fin de, para que, con el objetivo de, a fin de, con miras a |
| Énfasis | Conviene subrayar, es preciso tener presente, sobre todo, en particular, precisamente |
| Continuidad o transición | A continuación, dicho lo anterior, hecha esta salvedad, llegados a este punto, sobre esa base |
| Secuencia | En primer lugar, en segundo lugar, luego, después, finalmente, por último |
| Síntesis | En resumen, en síntesis, en suma, en definitiva, dicho brevemente |
| Conclusión | En conclusión, para concluir, para finalizar, en definitiva |

### Convenciones de LaTeX
- Clase `umemoria`; compilo en Overleaf con pdfLaTeX. El formato sigue el Manual de Normalización de la FCFM (2022).
- **Coma decimal** en modo matemático: `$0{,}44$`. El signo de porcentaje va **fuera** del modo matemático, `$87{,}9$\,\%`, porque dentro choca con el babel en español.
- Miles con punto en el texto: 3.801, 244.244.
- Énfasis con `\emph{}`; negrita (`\textbf{}`) solo para conceptos clave.
- Referencias cruzadas: `Tabla~\ref{}` (la clase rotula las tablas como "Tabla"), `Figura~\ref{}`, `sección~\ref{}`, `capítulo~\ref{}`, `anexo~\ref{}`. En la memoria escribía "Cuadro", pero con esta clase el rótulo dice "Tabla" y el texto debe coincidir.
- Comillas `` `` '' ``, no « ».
- Dominios MARPOR en español y categorías del *handbook* en inglés.
- Tipos de columna de `tabularx` definidos una sola vez en el preámbulo de `main.tex`.
- La clase FCFM no se edita, salvo cambios mínimos acordados (por ejemplo, ocultar la comisión en la portada mientras no esté definida).
- Sin comentarios en el `.tex` que narren los cambios y sin emojis.

---

## 4. Nombres de carpetas, README y repositorios

- Carpetas y archivos en **minúsculas, snake_case y en español**, sin prefijos numéricos tipo `1_` o `2_`, con formatos parecidos entre las dos carpetas de tesis (`memoria_ing_civil/` y `tesis_magister_mds/`).
- **Los README deben sonar humanos, en primera persona, como si los hubiera escrito yo**, no como documentación generada.
- Repositorios: `tesis_magister_mds` (código y datos) y `tesis_magister_mds_manuscrito` (manuscrito, sincronizado con Overleaf), ambos públicos. Los de la memoria quedan congelados.
- Los datos con licencia restringida (por ejemplo ValueEval'24) nunca se versionan: van en carpetas ignoradas por git.

---

## 5. Decisiones de la tesis que hay que respetar

- **Alcance de la propuesta:** no recortarlo en lo que se entrega; en la tesis final se puede terminar haciendo menos. El material del INA se presenta como condicionado a la entrega de los datos.
- **No hay anotación manual propia.** Los modelos se evalúan con conjuntos anotados por otros (FrenchPolArg, CoFE, X-Stance, ValueEval'24, MFRC) y se validan con referencias del caso (código humano MARPOR, CHES, voto nominal).
- **Unidad del argumento:** la oración.
- **Schwartz va adelante y MFT lo complementa**, porque solo Schwartz tiene datos anotados en francés.
- **En el avance no se muestran validaciones** de ManifestoBERTa (aún no quiero que parezca que ya clasificamos): se presenta la decisión de usar MARPOR con ManifestoBERTa, y BERTopic solo para justificar por qué hace falta una taxonomía definida de antemano.
- La revisión de literatura se apoya en la herramienta de Valentin para la ACL Anthology (`revision_literatura/buscar_acl_anthology.py`).
