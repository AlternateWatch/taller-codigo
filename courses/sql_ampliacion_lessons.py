"""Módulo de Ampliación de Bases de Datos para el curso de SQL (4 lecciones):
1. Big Data (4 Vs, Hadoop, HDFS, MapReduce, nodos maestro/worker, cluster, redundancia)
2. Analítico vs Transaccional (OLTP, OLAP, ETL, Data Warehouse / Lake / Mart, tipos de datos)
3. Normalización vs Desnormalización (Relacional, Estrella, Copo de nieve, Tabla ancha, PK/FK, Hechos/Dimensiones, Cardinalidad, Granularidad)
4. Business Intelligence (Medida/Indicador/KPI, Dashboard, N/D vs N/A, Null/Blank/Zero, Hipótesis, Forecast)
"""

from __future__ import annotations

BIG_DATA_SQL = """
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

NORMALIZAR_SQL = """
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

BI_SQL = """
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
"""

AMPLIACION_MODULE = {
    "name": "Ampliación de Bases de Datos",
    "accent": "coral",
    "description": "Big Data (4 Vs, Hadoop, HDFS, MapReduce), OLTP vs OLAP y ETL, Normalización vs Estrella/Copo de nieve y Business Intelligence (KPIs, Null/Blank/Zero, Forecast).",
}

AMPLIACION_LESSONS = [
    # =========================================================================
    # LECCIÓN 13: BIG DATA
    # =========================================================================
    {
        "id": "sql-13-big-data-hadoop",
        "index": 13,
        "module": "Ampliación de Bases de Datos",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Big Data: 4 Vs, Hadoop, HDFS, MapReduce, Cluster y Redundancia",
        "summary": "Comprende las 4 Vs del Big Data, la arquitectura distribuida de Hadoop (nodos maestro y worker), HDFS, MapReduce y la tolerancia a fallos por redundancia.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Hablamos de **Big Data** cuando los datos superan la capacidad de una sola máquina tradicional para almacenarlos o procesarlos en tiempo razonable. Se caracteriza por las **4 Vs**:"
            },
            {
                "type": "table",
                "headers": ["V de Big Data", "Qué significa", "Ejemplo real"],
                "rows": [
                    ["Volumen", "Cantidades masivas de datos (terabytes o petabytes)", "Histórico de transacciones bancarias de millones de clientes"],
                    ["Velocidad", "Ritmo al que llegan y deben procesarse los datos (streaming / tiempo real)", "Sensores IoT, clics web o detección de fraude en milisegundos"],
                    ["Variedad", "Diversidad de fuentes y formatos distintos", "Tablas SQL, JSON, logs, imágenes, audio y vídeo"],
                    ["Veracidad", "Calidad, fiabilidad y nivel de ruido o incertidumbre del dato", "Datos duplicados, sensores defectuosos o campos incompletos"],
                ],
            },
            {
                "type": "p",
                "text": "**Apache Hadoop** es el ecosistema clásico que resolvió el Big Data mediante un **Cluster** (conjunto de servidores económicos trabajando coordinados como un solo sistema) apoyado en dos pilares:"
            },
            {
                "type": "table",
                "headers": ["Componente", "Rol en el Cluster", "Cómo funciona"],
                "rows": [
                    ["HDFS", "Almacenamiento distribuido", "Trocea archivos gigantes en bloques (ej. 128 MB) repartidos por los nodos"],
                    ["MapReduce", "Procesamiento distribuido", "Fase Map (cada worker filtra/etiqueta su trozo en clave→valor) + Shuffle + Fase Reduce (agrega resultados)"],
                    ["Nodo Maestro", "Coordinador (NameNode / ResourceManager)", "Guarda los metadatos (qué bloque está en qué nodo) y reparte tareas; no almacena los datos masivos"],
                    ["Nodos Worker", "Trabajadores (DataNode / NodeManager)", "Almacenan los bloques de HDFS y ejecutan las tareas Map y Reduce cerca del dato"],
                    ["Redundancia", "Tolerancia a fallos (Factor de replicación)", "Cada bloque se copia en varios workers distintos (normalmente 3 copias): si un worker cae, el cluster sigue operando sin perder datos"],
                ],
            },
            {
                "type": "tip",
                "text": "Regla clave de MapReduce: en vez de mover terabytes de datos por la red hacia un servidor central, Hadoop **mueve el código (Map)** hacia los nodos worker donde ya viven los bloques."
            },
        ],
        "quiz": {
            "question": "En un cluster Hadoop con HDFS, ¿por qué se guarda cada bloque con un factor de replicación de 3 en distintos nodos worker?",
            "options": [
                "Para garantizar redundancia y tolerancia a fallos si algún nodo worker se cae",
                "Porque el nodo maestro solo puede leer archivos triplicados",
                "Para comprimir los datos y ocupar menos disco",
            ],
            "answer": 0,
            "explanation": "La redundancia (replicación en varios DataNodes) permite que el cluster siga funcionando y recupere copias si un servidor worker falla.",
        },
        "task": "Audita la redundancia del cluster HDFS (`nodos_cluster` y `bloques_hdfs`): obtén los bloques sub-replicados que tienen menos de 3 réplicas en nodos `worker` con estado `'activo'`.",
        "requirements": [
            "Cruza `bloques_hdfs` con `nodos_cluster` filtrando solo nodos con `rol = 'worker'` y `estado = 'activo'`.",
            "Agrupa por `bloque_id` y cuenta las réplicas activas como `replicas_activas`.",
            "Quédate con los bloques que tengan `replicas_activas < 3` y ordena por `bloque_id ASC`.",
        ],
        "starter_code": '''-- Audita qué bloques HDFS han perdido redundancia (< 3 réplicas en workers activos)
SELECT b.bloque_id,
       COUNT(*) AS replicas_activas
FROM bloques_hdfs b
-- Completa el JOIN con nodos_cluster, WHERE, GROUP BY, HAVING y ORDER BY
;
''',
        "hints": [
            "Usa `JOIN nodos_cluster n ON n.nodo_id = b.nodo_id WHERE n.rol = 'worker' AND n.estado = 'activo'`.",
            "Añade `GROUP BY b.bloque_id HAVING COUNT(DISTINCT b.nodo_id) < 3 ORDER BY b.bloque_id ASC`.",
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
        "sandbox_sqlite": {"cluster.db": BIG_DATA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas esperadas: bloque_id y replicas_activas", [c.lower() for c in cols] == ["bloque_id", "replicas_activas"], f"Columnas: {cols}")
check("Detecta exactamente blk_002 (2 réplicas) y blk_003 (1 réplica)", rows == [("blk_002", 2), ("blk_003", 1)], f"Obtenido: {rows}")
''',
    },
    # =========================================================================
    # LECCIÓN 14: ANALÍTICO VS TRANSACCIONAL (OLTP, OLAP, ETL, DW/DL/DM)
    # =========================================================================
    {
        "id": "sql-14-oltp-olap-etl",
        "index": 14,
        "module": "Ampliación de Bases de Datos",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "OLTP vs OLAP, ETL, Data Warehouse, Data Lake y Data Mart",
        "summary": "Distingue sistemas transaccionales y analíticos, el flujo ETL, las diferencias entre Data Lake/Warehouse/Mart y los tipos de datos.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Una base de datos optimizada para cobrar pedidos al segundo no rinde igual para analizar cinco años de ventas. Por eso se separan dos mundos: **OLTP** (transaccional) y **OLAP** (analítico)."
            },
            {
                "type": "table",
                "headers": ["Característica", "OLTP (Transaccional)", "OLAP (Analítico)"],
                "rows": [
                    ["Objetivo", "Operativa diaria (comprar, reservar, transferir)", "Análisis histórico y toma de decisiones"],
                    ["Consultas típicas", "Muchas INSERT/UPDATE/DELETE cortas y rápidas", "Pocas SELECT masivas con SUM, AVG, GROUP BY"],
                    ["Modelo de datos", "Normalizado (evitar duplicados)", "Desnormalizado (Estrella / Copo de nieve)"],
                    ["Horizonte temporal", "Datos actuales / recientes", "Histórico de meses o años"],
                ],
            },
            {
                "type": "p",
                "text": "Para mover datos desde los sistemas OLTP y fuentes externas al entorno analítico se ejecuta un proceso **ETL** (*Extract, Transform, Load*): **Extrae** datos en bruto, los **Transforma** (limpieza, formatos, deduplicación, reglas de negocio) y los **Carga** en el destino."
            },
            {
                "type": "table",
                "headers": ["Repositorio", "Qué guarda y cómo", "Cuándo se usa"],
                "rows": [
                    ["Data Lake", "Datos en bruto tal cual llegan (estructurados, semi y no estructurados). Schema-on-read", "Big Data, ciencia de datos, machine learning y archivo masivo barato"],
                    ["Data Warehouse", "Datos limpios, integrados, estructurados e históricos de toda la empresa. Schema-on-write", "Reporting corporativo, BI y consultas OLAP fiables"],
                    ["Data Mart", "Subconjunto temático del Data Warehouse (ej. solo Ventas o solo Finanzas)", "Acceso rápido y seguro para un departamento concreto"],
                ],
            },
            {
                "type": "table",
                "headers": ["Tipo de dato", "Definición", "Ejemplos"],
                "rows": [
                    ["Estructurados", "Esquema rígido en filas y columnas", "Tablas SQL, hojas de cálculo limpias"],
                    ["Semi-estructurados", "No tienen tabla fija, pero sí etiquetas o claves que organizan el dato", "JSON, XML, YAML, logs de servidor"],
                    ["No estructurados", "Sin esquema interno predefinido", "Imágenes, vídeos, audios, PDFs, correos de texto libre"],
                ],
            },
            {
                "type": "tip",
                "text": "En la variante moderna **ELT** (muy común en la nube), primero se cargan los datos brutos en el Data Lake/Warehouse y después se transforman dentro con SQL."
            },
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia principal entre un Data Warehouse y un Data Mart?",
            "options": [
                "El Data Warehouse guarda solo imágenes y el Data Mart solo tablas SQL",
                "El Data Warehouse integra datos históricos de toda la organización; un Data Mart es un subconjunto enfocado en un área o departamento",
                "El Data Mart es un sistema OLTP y el Data Warehouse es un archivo CSV",
            ],
            "answer": 1,
            "explanation": "Un Data Mart recorta y prepara una parte temática del Data Warehouse (por ejemplo, Ventas o Marketing) para consultas departamentales más rápidas.",
        },
        "task": "Simula un proceso **ETL** completo: transforma y carga en `dw_ventas` los registros válidos y únicos de `staging_ventas_raw`, y luego consulta el **Data Mart** de ventas totales por ciudad.",
        "requirements": [
            "Inserta en `dw_ventas (id_transaccion, ciudad, importe)` los registros `DISTINCT` de `staging_ventas_raw` que cumplan `estado = 'OK'` y `importe > 0`.",
            "En la transformación, limpia espacios y pasa `ciudad` a mayúsculas con `UPPER(TRIM(ciudad))`.",
            "Como sentencia final, lanza un `SELECT` sobre `dw_ventas` que devuelva `ciudad` y `ROUND(SUM(importe), 2) AS total_ventas` agrupado por `ciudad` y ordenado por `total_ventas DESC`.",
        ],
        "starter_code": '''-- 1. TRANSFORM + LOAD: limpia staging_ventas_raw y carga en dw_ventas
INSERT INTO dw_ventas (id_transaccion, ciudad, importe)
SELECT -- completa la transformación (DISTINCT, UPPER(TRIM(...)), WHERE...)
FROM staging_ventas_raw;

-- 2. DATA MART (OLAP): total de ventas por ciudad ordenado de mayor a menor
SELECT ciudad,
       ROUND(SUM(importe), 2) AS total_ventas
FROM dw_ventas
GROUP BY ciudad
ORDER BY total_ventas DESC;
''',
        "hints": [
            "Usa `SELECT DISTINCT id_transaccion, UPPER(TRIM(ciudad)), importe FROM staging_ventas_raw WHERE estado = 'OK' AND importe > 0`.",
            "Recuerda que los registros duplicados (1001), cancelados (1004) o con importe negativo (1003) deben quedar fuera de `dw_ventas`.",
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
ORDER BY total_ventas DESC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"etl_staging.db": ETL_SQL},
        "api_endpoints": [],
        "tests_code": r'''
cnt = query("SELECT COUNT(*) FROM dw_ventas")[0][0]
check("dw_ventas contiene exactamente 4 transacciones válidas y sin duplicados", cnt == 4, f"Filas en dw_ventas: {cnt}")
cities = [r[0] for r in query("SELECT DISTINCT ciudad FROM dw_ventas ORDER BY ciudad")]
check("Las ciudades están normalizadas en mayúsculas y sin espacios", cities == ["MADRID", "SEVILLA", "VALENCIA"], f"Ciudades: {cities}")
check("El Data Mart final agrupa por ciudad y ordena por total_ventas DESC",
    rows == [("SEVILLA", 150.0), ("VALENCIA", 150.0), ("MADRID", 120.0)] or
    rows == [("VALENCIA", 150.0), ("SEVILLA", 150.0), ("MADRID", 120.0)],
    f"Resultado final: {rows}")
''',
    },
    # =========================================================================
    # LECCIÓN 15: NORMALIZACIÓN VS DESNORMALIZACIÓN
    # =========================================================================
    {
        "id": "sql-15-normalizacion-estrella",
        "index": 15,
        "module": "Ampliación de Bases de Datos",
        "level": "Intermedio",
        "duration": "10 min",
        "title": "Normalización vs Desnormalización: Estrella, Copo de Nieve, Hechos y Dimensiones",
        "summary": "Aprende a normalizar tablas con PK/FK y compáralo con modelos analíticos (Estrella, Copo de nieve, Tabla ancha), Hechos, Dimensiones, Cardinalidad y Granularidad.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "**Normalizar** consiste en dividir los datos en tablas relacionadas mediante **PK** (*Primary Key*, identificador único de cada fila) y **FK** (*Foreign Key*, referencia a la PK de otra tabla) para eliminar redundancia y anomalías de actualización. Es el estándar en **OLTP** (1FN, 2FN, 3FN)."
            },
            {
                "type": "p",
                "text": "**Desnormalizar** hace lo contrario de forma controlada: agrupa columnas para reducir el número de `JOIN` y acelerar consultas masivas en **OLAP / BI**."
            },
            {
                "type": "table",
                "headers": ["Modelo", "Estructura", "Ventaja / Trade-off"],
                "rows": [
                    ["Relacional normalizado (3FN)", "Muchas tablas pequeñas sin datos repetidos (PK/FK)", "Máxima integridad y escrituras rápidas (OLTP); muchos JOIN al analizar"],
                    ["Modelo en Estrella (Star)", "1 tabla central de Hechos + tablas de Dimensiones planas a su alrededor", "Consultas BI muy simples y rápidas; algo de redundancia en dimensiones"],
                    ["Modelo en Copo de Nieve (Snowflake)", "Como Estrella, pero las dimensiones se normalizan en sub-dimensiones (ej. Producto → Categoría)", "Menos redundancia que Estrella, pero exige más JOIN"],
                    ["Tabla «ancha» (One Big Table)", "Todo desnormalizado en una única tabla plana con decenas de columnas", "Cero JOIN (muy rápida en motores columnares); alta redundancia y mantenimiento costoso"],
                ],
            },
            {
                "type": "table",
                "headers": ["Concepto clave", "Explicación práctica"],
                "rows": [
                    ["Tabla de Hechos (Fact)", "Registra eventos cuantitativos/medibles (ventas, envíos, clics) + claves foráneas (FK) a las dimensiones"],
                    ["Tabla de Dimensiones (Dim)", "Describe el contexto de los hechos: quién (Cliente), qué (Producto), cuándo (Tiempo), dónde (Tienda)"],
                    ["Relación Hechos ↔ Dimensiones", "Siempre **N:1** (muchos hechos apuntan a 1 fila de cada dimensión; desde la dimensión es **1:N**)"],
                    ["Cardinalidad", "Proporción de enlace entre tablas (1:1, 1:N, N:M) o número de valores únicos de una columna (alta vs baja cardinalidad)"],
                    ["Granularidad", "Nivel mínimo de detalle de cada fila de la tabla de hechos (ej. «1 fila = 1 línea de ticket» es más granular que «1 fila = total mensual»)"],
                ],
            },
            {
                "type": "warn",
                "text": "Define siempre la **granularidad** de tu tabla de hechos antes de diseñarla: si mezclas filas diarias con filas mensuales en la misma tabla de hechos, cualquier `SUM()` dará totales falsos."
            },
        ],
        "quiz": {
            "question": "En un modelo en estrella, ¿qué tipo de relación existe entre la tabla de Hechos y una tabla de Dimensión (por ejemplo `hechos_ventas` → `dim_productos`)?",
            "options": [
                "1:1 (cada producto solo puede venderse una vez en toda la historia)",
                "N:1 (muchas filas de hechos apuntan mediante FK a una misma fila de la dimensión)",
                "N:M sin tabla intermedia",
            ],
            "answer": 1,
            "explanation": "Un mismo producto (1 fila en `dim_productos`) puede aparecer en miles de filas de `hechos_ventas` (N filas con FK `producto_id`).",
        },
        "task": "Normaliza la tabla plana `ventas_planas` en un **modelo en estrella** creando `dim_clientes`, `dim_productos` y `hechos_ventas` (con PK y FK), puebla las 3 tablas sin duplicar dimensiones y consulta los ingresos por categoría.",
        "requirements": [
            "Crea `dim_clientes (cliente_id INTEGER PRIMARY KEY, cliente_nombre TEXT NOT NULL, cliente_ciudad TEXT NOT NULL)` y cárgalo con `SELECT DISTINCT` desde `ventas_planas`.",
            "Crea `dim_productos (producto_id INTEGER PRIMARY KEY, producto_nombre TEXT NOT NULL, categoria TEXT NOT NULL)` y cárgalo con `SELECT DISTINCT` desde `ventas_planas`.",
            "Crea `hechos_ventas (venta_id INTEGER PRIMARY KEY, fecha TEXT NOT NULL, cliente_id INTEGER NOT NULL REFERENCES dim_clientes(cliente_id), producto_id INTEGER NOT NULL REFERENCES dim_productos(producto_id), unidades INTEGER NOT NULL, importe REAL NOT NULL)` y cárgalo desde `ventas_planas`.",
            "Como sentencia final, cruza `hechos_ventas` con `dim_productos` para obtener `categoria` y `ROUND(SUM(h.importe), 2) AS total_ingresos` ordenado por `total_ingresos DESC`.",
        ],
        "starter_code": '''-- 1. Crea y carga las tablas de Dimensiones (PK única, sin duplicados)
CREATE TABLE dim_clientes (
    cliente_id INTEGER PRIMARY KEY,
    cliente_nombre TEXT NOT NULL,
    cliente_ciudad TEXT NOT NULL
);

CREATE TABLE dim_productos (
    producto_id INTEGER PRIMARY KEY,
    producto_nombre TEXT NOT NULL,
    categoria TEXT NOT NULL
);

-- 2. Crea la tabla de Hechos con FK hacia ambas dimensiones
CREATE TABLE hechos_ventas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL REFERENCES dim_clientes(cliente_id),
    producto_id INTEGER NOT NULL REFERENCES dim_productos(producto_id),
    unidades INTEGER NOT NULL,
    importe REAL NOT NULL
);

-- 3. Inserta los datos desde ventas_planas (usa SELECT DISTINCT en dimensiones)

-- 4. Consulta analítica del modelo en estrella: ingresos por categoría
''',
        "hints": [
            "Carga `dim_clientes` con `INSERT INTO dim_clientes SELECT DISTINCT cliente_id, cliente_nombre, cliente_ciudad FROM ventas_planas;` y haz lo equivalente para `dim_productos`.",
            "Carga `hechos_ventas` con `INSERT INTO hechos_ventas SELECT venta_id, fecha, cliente_id, producto_id, unidades, importe FROM ventas_planas;` y cruza `hechos_ventas h JOIN dim_productos p ON p.producto_id = h.producto_id`.",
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
        "sandbox_sqlite": {"normalizar.db": NORMALIZAR_SQL},
        "api_endpoints": [],
        "tests_code": r'''
dc = query("SELECT COUNT(*) FROM dim_clientes")[0][0]
dp = query("SELECT COUNT(*) FROM dim_productos")[0][0]
hv = query("SELECT COUNT(*) FROM hechos_ventas")[0][0]
fks = query("PRAGMA foreign_key_list(hechos_ventas)")
fk_tables = {r[2] for r in fks}
check("dim_clientes tiene 2 clientes únicos y dim_productos 3 productos únicos", dc == 2 and dp == 3, f"dim_clientes={dc}, dim_productos={dp}")
check("hechos_ventas tiene las 5 filas (granularidad = 1 venta) y FKs hacia ambas dimensiones", hv == 5 and fk_tables == {"dim_clientes", "dim_productos"}, f"hechos={hv}, FKs={fk_tables}")
check("La consulta en estrella calcula Monitores (870.0) y Periféricos (245.0)", rows == [("Monitores", 870.0), ("Periféricos", 245.0)], f"Obtenido: {rows}")
''',
    },
    # =========================================================================
    # LECCIÓN 16: BUSINESS INTELLIGENCE
    # =========================================================================
    {
        "id": "sql-16-business-intelligence-kpi",
        "index": 16,
        "module": "Ampliación de Bases de Datos",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "Business Intelligence: Medida, Indicador, KPI, Dashboard, Null/Blank/Zero y Forecast",
        "summary": "Diferencia medida, indicador y KPI, interpreta N/D vs N/A, evita trampas de NULL/blank/zero y plantea hipótesis y previsiones (forecast).",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "**Business Intelligence (BI)** convierte datos históricos en decisiones mediante métricas claras y **cuadros de mando (dashboards)**. Es fundamental no confundir tres niveles de métrica:"
            },
            {
                "type": "table",
                "headers": ["Concepto BI", "Definición", "Ejemplo"],
                "rows": [
                    ["Medida", "Valor numérico bruto sin contexto ni meta", "Ingresos = 12.800 €, Pedidos = 160"],
                    ["Indicador", "Relación o cálculo que aporta contexto comparativo", "Ticket medio = Ingresos / Pedidos = 80 €; Conversión = 4%"],
                    ["KPI (Key Performance Indicator)", "Indicador clave ligado a un objetivo estratégico con meta y umbral", "Superar 12.000 € de ingresos mensuales en canal Web (106,7% → Cumplido)"],
                    ["Cuadro de mando (Dashboard)", "Panel visual que agrupa KPIs y tendencias para monitorizar el negocio de un vistazo", "Dashboard de dirección con ventas, margen, retención y alertas"],
                ],
            },
            {
                "type": "table",
                "headers": ["Valor especial", "Significado exacto", "Impacto en SQL / BI"],
                "rows": [
                    ["N/D (No Disponible)", "El dato debería existir pero falta o no puede calcularse (ej. dividir entre 0)", "Se etiqueta explícitamente para no mostrar errores ni falsos ceros"],
                    ["N/A (No Aplica)", "El campo no tiene sentido para ese registro (ej. fecha de baja de cliente activo)", "No es un error ni un dato perdido"],
                    ["NULL", "Ausencia desconocida de valor", "`AVG()` y `COUNT(col)` lo **ignoran** correctamente"],
                    ["Blank (`''` / `'   '`)", "Texto vacío; NO es NULL", "Hay que convertirlo a NULL con `NULLIF(TRIM(col), '')` antes de agregar"],
                    ["Zero (`0`)", "Valor numérico real igual a cero", "`AVG()` **SÍ lo incluye** y baja la media; nunca sustituyas un NULL por 0 sin motivo"],
                ],
            },
            {
                "type": "p",
                "text": "Por último, el BI maduro no solo mira al pasado: formula **Hipótesis** comprobables (*«Si simplificamos el registro, la conversión subirá un 10%»*, validadas con experimentos/datos) y construye **Previsiones (Forecast)** proyectando ventas o demanda futura a partir de series históricas, tendencias o medias móviles."
            },
            {
                "type": "tip",
                "text": "En SQLite, dividir entre `0` devuelve `NULL` o falla en otros motores. Usa `CASE WHEN pedidos = 0 THEN 'N/D' ELSE ... END` para presentar KPIs limpios en tu dashboard."
            },
        ],
        "quiz": {
            "question": "Si una tabla de encuestas (puntuación 0 a 5) guarda cadenas vacías `''` cuando el usuario NO contestó y `'0'` cuando dio la peor nota, ¿qué debes hacer antes de calcular `AVG()`?",
            "options": [
                "Sustituir todos los `''` y `NULL` por `0`",
                "Convertir los blancos (`''` / espacios) en `NULL` con `NULLIF(TRIM(nota), '')` y mantener los `'0'` reales",
                "Eliminar todas las filas donde la nota sea `'0'`",
            ],
            "answer": 1,
            "explanation": "Los blancos representan ausencia de respuesta (NULL, ignorado por AVG), mientras que 0 es una valoración real que sí debe contar en la media.",
        },
        "task": "Construye la consulta de un **Cuadro de mando (Dashboard)** sobre `canales_mes` que calcule el **Indicador** `ticket_medio` (mostrando `'N/D'` si `pedidos = 0`), el estado del **KPI** (`'CUMPLIDO'` si `ingresos >= objetivo_ingresos`, si no `'BAJO OBJETIVO'`) y un **Forecast** (+10% de crecimiento proyectado sobre `ingresos`).",
        "requirements": [
            "Devuelve exactamente las columnas: `canal`, `ticket_medio`, `estado_kpi`, `forecast_prox_mes`.",
            "`ticket_medio`: si `pedidos = 0` devuelve `'N/D'`; si no, `ROUND(ingresos * 1.0 / pedidos, 2)`.",
            "`estado_kpi`: `'CUMPLIDO'` cuando `ingresos >= objetivo_ingresos`, en caso contrario `'BAJO OBJETIVO'`.",
            "`forecast_prox_mes`: `ROUND(ingresos * 1.10, 2)` (previsión de +10%). Ordena por `ingresos DESC`.",
        ],
        "starter_code": '''-- Consulta de Dashboard BI: Indicador (con N/D), KPI y Forecast (+10%)
SELECT canal,
       CASE
           WHEN pedidos = 0 THEN 'N/D'
           ELSE 0
       END AS ticket_medio,
       '' AS estado_kpi,
       0 AS forecast_prox_mes
FROM canales_mes
ORDER BY ingresos DESC;
''',
        "hints": [
            "En `ticket_medio`: `CASE WHEN pedidos = 0 THEN 'N/D' ELSE ROUND(ingresos * 1.0 / pedidos, 2) END`.",
            "En `estado_kpi`: `CASE WHEN ingresos >= objetivo_ingresos THEN 'CUMPLIDO' ELSE 'BAJO OBJETIVO' END`, y en `forecast_prox_mes`: `ROUND(ingresos * 1.10, 2)`.",
        ],
        "solution": '''SELECT canal,
       CASE
           WHEN pedidos = 0 THEN 'N/D'
           ELSE ROUND(ingresos * 1.0 / pedidos, 2)
       END AS ticket_medio,
       CASE
           WHEN ingresos >= objetivo_ingresos THEN 'CUMPLIDO'
           ELSE 'BAJO OBJETIVO'
       END AS estado_kpi,
       ROUND(ingresos * 1.10, 2) AS forecast_prox_mes
FROM canales_mes
ORDER BY ingresos DESC;
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bi_metricas.db": BI_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas del dashboard correctas", [c.lower() for c in cols] == ["canal", "ticket_medio", "estado_kpi", "forecast_prox_mes"], f"Columnas: {cols}")
expected = [
    ("Web", 80.0, "CUMPLIDO", 14080.0),
    ("App", 76.0, "BAJO OBJETIVO", 10450.0),
    ("Tienda", "N/D", "BAJO OBJETIVO", 0.0),
]
check("Calcula ticket_medio (con N/D si pedidos=0), estado_kpi y forecast +10%", rows == expected, f"Obtenido: {rows}")
''',
    },
]
