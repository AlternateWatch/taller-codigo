"""Curso interactivo SIN CÓDIGO de Ampliación de Bases de Datos (8 lecciones en 4 módulos).

Pura teoría clara + ejercicios visuales interactivos sin código (clasificación de
conceptos, normalización visual de tablas con PK/FK, diseño de Modelo en Estrella
y evaluación de KPIs/calidad de datos):
1. Big Data: 4 Vs, Hadoop, HDFS, MapReduce, nodos maestro/worker, cluster y redundancia.
2. Analítico vs Transaccional: OLTP, OLAP, ETL, Data Warehouse / Data Lake / Data Mart y tipos de datos.
3. Normalización vs Desnormalización: modelo relacional (PK/FK, cardinalidad) vs estrella, copo de nieve, tabla ancha, hechos, dimensiones y granularidad.
4. Business Intelligence: medida vs indicador vs KPI, dashboard, N/D vs N/A, null vs blank vs zero, hipótesis y previsión (forecast).
"""

from __future__ import annotations

import json

ADB_DEMO_CODE = """ESQUEMA VISUAL · MODELO EN ESTRELLA (SIN CÓDIGO)
================================================
           [ Dim_Clientes ]  (1)
                  ▲
                  │ FK: cliente_id (N:1)
[ Dim_Tiempo ] ◄──┼── [ Hechos_Ventas ] ──► [ Dim_Productos ]
     (1)          │    • venta_id (PK)            (1)
                  │    • unidades (Medida)
                  │    • importe  (Medida)

Granularidad: 1 fila = 1 línea de venta."""

MODULES = [
    {
        "name": "Big Data",
        "accent": "coral",
        "description": "Las 4 Vs (Volumen, Velocidad, Variedad, Veracidad), Hadoop, HDFS, MapReduce, nodos maestro vs worker, cluster y redundancia.",
    },
    {
        "name": "Analítico vs Transaccional",
        "accent": "cobalt",
        "description": "OLTP vs OLAP, procesos ETL, Data Warehouse, Data Lake, Data Mart y datos estructurados, semi-estructurados y no estructurados.",
    },
    {
        "name": "Normalización vs Desnormalización",
        "accent": "indigo",
        "description": "Normalización visual de tablas (PK vs FK, cardinalidad) frente a modelos desnormalizados (Estrella, Copo de nieve, Tabla ancha), Hechos, Dimensiones y Granularidad.",
    },
    {
        "name": "Business Intelligence",
        "accent": "ochre",
        "description": "Medida vs Indicador vs KPI, cuadro de mando (dashboard), N/D vs N/A, NULL vs blank vs zero, hipótesis y previsión (forecast).",
    },
]

LESSONS = [
    # =========================================================================
    # MÓDULO 1: BIG DATA
    # =========================================================================
    {
        "id": "adb-01-4vs-big-data",
        "index": 1,
        "module": "Big Data",
        "level": "Básico",
        "duration": "6 min",
        "title": "Big Data y las 4 Vs: Volumen, Velocidad, Variedad y Veracidad",
        "summary": "Identifica cuándo un reto de datos es realmente Big Data y distingue sus 4 dimensiones clave sin escribir código.",
        "theory": [
            {
                "type": "p",
                "text": "Hablamos de **Big Data** cuando el conjunto de datos supera la capacidad de un servidor tradicional para almacenarlo, procesarlo o analizarlo en tiempo útil. Se define clásicamente por las **4 Vs**:"
            },
            {
                "type": "table",
                "headers": ["V de Big Data", "Qué representa", "Ejemplo real"],
                "rows": [
                    ["Volumen", "Cantidad masiva de información almacenada (terabytes, petabytes)", "Histórico de 10 años de transacciones bancarias o telemetría mundial"],
                    ["Velocidad", "Ritmo al que llegan los datos y urgencia con la que deben procesarse", "Detección de fraude con tarjeta en milisegundos o sensores IoT en tiempo real"],
                    ["Variedad", "Diversidad de formatos y orígenes distintos que conviven", "Tablas relacionales + JSON de apps + imágenes + audios + correos"],
                    ["Veracidad", "Calidad, fiabilidad, exactitud y nivel de ruido o incertidumbre del dato", "Sensores descalibrados, registros duplicados o reseñas falsas"],
                ],
            },
            {
                "type": "warn",
                "text": "Sin **Veracidad**, acumular mucho Volumen a gran Velocidad solo acelera malas decisiones (*garbage in, garbage out*)."
            },
        ],
        "quiz": {
            "question": "¿Cuál de las 4 Vs del Big Data se refiere a la calidad, fiabilidad y ausencia de ruido en los datos?",
            "options": ["Variedad", "Veracidad", "Velocidad"],
            "answer": 1,
            "explanation": "La Veracidad mide hasta qué punto podemos confiar en que los datos son exactos, completos y consistentes.",
        },
        "task": "Clasifica cada escenario real en la V del Big Data que mejor lo describe (sin código).",
        "requirements": [
            "Asigna correctamente Volumen, Velocidad, Variedad o Veracidad a los 6 casos reales del panel derecho.",
            "Pulsa «Corregir ejercicio» para comprobar tus respuestas.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "Clasifica cada caso en una de las 4 Vs",
            "subtitle": "Elige la V dominante en cada situación empresarial.",
            "fields": [
                {"key": "v", "label": "V del Big Data", "options": ["Volumen", "Velocidad", "Variedad", "Veracidad"]},
            ],
            "items": [
                {"id": "c1", "label": "Almacenar 8 petabytes de histórico de grabaciones de satélite", "hint": "Escala masiva de almacenamiento"},
                {"id": "c2", "label": "Bloquear un pago fraudulento en menos de 150 milisegundos", "hint": "Procesamiento en tiempo real (streaming)"},
                {"id": "c3", "label": "Combinar facturas SQL, logs JSON, fotos de incidencias y audios de soporte", "hint": "Múltiples formatos heterogéneos"},
                {"id": "c4", "label": "Detectar sensores de temperatura averiados que envían valores imposibles (-999 °C)", "hint": "Fiabilidad y ruido del dato"},
                {"id": "c5", "label": "Ingerir 40.000 clics por segundo durante el Black Friday", "hint": "Ritmo de entrada continuo"},
                {"id": "c6", "label": "Limpiar registros de clientes duplicados con teléfonos incompletos antes de analizar", "hint": "Calidad y consistencia"},
            ],
            "answers": {
                "c1": {"v": "Volumen"},
                "c2": {"v": "Velocidad"},
                "c3": {"v": "Variedad"},
                "c4": {"v": "Veracidad"},
                "c5": {"v": "Velocidad"},
                "c6": {"v": "Veracidad"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Piensa en: cuánto ocupa = Volumen; qué rápido llega/responde = Velocidad; cuántos formatos mezcla = Variedad; cuánto te puedes fiar = Veracidad.",
            "Tanto los sensores averiados como los clientes duplicados son problemas de calidad (Veracidad).",
        ],
        "solution": (
            "1. 8 petabytes de satélite -> Volumen\n"
            "2. Bloquear fraude en <150 ms -> Velocidad\n"
            "3. Facturas + JSON + fotos + audios -> Variedad\n"
            "4. Sensores averiados (-999 °C) -> Veracidad\n"
            "5. 40.000 clics/segundo -> Velocidad\n"
            "6. Clientes duplicados/incompletos -> Veracidad"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    {
        "id": "adb-02-hadoop-hdfs-mapreduce",
        "index": 2,
        "module": "Big Data",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Hadoop: HDFS, MapReduce, Cluster, Nodos Maestro/Worker y Redundancia",
        "summary": "Comprende cómo trabaja un cluster Hadoop distribuyendo bloques con redundancia y procesándolos en paralelo.",
        "theory": [
            {
                "type": "p",
                "text": "**Apache Hadoop** resuelve el almacenamiento y cálculo masivo uniendo muchos servidores económicos en un **Cluster** que funciona como una sola máquina gigante (escalado horizontal)."
            },
            {
                "type": "table",
                "headers": ["Concepto", "Papel en Hadoop", "Cómo funciona"],
                "rows": [
                    ["Cluster", "Conjunto coordinado de nodos", "Suma disco y CPU de decenas o miles de máquinas conectadas en red"],
                    ["Nodo Maestro", "Coordinador (NameNode / ResourceManager)", "Mantiene el mapa de metadatos (qué bloque está en qué nodo) y reparte el trabajo; no guarda los bloques masivos"],
                    ["Nodos Worker", "Trabajadores (DataNode / NodeManager)", "Guardan físicamente los bloques de datos y ejecutan las tareas de cálculo"],
                    ["HDFS", "Sistema de archivos distribuido", "Trocea archivos enormes en bloques (p. ej. 128 MB) repartidos entre los workers"],
                    ["Redundancia", "Tolerancia a fallos por replicación", "Cada bloque se replica en varios workers distintos (normalmente factor 3): si cae un servidor, el cluster sigue sin perder datos"],
                    ["MapReduce", "Procesamiento distribuido en dos fases", "**Map** convierte bloques locales en pares `(clave, valor)` → *Shuffle* agrupa por clave → **Reduce** agrega y resume cada clave"],
                ],
            },
            {
                "type": "tip",
                "text": "**Localidad de datos**: en vez de mover terabytes por la red a un único servidor, MapReduce envía el cálculo a los nodos **Worker** donde ya viven los bloques HDFS."
            },
        ],
        "quiz": {
            "question": "¿Por qué HDFS guarda por defecto 3 copias de cada bloque en nodos worker distintos?",
            "options": [
                "Para garantizar redundancia y tolerancia a fallos si algún nodo worker se avería",
                "Porque el nodo maestro solo puede leer archivos triplicados",
                "Para comprimir los archivos y ahorrar disco",
            ],
            "answer": 0,
            "explanation": "La redundancia (replicación en distintos DataNodes) permite seguir operando sin pérdida de información cuando un servidor falla.",
        },
        "task": "Relaciona cada función o situación dentro de un entorno Hadoop con el concepto correcto.",
        "requirements": [
            "Asigna el componente adecuado (Cluster, Nodo Maestro, Nodo Worker, HDFS, MapReduce o Redundancia) a cada descripción.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "Arquitectura de un Cluster Hadoop",
            "subtitle": "Observa el estado del cluster y asigna cada función a su pieza exacta.",
            "source_table": {
                "caption": "Ejemplo visual de Cluster Hadoop (factor de replicación = 3)",
                "headers": ["Nodo", "Rol", "Estado", "Bloques almacenados"],
                "rows": [
                    ["nn-01", "Maestro (NameNode)", "Activo", "Solo metadatos (mapa de bloques)"],
                    ["dn-01", "Worker (DataNode)", "Activo", "blk_001, blk_002, blk_004"],
                    ["dn-02", "Worker (DataNode)", "Activo", "blk_001, blk_002, blk_003"],
                    ["dn-03", "Worker (DataNode)", "Activo", "blk_001, blk_003, blk_004"],
                    ["dn-04", "Worker (DataNode)", "Caído", "blk_002 (se re-replica en otro worker)"],
                ],
            },
            "fields": [
                {
                    "key": "comp",
                    "label": "Componente / Concepto",
                    "options": ["Cluster", "Nodo Maestro", "Nodo Worker", "HDFS", "MapReduce", "Redundancia"],
                },
            ],
            "items": [
                {"id": "h1", "label": "Guardar el índice que sabe en qué máquinas está cada bloque, sin almacenar los datos brutos", "hint": "Rol de coordinación"},
                {"id": "h2", "label": "Trocear un archivo de 50 GB en bloques de 128 MB distribuidos por la red", "hint": "Capa de almacenamiento distribuido"},
                {"id": "h3", "label": "Almacenar físicamente los bloques en disco y ejecutar tareas sobre ellos", "hint": "Máquinas trabajadoras"},
                {"id": "h4", "label": "Mantener 3 réplicas de blk_001 en distintos servidores para sobrevivir a la caída de dn-04", "hint": "Tolerancia a fallos"},
                {"id": "h5", "label": "Dividir un conteo masivo en fase Map (pares clave-valor) y fase Reduce (sumar por clave)", "hint": "Modelo de procesamiento"},
                {"id": "h6", "label": "El conjunto completo de los 5 servidores (nn-01 + dn-01..dn-04) operando coordinadamente", "hint": "Agrupación de máquinas"},
            ],
            "answers": {
                "h1": {"comp": "Nodo Maestro"},
                "h2": {"comp": "HDFS"},
                "h3": {"comp": "Nodo Worker"},
                "h4": {"comp": "Redundancia"},
                "h5": {"comp": "MapReduce"},
                "h6": {"comp": "Cluster"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "HDFS almacena (trocea en bloques); MapReduce procesa (Map + Reduce).",
            "El Nodo Maestro coordina metadatos; los Nodos Worker guardan bloques y trabajan; la Redundancia replica copias.",
        ],
        "solution": (
            "1. Índice de metadatos -> Nodo Maestro\n"
            "2. Trocear en bloques de 128 MB -> HDFS\n"
            "3. Almacenar bloques y ejecutar tareas -> Nodo Worker\n"
            "4. Mantener 3 réplicas ante caída -> Redundancia\n"
            "5. Fase Map + fase Reduce -> MapReduce\n"
            "6. Conjunto coordinado de servidores -> Cluster"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    # =========================================================================
    # MÓDULO 2: ANALÍTICO VS TRANSACCIONAL
    # =========================================================================
    {
        "id": "adb-03-oltp-olap-tipos-datos",
        "index": 3,
        "module": "Analítico vs Transaccional",
        "level": "Básico",
        "duration": "7 min",
        "title": "OLTP vs OLAP y Datos Estructurados, Semi-estructurados y No estructurados",
        "summary": "Diferencia bases transaccionales y analíticas, y clasifica los tres grandes tipos de datos según su estructura.",
        "theory": [
            {
                "type": "p",
                "text": "Una base diseñada para cobrar pedidos al instante no sirve igual para cruzar 5 años de ventas sin frenar la tienda. Por eso se separan **OLTP** (transaccional) y **OLAP** (analítico):"
            },
            {
                "type": "table",
                "headers": ["Característica", "OLTP (Transaccional)", "OLAP (Analítico)"],
                "rows": [
                    ["Objetivo", "Operativa diaria en tiempo real (comprar, reservar, transferir)", "Análisis histórico, tendencias y toma de decisiones"],
                    ["Operaciones", "Muchas inserciones, actualizaciones y borrados cortos", "Consultas de lectura complejas con agregaciones masivas"],
                    ["Modelo habitual", "Normalizado (máxima integridad, cero duplicados)", "Desnormalizado (Estrella / Copo de nieve, menos cruces)"],
                    ["Horizonte", "Datos actuales / recientes", "Histórico de meses o años"],
                ],
            },
            {
                "type": "p",
                "text": "Según su organización interna, cualquier fuente de datos entra en una de estas tres categorías:"
            },
            {
                "type": "table",
                "headers": ["Tipo de dato", "Estructura", "Ejemplos"],
                "rows": [
                    ["Estructurado", "Esquema rígido de filas y columnas tipadas", "Tablas de BD relacional, ERP, hojas de cálculo limpias"],
                    ["Semi-estructurado", "No es una tabla fija, pero usa etiquetas o claves jerárquicas", "JSON, XML, YAML, logs de servidor"],
                    ["No estructurado", "Sin esquema interno predefinido", "Vídeos, imágenes, audios, PDFs escaneados, correos de texto libre"],
                ],
            },
        ],
        "quiz": {
            "question": "¿Cuál es la principal característica de un sistema OLTP frente a uno OLAP?",
            "options": [
                "OLTP está optimizado para muchas transacciones cortas del día a día (altas, cambios y pagos); OLAP para consultas analíticas sobre grandes históricos",
                "OLTP solo guarda vídeos y OLAP solo guarda números",
                "OLAP reemplaza siempre a OLTP en las cajas registradoras",
            ],
            "answer": 0,
            "explanation": "OLTP sostiene la operación diaria concurrente y rápida; OLAP sostiene el análisis histórico agregado.",
        },
        "task": "Clasifica cada escenario en **OLTP** o **OLAP**, y clasifica cada fuente de datos en **Estructurado**, **Semi-estructurado** o **No estructurado**.",
        "requirements": [
            "Completa correctamente los 6 casos del panel derecho sin escribir código.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "OLTP vs OLAP y Tipos de Datos",
            "subtitle": "Elige la categoría exacta para cada caso.",
            "fields": [
                {
                    "key": "cat",
                    "label": "Clasificación",
                    "options": ["OLTP", "OLAP", "Estructurado", "Semi-estructurado", "No estructurado"],
                },
            ],
            "items": [
                {"id": "o1", "label": "Sistema de reserva de billetes de tren que actualiza asientos libres al segundo", "hint": "Entorno transaccional o analítico"},
                {"id": "o2", "label": "Informe trimestral que compara ventas de los últimos 4 años por país y categoría", "hint": "Entorno transaccional o analítico"},
                {"id": "o3", "label": "Tabla de nóminas con columnas fijas (id_empleado, fecha, salario_bruto)", "hint": "Tipo de dato"},
                {"id": "o4", "label": "Archivo JSON devuelto por una API con propiedades opcionales y anidadas", "hint": "Tipo de dato"},
                {"id": "o5", "label": "Grabaciones de audio de llamadas de atención al cliente (MP3) y fotos de tickets", "hint": "Tipo de dato"},
                {"id": "o6", "label": "Fichero XML de intercambio de facturas electrónicas con etiquetas <factura>", "hint": "Tipo de dato"},
            ],
            "answers": {
                "o1": {"cat": "OLTP"},
                "o2": {"cat": "OLAP"},
                "o3": {"cat": "Estructurado"},
                "o4": {"cat": "Semi-estructurado"},
                "o5": {"cat": "No estructurado"},
                "o6": {"cat": "Semi-estructurado"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Operativa al segundo (reservas, pagos) = OLTP; análisis histórico agregado = OLAP.",
            "JSON y XML tienen etiquetas/claves pero no filas/columnas rígidas -> Semi-estructurado.",
        ],
        "solution": (
            "1. Reserva de billetes al segundo -> OLTP\n"
            "2. Informe comparativo de 4 años -> OLAP\n"
            "3. Tabla de nóminas con columnas fijas -> Estructurado\n"
            "4. Archivo JSON de API -> Semi-estructurado\n"
            "5. Audios MP3 y fotos -> No estructurado\n"
            "6. Fichero XML con etiquetas -> Semi-estructurado"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    {
        "id": "adb-04-etl-dw-lake-mart",
        "index": 4,
        "module": "Analítico vs Transaccional",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "ETL, Data Warehouse, Data Lake y Data Mart",
        "summary": "Domina las 3 fases de un proceso ETL y distingue exactamente cuándo encaja un Data Lake, un Data Warehouse o un Data Mart.",
        "theory": [
            {
                "type": "p",
                "text": "Para llevar datos desde múltiples orígenes hasta los informes analíticos se utiliza un flujo **ETL**:"
            },
            {
                "type": "table",
                "headers": ["Fase ETL", "Significado", "Qué ocurre aquí"],
                "rows": [
                    ["E · Extract (Extraer)", "Leer datos de los orígenes", "Conectar con ERPs, bases OLTP, CSVs o APIs externas"],
                    ["T · Transform (Transformar)", "Limpiar y unificar", "Quitar duplicados, corregir fechas/mayúsculas, filtrar errores y calcular métricas"],
                    ["L · Load (Cargar)", "Escribir en el destino", "Volcar el resultado limpio en el Data Warehouse o Data Mart"],
                ],
            },
            {
                "type": "table",
                "headers": ["Repositorio", "Qué guarda", "Característica clave"],
                "rows": [
                    ["Data Lake", "Todos los datos en bruto tal cual llegan (estructurados, semi y no estructurados)", "*Schema-on-read*: barato y flexible; ideal para Big Data y ciencia de datos"],
                    ["Data Warehouse", "Datos ya limpios, integrados, estructurados e históricos de toda la empresa", "*Schema-on-write*: fuente única de verdad para BI corporativo"],
                    ["Data Mart", "Subconjunto temático del Data Warehouse orientado a un único departamento (ej. Ventas o RRHH)", "Más rápido, simple y con permisos acotados al área"],
                ],
            },
        ],
        "quiz": {
            "question": "¿Qué diferencia clave existe entre un Data Warehouse y un Data Mart?",
            "options": [
                "El Data Warehouse integra datos corporativos de toda la empresa; el Data Mart es un subconjunto enfocado en un área o departamento concreto",
                "El Data Mart guarda datos en bruto sin limpiar y el Data Warehouse guarda fotos",
                "No existe ninguna diferencia",
            ],
            "answer": 0,
            "explanation": "Un Data Mart recorta una vista temática del Data Warehouse (por ejemplo, solo Finanzas o solo Marketing) para facilitar el acceso departamental.",
        },
        "task": "Asigna cada actividad o arquitectura a su fase **ETL** (**Extract / Transform / Load**) o repositorio (**Data Lake / Data Warehouse / Data Mart**).",
        "requirements": [
            "Clasifica correctamente las 6 situaciones del panel derecho.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "Fases ETL y Repositorios Analíticos",
            "subtitle": "Identifica la fase del pipeline o el tipo de almacén correcto.",
            "fields": [
                {
                    "key": "etapa",
                    "label": "Fase ETL / Repositorio",
                    "options": ["Extract (ETL)", "Transform (ETL)", "Load (ETL)", "Data Lake", "Data Warehouse", "Data Mart"],
                },
            ],
            "items": [
                {"id": "e1", "label": "Descargar cada noche los ficheros de ventas del ERP y de la tienda online", "hint": "Primera fase del flujo"},
                {"id": "e2", "label": "Eliminar filas duplicadas, convertir monedas a EUR y unificar 'madrid '/'MADRID'", "hint": "Limpieza y reglas de negocio"},
                {"id": "e3", "label": "Insertar la tabla ya depurada en el almacén analítico corporativo", "hint": "Última fase del flujo"},
                {"id": "e4", "label": "Guardar en bruto millones de imágenes, logs JSON y CSVs sin esquema previo para entrenar IA", "hint": "Repositorio schema-on-read"},
                {"id": "e5", "label": "Almacén central, limpio e histórico que integra Ventas, Compras, Logística y Finanzas", "hint": "Repositorio corporativo schema-on-write"},
                {"id": "e6", "label": "Subconjunto dedicado exclusivamente al equipo de Recursos Humanos con sus tablas de plantilla", "hint": "Repositorio departamental"},
            ],
            "answers": {
                "e1": {"etapa": "Extract (ETL)"},
                "e2": {"etapa": "Transform (ETL)"},
                "e3": {"etapa": "Load (ETL)"},
                "e4": {"etapa": "Data Lake"},
                "e5": {"etapa": "Data Warehouse"},
                "e6": {"etapa": "Data Mart"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Extract lee de orígenes, Transform limpia/unifica, Load escribe en destino.",
            "Bruto y variado = Data Lake; limpio corporativo global = Data Warehouse; recorte de un departamento = Data Mart.",
        ],
        "solution": (
            "1. Descargar ventas de ERP/web -> Extract (ETL)\n"
            "2. Eliminar duplicados y unificar formatos -> Transform (ETL)\n"
            "3. Volcar datos depurados en destino -> Load (ETL)\n"
            "4. Guardar bruto sin esquema para IA -> Data Lake\n"
            "5. Almacén central limpio de toda la empresa -> Data Warehouse\n"
            "6. Subconjunto exclusivo de RRHH -> Data Mart"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    # =========================================================================
    # MÓDULO 3: NORMALIZACIÓN VS DESNORMALIZACIÓN
    # =========================================================================
    {
        "id": "adb-05-normalizacion-pk-fk",
        "index": 5,
        "module": "Normalización vs Desnormalización",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "Normalización de Tablas (Modelo Relacional), PK vs FK y Cardinalidad",
        "summary": "Aprende a normalizar visualmente una tabla con datos repetidos separándola en entidades con PK y FK, sin escribir nada de código.",
        "theory": [
            {
                "type": "p",
                "text": "**Normalizar** una base de datos consiste en dividir una tabla grande con información repetida en tablas más pequeñas bien relacionadas (1FN, 2FN, 3FN). Así evitas **redundancia** y **anomalías** (si un alumno cambia de email, solo lo actualizas en 1 sitio, no en 15 filas)."
            },
            {
                "type": "table",
                "headers": ["Concepto", "Definición clara", "Ejemplo"],
                "rows": [
                    ["PK (Primary Key)", "Identificador único e irrepetible de cada fila de una tabla (nunca NULL)", "`id_alumno` en la tabla `Alumnos`"],
                    ["FK (Foreign Key)", "Columna que apunta a la PK de otra tabla para mantener integridad referencial", "`id_alumno` dentro de `Matrículas` apuntando a `Alumnos`"],
                    ["Cardinalidad 1:1", "1 fila de A se relaciona con máximo 1 de B", "Empleado ↔ Tarjeta de acceso personal"],
                    ["Cardinalidad 1:N", "1 fila de A se relaciona con muchas de B", "Cliente → Pedidos"],
                    ["Cardinalidad N:M", "Muchos de A con muchos de B; se resuelve con una **tabla intermedia** con 2 FKs", "Alumnos ↔ Cursos mediante tabla `Matrículas`"],
                ],
            },
            {
                "type": "tip",
                "text": "Fíjate en la tabla sin normalizar del panel derecho: *Sara Gómez* y *SQL Avanzado* aparecen repetidos varias veces. Al normalizar, cada entidad va a su tabla (`Alumnos` y `Cursos`) y la relación N:M vive en la tabla intermedia `Matrículas`."
            },
        ],
        "quiz": {
            "question": "¿Cómo se resuelve una relación con cardinalidad N:M (un alumno cursa muchos cursos y un curso tiene muchos alumnos) en un modelo relacional normalizado?",
            "options": [
                "Metiendo todos los cursos separados por comas en una sola celda de la tabla Alumnos",
                "Creando una tabla intermedia (Matrículas) con una FK hacia Alumnos y otra FK hacia Cursos",
                "Repitiendo el nombre y email del alumno en cada fila de la tabla Cursos",
            ],
            "answer": 1,
            "explanation": "La tabla intermedia descompone una relación N:M en dos relaciones 1:N limpias con PK/FK y sin duplicar datos.",
        },
        "task": "**Normaliza visualmente** la tabla `Matrículas_Sin_Normalizar`: asigna cada columna a su tabla destino (`Alumnos`, `Cursos` o `Matrículas (Intermedia)`) y marca si es **PK**, **FK** o **Atributo**.",
        "requirements": [
            "Separa los datos propios del alumno en `Alumnos` y los del curso en `Cursos`.",
            "Coloca las referencias (`id_alumno` e `id_curso` de enlace) y `fecha_alta` en `Matrículas (Intermedia)` indicando correctamente PK y FK.",
        ],
        "nocode_exercise": {
            "kind": "table_normalize",
            "title": "Normaliza esta tabla sin código (3FN)",
            "subtitle": "Observa los datos repetidos y decide a qué tabla normalizada va cada campo y qué rol de clave tiene.",
            "source_table": {
                "caption": "Tabla SIN normalizar: Matrículas_Sin_Normalizar (datos repetidos en naranja)",
                "headers": ["id_matricula", "id_alumno", "nombre_alumno", "email_alumno", "id_curso", "titulo_curso", "fecha_alta"],
                "rows": [
                    ["1", "10", "Sara Gómez", "sara@mail.com", "100", "Big Data", "2026-10-01"],
                    ["2", "10", "Sara Gómez", "sara@mail.com", "200", "Business Intelligence", "2026-10-03"],
                    ["3", "20", "Iván Torres", "ivan@mail.com", "100", "Big Data", "2026-10-04"],
                ],
            },
            "fields": [
                {
                    "key": "tabla",
                    "label": "Tabla destino",
                    "options": ["Alumnos", "Cursos", "Matrículas (Intermedia)"],
                },
                {
                    "key": "rol",
                    "label": "Tipo de columna",
                    "options": ["PK (Clave Primaria)", "FK (Clave Foránea)", "Atributo"],
                },
            ],
            "items": [
                {"id": "n1", "label": "id_alumno (en tabla de identidad del alumno)", "hint": "Identifica de forma única a cada estudiante"},
                {"id": "n2", "label": "nombre_alumno y email_alumno", "hint": "Datos personales que antes se repetían"},
                {"id": "n3", "label": "id_curso (en tabla de catálogo de cursos)", "hint": "Identifica de forma única a cada curso"},
                {"id": "n4", "label": "titulo_curso", "hint": "Descripción del curso"},
                {"id": "n5", "label": "id_matricula", "hint": "Identificador único de cada inscripción"},
                {"id": "n6", "label": "id_alumno_ref (enlace hacia Alumnos)", "hint": "Conecta la matrícula con el alumno"},
                {"id": "n7", "label": "id_curso_ref (enlace hacia Cursos)", "hint": "Conecta la matrícula con el curso"},
                {"id": "n8", "label": "fecha_alta", "hint": "Fecha en la que ese alumno se inscribió en ese curso"},
            ],
            "answers": {
                "n1": {"tabla": "Alumnos", "rol": "PK (Clave Primaria)"},
                "n2": {"tabla": "Alumnos", "rol": "Atributo"},
                "n3": {"tabla": "Cursos", "rol": "PK (Clave Primaria)"},
                "n4": {"tabla": "Cursos", "rol": "Atributo"},
                "n5": {"tabla": "Matrículas (Intermedia)", "rol": "PK (Clave Primaria)"},
                "n6": {"tabla": "Matrículas (Intermedia)", "rol": "FK (Clave Foránea)"},
                "n7": {"tabla": "Matrículas (Intermedia)", "rol": "FK (Clave Foránea)"},
                "n8": {"tabla": "Matrículas (Intermedia)", "rol": "Atributo"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Cada tabla tiene su propia PK: Alumnos -> id_alumno, Cursos -> id_curso, Matrículas -> id_matricula.",
            "La tabla intermedia Matrículas guarda las dos FKs (hacia Alumnos y hacia Cursos) más los atributos propios de la inscripción (fecha_alta).",
        ],
        "solution": (
            "Tabla Alumnos: id_alumno (PK), nombre_alumno y email_alumno (Atributo)\n"
            "Tabla Cursos: id_curso (PK), titulo_curso (Atributo)\n"
            "Tabla Matrículas (Intermedia): id_matricula (PK), id_alumno_ref (FK), id_curso_ref (FK), fecha_alta (Atributo)"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    {
        "id": "adb-06-estrella-copo-tabla-ancha",
        "index": 6,
        "module": "Normalización vs Desnormalización",
        "level": "Intermedio",
        "duration": "10 min",
        "title": "Desnormalización: Estrella, Copo de Nieve, Tabla Ancha, Hechos, Dimensiones y Granularidad",
        "summary": "Transforma visualmente una tabla ancha en un Modelo en Estrella y domina los conceptos de Hechos, Dimensiones (N:1) y Granularidad.",
        "theory": [
            {
                "type": "p",
                "text": "En análisis (**OLAP / BI**), tener demasiadas tablas normalizadas obliga a hacer muchos cruces lentos. Por eso se usa el **modelo desnormalizado**, con tres diseños clásicos:"
            },
            {
                "type": "table",
                "headers": ["Modelo desnormalizado", "Estructura", "Ventaja / Trade-off"],
                "rows": [
                    ["Modelo en Estrella (Star)", "1 tabla central de **Hechos** rodeada de **Dimensiones** planas (sin sub-tablas)", "Simple y rapidísimo para BI; estándar de Data Warehouses"],
                    ["Modelo en Copo de Nieve (Snowflake)", "Como Estrella, pero las dimensiones se normalizan en sub-dimensiones (ej. Producto → Categoría → Familia)", "Menos redundancia, pero más cruces al consultar"],
                    ["Tabla «ancha» (One Big Table)", "Todo en una sola tabla plana con decenas de columnas", "Cero cruces (muy rápida en motores columnares), pero mucha redundancia"],
                ],
            },
            {
                "type": "table",
                "headers": ["Concepto clave", "Explicación práctica"],
                "rows": [
                    ["Hechos (Fact Table)", "Registra eventos medibles (`unidades`, `importe`) + las claves foráneas (**FK**) hacia cada dimensión"],
                    ["Dimensiones (Dim Tables)", "Guardan el contexto descriptivo (*quién, qué, dónde, cuándo*: Cliente, Producto, Tienda, Tiempo)"],
                    ["Relación Hechos ↔ Dimensiones", "Siempre **N:1** (muchos hechos apuntan a 1 registro de cada dimensión; desde la dimensión es **1:N**)"],
                    ["Granularidad", "Nivel mínimo de detalle que representa UNA fila de la tabla de hechos (ej. «1 fila = 1 línea de ticket» es más granular que «1 fila = total mensual»)"],
                ],
            },
            {
                "type": "warn",
                "text": "Nunca mezcles dos **granularidades** distintas en la misma tabla de hechos (por ejemplo, ventas diarias junto a totales mensuales), porque cualquier suma duplicaría los importes."
            },
        ],
        "quiz": {
            "question": "En un Modelo en Estrella, ¿qué tipo de relación existe entre la tabla de Hechos y cada tabla de Dimensión?",
            "options": [
                "N:1 (muchas filas de hechos apuntan mediante FK a 1 fila de la dimensión)",
                "1:1 (cada producto solo puede venderse una vez)",
                "N:M directa sin claves",
            ],
            "answer": 0,
            "explanation": "Un mismo producto (1 fila en Dim_Producto) aparece en miles de ventas (N filas en Hechos_Ventas con FK).",
        },
        "task": "Convierte visualmente la **Tabla Ancha** de ventas en un **Modelo en Estrella**: asigna cada columna a `Hechos_Ventas`, `Dim_Cliente`, `Dim_Producto` o `Dim_Tiempo`, y marca su papel (`Medida (Hecho)`, `FK (N:1)` o `Atributo de Dimensión`).",
        "requirements": [
            "Separa las medidas numéricas y FKs en `Hechos_Ventas` y el contexto descriptivo en las tres dimensiones.",
        ],
        "nocode_exercise": {
            "kind": "table_normalize",
            "title": "De Tabla Ancha a Modelo en Estrella (sin código)",
            "subtitle": "Granularidad definida: 1 fila en Hechos_Ventas = 1 venta individual.",
            "source_table": {
                "caption": "Tabla Ancha original: Ventas_Tabla_Ancha",
                "headers": ["fecha", "mes_anio", "cliente_id", "cliente_ciudad", "producto_id", "categoria", "unidades", "importe_eur"],
                "rows": [
                    ["2026-11-01", "Nov-2026", "10", "Madrid", "100", "Periféricos", "2", "140 €"],
                    ["2026-11-02", "Nov-2026", "10", "Madrid", "102", "Monitores", "1", "290 €"],
                    ["2026-11-04", "Nov-2026", "20", "Bilbao", "100", "Periféricos", "1", "70 €"],
                ],
            },
            "fields": [
                {
                    "key": "tabla",
                    "label": "Tabla en Estrella",
                    "options": ["Hechos_Ventas", "Dim_Cliente", "Dim_Producto", "Dim_Tiempo"],
                },
                {
                    "key": "rol",
                    "label": "Papel en el modelo",
                    "options": ["Medida (Hecho)", "FK (N:1)", "Atributo de Dimensión"],
                },
            ],
            "items": [
                {"id": "s1", "label": "unidades", "hint": "Cantidad vendida en la operación"},
                {"id": "s2", "label": "importe_eur", "hint": "Valor monetario de la venta"},
                {"id": "s3", "label": "cliente_id (en Hechos_Ventas)", "hint": "Conecta muchas ventas con 1 cliente"},
                {"id": "s4", "label": "producto_id (en Hechos_Ventas)", "hint": "Conecta muchas ventas con 1 producto"},
                {"id": "s5", "label": "cliente_ciudad", "hint": "Contexto geográfico del cliente"},
                {"id": "s6", "label": "categoria", "hint": "Contexto descriptivo del producto"},
                {"id": "s7", "label": "mes_anio", "hint": "Agrupación temporal (Nov-2026)"},
            ],
            "answers": {
                "s1": {"tabla": "Hechos_Ventas", "rol": "Medida (Hecho)"},
                "s2": {"tabla": "Hechos_Ventas", "rol": "Medida (Hecho)"},
                "s3": {"tabla": "Hechos_Ventas", "rol": "FK (N:1)"},
                "s4": {"tabla": "Hechos_Ventas", "rol": "FK (N:1)"},
                "s5": {"tabla": "Dim_Cliente", "rol": "Atributo de Dimensión"},
                "s6": {"tabla": "Dim_Producto", "rol": "Atributo de Dimensión"},
                "s7": {"tabla": "Dim_Tiempo", "rol": "Atributo de Dimensión"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Hechos_Ventas solo guarda cifras sumables (unidades, importe_eur) y las FKs (cliente_id, producto_id) hacia las dimensiones.",
            "Los textos descriptivos (cliente_ciudad, categoria, mes_anio) viven en su tabla de Dimensión correspondiente.",
        ],
        "solution": (
            "Hechos_Ventas: unidades (Medida), importe_eur (Medida), cliente_id (FK N:1), producto_id (FK N:1)\n"
            "Dim_Cliente: cliente_ciudad (Atributo de Dimensión)\n"
            "Dim_Producto: categoria (Atributo de Dimensión)\n"
            "Dim_Tiempo: mes_anio (Atributo de Dimensión)"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    # =========================================================================
    # MÓDULO 4: BUSINESS INTELLIGENCE
    # =========================================================================
    {
        "id": "adb-07-medida-indicador-kpi",
        "index": 7,
        "module": "Business Intelligence",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Business Intelligence: Medida vs Indicador vs KPI y Cuadro de Mando",
        "summary": "Aprende a distinguir una cifra bruta de un indicador y de un KPI estratégico para diseñar cuadros de mando útiles.",
        "theory": [
            {
                "type": "p",
                "text": "En **Business Intelligence (BI)** es muy común confundir cualquier número con un KPI. Hay tres niveles distintos:"
            },
            {
                "type": "table",
                "headers": ["Nivel", "Qué es", "Ejemplo"],
                "rows": [
                    ["Medida", "Dato numérico bruto sin contexto ni meta", "Ingresos = 12.800 € · Visitas = 4.000 · Pedidos = 160"],
                    ["Indicador", "Cálculo o ratio que relaciona medidas para dar contexto", "Ticket medio = 80 € · Tasa de conversión = 4%"],
                    ["KPI (*Key Performance Indicator*)", "Indicador crítico atado a un **objetivo estratégico, meta numérica y plazo**", "Alcanzar ≥ 3,5% de conversión web en Q4 (actual: 4% → Cumplido)"],
                    ["Cuadro de mando (Dashboard)", "Panel visual interactivo que agrupa los KPIs y gráficos clave para decidir de un vistazo", "Dashboard de Dirección con ventas vs objetivo, margen y alertas"],
                ],
            },
            {
                "type": "tip",
                "text": "Todos los KPI son indicadores, pero **no todos los indicadores son KPI**. Un buen dashboard prioriza 5–8 KPIs accionables frente a decenas de cifras sin objetivo."
            },
        ],
        "quiz": {
            "question": "¿Cuál de estas afirmaciones corresponde a un KPI y no a una simple Medida?",
            "options": [
                "«En noviembre se registraron 160 pedidos»",
                "«Mantener la tasa de devoluciones por debajo del 2% durante el cuarto trimestre (actual: 1,4%)»",
                "«El catálogo tiene 240 referencias»",
            ],
            "answer": 1,
            "explanation": "Un KPI combina un indicador relevante con una meta concreta (< 2%) y un horizonte temporal (Q4) ligado al negocio.",
        },
        "task": "Clasifica cada elemento de negocio en **Medida**, **Indicador**, **KPI** o **Cuadro de mando (Dashboard)**.",
        "requirements": [
            "Asigna correctamente la categoría de Business Intelligence a los 6 casos.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "Medida vs Indicador vs KPI vs Dashboard",
            "subtitle": "Analiza el grado de contexto y si existe un objetivo estratégico.",
            "fields": [
                {
                    "key": "bi",
                    "label": "Concepto BI",
                    "options": ["Medida", "Indicador", "KPI", "Cuadro de mando (Dashboard)"],
                },
            ],
            "items": [
                {"id": "b1", "label": "Número total de llamadas recibidas hoy: 312", "hint": "Cifra bruta sin relación ni objetivo"},
                {"id": "b2", "label": "Ticket medio por pedido = Ingresos totales / Número de pedidos (78 €)", "hint": "Ratio comparativo sin meta fija"},
                {"id": "b3", "label": "Reducir el tiempo medio de respuesta en soporte a menos de 5 min antes de junio", "hint": "Indicador clave con meta y plazo"},
                {"id": "b4", "label": "Pantalla ejecutiva que muestra en tiempo real los 6 KPIs clave con semáforos y evolución", "hint": "Herramienta visual de seguimiento"},
                {"id": "b5", "label": "Unidades en stock en el almacén central: 1.450", "hint": "Conteo bruto"},
                {"id": "b6", "label": "Aumentar la retención anual de suscriptores del 82% al 90% este año", "hint": "Objetivo estratégico medible"},
            ],
            "answers": {
                "b1": {"bi": "Medida"},
                "b2": {"bi": "Indicador"},
                "b3": {"bi": "KPI"},
                "b4": {"bi": "Cuadro de mando (Dashboard)"},
                "b5": {"bi": "Medida"},
                "b6": {"bi": "KPI"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "Un conteo o suma aislada = Medida. Un ratio/porcentaje sin meta = Indicador. Un indicador atado a una meta y plazo = KPI.",
        ],
        "solution": (
            "1. 312 llamadas -> Medida\n"
            "2. Ticket medio (78 €) -> Indicador\n"
            "3. Reducir respuesta a <5 min antes de junio -> KPI\n"
            "4. Pantalla ejecutiva con semáforos -> Cuadro de mando (Dashboard)\n"
            "5. 1.450 unidades en stock -> Medida\n"
            "6. Subir retención del 82% al 90% este año -> KPI"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
    {
        "id": "adb-08-calidad-nd-null-hipotesis-forecast",
        "index": 8,
        "module": "Business Intelligence",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "N/D vs N/A, Null vs Blank vs Zero, Hipótesis y Previsión (Forecast)",
        "summary": "Domina la interpretación exacta de valores ausentes frente a ceros, y diferencia hipótesis de negocio de previsiones (forecast).",
        "theory": [
            {
                "type": "p",
                "text": "Un dashboard puede dar conclusiones totalmente falsas si mezcla valores desconocidos, campos vacíos y ceros reales. Aprende a distinguirlos:"
            },
            {
                "type": "table",
                "headers": ["Concepto", "Significado exacto", "Ejemplo e impacto"],
                "rows": [
                    ["N/D (No Disponible)", "El dato debería existir pero falta o no puede calcularse", "Ticket medio de una tienda con 0 pedidos (división entre 0 → N/D)"],
                    ["N/A (No Aplica)", "El campo no tiene sentido para ese registro", "«Fecha de baja» de un cliente que sigue activo"],
                    ["NULL", "Ausencia desconocida de valor en base de datos", "Un cliente no respondió la encuesta: un promedio debe **ignorarlo**"],
                    ["Blank (vacío `''`)", "Cadena de texto sin caracteres (NO es NULL)", "Campo de texto dejado en blanco; debe tratarse como NULL antes de agregar"],
                    ["Zero (`0`)", "Valor numérico real igual a cero (sí se midió)", "Un cliente valoró con 0 estrellas o vendimos 0 €: **SÍ entra en la media**"],
                ],
            },
            {
                "type": "table",
                "headers": ["Práctica BI", "Qué es", "Ejemplo"],
                "rows": [
                    ["Hipótesis", "Suposición comprobable basada en negocio que se valida con datos o pruebas A/B", "«Si añadimos envío gratis desde 30 €, el ticket medio subirá un 15%»"],
                    ["Previsión / Forecast", "Estimación cuantitativa del futuro (ventas, demanda, ingresos) usando históricos y tendencias", "Estimar que en diciembre facturaremos 13.200 € según la tendencia de sep–nov"],
                ],
            },
            {
                "type": "warn",
                "text": "Error clásico de examen y de empresa: sustituir un **NULL** por **Zero (`0`)** hunde artificialmente las medias y falsea los KPIs."
            },
        ],
        "quiz": {
            "question": "Si un cliente sigue activo y el informe tiene una columna «Fecha de baja», ¿qué etiqueta corresponde mostrar?",
            "options": [
                "0 (Zero)",
                "N/A (No Aplica, porque el campo no tiene sentido para un cliente activo)",
                "N/D (No Disponible, porque se perdió el dato)",
            ],
            "answer": 1,
            "explanation": "N/A indica que el atributo no aplica a esa entidad; N/D indica que sí aplicaría pero el dato no está disponible o no puede calcularse.",
        },
        "task": "Observa la tabla de encuestas/clientes y clasifica cada situación en **NULL**, **Blank**, **Zero**, **N/D**, **N/A**, **Hipótesis** o **Previsión / Forecast**.",
        "requirements": [
            "Identifica correctamente los 7 casos del panel derecho.",
        ],
        "nocode_exercise": {
            "kind": "classify",
            "title": "Calidad del Dato, Hipótesis y Forecast",
            "subtitle": "Relaciona cada escenario con su concepto exacto de Business Intelligence.",
            "source_table": {
                "caption": "Ejemplo visual de valores especiales en una tabla de clientes y encuestas",
                "headers": ["Cliente", "Estado", "Fecha baja", "Nota encuesta (0-5)", "Ticket medio"],
                "rows": [
                    ["Ana", "Activo", "N/A", "5", "80 €"],
                    ["Luis", "Activo", "N/A", "0 (muy insatisfecho)", "65 €"],
                    ["Clara", "Activo", "N/A", "NULL (no respondió)", "N/D (0 pedidos)"],
                    ["David", "Baja", "2026-10-12", "'' (blank sin rellenar)", "42 €"],
                ],
            },
            "fields": [
                {
                    "key": "q",
                    "label": "Concepto",
                    "options": ["NULL", "Blank", "Zero", "N/D", "N/A", "Hipótesis", "Previsión / Forecast"],
                },
            ],
            "items": [
                {"id": "q1", "label": "Columna «Fecha de baja» para un cliente que sigue activo", "hint": "El campo no tiene sentido aquí"},
                {"id": "q2", "label": "Ticket medio de Clara cuando tiene 0 pedidos (no se puede dividir entre 0)", "hint": "Dato no calculable"},
                {"id": "q3", "label": "Ausencia de dato en BD porque Clara no contestó la encuesta (debe ignorarse en la media)", "hint": "Valor desconocido en BD"},
                {"id": "q4", "label": "Cadena de texto vacía '' guardada en un formulario que el usuario dejó sin escribir", "hint": "Texto vacío distinto de NULL"},
                {"id": "q5", "label": "Puntuación numérica 0 dada por Luis porque quedó muy insatisfecho (sí cuenta en la media)", "hint": "Medición real igual a cero"},
                {"id": "q6", "label": "«Si reducimos el checkout de 4 pasos a 2, la conversión aumentará al menos un 10%»", "hint": "Suposición a validar con datos"},
                {"id": "q7", "label": "«Según la tendencia de los últimos 3 meses (10k, 11k, 12k), proyectamos 13k € en diciembre»", "hint": "Estimación futura"},
            ],
            "answers": {
                "q1": {"q": "N/A"},
                "q2": {"q": "N/D"},
                "q3": {"q": "NULL"},
                "q4": {"q": "Blank"},
                "q5": {"q": "Zero"},
                "q6": {"q": "Hipótesis"},
                "q7": {"q": "Previsión / Forecast"},
            },
        },
        "starter_code": "{}",
        "hints": [
            "N/A = no aplica; N/D = no disponible / no calculable; NULL = ausente en BD; Blank = texto vacío ''; Zero = valor numérico 0 real.",
            "Una suposición que vamos a comprobar con un experimento es Hipótesis; una proyección numérica futura es Previsión / Forecast.",
        ],
        "solution": (
            "1. Fecha baja en cliente activo -> N/A\n"
            "2. Ticket medio con 0 pedidos -> N/D\n"
            "3. No contestó encuesta (ignorado en media) -> NULL\n"
            "4. Cadena vacía '' -> Blank\n"
            "5. Puntuación 0 real -> Zero\n"
            "6. Suposición sobre checkout -> Hipótesis\n"
            "7. Proyección de 13k € en diciembre -> Previsión / Forecast"
        ),
        "sandbox_files": {},
        "api_endpoints": [],
    },
]

CHEATSHEET = [
    {
        "category": "Big Data",
        "items": [
            {"label": "Las 4 Vs", "code": "Volumen · Velocidad · Variedad · Veracidad"},
            {"label": "Hadoop (HDFS + MapReduce)", "code": "Cluster = Nodo Maestro (metadatos/coordinación) + Nodos Worker (bloques/cálculo)\nHDFS = bloques distribuidos con Redundancia (réplicas x3)\nMapReduce = Map (clave,valor) -> Shuffle -> Reduce"},
        ],
    },
    {
        "category": "Analítico vs Transaccional",
        "items": [
            {"label": "OLTP vs OLAP", "code": "OLTP = operativa diaria rápida (normalizado)\nOLAP = análisis histórico masivo (desnormalizado)"},
            {"label": "ETL y Repositorios", "code": "ETL = Extract -> Transform -> Load\nData Lake (bruto) · Data Warehouse (limpio corporativo) · Data Mart (departamental)"},
        ],
    },
    {
        "category": "Normalización vs Desnormalización",
        "items": [
            {"label": "Relacional vs Analítico", "code": "Normalizado (PK/FK, 1FN–3FN, sin duplicados)\nDesnormalizado: Estrella · Copo de Nieve · Tabla Ancha"},
            {"label": "Hechos, Dimensiones y Granularidad", "code": "Hechos (medidas + FKs) --[N:1]--> Dimensiones (contexto)\nGranularidad = nivel de detalle de 1 fila de Hechos"},
        ],
    },
    {
        "category": "Business Intelligence",
        "items": [
            {"label": "Medida · Indicador · KPI", "code": "Medida (cifra bruta) < Indicador (ratio) < KPI (atado a meta y plazo)"},
            {"label": "Valores especiales", "code": "N/D (no disponible) · N/A (no aplica) · NULL (ausente) · Blank ('') · Zero (0 real)"},
        ],
    },
]


def grade_nocode_exercise(lesson: dict, raw_submission: str) -> dict:
    """Corrige de forma determinista un ejercicio interactivo sin código."""
    ex = lesson.get("nocode_exercise") or {}
    answers = ex.get("answers") or {}
    items = ex.get("items") or []
    fields = ex.get("fields") or []

    try:
        submitted = json.loads(raw_submission or "{}")
        if not isinstance(submitted, dict):
            submitted = {}
    except Exception:
        submitted = {}

    tests = []
    ok_count = 0
    for item in items:
        iid = item["id"]
        expected_map = answers.get(iid) or {}
        got_map = submitted.get(iid) if isinstance(submitted.get(iid), dict) else {}
        missing = []
        wrong = []
        for f in fields:
            fk = f["key"]
            exp_val = expected_map.get(fk)
            got_val = (got_map.get(fk) or "").strip()
            if not got_val:
                missing.append(f["label"])
            elif got_val != exp_val:
                wrong.append(f"{f['label']}: elegido «{got_val}»")
        passed = not missing and not wrong
        if passed:
            ok_count += 1
            detail = ""
        elif missing:
            detail = f"Falta seleccionar: {', '.join(missing)}."
        else:
            detail = "Revisa tu selección (" + "; ".join(wrong) + ")."
        tests.append({"name": item["label"], "passed": passed, "detail": detail})

    total = len(items)
    all_passed = total > 0 and ok_count == total
    summary = (
        f"¡Perfecto! {ok_count}/{total} aciertos."
        if all_passed
        else f"Resultado: {ok_count}/{total} correctos. Revisa los elementos marcados en rojo."
    )
    return {
        "stdout": summary + "\n",
        "stderr": "",
        "duration_ms": 1.0,
        "variables": [],
        "error": None,
        "files": {},
        "file_statuses": {},
        "tests": tests,
        "all_passed": all_passed,
    }


_PUBLIC_CACHE: dict | None = None


def get_public_curriculum():
    global _PUBLIC_CACHE
    if _PUBLIC_CACHE is not None:
        return _PUBLIC_CACHE

    public_lessons = []
    for l in LESSONS:
        item = {k: v for k, v in l.items() if k != "tests_code"}
        if "nocode_exercise" in item and isinstance(item["nocode_exercise"], dict):
            ex_pub = {k: v for k, v in item["nocode_exercise"].items() if k != "answers"}
            item["nocode_exercise"] = ex_pub
        public_lessons.append(item)

    _PUBLIC_CACHE = {
        "modules": MODULES,
        "lessons": public_lessons,
        "playground": {"files": {}, "templates": []},
        "cheatsheet": CHEATSHEET,
    }
    return _PUBLIC_CACHE


def get_lesson_by_id(lesson_id: str):
    for l in LESSONS:
        if l["id"] == lesson_id:
            return l
    return None


COURSE = {
    "id": "adb",
    "name": "Ampliación de BD",
    "short": "bd",
    "syntax": "nocode",
    "extension": ".txt",
    "default_filename": "Ejercicio interactivo",
    "playground_filename": "esquema.txt",
    "status": "available",
    "runtime": "Teoría + Ejercicios visuales (sin código)",
    "level_range": "Big Data, ETL y BI",
    "tagline": "Pura teoría y ejercicios visuales sin código: Big Data (4 Vs, Hadoop), OLTP/OLAP, ETL, Normalización, Estrella y BI",
    "description": (
        "Curso 100% teórico y visual sin escribir código: domina Big Data (4 Vs, Hadoop, HDFS, MapReduce), "
        "OLTP vs OLAP, ETL, Data Warehouse/Lake/Mart, normalización visual de tablas (PK/FK), "
        "Modelo en Estrella/Copo de Nieve/Tabla Ancha y Business Intelligence (KPIs, N/D, Null/Blank/Zero y Forecast)."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 7) for l in LESSONS),
    "highlights": ["Sin código", "Big Data y 4 Vs", "Hadoop / HDFS", "OLTP vs OLAP / ETL", "Normalización visual", "Estrella y BI / KPIs"],
    "theme": {
        "primary": "#9333EA",
        "primaryDeep": "#7E22CE",
        "accent": "#F59E0B",
        "accentInk": "#111A2E",
        "heroStart": "#4C1D95",
        "heroMid": "#9333EA",
        "heroEnd": "#DB2777",
        "badgeBg": "#9333EA",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#F3E8FF",
        "cardTint": "#F5EEFF",
        "cardBorder": "#D8B4FE",
    },
    "demo_filename": "modelo_estrella.txt",
    "demo_code": ADB_DEMO_CODE,
    "playground_files": {},
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
