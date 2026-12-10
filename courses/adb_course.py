"""Curso interactivo de Ampliación de Bases de Datos (8 lecciones en 4 módulos).

Teoría clara + ejercicios prácticos con SQLite 3 real:
- Big Data: 4 Vs, Hadoop, HDFS, MapReduce, nodos maestro/worker, cluster y redundancia.
- Analítico vs Transaccional: OLTP, OLAP, ETL, Data Warehouse / Data Lake / Data Mart y tipos de datos.
- Normalización vs Desnormalización: modelo relacional (1FN–3FN), PK/FK, cardinalidad, estrella, copo de nieve, tabla ancha, hechos, dimensiones y granularidad.
- Business Intelligence: medida vs indicador vs KPI, dashboard, N/D vs N/A, null vs blank vs zero, hipótesis y previsión (forecast).
"""

from __future__ import annotations

from courses.sql_runner import render_sqlite_sql_preview

ADB_DEMO_CODE = r'''-- Modelo en estrella: Hechos (N) -> Dimensión Producto (1)
SELECT p.categoria,
       COUNT(h.venta_id) AS operaciones,
       ROUND(SUM(h.importe), 2) AS total_ingresos
FROM hechos_ventas h
JOIN dim_productos p ON p.producto_id = h.producto_id
GROUP BY p.categoria
ORDER BY total_ingresos DESC;'''

PLAYGROUND_DB_SQL = """
CREATE TABLE dim_clientes (
    cliente_id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL
);
INSERT INTO dim_clientes VALUES
    (10, 'Ana López', 'Madrid'),
    (20, 'Luis Pérez', 'Bilbao'),
    (30, 'Clara Ruiz', 'Valencia');

CREATE TABLE dim_productos (
    producto_id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL
);
INSERT INTO dim_productos VALUES
    (100, 'Teclado Pro', 'Periféricos'),
    (101, 'Ratón Óptico', 'Periféricos'),
    (102, 'Monitor 27', 'Monitores');

CREATE TABLE hechos_ventas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL REFERENCES dim_clientes(cliente_id),
    producto_id INTEGER NOT NULL REFERENCES dim_productos(producto_id),
    unidades INTEGER NOT NULL,
    importe REAL NOT NULL
);
INSERT INTO hechos_ventas VALUES
    (1, '2026-11-01', 10, 100, 2, 140.0),
    (2, '2026-11-02', 10, 101, 1, 35.0),
    (3, '2026-11-03', 20, 100, 1, 70.0),
    (4, '2026-11-04', 20, 102, 1, 290.0),
    (5, '2026-11-05', 30, 102, 2, 580.0);
"""

# --- Esquemas por lección ---

CUATRO_VS_SQL = """
CREATE TABLE fuentes_datos (
    fuente TEXT PRIMARY KEY,
    formato TEXT NOT NULL,
    volumen_gb INTEGER NOT NULL,
    eventos_seg INTEGER NOT NULL,
    veracidad_pct REAL NOT NULL
);
INSERT INTO fuentes_datos VALUES
    ('ERP_Ventas', 'estructurado', 450, 120, 99.2),
    ('Sensores_IoT', 'semi-estructurado', 3200, 18500, 84.5),
    ('Redes_Sociales', 'no-estructurado', 5100, 9400, 76.0),
    ('Logs_Web', 'semi-estructurado', 1800, 6200, 95.8),
    ('Pagos_TPV', 'estructurado', 920, 4100, 99.9);
"""

HADOOP_SQL = """
CREATE TABLE nodos_cluster (
    nodo_id TEXT PRIMARY KEY,
    rol TEXT NOT NULL,
    estado TEXT NOT NULL
);
INSERT INTO nodos_cluster VALUES
    ('nn-01', 'maestro', 'activo'),
    ('dn-01', 'worker', 'activo'),
    ('dn-02', 'worker', 'activo'),
    ('dn-03', 'worker', 'activo'),
    ('dn-04', 'worker', 'caido');

CREATE TABLE bloques_hdfs (
    bloque_id TEXT NOT NULL,
    nodo_id TEXT NOT NULL REFERENCES nodos_cluster(nodo_id),
    tamano_mb INTEGER NOT NULL,
    PRIMARY KEY (bloque_id, nodo_id)
);
INSERT INTO bloques_hdfs VALUES
    ('blk_001', 'dn-01', 128),
    ('blk_001', 'dn-02', 128),
    ('blk_001', 'dn-03', 128),
    ('blk_002', 'dn-01', 128),
    ('blk_002', 'dn-02', 128),
    ('blk_002', 'dn-04', 128),
    ('blk_003', 'dn-02', 128),
    ('blk_003', 'dn-04', 128),
    ('blk_004', 'dn-01', 128),
    ('blk_004', 'dn-02', 128),
    ('blk_004', 'dn-03', 128);
"""

OLTP_OLAP_SQL = """
CREATE TABLE cargas_sistema (
    sistema TEXT PRIMARY KEY,
    tipo_sistema TEXT NOT NULL,
    tipo_dato TEXT NOT NULL,
    ops_lectura_pct INTEGER NOT NULL,
    volumen_tb REAL NOT NULL
);
INSERT INTO cargas_sistema VALUES
    ('Tienda_Checkout', 'OLTP', 'estructurado', 35, 0.8),
    ('App_Reservas', 'OLTP', 'estructurado', 40, 1.2),
    ('DataWarehouse_BI', 'OLAP', 'estructurado', 96, 28.5),
    ('Lake_EventosJSON', 'OLAP', 'semi-estructurado', 92, 64.0),
    ('Lake_MediaPDF', 'OLAP', 'no-estructurado', 98, 120.0);
"""

ETL_SQL = """
CREATE TABLE staging_ventas_raw (
    id_transaccion INTEGER,
    ciudad TEXT,
    importe REAL,
    estado TEXT
);
INSERT INTO staging_ventas_raw VALUES
    (1001, '  madrid ', 120.0, 'OK'),
    (1001, '  madrid ', 120.0, 'OK'),
    (1002, 'Sevilla', 85.5, 'OK'),
    (1003, 'madrid', -15.0, 'OK'),
    (1004, 'VALENCIA ', 210.0, 'CANCELADO'),
    (1005, ' valencia', 150.0, 'OK'),
    (1006, 'sevilla ', 64.5, 'OK');

CREATE TABLE dw_ventas (
    id_transaccion INTEGER PRIMARY KEY,
    ciudad TEXT NOT NULL,
    importe REAL NOT NULL CHECK (importe > 0)
);
"""

NORM_RELACIONAL_SQL = """
CREATE TABLE matriculas_brutas (
    matricula_id INTEGER PRIMARY KEY,
    alumno_id INTEGER NOT NULL,
    alumno_nombre TEXT NOT NULL,
    alumno_email TEXT NOT NULL,
    curso_id INTEGER NOT NULL,
    curso_titulo TEXT NOT NULL
);
INSERT INTO matriculas_brutas VALUES
    (1, 1, 'Sara Gómez', 'sara@mail.com', 10, 'SQL Avanzado'),
    (2, 1, 'Sara Gómez', 'sara@mail.com', 20, 'Big Data'),
    (3, 2, 'Iván Torres', 'ivan@mail.com', 10, 'SQL Avanzado'),
    (4, 3, 'Nuria Díaz', 'nuria@mail.com', 20, 'Big Data'),
    (5, 3, 'Nuria Díaz', 'nuria@mail.com', 30, 'Business Intelligence');
"""

ESTRELLA_SQL = """
CREATE TABLE ventas_planas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL,
    cliente_nombre TEXT NOT NULL,
    cliente_ciudad TEXT NOT NULL,
    producto_id INTEGER NOT NULL,
    producto_nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    unidades INTEGER NOT NULL,
    importe REAL NOT NULL
);
INSERT INTO ventas_planas VALUES
    (1, '2026-11-01', 10, 'Ana López', 'Madrid', 100, 'Teclado Pro', 'Periféricos', 2, 140.0),
    (2, '2026-11-02', 10, 'Ana López', 'Madrid', 101, 'Ratón Óptico', 'Periféricos', 1, 35.0),
    (3, '2026-11-03', 20, 'Luis Pérez', 'Bilbao', 100, 'Teclado Pro', 'Periféricos', 1, 70.0),
    (4, '2026-11-04', 20, 'Luis Pérez', 'Bilbao', 102, 'Monitor 27', 'Monitores', 1, 290.0),
    (5, '2026-11-05', 10, 'Ana López', 'Madrid', 102, 'Monitor 27', 'Monitores', 2, 580.0);
"""

BI_KPI_SQL = """
CREATE TABLE canales_mes (
    canal TEXT PRIMARY KEY,
    visitas INTEGER NOT NULL,
    pedidos INTEGER NOT NULL,
    ingresos REAL NOT NULL,
    objetivo_ingresos REAL NOT NULL
);
INSERT INTO canales_mes VALUES
    ('Web', 4000, 160, 12800.0, 12000.0),
    ('App', 2500, 125, 9500.0, 10000.0),
    ('Tienda', 800, 0, 0.0, 2000.0);
"""

BI_CALIDAD_FORECAST_SQL = """
CREATE TABLE encuestas_raw (
    id INTEGER PRIMARY KEY,
    nota_texto TEXT
);
INSERT INTO encuestas_raw VALUES
    (1, '5'),
    (2, '4'),
    (3, ''),
    (4, '   '),
    (5, NULL),
    (6, '3'),
    (7, '0');

CREATE TABLE ventas_mensuales (
    mes_num INTEGER PRIMARY KEY,
    mes TEXT NOT NULL,
    ventas REAL NOT NULL
);
INSERT INTO ventas_mensuales VALUES
    (1, '2026-09', 10000.0),
    (2, '2026-10', 11000.0),
    (3, '2026-11', 12000.0);
"""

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
        "description": "Modelo relacional (PK/FK, cardinalidad) frente a modelos desnormalizados (Estrella, Copo de nieve, Tabla ancha), Hechos, Dimensiones y Granularidad.",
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
        "summary": "Entiende cuándo un problema es realmente Big Data y qué significa cada una de las 4 Vs.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Hablamos de **Big Data** cuando los datos superan la capacidad de una sola máquina tradicional para almacenarlos, procesarlos o analizarlos a tiempo. El marco clásico lo describe mediante las **4 Vs**:"
            },
            {
                "type": "table",
                "headers": ["V de Big Data", "Qué mide", "Ejemplo real"],
                "rows": [
                    ["Volumen", "Cantidad masiva de datos (terabytes o petabytes)", "Histórico de transacciones o logs de millones de usuarios"],
                    ["Velocidad", "Ritmo al que se generan y deben procesarse los datos (streaming / tiempo real)", "Sensores IoT, telemetría o detección de fraude en milisegundos"],
                    ["Variedad", "Diversidad de fuentes y formatos distintos", "Tablas SQL, JSON, XML, imágenes, audios y texto libre"],
                    ["Veracidad", "Calidad, fiabilidad y nivel de ruido o incertidumbre del dato", "Sensores defectuosos, registros duplicados o campos incompletos"],
                ],
            },
            {
                "type": "warn",
                "text": "Sin **Veracidad**, tener mucho Volumen y Velocidad solo sirve para tomar malas decisiones más rápido (*garbage in, garbage out*)."
            },
        ],
        "quiz": {
            "question": "¿Cuál de las 4 Vs del Big Data se refiere a la calidad, fiabilidad y ausencia de ruido en los datos?",
            "options": [
                "Variedad",
                "Veracidad",
                "Velocidad",
            ],
            "answer": 1,
            "explanation": "La Veracidad mide hasta qué punto podemos confiar en que los datos son exactos, completos y consistentes.",
        },
        "task": "Analiza el catálogo `fuentes_datos` para localizar las fuentes críticas de Big Data que tienen **baja veracidad** (`veracidad_pct < 90`) y **alto volumen** (`volumen_gb >= 1000`).",
        "requirements": [
            "Devuelve las columnas `fuente`, `formato`, `volumen_gb` y `veracidad_pct` desde `fuentes_datos`.",
            "Filtra donde `veracidad_pct < 90` y `volumen_gb >= 1000`.",
            "Ordena por `veracidad_pct ASC` (la menos fiable primero).",
        ],
        "starter_code": '''-- Localiza fuentes de alto volumen (>= 1000 GB) con baja veracidad (< 90%)
SELECT fuente, formato, volumen_gb, veracidad_pct
FROM fuentes_datos
-- Añade WHERE y ORDER BY
;
''',
        "hints": [
            "Usa `WHERE veracidad_pct < 90 AND volumen_gb >= 1000`.",
            "Ordena de menor a mayor veracidad con `ORDER BY veracidad_pct ASC`.",
        ],
        "solution": '''SELECT fuente, formato, volumen_gb, veracidad_pct
FROM fuentes_datos
WHERE veracidad_pct < 90 AND volumen_gb >= 1000
ORDER BY veracidad_pct ASC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bigdata_vs.db": CUATRO_VS_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas correctas", [c.lower() for c in cols] == ["fuente", "formato", "volumen_gb", "veracidad_pct"], f"Columnas: {cols}")
check("Detecta Redes_Sociales y Sensores_IoT ordenados por veracidad ASC",
    rows == [("Redes_Sociales", "no-estructurado", 5100, 76.0), ("Sensores_IoT", "semi-estructurado", 3200, 84.5)],
    f"Obtenido: {rows}")
''',
    },
    {
        "id": "adb-02-hadoop-hdfs-mapreduce",
        "index": 2,
        "module": "Big Data",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Hadoop: HDFS, MapReduce, Cluster, Nodos Maestro/Worker y Redundancia",
        "summary": "Domina cómo un cluster Hadoop reparte bloques en HDFS con redundancia y los procesa en paralelo con MapReduce.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "**Apache Hadoop** permite almacenar y procesar petabytes repartiendo el trabajo entre muchas máquinas económicas coordinadas en un **Cluster** (en lugar de comprar un único superordenador carísimo)."
            },
            {
                "type": "table",
                "headers": ["Concepto", "Papel en Hadoop", "Detalle clave"],
                "rows": [
                    ["Cluster", "Conjunto de servidores que trabajan como un único sistema", "Escala horizontalmente añadiendo más nodos"],
                    ["Nodo Maestro", "Coordinador (NameNode en HDFS / ResourceManager en YARN)", "Guarda metadatos (qué bloque está en qué nodo) y reparte tareas; no guarda el grueso de los datos"],
                    ["Nodos Worker", "Trabajadores (DataNode / NodeManager)", "Almacenan físicamente los bloques y ejecutan el cómputo en paralelo"],
                    ["HDFS", "Sistema de archivos distribuido (*Hadoop Distributed File System*)", "Divide archivos enormes en bloques (p. ej. 128 MB) repartidos por los workers"],
                    ["Redundancia", "Replicación de bloques (factor 3 por defecto)", "Cada bloque se copia en 3 workers distintos: si un worker se cae, no se pierden datos"],
                    ["MapReduce", "Modelo de procesamiento distribuido en 2 fases", "**Map** transforma cada bloque local en pares `(clave, valor)` → *Shuffle* agrupa por clave → **Reduce** agrega el resultado final"],
                ],
            },
            {
                "type": "tip",
                "text": "Principio de **localidad de datos**: MapReduce envía el código a los nodos worker donde ya residen los bloques HDFS, evitando mover terabytes por la red."
            },
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre un nodo Maestro (NameNode) y los nodos Worker (DataNodes) en HDFS?",
            "options": [
                "El Maestro guarda los metadatos y coordina dónde está cada bloque; los Workers almacenan los bloques reales y ejecutan las tareas",
                "El Maestro guarda todos los archivos y los Workers solo hacen copias de seguridad",
                "No existe diferencia, todos los nodos hacen exactamente lo mismo",
            ],
            "answer": 0,
            "explanation": "El NameNode mantiene el índice/metadatos del sistema de archivos, mientras que los DataNodes (workers) guardan los bloques replicados.",
        },
        "task": "Audita la **redundancia** del cluster HDFS (`nodos_cluster` y `bloques_hdfs`): encuentra los bloques que tienen menos de 3 réplicas en nodos `worker` con estado `'activo'`.",
        "requirements": [
            "Cruza `bloques_hdfs` con `nodos_cluster` filtrando `rol = 'worker'` y `estado = 'activo'`.",
            "Agrupa por `bloque_id` y cuenta las réplicas activas como `replicas_activas`.",
            "Filtra con `HAVING` los bloques con `replicas_activas < 3` y ordena por `bloque_id ASC`.",
        ],
        "starter_code": '''-- Detecta bloques HDFS que han perdido redundancia (< 3 réplicas en workers activos)
SELECT b.bloque_id,
       COUNT(DISTINCT b.nodo_id) AS replicas_activas
FROM bloques_hdfs b
-- Completa JOIN, WHERE, GROUP BY, HAVING y ORDER BY
;
''',
        "hints": [
            "Haz `JOIN nodos_cluster n ON n.nodo_id = b.nodo_id WHERE n.rol = 'worker' AND n.estado = 'activo'`.",
            "Agrupa con `GROUP BY b.bloque_id HAVING COUNT(DISTINCT b.nodo_id) < 3 ORDER BY b.bloque_id ASC`.",
        ],
        "solution": '''SELECT b.bloque_id,
       COUNT(DISTINCT b.nodo_id) AS replicas_activas
FROM bloques_hdfs b
JOIN nodos_cluster n ON n.nodo_id = b.nodo_id
WHERE n.rol = 'worker' AND n.estado = 'activo'
GROUP BY b.bloque_id
HAVING COUNT(DISTINCT b.nodo_id) < 3
ORDER BY b.bloque_id ASC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"cluster.db": HADOOP_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas esperadas: bloque_id y replicas_activas", [c.lower() for c in cols] == ["bloque_id", "replicas_activas"], f"Columnas: {cols}")
check("Detecta blk_002 (2 réplicas) y blk_003 (1 réplica)", rows == [("blk_002", 2), ("blk_003", 1)], f"Obtenido: {rows}")
''',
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
        "summary": "Distingue las cargas transaccionales de las analíticas y clasifica correctamente los tres grandes tipos de datos.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Una base de datos pensada para cobrar pedidos en tiempo real no puede sostener a la vez informes pesados de 5 años sin bloquear a los clientes. Por eso se separan los entornos **OLTP** (transaccional) y **OLAP** (analítico):"
            },
            {
                "type": "table",
                "headers": ["Dimensión", "OLTP (Transaccional)", "OLAP (Analítico)"],
                "rows": [
                    ["Propósito", "Operativa diaria (vender, reservar, pagar)", "Análisis histórico, reporting y toma de decisiones"],
                    ["Operaciones", "Miles de INSERT / UPDATE / DELETE rápidos", "Pocas SELECT masivas con SUM, AVG, GROUP BY"],
                    ["Modelo", "Normalizado (integridad, sin duplicados)", "Desnormalizado (Estrella / Copo de nieve)"],
                    ["Volumen por consulta", "Pocas filas por operación", "Millones de filas agregadas"],
                ],
            },
            {
                "type": "p",
                "text": "Además, según su grado de organización interna, los datos se clasifican en tres categorías:"
            },
            {
                "type": "table",
                "headers": ["Tipo de dato", "Estructura", "Ejemplos"],
                "rows": [
                    ["Estructurados", "Esquema fijo en filas y columnas tipadas", "Tablas SQL, ERP, hojas de cálculo limpias"],
                    ["Semi-estructurados", "Sin tabla fija, pero con etiquetas, claves o jerarquía autodescriptiva", "JSON, XML, YAML, logs de servidor"],
                    ["No estructurados", "Sin esquema interno predefinido", "Imágenes, vídeos, audios, PDFs, correos de texto libre"],
                ],
            },
        ],
        "quiz": {
            "question": "¿En qué categoría clasificarías un archivo JSON de eventos de una API web?",
            "options": [
                "Estructurado (tabla fija relacional)",
                "Semi-estructurado (tiene claves y jerarquía, pero esquema flexible)",
                "No estructurado (igual que un vídeo MP4)",
            ],
            "answer": 1,
            "explanation": "JSON y XML no siguen una tabla fija con columnas obligatorias, pero sí contienen etiquetas/claves que organizan los campos.",
        },
        "task": "Resume el volumen total en terabytes (`total_tb`) por `tipo_sistema` (`OLTP` vs `OLAP`) y `tipo_dato` a partir de `cargas_sistema`.",
        "requirements": [
            "Devuelve `tipo_sistema`, `tipo_dato` y `ROUND(SUM(volumen_tb), 2) AS total_tb`.",
            "Agrupa por `tipo_sistema, tipo_dato`.",
            "Ordena por `total_tb DESC`.",
        ],
        "starter_code": '''-- Compara el volumen almacenado por entorno (OLTP/OLAP) y tipo de dato
SELECT tipo_sistema,
       tipo_dato,
       0 AS total_tb
FROM cargas_sistema
-- Completa SUM, GROUP BY y ORDER BY
;
''',
        "hints": [
            "Usa `ROUND(SUM(volumen_tb), 2) AS total_tb`.",
            "Agrupa con `GROUP BY tipo_sistema, tipo_dato ORDER BY total_tb DESC`.",
        ],
        "solution": '''SELECT tipo_sistema,
       tipo_dato,
       ROUND(SUM(volumen_tb), 2) AS total_tb
FROM cargas_sistema
GROUP BY tipo_sistema, tipo_dato
ORDER BY total_tb DESC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"oltp_olap.db": OLTP_OLAP_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas esperadas", [c.lower() for c in cols] == ["tipo_sistema", "tipo_dato", "total_tb"], f"Columnas: {cols}")
expected = [
    ("OLAP", "no-estructurado", 120.0),
    ("OLAP", "semi-estructurado", 64.0),
    ("OLAP", "estructurado", 28.5),
    ("OLTP", "estructurado", 2.0),
]
check("Agrupa OLAP/OLTP y tipos de datos correctamente", rows == expected, f"Obtenido: {rows}")
''',
    },
    {
        "id": "adb-04-etl-dw-lake-mart",
        "index": 4,
        "module": "Analítico vs Transaccional",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "ETL, Data Warehouse, Data Lake y Data Mart",
        "summary": "Aprende el flujo Extract-Transform-Load y cuándo usar Data Lake, Data Warehouse o Data Mart.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Un proceso **ETL** (*Extract, Transform, Load*) es la tubería que lleva datos desde sistemas origen (OLTP, CSV, APIs) hasta el entorno analítico: **Extrae** los datos brutos, los **Transforma** (limpia espacios, unifica formatos, elimina duplicados y descarta inválidos) y los **Carga** en el almacén destino."
            },
            {
                "type": "table",
                "headers": ["Repositorio", "Qué almacena", "Esquema y público"],
                "rows": [
                    ["Data Lake", "Datos en bruto tal cual llegan (estructurados, semi y no estructurados)", "*Schema-on-read* — ideal para Big Data, IA y científicos de datos"],
                    ["Data Warehouse", "Datos limpios, integrados, estructurados e históricos de toda la empresa", "*Schema-on-write* — fuente única de verdad para BI y OLAP"],
                    ["Data Mart", "Subconjunto temático del Data Warehouse (ej. solo Ventas o solo Finanzas)", "Consultas rápidas y permisos acotados para un departamento"],
                ],
            },
            {
                "type": "tip",
                "text": "En arquitectura cloud moderna también se usa **ELT** (*Extract, Load, Transform*): primero se cargan los datos crudos en el lago/almacén y luego se transforman dentro con SQL."
            },
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia clave entre un Data Lake y un Data Warehouse?",
            "options": [
                "El Data Lake guarda datos en bruto de cualquier formato (schema-on-read); el Data Warehouse guarda datos ya limpiados, integrados y estructurados (schema-on-write)",
                "El Data Warehouse solo funciona con Hadoop y el Data Lake solo con SQLite",
                "Son dos nombres distintos para exactamente lo mismo",
            ],
            "answer": 0,
            "explanation": "El Data Lake almacena materia prima sin transformar; el Data Warehouse almacena datos modelados y limpios listos para análisis corporativo.",
        },
        "task": "Ejecuta un flujo **ETL** real: transforma y carga en `dw_ventas` los registros únicos y válidos de `staging_ventas_raw`, y luego consulta el **Data Mart** de ventas por ciudad.",
        "requirements": [
            "Inserta en `dw_ventas (id_transaccion, ciudad, importe)` los registros `DISTINCT` de `staging_ventas_raw` con `estado = 'OK'` y `importe > 0`.",
            "Normaliza `ciudad` con `UPPER(TRIM(ciudad))`.",
            "Como sentencia final, consulta `ciudad` y `ROUND(SUM(importe), 2) AS total_ventas` desde `dw_ventas`, agrupado por `ciudad` y ordenado por `total_ventas DESC, ciudad ASC`.",
        ],
        "starter_code": '''-- 1. TRANSFORM + LOAD: limpia staging_ventas_raw y carga en dw_ventas
INSERT INTO dw_ventas (id_transaccion, ciudad, importe)
SELECT -- DISTINCT, UPPER(TRIM(ciudad)), importe + WHERE estado='OK' AND importe > 0
FROM staging_ventas_raw;

-- 2. DATA MART: resumen OLAP por ciudad
SELECT ciudad,
       ROUND(SUM(importe), 2) AS total_ventas
FROM dw_ventas
GROUP BY ciudad
ORDER BY total_ventas DESC, ciudad ASC;
''',
        "hints": [
            "Usa `SELECT DISTINCT id_transaccion, UPPER(TRIM(ciudad)), importe FROM staging_ventas_raw WHERE estado = 'OK' AND importe > 0;`.",
            "Así se descartan el duplicado (1001), el importe negativo (1003) y el cancelado (1004).",
        ],
        "solution": '''INSERT INTO dw_ventas (id_transaccion, ciudad, importe)
SELECT DISTINCT id_transaccion,
       UPPER(TRIM(ciudad)),
       importe
FROM staging_ventas_raw
WHERE estado = 'OK' AND importe > 0;

SELECT ciudad,
       ROUND(SUM(importe), 2) AS total_ventas
FROM dw_ventas
GROUP BY ciudad
ORDER BY total_ventas DESC, ciudad ASC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"etl_staging.db": ETL_SQL},
        "api_endpoints": [],
        "tests_code": r'''
cnt = query("SELECT COUNT(*) FROM dw_ventas")[0][0]
check("dw_ventas contiene las 4 transacciones limpias y sin duplicados", cnt == 4, f"Filas en dw_ventas: {cnt}")
cities = [r[0] for r in query("SELECT DISTINCT ciudad FROM dw_ventas ORDER BY ciudad")]
check("Ciudades normalizadas en mayúsculas sin espacios", cities == ["MADRID", "SEVILLA", "VALENCIA"], f"Ciudades: {cities}")
check("El Data Mart devuelve SEVILLA (150), VALENCIA (150) y MADRID (120)",
    rows == [("SEVILLA", 150.0), ("VALENCIA", 150.0), ("MADRID", 120.0)],
    f"Obtenido: {rows}")
''',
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
        "title": "Modelo Relacional Normalizado, PK vs FK y Cardinalidad",
        "summary": "Normaliza tablas con datos repetidos separando entidades con Primary Key, Foreign Key y resolviendo relaciones N:M.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "El **modelo relacional normalizado** (1FN, 2FN, 3FN) busca guardar cada dato en un único lugar para evitar **redundancia** y **anomalías** (por ejemplo, tener que cambiar el email de un alumno en 20 filas distintas si se repite en cada matrícula)."
            },
            {
                "type": "table",
                "headers": ["Concepto", "Qué es", "Ejemplo"],
                "rows": [
                    ["PK (Primary Key)", "Columna (o conjunto) que identifica de forma única cada fila; no admite duplicados ni NULL", "`alumno_id` en tabla `alumnos`"],
                    ["FK (Foreign Key)", "Columna que apunta a la PK de otra tabla para asegurar integridad referencial", "`alumno_id` en tabla `matriculas` → `alumnos(alumno_id)`"],
                    ["Cardinalidad 1:1", "1 registro de A corresponde como máximo a 1 de B", "Usuario ↔ Perfil fiscal"],
                    ["Cardinalidad 1:N", "1 registro de A puede relacionarse con muchos de B", "Cliente → Pedidos"],
                    ["Cardinalidad N:M", "Muchos de A con muchos de B; requiere una **tabla intermedia** con 2 FKs", "Alumnos ↔ Cursos mediante tabla `matriculas`"],
                ],
            },
            {
                "type": "tip",
                "text": "En bases de datos también se usa *cardinalidad* para describir cuántos valores distintos tiene una columna: *alta cardinalidad* (DNI, email) frente a *baja cardinalidad* (país, activo/inactivo)."
            },
        ],
        "quiz": {
            "question": "¿Cómo se implementa correctamente una relación con cardinalidad N:M (por ejemplo Alumnos ↔ Cursos) en un modelo relacional normalizado?",
            "options": [
                "Guardando todos los cursos separados por comas en una sola columna de `alumnos`",
                "Creando una tabla intermedia (p. ej. `matriculas`) con FK hacia `alumnos` y FK hacia `cursos`",
                "Duplicando la fila completa del alumno por cada curso dentro de la tabla `alumnos`",
            ],
            "answer": 1,
            "explanation": "Una tabla puente descompone la relación N:M en dos relaciones 1:N limpias con claves foráneas y sin datos repetidos.",
        },
        "task": "**Normaliza** la tabla `matriculas_brutas` separándola en tres tablas relacionales (`alumnos`, `cursos` y `matriculas` con PK y FK) sin duplicar alumnos ni cursos, y cuenta cuántos cursos tiene cada alumno.",
        "requirements": [
            "Crea `alumnos (alumno_id INTEGER PRIMARY KEY, alumno_nombre TEXT NOT NULL, alumno_email TEXT NOT NULL)` y cárgalo con `SELECT DISTINCT` desde `matriculas_brutas`.",
            "Crea `cursos (curso_id INTEGER PRIMARY KEY, curso_titulo TEXT NOT NULL)` y cárgalo con `SELECT DISTINCT` desde `matriculas_brutas`.",
            "Crea `matriculas (matricula_id INTEGER PRIMARY KEY, alumno_id INTEGER NOT NULL REFERENCES alumnos(alumno_id), curso_id INTEGER NOT NULL REFERENCES cursos(curso_id))` y cárgalo desde `matriculas_brutas`.",
            "Como sentencia final, cruza `alumnos` y `matriculas` para devolver `alumno_nombre` y `COUNT(m.curso_id) AS total_cursos` ordenado por `total_cursos DESC, alumno_nombre ASC`.",
        ],
        "starter_code": '''-- 1. Crea las tablas normalizadas alumnos, cursos y matriculas (con PK y FK)
CREATE TABLE alumnos (
    alumno_id INTEGER PRIMARY KEY,
    alumno_nombre TEXT NOT NULL,
    alumno_email TEXT NOT NULL
);

CREATE TABLE cursos (
    curso_id INTEGER PRIMARY KEY,
    curso_titulo TEXT NOT NULL
);

CREATE TABLE matriculas (
    matricula_id INTEGER PRIMARY KEY,
    alumno_id INTEGER NOT NULL REFERENCES alumnos(alumno_id),
    curso_id INTEGER NOT NULL REFERENCES cursos(curso_id)
);

-- 2. Carga cada tabla desde matriculas_brutas sin duplicar entidades

-- 3. Consulta el número de cursos por alumno usando JOIN
''',
        "hints": [
            "Usa `INSERT INTO alumnos SELECT DISTINCT alumno_id, alumno_nombre, alumno_email FROM matriculas_brutas;` y lo mismo para `cursos`.",
            "Carga `matriculas` con `SELECT matricula_id, alumno_id, curso_id FROM matriculas_brutas;` y haz `SELECT a.alumno_nombre, COUNT(m.curso_id) AS total_cursos FROM alumnos a JOIN matriculas m ON m.alumno_id = a.alumno_id GROUP BY a.alumno_id ORDER BY total_cursos DESC, a.alumno_nombre ASC;`.",
        ],
        "solution": '''CREATE TABLE alumnos (
    alumno_id INTEGER PRIMARY KEY,
    alumno_nombre TEXT NOT NULL,
    alumno_email TEXT NOT NULL
);

CREATE TABLE cursos (
    curso_id INTEGER PRIMARY KEY,
    curso_titulo TEXT NOT NULL
);

CREATE TABLE matriculas (
    matricula_id INTEGER PRIMARY KEY,
    alumno_id INTEGER NOT NULL REFERENCES alumnos(alumno_id),
    curso_id INTEGER NOT NULL REFERENCES cursos(curso_id)
);

INSERT INTO alumnos
SELECT DISTINCT alumno_id, alumno_nombre, alumno_email
FROM matriculas_brutas;

INSERT INTO cursos
SELECT DISTINCT curso_id, curso_titulo
FROM matriculas_brutas;

INSERT INTO matriculas
SELECT matricula_id, alumno_id, curso_id
FROM matriculas_brutas;

SELECT a.alumno_nombre,
       COUNT(m.curso_id) AS total_cursos
FROM alumnos a
JOIN matriculas m ON m.alumno_id = a.alumno_id
GROUP BY a.alumno_id
ORDER BY total_cursos DESC, a.alumno_nombre ASC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"normalizar_rel.db": NORM_RELACIONAL_SQL},
        "api_endpoints": [],
        "tests_code": r'''
na = query("SELECT COUNT(*) FROM alumnos")[0][0]
nc = query("SELECT COUNT(*) FROM cursos")[0][0]
nm = query("SELECT COUNT(*) FROM matriculas")[0][0]
fk_tables = {r[2] for r in query("PRAGMA foreign_key_list(matriculas)")}
check("Entidades normalizadas sin duplicados (3 alumnos, 3 cursos, 5 matrículas)", na == 3 and nc == 3 and nm == 5, f"alumnos={na}, cursos={nc}, matriculas={nm}")
check("matriculas define FK hacia alumnos y cursos", fk_tables == {"alumnos", "cursos"}, f"FKs: {fk_tables}")
check("Resultado final: Nuria (2), Sara (2), Iván (1)",
    rows == [("Nuria Díaz", 2), ("Sara Gómez", 2), ("Iván Torres", 1)],
    f"Obtenido: {rows}")
''',
    },
    {
        "id": "adb-06-estrella-copo-tabla-ancha",
        "index": 6,
        "module": "Normalización vs Desnormalización",
        "level": "Intermedio",
        "duration": "10 min",
        "title": "Modelos Desnormalizados: Estrella, Copo de Nieve, Tabla Ancha, Hechos y Granularidad",
        "summary": "Diseña un modelo en estrella con tabla de Hechos y Dimensiones, entiende su relación N:1, la granularidad y las alternativas analíticas.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En análisis (**OLAP / BI**), tener 15 tablas normalizadas obliga a hacer demasiados `JOIN` lentos. Por eso se aplica **desnormalización controlada** con tres arquitecturas principales:"
            },
            {
                "type": "table",
                "headers": ["Modelo desnormalizado", "Cómo se organiza", "Ventaja / Coste"],
                "rows": [
                    ["Modelo en Estrella (Star Schema)", "1 tabla central de **Hechos** conectada a **Dimensiones** planas (sin sub-tablas)", "Muy simple y rápido para BI; estándar de oro en Data Warehouses"],
                    ["Modelo en Copo de Nieve (Snowflake)", "Igual que Estrella, pero las dimensiones se normalizan en sub-dimensiones (ej. `dim_producto → dim_categoria`)", "Menos espacio repetido, pero más `JOIN` en cada consulta"],
                    ["Tabla «ancha» (One Big Table)", "Todo en una sola tabla plana con decenas de columnas", "Cero `JOIN` (muy veloz en motores columnares); alta redundancia"],
                ],
            },
            {
                "type": "table",
                "headers": ["Pieza clave", "Definición"],
                "rows": [
                    ["Hechos (Fact Table)", "Guarda eventos cuantitativos/medibles (`unidades`, `importe`) y las claves foráneas (**FK**) hacia las dimensiones"],
                    ["Dimensiones (Dim Tables)", "Guardan el contexto descriptivo (*quién, qué, dónde, cuándo*: cliente, producto, tienda, fecha)"],
                    ["Relación Hechos ↔ Dimensiones", "Siempre **N:1** (muchos hechos apuntan a 1 fila de cada dimensión; visto desde la dimensión es **1:N**)"],
                    ["Granularidad", "Nivel mínimo de detalle que representa UNA fila de la tabla de hechos (ej. «1 fila = 1 línea de ticket» es más granular que «1 fila = total mensual»)"],
                ],
            },
            {
                "type": "warn",
                "text": "Nunca mezcles dos granularidades distintas (por ejemplo, ventas diarias y objetivos mensuales) en la misma tabla de hechos: cualquier `SUM()` multiplicaría cifras."
            },
        ],
        "quiz": {
            "question": "En un modelo en estrella, ¿qué tipo de relación une la tabla de Hechos con cada tabla de Dimensión?",
            "options": [
                "N:1 (muchas filas de hechos apuntan mediante FK a una misma fila de dimensión)",
                "1:1 (cada dimensión solo puede usarse en una fila de hechos)",
                "N:M directa sin claves foráneas",
            ],
            "answer": 0,
            "explanation": "Un producto (1 fila en `dim_productos`) puede venderse miles de veces (N filas en `hechos_ventas` con FK `producto_id`).",
        },
        "task": "Transforma la tabla plana `ventas_planas` en un **modelo en estrella** (`dim_clientes`, `dim_productos` y `hechos_ventas` con FK N:1 y granularidad de 1 venta por fila) y calcula los ingresos por categoría.",
        "requirements": [
            "Crea `dim_clientes`, `dim_productos` y `hechos_ventas` (con `REFERENCES dim_clientes(cliente_id)` y `REFERENCES dim_productos(producto_id)`).",
            "Puebla las dimensiones con `SELECT DISTINCT` (sin repetir clientes ni productos) y `hechos_ventas` con las 5 ventas.",
            "Consulta `p.categoria` y `ROUND(SUM(h.importe), 2) AS total_ingresos` cruzando `hechos_ventas` con `dim_productos`, ordenado por `total_ingresos DESC`.",
        ],
        "starter_code": '''CREATE TABLE dim_clientes (
    cliente_id INTEGER PRIMARY KEY,
    cliente_nombre TEXT NOT NULL,
    cliente_ciudad TEXT NOT NULL
);

CREATE TABLE dim_productos (
    producto_id INTEGER PRIMARY KEY,
    producto_nombre TEXT NOT NULL,
    categoria TEXT NOT NULL
);

CREATE TABLE hechos_ventas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL REFERENCES dim_clientes(cliente_id),
    producto_id INTEGER NOT NULL REFERENCES dim_productos(producto_id),
    unidades INTEGER NOT NULL,
    importe REAL NOT NULL
);

-- Carga dimensiones (DISTINCT) y hechos desde ventas_planas, y lanza la consulta por categoría
''',
        "hints": [
            "Inserta dimensiones con `INSERT INTO dim_clientes SELECT DISTINCT cliente_id, cliente_nombre, cliente_ciudad FROM ventas_planas;` y equivalente para `dim_productos`.",
            "Inserta los hechos y termina con `SELECT p.categoria, ROUND(SUM(h.importe), 2) AS total_ingresos FROM hechos_ventas h JOIN dim_productos p ON p.producto_id = h.producto_id GROUP BY p.categoria ORDER BY total_ingresos DESC;`.",
        ],
        "solution": '''CREATE TABLE dim_clientes (
    cliente_id INTEGER PRIMARY KEY,
    cliente_nombre TEXT NOT NULL,
    cliente_ciudad TEXT NOT NULL
);

CREATE TABLE dim_productos (
    producto_id INTEGER PRIMARY KEY,
    producto_nombre TEXT NOT NULL,
    categoria TEXT NOT NULL
);

CREATE TABLE hechos_ventas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL REFERENCES dim_clientes(cliente_id),
    producto_id INTEGER NOT NULL REFERENCES dim_productos(producto_id),
    unidades INTEGER NOT NULL,
    importe REAL NOT NULL
);

INSERT INTO dim_clientes
SELECT DISTINCT cliente_id, cliente_nombre, cliente_ciudad
FROM ventas_planas;

INSERT INTO dim_productos
SELECT DISTINCT producto_id, producto_nombre, categoria
FROM ventas_planas;

INSERT INTO hechos_ventas
SELECT venta_id, fecha, cliente_id, producto_id, unidades, importe
FROM ventas_planas;

SELECT p.categoria,
       ROUND(SUM(h.importe), 2) AS total_ingresos
FROM hechos_ventas h
JOIN dim_productos p ON p.producto_id = h.producto_id
GROUP BY p.categoria
ORDER BY total_ingresos DESC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"estrella.db": ESTRELLA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
dc = query("SELECT COUNT(*) FROM dim_clientes")[0][0]
dp = query("SELECT COUNT(*) FROM dim_productos")[0][0]
hv = query("SELECT COUNT(*) FROM hechos_ventas")[0][0]
fk_tables = {r[2] for r in query("PRAGMA foreign_key_list(hechos_ventas)")}
check("Dimensiones sin duplicados (2 clientes, 3 productos)", dc == 2 and dp == 3, f"dim_clientes={dc}, dim_productos={dp}")
check("hechos_ventas tiene granularidad de 5 ventas y FKs N:1 hacia ambas dimensiones", hv == 5 and fk_tables == {"dim_clientes", "dim_productos"}, f"hechos={hv}, FKs={fk_tables}")
check("Consulta en estrella calcula Monitores (870.0) y Periféricos (245.0)", rows == [("Monitores", 870.0), ("Periféricos", 245.0)], f"Obtenido: {rows}")
''',
    },
    # =========================================================================
    # MÓDULO 4: BUSINESS INTELLIGENCE
    # =========================================================================
    {
        "id": "adb-07-medida-indicador-kpi",
        "index": 7,
        "module": "Business Intelligence",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Medida vs Indicador vs KPI y Cuadro de Mando (Dashboard)",
        "summary": "Diferencia una cifra bruta de un indicador y de un KPI estratégico, y construye la consulta base de un cuadro de mando.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En **Business Intelligence (BI)** es un error clásico llamar *KPI* a cualquier número. Existen tres niveles muy claros:"
            },
            {
                "type": "table",
                "headers": ["Nivel", "Definición", "Ejemplo"],
                "rows": [
                    ["Medida", "Dato numérico bruto sin contexto ni meta", "Ingresos = 12.800 €, Pedidos = 160"],
                    ["Indicador", "Cálculo o ratio que relaciona medidas para dar contexto", "Ticket medio = Ingresos / Pedidos = 80 €; Conversión = 4%"],
                    ["KPI (*Key Performance Indicator*)", "Indicador crítico ligado a un **objetivo estratégico, meta y plazo**", "Superar 12.000 € mensuales en canal Web → **CUMPLIDO**"],
                    ["Cuadro de mando (Dashboard)", "Panel visual que concentra los KPIs y tendencias clave para decidir de un vistazo", "Panel ejecutivo con ingresos, ticket medio, conversión y alertas por canal"],
                ],
            },
            {
                "type": "tip",
                "text": "Todos los KPI son indicadores, pero **no todos los indicadores son KPI**. Un buen cuadro de mando muestra pocos KPIs accionables (5–8), no cien gráficas sin objetivo."
            },
        ],
        "quiz": {
            "question": "¿Cuál de estos ejemplos es un KPI (y no una simple medida)?",
            "options": [
                "«Hoy hemos tenido 400 visitas en la web»",
                "«Alcanzar al menos 12.000 € de ingresos mensuales en el canal Web (actual: 12.800 €, 106,7%)»",
                "«El archivo pesa 14 MB»",
            ],
            "answer": 1,
            "explanation": "Un KPI vincula una métrica clave con un objetivo/meta concreta para evaluar si el negocio va bien o requiere acción.",
        },
        "task": "Construye la consulta de un **Cuadro de mando** sobre `canales_mes` calculando la medida (`ingresos`), el indicador `ticket_medio` (con `'N/D'` si `pedidos = 0`) y el estado del KPI (`'CUMPLIDO'` si `ingresos >= objetivo_ingresos`, si no `'BAJO OBJETIVO'`).",
        "requirements": [
            "Devuelve exactamente las columnas: `canal`, `ingresos`, `ticket_medio`, `estado_kpi`.",
            "`ticket_medio`: `'N/D'` si `pedidos = 0`; si no, `ROUND(ingresos * 1.0 / pedidos, 2)`.",
            "`estado_kpi`: `'CUMPLIDO'` si `ingresos >= objetivo_ingresos`, en otro caso `'BAJO OBJETIVO'`.",
            "Ordena por `ingresos DESC`.",
        ],
        "starter_code": '''-- Consulta de Cuadro de Mando: Medida, Indicador (con N/D) y KPI
SELECT canal,
       ingresos,
       0 AS ticket_medio,
       '' AS estado_kpi
FROM canales_mes
ORDER BY ingresos DESC;
''',
        "hints": [
            "Usa `CASE WHEN pedidos = 0 THEN 'N/D' ELSE ROUND(ingresos * 1.0 / pedidos, 2) END AS ticket_medio`.",
            "Usa `CASE WHEN ingresos >= objetivo_ingresos THEN 'CUMPLIDO' ELSE 'BAJO OBJETIVO' END AS estado_kpi`.",
        ],
        "solution": '''SELECT canal,
       ingresos,
       CASE
           WHEN pedidos = 0 THEN 'N/D'
           ELSE ROUND(ingresos * 1.0 / pedidos, 2)
       END AS ticket_medio,
       CASE
           WHEN ingresos >= objetivo_ingresos THEN 'CUMPLIDO'
           ELSE 'BAJO OBJETIVO'
       END AS estado_kpi
FROM canales_mes
ORDER BY ingresos DESC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bi_kpi.db": BI_KPI_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas correctas", [c.lower() for c in cols] == ["canal", "ingresos", "ticket_medio", "estado_kpi"], f"Columnas: {cols}")
expected = [
    ("Web", 12800.0, 80.0, "CUMPLIDO"),
    ("App", 9500.0, 76.0, "BAJO OBJETIVO"),
    ("Tienda", 0.0, "N/D", "BAJO OBJETIVO"),
]
check("Calcula medida, ticket_medio (N/D en Tienda) y estado_kpi", rows == expected, f"Obtenido: {rows}")
''',
    },
    {
        "id": "adb-08-calidad-nd-null-hipotesis-forecast",
        "index": 8,
        "module": "Business Intelligence",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "N/D vs N/A, Null vs Blank vs Zero, Hipótesis y Previsión (Forecast)",
        "summary": "Evita trampas clásicas de calidad del dato en BI y aplica hipótesis y previsiones (forecast) basadas en históricos.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Muchos cuadros de mando fallan no por el diseño visual, sino por confundir valores ausentes con ceros o textos vacíos:"
            },
            {
                "type": "table",
                "headers": ["Concepto", "Significado exacto", "Cómo tratarlo en SQL / BI"],
                "rows": [
                    ["N/D (No Disponible)", "El dato debería existir pero falta o no es calculable (ej. dividir por 0)", "Mostrar `'N/D'` para no engañar con un 0 falso"],
                    ["N/A (No Aplica)", "El atributo no tiene sentido para esa fila (ej. fecha de baja de cliente activo)", "No es un error de captura ni un dato perdido"],
                    ["NULL", "Ausencia desconocida de valor", "`AVG()` y `COUNT(col)` lo **ignoran** correctamente"],
                    ["Blank (`''` / `'   '`)", "Cadena de texto vacía; NO es NULL", "Convertir a NULL con `NULLIF(TRIM(col), '')` antes de agregar"],
                    ["Zero (`0`)", "Valor numérico real igual a cero (sí se midió y fue 0)", "`AVG()` **SÍ lo incluye** y baja la media"],
                ],
            },
            {
                "type": "p",
                "text": "Una vez los datos son fiables, el análisis avanza en dos direcciones complementarias:"
            },
            {
                "type": "table",
                "headers": ["Práctica analítica", "En qué consiste", "Ejemplo"],
                "rows": [
                    ["Hipótesis", "Suposición comprobable basada en negocio que se valida con datos o tests A/B", "«Reducir el formulario de 5 a 2 campos aumentará la conversión un 12%»"],
                    ["Previsión / Forecast", "Estimación cuantitativa del futuro (ventas, stock, demanda) usando series históricas, tendencias o medias móviles", "Proyectar las ventas de diciembre usando la media móvil de los últimos 3 meses + crecimiento"],
                ],
            },
            {
                "type": "warn",
                "text": "En `encuestas_raw` hay 4 respuestas reales (`5`, `4`, `3`, `0` → media = **3.0**) y 3 sin responder (`''`, `'   '`, `NULL`). Si convirtieras los blancos a `0`, la media caería falsamente a `1.71`."
            },
        ],
        "quiz": {
            "question": "Si en una columna de texto `nota_texto` tienes respuestas `'5'`, `'0'`, `''` (blank) y `NULL`, ¿cómo calculas la media real sin distorsionarla?",
            "options": [
                "Convirtiendo `NULL` y `''` en `0`",
                "Convirtiendo los blancos a `NULL` con `NULLIF(TRIM(nota_texto), '')` antes de convertir a número y aplicar `AVG()`",
                "Ignorando también el valor `'0'`",
            ],
            "answer": 1,
            "explanation": "`NULLIF(TRIM(col), '')` convierte cadenas vacías/espacios en `NULL` (ignorados por `AVG`), manteniendo el `'0'` real en el cálculo.",
        },
        "task": "Calcula en una sola fila: (1) `respuestas_validas` y `media_encuesta` limpiando `NULL` y blancos (`''`/`'   '`) pero conservando el `'0'` real en `encuestas_raw`, y (2) `forecast_media_movil` como la media de los últimos 3 meses de `ventas_mensuales`.",
        "requirements": [
            "Devuelve exactamente una fila con columnas: `respuestas_validas`, `media_encuesta`, `forecast_media_movil`.",
            "Limpia `encuestas_raw.nota_texto` con `NULLIF(TRIM(nota_texto), '')`: `COUNT(...)` debe dar `4` y `ROUND(AVG(CAST(... AS REAL)), 2)` debe dar `3.0`.",
            "`forecast_media_movil`: `ROUND((SELECT AVG(ventas) FROM ventas_mensuales), 2)` (media móvil de los 3 meses = `11000.0`).",
        ],
        "starter_code": '''-- Limpia NULL vs Blank vs Zero en encuestas_raw y calcula el Forecast de ventas_mensuales
SELECT COUNT(NULLIF(TRIM(nota_texto), '')) AS respuestas_validas,
       0 AS media_encuesta,
       0 AS forecast_media_movil
FROM encuestas_raw;
''',
        "hints": [
            "Para `media_encuesta` usa `ROUND(AVG(CAST(NULLIF(TRIM(nota_texto), '') AS REAL)), 2)`.",
            "Para `forecast_media_movil` usa una subconsulta escalar: `ROUND((SELECT AVG(ventas) FROM ventas_mensuales), 2)`.",
        ],
        "solution": '''SELECT COUNT(NULLIF(TRIM(nota_texto), '')) AS respuestas_validas,
       ROUND(AVG(CAST(NULLIF(TRIM(nota_texto), '') AS REAL)), 2) AS media_encuesta,
       ROUND((SELECT AVG(ventas) FROM ventas_mensuales), 2) AS forecast_media_movil
FROM encuestas_raw;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bi_calidad.db": BI_CALIDAD_FORECAST_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas esperadas", [c.lower() for c in cols] == ["respuestas_validas", "media_encuesta", "forecast_media_movil"], f"Columnas: {cols}")
check("4 respuestas válidas, media exacta 3.0 (con 0 incluido y blanks/NULL excluidos) y forecast 11000.0",
    rows == [(4, 3.0, 11000.0)],
    f"Obtenido: {rows}")
''',
    },
]

PLAYGROUND_SQLITE = {"estrella_lab.db": PLAYGROUND_DB_SQL}

PLAYGROUND_TEMPLATES = [
    {
        "label": "Modelo en estrella",
        "code": ADB_DEMO_CODE,
    },
    {
        "label": "Ventas por cliente (JOIN)",
        "code": (
            "SELECT c.nombre, c.ciudad, ROUND(SUM(h.importe), 2) AS gasto\n"
            "FROM hechos_ventas h\n"
            "JOIN dim_clientes c ON c.cliente_id = h.cliente_id\n"
            "GROUP BY c.cliente_id\n"
            "ORDER BY gasto DESC;"
        ),
    },
    {
        "label": "Limpiar Blank vs NULL",
        "code": (
            "WITH muestras(v) AS (VALUES ('5'), (''), ('  '), (NULL), ('0'))\n"
            "SELECT COUNT(NULLIF(TRIM(v), '')) AS validos,\n"
            "       AVG(CAST(NULLIF(TRIM(v), '') AS REAL)) AS media\n"
            "FROM muestras;"
        ),
    },
]

CHEATSHEET = [
    {
        "category": "Big Data y Hadoop",
        "items": [
            {"label": "Las 4 Vs", "code": "-- Volumen, Velocidad, Variedad, Veracidad"},
            {"label": "HDFS + MapReduce", "code": "-- HDFS: bloques replicados (redundancia x3 en Workers)\n-- MapReduce: Map (clave,valor) -> Shuffle -> Reduce (agregación)"},
        ],
    },
    {
        "category": "OLTP vs OLAP y ETL",
        "items": [
            {"label": "ETL limpio con SQL", "code": "INSERT INTO dw_ventas\nSELECT DISTINCT id_transaccion, UPPER(TRIM(ciudad)), importe\nFROM staging_ventas_raw WHERE estado = 'OK' AND importe > 0;"},
            {"label": "Data Lake / Warehouse / Mart", "code": "-- Lake: bruto (schema-on-read)\n-- Warehouse: limpio corporativo (schema-on-write)\n-- Mart: subconjunto departamental"},
        ],
    },
    {
        "category": "Normalización y Estrella",
        "items": [
            {"label": "Dimensión sin duplicados", "code": "INSERT INTO dim_clientes\nSELECT DISTINCT cliente_id, cliente_nombre, cliente_ciudad FROM ventas_planas;"},
            {"label": "Hechos (N) -> Dimensión (1)", "code": "SELECT p.categoria, SUM(h.importe)\nFROM hechos_ventas h\nJOIN dim_productos p ON p.producto_id = h.producto_id\nGROUP BY p.categoria;"},
        ],
    },
    {
        "category": "Business Intelligence",
        "items": [
            {"label": "Blank vs NULL vs Zero", "code": "AVG(CAST(NULLIF(TRIM(nota_texto), '') AS REAL))"},
            {"label": "Indicador seguro (N/D)", "code": "CASE WHEN pedidos = 0 THEN 'N/D' ELSE ROUND(ingresos * 1.0 / pedidos, 2) END"},
        ],
    },
]

_PUBLIC_CACHE: dict | None = None


def get_public_curriculum():
    global _PUBLIC_CACHE
    if _PUBLIC_CACHE is not None:
        return _PUBLIC_CACHE

    public_lessons = []
    for l in LESSONS:
        item = {k: v for k, v in l.items() if k not in ("tests_code", "sandbox_sqlite")}
        sf = dict(item.get("sandbox_files", {}))
        for db_name, sql_script in (l.get("sandbox_sqlite") or {}).items():
            sf[db_name] = render_sqlite_sql_preview(sql_script)
        item["sandbox_files"] = sf
        public_lessons.append(item)

    pg_files = {}
    for db_name, sql_script in PLAYGROUND_SQLITE.items():
        pg_files[db_name] = render_sqlite_sql_preview(sql_script)

    _PUBLIC_CACHE = {
        "modules": MODULES,
        "lessons": public_lessons,
        "playground": {
            "files": pg_files,
            "templates": PLAYGROUND_TEMPLATES,
        },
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
    "syntax": "sql",
    "extension": ".sql",
    "default_filename": "ejercicio.sql",
    "playground_filename": "laboratorio_bd.sql",
    "status": "available",
    "runtime": "Teoría + SQLite 3",
    "level_range": "Big Data, ETL y BI",
    "tagline": "Big Data (4 Vs, Hadoop), OLTP/OLAP, ETL, Normalización vs Estrella y Business Intelligence",
    "description": (
        "Teoría clara y ejercicios prácticos de modelado y analítica sobre SQLite 3: "
        "Big Data (4 Vs, Hadoop, HDFS, MapReduce), OLTP vs OLAP, ETL y Data Warehouse/Lake/Mart, "
        "normalización frente a modelo en estrella/copo de nieve/tabla ancha y Business Intelligence (KPIs, N/D, Null/Blank/Zero y Forecast)."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 7) for l in LESSONS),
    "highlights": ["Big Data y 4 Vs", "Hadoop / HDFS", "OLTP vs OLAP / ETL", "Estrella y Copo de nieve", "Hechos y Dimensiones", "BI, KPIs y Forecast"],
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
    "demo_filename": "estrella.sql",
    "demo_code": ADB_DEMO_CODE,
    "playground_files": {},
    "playground_sqlite": PLAYGROUND_SQLITE,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
