"""Curso interactivo de SQL con SQLite 3 real (12 lecciones en 4 módulos).

Practica consultas reales contra una base relacional completa (clientes,
productos, pedidos, detalle_pedidos): SELECT, WHERE, ORDER BY, agregaciones,
GROUP BY, HAVING, INNER/LEFT JOIN, subconsultas, CTE WITH, DML y DDL.
"""

from __future__ import annotations

from courses.sql_ampliacion_lessons import AMPLIACION_LESSONS, AMPLIACION_MODULE
from courses.sql_runner import render_sqlite_sql_preview

SQL_DEMO_CODE = r'''SELECT c.nombre,
       COUNT(p.id) AS pedidos,
       ROUND(SUM(p.total), 2) AS gasto
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
WHERE p.pagado = 1
GROUP BY c.id
ORDER BY gasto DESC;'''

TIENDA_SQL = """
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    vip INTEGER NOT NULL DEFAULT 0,
    alta TEXT NOT NULL
);
INSERT INTO clientes VALUES
    (1, 'Elena Ruiz', 'Madrid', 1, '2025-02-10'),
    (2, 'Carlos Vega', 'Sevilla', 0, '2025-05-14'),
    (3, 'Marta Soler', 'Valencia', 1, '2025-07-22'),
    (4, 'David Gil', 'Madrid', 0, '2026-01-09'),
    (5, 'Lucía Mora', 'Bilbao', 0, '2026-03-18');

CREATE TABLE productos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL
);
INSERT INTO productos VALUES
    (1, 'Teclado Mecánico', 'perifericos', 69.00, 14),
    (2, 'Monitor 27 UHD', 'monitores', 299.00, 6),
    (3, 'Ratón Inalámbrico', 'perifericos', 39.50, 22),
    (4, 'Hub USB-C 7en1', 'accesorios', 34.00, 0),
    (5, 'Auriculares Studio', 'audio', 129.00, 9),
    (6, 'Soporte Portátil', 'accesorios', 24.50, 18);

CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes(id),
    fecha TEXT NOT NULL,
    total REAL NOT NULL,
    pagado INTEGER NOT NULL
);
INSERT INTO pedidos VALUES
    (101, 1, '2026-10-05', 368.00, 1),
    (102, 2, '2026-10-12', 63.50, 1),
    (103, 1, '2026-11-02', 129.00, 1),
    (104, 3, '2026-11-14', 299.00, 0),
    (105, 4, '2026-11-28', 69.00, 1),
    (106, 3, '2026-12-01', 168.50, 1);
"""

MODULES = [
    {
        "name": "Consultas y filtros",
        "accent": "teal",
        "description": "SELECT, alias, DISTINCT, ORDER BY, LIMIT y filtros con WHERE, IN, BETWEEN y LIKE.",
    },
    {
        "name": "Agregaciones y grupos",
        "accent": "cobalt",
        "description": "COUNT, SUM, AVG, MIN/MAX, agrupaciones con GROUP BY y filtros de grupo con HAVING.",
    },
    {
        "name": "JOIN, subconsultas y CTE",
        "accent": "indigo",
        "description": "Cruces INNER JOIN, LEFT JOIN para detectar ausencias, subconsultas y tablas CTE con WITH.",
    },
    {
        "name": "DML, tablas y proyecto",
        "accent": "ochre",
        "description": "INSERT, UPDATE, DELETE seguros, CREATE TABLE con restricciones y consulta analítica final.",
    },
]

LESSONS = [
    {
        "id": "sql-01-select-order",
        "index": 1,
        "module": "Consultas y filtros",
        "level": "Básico",
        "duration": "5 min",
        "title": "SELECT, alias, ORDER BY y LIMIT",
        "summary": "Elige columnas exactas, ordénalas de mayor a menor y limita el número de resultados.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En SQL los datos viven en **tablas** formadas por filas (registros) y columnas (campos). Con `SELECT` eliges qué columnas quieres ver y con `FROM` indicas la tabla. Evita `SELECT *` cuando no necesites todo: pedir solo las columnas exactas hace la consulta más clara y rápida."
            },
            {
                "type": "p",
                "text": "Las cláusulas deben ir siempre en orden fijo: `SELECT` -> `FROM` -> `ORDER BY` -> `LIMIT`. Puedes renombrar cualquier columna en el resultado con `AS`, ordenar de mayor a menor con `DESC` (o `ASC` de menor a mayor) y quedarte con las primeras filas con `LIMIT`."
            },
            {
                "type": "table",
                "headers": ["Cláusula", "Qué hace", "Ejemplo"],
                "rows": [
                    ["SELECT col1, col2", "Elige las columnas exactas que aparecerán en el resultado", "SELECT nombre, precio"],
                    ["AS alias", "Renombra una columna solo para la salida de la consulta", "precio AS precio_eur"],
                    ["FROM tabla", "Indica de qué tabla se leen las filas", "FROM productos"],
                    ["ORDER BY col DESC", "Ordena los resultados (ASC ascendente, DESC descendente)", "ORDER BY precio DESC"],
                    ["LIMIT N", "Recorta el resultado a las N primeras filas", "LIMIT 3"],
                ]
            },
            {
                "type": "code",
                "label": "Top 3 productos más caros",
                "code": r'''-- 1. Elegimos solo las columnas que queremos mostrar
SELECT nombre, precio
-- 2. Indicamos la tabla origen
FROM productos
-- 3. Ordenamos del precio más alto al más bajo
ORDER BY precio DESC
-- 4. Nos quedamos solo con los 3 primeros
LIMIT 3;'''
            },
            {
                "type": "tip",
                "text": "Abre la pestaña «Archivos y API» para ver las tablas y filas iniciales de `tienda.db` antes de escribir tu consulta."
            }
        ],
        "quiz": {
            "question": "¿En qué orden deben aparecer estas cláusulas en una consulta SQL estándar?",
            "options": [
                "SELECT -> LIMIT -> FROM -> ORDER BY",
                "SELECT -> FROM -> ORDER BY -> LIMIT",
                "FROM -> SELECT -> ORDER BY -> LIMIT"
            ],
            "answer": 1,
            "explanation": "La sintaxis estándar coloca siempre `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` y `LIMIT`."
        },
        "task": "Devuelve los 3 productos más caros mostrando exactamente las columnas `nombre` y `precio`, ordenados por `precio DESC`.",
        "requirements": [
            "Columnas exactas: `nombre`, `precio`.",
            "Ordenados por `precio DESC` y limitados a 3 filas (`LIMIT 3`)."
        ],
        "starter_code": r'''-- Muestra nombre y precio de los 3 productos más caros
SELECT nombre, precio
FROM productos;
''',
        "hints": [
            "Añade `ORDER BY precio DESC` después de `FROM productos`.",
            "Añade `LIMIT 3;` al final."
        ],
        "solution": r'''SELECT nombre, precio
FROM productos
ORDER BY precio DESC
LIMIT 3;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Devuelve columnas nombre y precio", [c.lower() for c in cols] == ["nombre", "precio"], f"Columnas: {cols}")
check("Devuelve exactamente 3 filas", len(rows) == 3, f"Obtenidas {len(rows)} filas")
check("Top 3 correcto: Monitor 27 UHD (299), Auriculares Studio (129), Teclado Mecánico (69)",
    rows == [("Monitor 27 UHD", 299.0), ("Auriculares Studio", 129.0), ("Teclado Mecánico", 69.0)],
    f"Filas: {rows}")
'''
    },
    {
        "id": "sql-02-where-and-or",
        "index": 2,
        "module": "Consultas y filtros",
        "level": "Básico",
        "duration": "6 min",
        "title": "Filtros con WHERE, AND, OR y paréntesis",
        "summary": "Filtra filas por precio, stock y categoría combinando condiciones lógicas sin errores de precedencia.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "`WHERE` va justo después de `FROM` y filtra las filas antes de ordenarlas: solo pasan las que cumplen la condición. Puedes comparar números, fechas o textos con `=`, `!=`, `<`, `<=`, `>` y `>=`."
            },
            {
                "type": "p",
                "text": "Para combinar varias condiciones usa `AND` (deben cumplirse todas) y `OR` (basta con que se cumpla una). Como `AND` tiene prioridad sobre `OR`, siempre que mezcles ambos pon paréntesis para dejar claro qué va junto."
            },
            {
                "type": "table",
                "headers": ["Operador", "Qué hace", "Ejemplo"],
                "rows": [
                    ["WHERE", "Filtra filas antes de ordenar o limitar", "WHERE stock > 0"],
                    ["=, !=, <, <=, >, >=", "Comparan valores numéricos, textos o fechas", "precio <= 100"],
                    ["AND", "Exige que se cumplan ambas condiciones a la vez", "stock > 0 AND precio <= 100"],
                    ["OR", "Deja pasar la fila si se cumple al menos una condición", "categoria = 'audio' OR precio < 40"],
                    ["( ... )", "Agrupa condiciones para controlar la prioridad de AND y OR", "stock > 0 AND (categoria = 'audio' OR categoria = 'perifericos')"],
                ]
            },
            {
                "type": "code",
                "label": "Filtrar por categoría y stock disponible",
                "code": r'''SELECT nombre, precio, stock
FROM productos
-- Primero exige stock positivo y, además, una de las dos categorías
WHERE stock > 0
  AND (categoria = 'perifericos' OR categoria = 'audio')
-- Ordena de menor a mayor precio (ASC es el valor por defecto)
ORDER BY precio ASC;'''
            },
            {
                "type": "warn",
                "text": "En SQL los textos van siempre entre comillas simples (`'Madrid'`), nunca dobles, y los números se escriben sin comillas."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene poner paréntesis al mezclar `AND` y `OR` en un `WHERE`?",
            "options": [
                "Porque SQLite prohíbe usar `OR` sin paréntesis",
                "Porque `AND` se evalúa antes que `OR` y puede cambiar por completo el filtro",
                "Para acelerar el índice primario"
            ],
            "answer": 1,
            "explanation": "`A AND B OR C` se interpreta como `(A AND B) OR C`, no como `A AND (B OR C)`."
        },
        "task": "Devuelve `nombre` y `precio` de los productos con `stock > 0` y `precio <= 100`, ordenados por `precio ASC`.",
        "requirements": [
            "Columnas: `nombre`, `precio`.",
            "Condición: `stock > 0 AND precio <= 100`.",
            "Ordenados por `precio ASC`."
        ],
        "starter_code": r'''-- Productos con stock > 0 y precio <= 100 ordenados de menor a mayor precio
SELECT nombre, precio
FROM productos;
''',
        "hints": [
            "Añade `WHERE stock > 0 AND precio <= 100`.",
            "Ordena con `ORDER BY precio ASC;`."
        ],
        "solution": r'''SELECT nombre, precio
FROM productos
WHERE stock > 0 AND precio <= 100
ORDER BY precio ASC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas nombre y precio", [c.lower() for c in cols] == ["nombre", "precio"], f"Columnas: {cols}")
check("Excluye Hub USB-C (stock 0) y >100, ordenados por precio ASC",
    rows == [("Soporte Portátil", 24.5), ("Ratón Inalámbrico", 39.5), ("Teclado Mecánico", 69.0)],
    f"Filas: {rows}")
'''
    },
    {
        "id": "sql-03-in-between-like",
        "index": 3,
        "module": "Consultas y filtros",
        "level": "Básico",
        "duration": "6 min",
        "title": "IN, BETWEEN, LIKE y DISTINCT",
        "summary": "Simplifica filtros múltiples con `IN`, rangos inclusivos con `BETWEEN`, patrones `%` con `LIKE` y valores únicos.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Cuando tienes que comprobar varios valores posibles o rangos, encadenar muchos `OR` y `>=` ensucia la consulta. SQL ofrece atajos mucho más legibles: `IN` para listas de valores, `BETWEEN` para rangos inclusivos y `LIKE` para buscar patrones de texto."
            },
            {
                "type": "p",
                "text": "Además, si una columna repite valores (como la ciudad de varios clientes) y solo quieres ver cada valor una vez, coloca `DISTINCT` justo después de `SELECT`."
            },
            {
                "type": "table",
                "headers": ["Cláusula", "Qué hace", "Ejemplo"],
                "rows": [
                    ["IN (a, b, ...)", "Comprueba si el valor coincide con alguno de la lista", "ciudad IN ('Madrid', 'Valencia')"],
                    ["BETWEEN a AND b", "Filtra un rango inclusivo (>= a y <= b); sirve para números y fechas ISO", "alta BETWEEN '2025-01-01' AND '2025-12-31'"],
                    ["LIKE 'patron'", "Busca texto con comodines: % (cualquier texto) y _ (1 carácter)", "nombre LIKE '%USB%'"],
                    ["SELECT DISTINCT", "Elimina filas repetidas en el resultado", "SELECT DISTINCT ciudad FROM clientes"],
                ]
            },
            {
                "type": "code",
                "label": "Uso de IN, BETWEEN y LIKE",
                "code": r'''SELECT nombre, ciudad
FROM clientes
-- Equivalente a ciudad = 'Madrid' OR ciudad = 'Bilbao'
WHERE ciudad IN ('Madrid', 'Bilbao')
  -- %a% coincide con cualquier nombre que contenga la letra 'a'
  AND nombre LIKE '%a%'
  -- Las fechas en formato 'AAAA-MM-DD' se comparan directamente con BETWEEN
  AND alta BETWEEN '2025-01-01' AND '2026-12-31'
ORDER BY nombre ASC;'''
            },
            {
                "type": "tip",
                "text": "Con `SELECT DISTINCT ciudad FROM clientes ORDER BY ciudad;` obtienes la lista de ciudades únicas ordenadas alfabéticamente."
            }
        ],
        "quiz": {
            "question": "¿Incluye `precio BETWEEN 30 AND 70` los valores exactos 30 y 70?",
            "options": [
                "No, solo 31 a 69",
                "Sí, ambos extremos son inclusivos (`>= 30 AND <= 70`)",
                "Solo incluye el 30"
            ],
            "answer": 1,
            "explanation": "`BETWEEN a AND b` siempre equivale a `>= a AND <= b`."
        },
        "task": "Devuelve `nombre` y `ciudad` de los clientes cuya ciudad esté en `('Madrid', 'Valencia')` y cuya fecha `alta` esté entre `'2025-01-01'` y `'2025-12-31'`, ordenados por `nombre ASC`.",
        "requirements": [
            "Columnas: `nombre`, `ciudad`.",
            "Filtra con `ciudad IN ('Madrid', 'Valencia')` y `alta BETWEEN '2025-01-01' AND '2025-12-31'`.",
            "Ordena por `nombre ASC`."
        ],
        "starter_code": r'''-- Clientes de Madrid o Valencia dados de alta en 2025
SELECT nombre, ciudad
FROM clientes;
''',
        "hints": [
            "Usa `WHERE ciudad IN ('Madrid', 'Valencia') AND alta BETWEEN '2025-01-01' AND '2025-12-31'`.",
            "Termina con `ORDER BY nombre ASC;`."
        ],
        "solution": r'''SELECT nombre, ciudad
FROM clientes
WHERE ciudad IN ('Madrid', 'Valencia')
  AND alta BETWEEN '2025-01-01' AND '2025-12-31'
ORDER BY nombre ASC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas nombre y ciudad", [c.lower() for c in cols] == ["nombre", "ciudad"], f"Columnas: {cols}")
check("Devuelve Elena Ruiz (Madrid) y Marta Soler (Valencia)",
    rows == [("Elena Ruiz", "Madrid"), ("Marta Soler", "Valencia")],
    f"Filas: {rows}")
'''
    },
    {
        "id": "sql-04-agregaciones",
        "index": 4,
        "module": "Agregaciones y grupos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Funciones agregadas: COUNT, SUM, AVG, ROUND",
        "summary": "Resume una tabla entera en una sola fila de métricas clave.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Las **funciones agregadas** toman muchas filas y las resumen en un único valor: cuántos pedidos hay, cuánto suman en total o cuál es el importe medio. Si no usas `GROUP BY`, la consulta devuelve siempre una sola fila con las métricas de toda la tabla (o de las filas que pasaron el `WHERE`)."
            },
            {
                "type": "p",
                "text": "Acompaña siempre estas funciones con `ROUND(valor, 2)` para evitar decimales largos y con un alias `AS` para dar un nombre limpio a cada columna calculada."
            },
            {
                "type": "table",
                "headers": ["Función", "Qué hace", "Ejemplo"],
                "rows": [
                    ["COUNT(*)", "Cuenta todas las filas, aunque alguna columna sea NULL", "COUNT(*) AS num_pedidos"],
                    ["COUNT(col)", "Cuenta solo las filas donde esa columna no es NULL", "COUNT(total) AS con_importe"],
                    ["SUM(col)", "Suma todos los valores numéricos de la columna", "SUM(total)"],
                    ["AVG(col)", "Calcula la media aritmética de la columna", "AVG(total)"],
                    ["MIN(col) / MAX(col)", "Devuelve el valor mínimo o máximo de la columna", "MAX(precio)"],
                    ["ROUND(valor, n)", "Redondea un número a n decimales", "ROUND(AVG(total), 2) AS ticket_medio"],
                ]
            },
            {
                "type": "code",
                "label": "Resumen de pedidos pagados",
                "code": r'''-- Cada función colapsa todas las filas filtradas en un único número
SELECT COUNT(*) AS num_pedidos,
       ROUND(SUM(total), 2) AS facturacion,
       ROUND(AVG(total), 2) AS ticket_medio
FROM pedidos
-- WHERE se aplica antes de contar, sumar o promediar
WHERE pagado = 1;'''
            },
            {
                "type": "tip",
                "text": "Recuerda la diferencia clave: `COUNT(*)` cuenta filas completas, mientras que `COUNT(columna)` ignora las celdas vacías (`NULL`)."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre `COUNT(*)` y `COUNT(columna)`?",
            "options": [
                "No hay ninguna diferencia",
                "`COUNT(*)` cuenta todas las filas; `COUNT(columna)` ignora los valores `NULL`",
                "`COUNT(columna)` cuenta solo valores distintos"
            ],
            "answer": 1,
            "explanation": "`COUNT(col)` omite filas donde `col IS NULL`; para valores únicos se usa `COUNT(DISTINCT col)`."
        },
        "task": "Calcula sobre los `pedidos` con `pagado = 1` una única fila con alias exactos: `num_pedidos`, `facturacion` (SUM redondeado a 2 decimales) y `ticket_medio` (AVG redondeado a 2 decimales).",
        "requirements": [
            "Filtra `WHERE pagado = 1`.",
            "Columnas exactas: `num_pedidos`, `facturacion`, `ticket_medio`."
        ],
        "starter_code": r'''-- Métricas de pedidos pagados: num_pedidos, facturacion, ticket_medio
SELECT COUNT(*) AS num_pedidos
FROM pedidos;
''',
        "hints": [
            "Añade `ROUND(SUM(total), 2) AS facturacion, ROUND(AVG(total), 2) AS ticket_medio`.",
            "No olvides `WHERE pagado = 1;`."
        ],
        "solution": r'''SELECT COUNT(*) AS num_pedidos,
       ROUND(SUM(total), 2) AS facturacion,
       ROUND(AVG(total), 2) AS ticket_medio
FROM pedidos
WHERE pagado = 1;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas exactas: num_pedidos, facturacion, ticket_medio",
    [c.lower() for c in cols] == ["num_pedidos", "facturacion", "ticket_medio"], f"Columnas: {cols}")
check("5 pedidos pagados, facturacion=798.0, ticket_medio=159.6",
    len(rows) == 1 and rows[0][0] == 5 and abs(rows[0][1] - 798.0) < 0.01 and abs(rows[0][2] - 159.6) < 0.01,
    f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-05-group-by",
        "index": 5,
        "module": "Agregaciones y grupos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Agrupar resultados con GROUP BY",
        "summary": "Calcula totales, conteos y medias por categoría o ciudad agrupando filas.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Sin `GROUP BY`, funciones como `COUNT` o `SUM` devuelven una única fila para toda la tabla. Cuando añades `GROUP BY columna`, SQL divide las filas en bloques con el mismo valor (por ejemplo, una fila por categoría o por ciudad) y calcula las métricas dentro de cada bloque por separado."
            },
            {
                "type": "p",
                "text": "Regla de oro: toda columna que pongas en `SELECT` fuera de una función agregada debe aparecer también en `GROUP BY`. Además, dentro de `SUM(...)` puedes escribir operaciones entre columnas, como `SUM(precio * stock)`."
            },
            {
                "type": "table",
                "headers": ["Cláusula / patrón", "Qué hace", "Ejemplo"],
                "rows": [
                    ["GROUP BY col", "Agrupa las filas que comparten valor en esa columna", "GROUP BY categoria"],
                    ["SUM(a * b)", "Multiplica fila a fila y suma el resultado de cada grupo", "ROUND(SUM(precio * stock), 2)"],
                    ["ORDER BY c1 DESC, c2 ASC", "Ordena por la primera columna y desempata con la segunda", "ORDER BY total_clientes DESC, ciudad ASC"],
                ]
            },
            {
                "type": "code",
                "label": "Clientes por ciudad",
                "code": r'''-- 'ciudad' está fuera de COUNT(*), así que debe ir en GROUP BY
SELECT ciudad, COUNT(*) AS total_clientes
FROM clientes
-- Forma un grupo por cada ciudad distinta
GROUP BY ciudad
-- Ordena por número de clientes y, en empate, alfabéticamente
ORDER BY total_clientes DESC, ciudad ASC;'''
            },
            {
                "type": "tip",
                "text": "Puedes usar el alias creado en el `SELECT` (como `total_clientes` o `valor_stock`) directamente en el `ORDER BY`."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si haces `SELECT categoria, COUNT(*) FROM productos` SIN `GROUP BY categoria`?",
            "options": [
                "Agrupa automáticamente por categoría",
                "Devuelve una sola fila con el conteo total (y una categoría arbitraria en SQLite / error en Postgres)",
                "Devuelve 0 filas"
            ],
            "answer": 1,
            "explanation": "Sin `GROUP BY`, las funciones agregadas colapsan toda la tabla en una única fila."
        },
        "task": "Agrupa `productos` por `categoria` devolviendo `categoria`, `num_productos` (`COUNT(*)`) y `valor_stock` (`ROUND(SUM(precio * stock), 2)`), ordenados por `valor_stock DESC`.",
        "requirements": [
            "Columnas exactas: `categoria`, `num_productos`, `valor_stock`.",
            "Agrupado por `categoria` y ordenado por `valor_stock DESC`."
        ],
        "starter_code": r'''-- Resumen de inventario por categoría
SELECT categoria
FROM productos;
''',
        "hints": [
            "Usa `COUNT(*) AS num_productos, ROUND(SUM(precio * stock), 2) AS valor_stock`.",
            "Agrupa con `GROUP BY categoria` y ordena con `ORDER BY valor_stock DESC;`."
        ],
        "solution": r'''SELECT categoria,
       COUNT(*) AS num_productos,
       ROUND(SUM(precio * stock), 2) AS valor_stock
FROM productos
GROUP BY categoria
ORDER BY valor_stock DESC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas: categoria, num_productos, valor_stock",
    [c.lower() for c in cols] == ["categoria", "num_productos", "valor_stock"], f"Columnas: {cols}")
expected = [
    ("perifericos", 2, 1835.0),
    ("monitores", 1, 1794.0),
    ("audio", 1, 1161.0),
    ("accesorios", 2, 441.0),
]
check("Totales por categoría ordenados por valor_stock DESC", rows == expected, f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-06-having",
        "index": 6,
        "module": "Agregaciones y grupos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Filtrar grupos con HAVING",
        "summary": "Entiende la diferencia entre `WHERE` (filtra filas antes de agrupar) y `HAVING` (filtra grupos ya calculados).",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Una duda muy común es cómo filtrar por el resultado de un `COUNT(*)` o un `SUM(total)`. No puedes hacerlo en `WHERE` porque `WHERE` se ejecuta antes de agrupar, cuando esos totales todavía no existen."
            },
            {
                "type": "p",
                "text": "Para filtrar grupos ya calculados existe `HAVING`, que va justo después de `GROUP BY`. El motor procesa la consulta en este orden: `WHERE` -> `GROUP BY` -> `HAVING` -> `ORDER BY`."
            },
            {
                "type": "table",
                "headers": ["Cláusula", "Cuándo actúa", "Ejemplo"],
                "rows": [
                    ["WHERE", "Antes de agrupar: descarta filas individuales", "WHERE pagado = 1"],
                    ["GROUP BY", "Forma los grupos con las filas que pasaron el WHERE", "GROUP BY cliente_id"],
                    ["HAVING", "Después de agrupar: filtra grupos por funciones agregadas", "HAVING SUM(total) >= 150"],
                    ["ORDER BY", "Al final: ordena los grupos que superaron el HAVING", "ORDER BY gasto DESC"],
                ]
            },
            {
                "type": "code",
                "label": "WHERE antes + HAVING después de GROUP BY",
                "code": r'''SELECT cliente_id, COUNT(*) AS num_pedidos, ROUND(SUM(total), 2) AS gasto
FROM pedidos
-- 1. Primero nos quedamos solo con pedidos pagados (filas individuales)
WHERE pagado = 1
-- 2. Agrupamos esos pedidos por cliente
GROUP BY cliente_id
-- 3. Descartamos los clientes cuyo gasto total no llega a 150
HAVING SUM(total) >= 150
-- 4. Ordenamos de mayor a menor gasto
ORDER BY gasto DESC;'''
            },
            {
                "type": "tip",
                "text": "Regla práctica: filtra en `WHERE` todo lo que dependa de una fila individual (como `pagado = 1`) y deja en `HAVING` solo condiciones sobre agregados (`COUNT`, `SUM`, `AVG`)."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia clave entre `WHERE` y `HAVING`?",
            "options": [
                "`WHERE` filtra filas individuales antes del `GROUP BY`; `HAVING` filtra grupos tras el `GROUP BY`",
                "`HAVING` solo funciona con `JOIN`",
                "Son sinónimos intercambiables"
            ],
            "answer": 0,
            "explanation": "El motor aplica `WHERE` -> `GROUP BY` -> `HAVING` -> `ORDER BY`."
        },
        "task": "Devuelve `cliente_id` y `gasto` (`ROUND(SUM(total), 2)`) de los clientes con pedidos `pagado = 1` cuyo gasto total sea `>= 150`, ordenados por `gasto DESC`.",
        "requirements": [
            "Columnas: `cliente_id`, `gasto`.",
            "Solo `WHERE pagado = 1`, `GROUP BY cliente_id`, `HAVING SUM(total) >= 150`, `ORDER BY gasto DESC`."
        ],
        "starter_code": r'''-- Clientes con gasto pagado >= 150
SELECT cliente_id, ROUND(SUM(total), 2) AS gasto
FROM pedidos
GROUP BY cliente_id;
''',
        "hints": [
            "Añade `WHERE pagado = 1` antes de `GROUP BY`.",
            "Añade `HAVING SUM(total) >= 150 ORDER BY gasto DESC;`."
        ],
        "solution": r'''SELECT cliente_id, ROUND(SUM(total), 2) AS gasto
FROM pedidos
WHERE pagado = 1
GROUP BY cliente_id
HAVING SUM(total) >= 150
ORDER BY gasto DESC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas cliente_id y gasto", [c.lower() for c in cols] == ["cliente_id", "gasto"], f"Columnas: {cols}")
check("Devuelve cliente 1 (497.0) y cliente 3 (168.5)",
    rows == [(1, 497.0), (3, 168.5)], f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-07-inner-join",
        "index": 7,
        "module": "JOIN, subconsultas y CTE",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Cruzar tablas con INNER JOIN",
        "summary": "Une `pedidos` con `clientes` por clave foránea `cliente_id` usando alias cortos.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En una base de datos relacional la información se reparte en varias tablas conectadas por identificadores: cada fila de `pedidos` guarda un `cliente_id` (clave foránea) que apunta al `id` de la tabla `clientes`. Para juntar columnas de ambas tablas en un solo resultado se usa `INNER JOIN` (o simplemente `JOIN`)."
            },
            {
                "type": "p",
                "text": "`INNER JOIN` devuelve únicamente las filas que tienen coincidencia en ambas tablas según la condición `ON`. Conviene dar un alias corto a cada tabla (`clientes c`, `pedidos p`) para escribir `c.nombre` o `p.id` sin ambigüedad cuando ambas tienen una columna llamada `id`."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["INNER JOIN tabla alias", "Cruza dos tablas conservando solo filas con pareja en ambas", "INNER JOIN pedidos p"],
                    ["ON condicion", "Indica qué columnas enlazan las filas de las dos tablas", "ON p.cliente_id = c.id"],
                    ["Alias de tabla (c, p)", "Acorta los nombres y evita choques entre columnas iguales (como id)", "c.nombre, COUNT(p.id)"],
                    ["JOIN + GROUP BY", "Permite contar o sumar pedidos agrupados por cada cliente", "GROUP BY c.id, c.nombre"],
                ]
            },
            {
                "type": "code",
                "label": "Pedidos pagados con nombre del cliente",
                "code": r'''-- Usamos alias p (pedidos) y c (clientes) para distinguir p.id de c.id
SELECT p.id, c.nombre, p.fecha, p.total
FROM pedidos p
-- Empareja cada pedido con el cliente cuyo id coincide con cliente_id
INNER JOIN clientes c ON c.id = p.cliente_id
WHERE p.pagado = 1
ORDER BY p.total DESC;'''
            },
            {
                "type": "warn",
                "text": "Nunca olvides la cláusula `ON`: sin ella SQL cruza cada fila con todas las de la otra tabla (producto cartesiano). Y si agrupas tras un `JOIN`, incluye `c.id, c.nombre` en el `GROUP BY`."
            }
        ],
        "quiz": {
            "question": "¿Qué filas devuelve `INNER JOIN` entre `clientes` y `pedidos`?",
            "options": [
                "Todos los clientes aunque no tengan pedidos",
                "Solo las combinaciones donde `clientes.id = pedidos.cliente_id` existe en ambas tablas",
                "Solo los clientes sin pedidos"
            ],
            "answer": 1,
            "explanation": "`INNER JOIN` descarta filas sin pareja; para conservar todos los clientes usa `LEFT JOIN`."
        },
        "task": "Devuelve `nombre` (del cliente), `num_pedidos` (`COUNT(p.id)`) y `gasto` (`ROUND(SUM(p.total), 2)`) de los pedidos `pagado = 1`, agrupado por cliente y ordenado por `gasto DESC`.",
        "requirements": [
            "Columnas exactas: `nombre`, `num_pedidos`, `gasto`.",
            "Cruza `clientes c` con `pedidos p` (`p.pagado = 1`), agrupa por `c.id` y ordena por `gasto DESC`."
        ],
        "starter_code": r'''-- Gasto pagado por nombre de cliente usando INNER JOIN
SELECT c.nombre
FROM clientes c;
''',
        "hints": [
            "Usa `INNER JOIN pedidos p ON p.cliente_id = c.id WHERE p.pagado = 1`.",
            "Agrupa con `GROUP BY c.id, c.nombre ORDER BY gasto DESC;`."
        ],
        "solution": r'''SELECT c.nombre,
       COUNT(p.id) AS num_pedidos,
       ROUND(SUM(p.total), 2) AS gasto
FROM clientes c
INNER JOIN pedidos p ON p.cliente_id = c.id
WHERE p.pagado = 1
GROUP BY c.id, c.nombre
ORDER BY gasto DESC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas: nombre, num_pedidos, gasto",
    [c.lower() for c in cols] == ["nombre", "num_pedidos", "gasto"], f"Columnas: {cols}")
expected = [
    ("Elena Ruiz", 2, 497.0),
    ("Marta Soler", 1, 168.5),
    ("David Gil", 1, 69.0),
    ("Carlos Vega", 1, 63.5),
]
check("Ranking de gasto pagado por cliente correcto", rows == expected, f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-08-left-join",
        "index": 8,
        "module": "JOIN, subconsultas y CTE",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "LEFT JOIN y COALESCE para detectar ausencias",
        "summary": "Conserva todos los clientes aunque no tengan pedidos y sustituye `NULL` por `0` con `COALESCE`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Con `INNER JOIN`, un cliente que nunca haya comprado desaparece del resultado. Si quieres conservar siempre **todas** las filas de la tabla izquierda (`FROM clientes c`), usa `LEFT JOIN`: cuando no haya coincidencia en `pedidos`, SQL rellena las columnas de la derecha con `NULL` (ausencia de valor)."
            },
            {
                "type": "p",
                "text": "Ese `NULL` es muy útil para dos cosas: detectar ausencias con `IS NULL` (nunca uses `= NULL`) o sustituir el `NULL` que devuelve `SUM(p.total)` por un `0` usando `COALESCE(SUM(p.total), 0)`."
            },
            {
                "type": "table",
                "headers": ["Cláusula / función", "Qué hace", "Ejemplo"],
                "rows": [
                    ["LEFT JOIN", "Mantiene todas las filas de la tabla izquierda; pone NULL si no hay pareja", "LEFT JOIN pedidos p ON p.cliente_id = c.id"],
                    ["IS NULL / IS NOT NULL", "Comprueba si un valor falta (en SQL = NULL siempre falla)", "WHERE p.id IS NULL"],
                    ["COALESCE(a, b)", "Devuelve el primer valor que no sea NULL (cambia NULL por 0)", "ROUND(COALESCE(SUM(p.total), 0), 2)"],
                    ["Filtro dentro de ON", "Filtra la tabla derecha sin eliminar filas sin pareja de la izquierda", "ON p.cliente_id = c.id AND p.pagado = 1"],
                ]
            },
            {
                "type": "code",
                "label": "Todos los clientes con su total (0 si no compraron)",
                "code": r'''SELECT c.nombre,
       -- COUNT(p.id) ignora NULL y devuelve 0 si el cliente no tiene pedidos
       COUNT(p.id) AS num_pedidos,
       -- COALESCE convierte el NULL de SUM() en 0 antes de redondear
       ROUND(COALESCE(SUM(p.total), 0), 2) AS gasto
FROM clientes c
-- El filtro p.pagado = 1 va en ON para no perder clientes sin pedidos
LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1
GROUP BY c.id, c.nombre
ORDER BY gasto DESC, c.nombre ASC;'''
            },
            {
                "type": "warn",
                "text": "Pon `AND p.pagado = 1` dentro del `ON` del `LEFT JOIN`, NO en el `WHERE`. En los clientes sin pedidos `p.pagado` vale `NULL`, y un `WHERE p.pagado = 1` los descartaría convirtiendo el `LEFT JOIN` en un `INNER JOIN`."
            }
        ],
        "quiz": {
            "question": "¿Por qué `p.pagado = 1` debe ir en el `ON` de un `LEFT JOIN` si quieres conservar clientes sin pedidos?",
            "options": [
                "Porque un `WHERE p.pagado = 1` descarta las filas donde `p.pagado` es `NULL`",
                "Porque SQLite no admite `WHERE` con `LEFT JOIN`",
                "Solo por estilo visual"
            ],
            "answer": 0,
            "explanation": "En las filas sin coincidencia, `p.pagado` es `NULL`, y `NULL = 1` evalúa falso en `WHERE`."
        },
        "task": "Devuelve TODOS los clientes (`nombre`, `ciudad`, `gasto`) con su gasto en pedidos pagados (`0.0` si no tienen, usando `COALESCE`), ordenados por `gasto DESC, nombre ASC`.",
        "requirements": [
            "Columnas exactas: `nombre`, `ciudad`, `gasto`.",
            "Debe incluir las 5 filas (incluida `Lucía Mora` con `gasto = 0.0`)."
        ],
        "starter_code": r'''-- Todos los clientes con su gasto pagado (0 si no tienen pedidos)
SELECT c.nombre, c.ciudad, 0 AS gasto
FROM clientes c;
''',
        "hints": [
            "Usa `LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1`.",
            "Calcula `ROUND(COALESCE(SUM(p.total), 0), 2) AS gasto` y agrupa por `c.id, c.nombre, c.ciudad`."
        ],
        "solution": r'''SELECT c.nombre,
       c.ciudad,
       ROUND(COALESCE(SUM(p.total), 0), 2) AS gasto
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1
GROUP BY c.id, c.nombre, c.ciudad
ORDER BY gasto DESC, c.nombre ASC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas: nombre, ciudad, gasto", [c.lower() for c in cols] == ["nombre", "ciudad", "gasto"], f"Columnas: {cols}")
check("Incluye los 5 clientes (Lucía Mora con 0.0)",
    len(rows) == 5 and rows[-1] == ("Lucía Mora", "Bilbao", 0.0) and rows[0] == ("Elena Ruiz", "Madrid", 497.0),
    f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-09-subconsultas-cte",
        "index": 9,
        "module": "JOIN, subconsultas y CTE",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Subconsultas y CTE con WITH",
        "summary": "Compara contra medias dinámicas con subconsultas y estructura consultas complejas con `WITH`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "A veces necesitas comparar cada fila contra un dato calculado por otra consulta (por ejemplo, el precio medio de toda la tabla). Para eso sirve una **subconsulta**: un `SELECT` entre paréntesis incrustado dentro de otro, como `WHERE precio > (SELECT AVG(precio) FROM productos)`."
            },
            {
                "type": "p",
                "text": "Cuando una consulta tiene varios pasos, las **CTE** (`Common Table Expression`, escritas con `WITH nombre AS (...)`) permiten definir un resultado temporal con nombre arriba del todo y leer la consulta de arriba abajo como si fuera una tabla normal."
            },
            {
                "type": "table",
                "headers": ["Técnica", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Subconsulta en WHERE", "Calcula un valor dinámico dentro de otra consulta sin fijarlo a mano", "WHERE precio > (SELECT AVG(precio) FROM productos)"],
                    ["WITH nombre AS (...)", "Define una tabla temporal (CTE) que solo existe durante esta consulta", "WITH media AS (SELECT AVG(precio) AS precio_medio FROM productos)"],
                    ["JOIN con la CTE", "Combina la tabla real con el resultado nombrado en el WITH", "FROM productos p JOIN media m ON p.precio > m.precio_medio"],
                ]
            },
            {
                "type": "code",
                "label": "CTE limpia con WITH",
                "code": r'''-- 1. Calculamos la media una sola vez en una tabla temporal llamada 'media'
WITH media AS (
    SELECT AVG(precio) AS precio_medio FROM productos
)
-- 2. Cruzamos productos con la CTE quedándonos con los que superan la media
SELECT p.nombre, p.precio
FROM productos p
JOIN media m ON p.precio > m.precio_medio
ORDER BY p.precio DESC;'''
            },
            {
                "type": "tip",
                "text": "Una CTE no crea ninguna tabla permanente en disco: solo vive mientras se ejecuta la consulta y hace mucho más fácil leer y depurar consultas largas."
            }
        ],
        "quiz": {
            "question": "¿Para qué sirve una cláusula `WITH` (CTE) en SQL?",
            "options": [
                "Crea una tabla permanente en disco",
                "Define un resultado temporal con nombre solo durante la consulta actual para mejorar la claridad",
                "Cifra las columnas del resultado"
            ],
            "answer": 1,
            "explanation": "Una Common Table Expression (CTE) existe solo mientras se ejecuta esa sentencia."
        },
        "task": "Devuelve `nombre` y `precio` de los productos cuyo `precio` sea estrictamente mayor que el precio medio de toda la tabla `productos`, ordenados por `precio DESC`.",
        "requirements": [
            "Columnas: `nombre`, `precio`.",
            "Usa una subconsulta o CTE (no pongas un número fijo a mano).",
            "Ordenados por `precio DESC`."
        ],
        "starter_code": r'''-- Productos por encima del precio medio de la tienda
SELECT nombre, precio
FROM productos;
''',
        "hints": [
            "Usa `WHERE precio > (SELECT AVG(precio) FROM productos)`.",
            "Ordena con `ORDER BY precio DESC;`."
        ],
        "solution": r'''WITH promedio AS (
    SELECT AVG(precio) AS media_precio FROM productos
)
SELECT p.nombre, p.precio
FROM productos p
JOIN promedio pr ON p.precio > pr.media_precio
ORDER BY p.precio DESC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Usa subconsulta o CTE (SELECT AVG)", "avg(" in code.lower(), "Calcula la media dinámicamente con AVG(precio)")
check("Columnas nombre y precio", [c.lower() for c in cols] == ["nombre", "precio"], f"Columnas: {cols}")
check("Devuelve Monitor 27 UHD (299.0) y Auriculares Studio (129.0)",
    rows == [("Monitor 27 UHD", 299.0), ("Auriculares Studio", 129.0)], f"Obtenido: {rows}")
'''
    },
    {
        "id": "sql-10-dml-insert-update",
        "index": 10,
        "module": "DML, tablas y proyecto",
        "level": "Práctico",
        "duration": "7 min",
        "title": "Modificar datos: INSERT, UPDATE y DELETE",
        "summary": "Inserta filas nuevas, actualiza precios con `WHERE` y borra registros obsoletos de forma segura.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Hasta ahora solo has leído datos con `SELECT`. Las sentencias **DML** (Data Manipulation Language) modifican el contenido real de las tablas: `INSERT` añade filas nuevas, `UPDATE` cambia columnas en filas existentes y `DELETE` elimina filas."
            },
            {
                "type": "p",
                "text": "Puedes encadenar varias sentencias en un mismo script separándolas con punto y coma (`;`). El orden importa: si insertas un producto antes de un `UPDATE`, ese producto nuevo también recibirá la actualización si cumple el `WHERE`."
            },
            {
                "type": "table",
                "headers": ["Sentencia", "Qué hace", "Ejemplo"],
                "rows": [
                    ["INSERT INTO ... VALUES", "Inserta una o varias filas nuevas indicando columnas y valores", "INSERT INTO productos (id, nombre, categoria, precio, stock) VALUES (7, 'Webcam', 'perifericos', 80.0, 10)"],
                    ["UPDATE ... SET ... WHERE", "Modifica columnas en las filas que cumplan el WHERE", "UPDATE productos SET precio = ROUND(precio * 1.10, 2) WHERE categoria = 'audio'"],
                    ["DELETE FROM ... WHERE", "Borra únicamente las filas que cumplan el WHERE", "DELETE FROM productos WHERE stock = 0"],
                ]
            },
            {
                "type": "code",
                "label": "Alta, subida del 10 % y borrado filtrado",
                "code": r'''-- 1. Alta de un nuevo producto indicando las columnas explícitamente
INSERT INTO productos (id, nombre, categoria, precio, stock)
VALUES (7, 'Webcam 4K', 'perifericos', 89.00, 10);

-- 2. Subida del 10 % solo a la categoría 'audio' (usa el precio actual)
UPDATE productos
SET precio = ROUND(precio * 1.10, 2)
WHERE categoria = 'audio';

-- 3. Borrado solo de los artículos sin unidades en almacén
DELETE FROM productos
WHERE stock = 0;'''
            },
            {
                "type": "warn",
                "text": "Un `UPDATE` o `DELETE` sin cláusula `WHERE` modifica o borra **todas** las filas de la tabla. En proyectos reales conviene lanzar antes un `SELECT` con el mismo `WHERE` para verificar qué filas afectará."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si ejecutas `DELETE FROM productos;` sin cláusula `WHERE`?",
            "options": [
                "No borra nada por seguridad",
                "Borra todas las filas de la tabla `productos`",
                "Borra solo la última fila insertada"
            ],
            "answer": 1,
            "explanation": "Sin `WHERE`, `DELETE` elimina todos los registros de la tabla."
        },
        "task": "Escribe un script con 3 sentencias sobre `productos`: (1) inserta `id=7, 'Webcam 4K', 'perifericos', 80.0, 10`, (2) sube un 10 % el precio (`ROUND(precio * 1.10, 2)`) a los productos de `'perifericos'`, y (3) elimina los productos con `stock = 0`.",
        "requirements": [
            "Inserta producto id 7 ('Webcam 4K', 'perifericos', precio inicial 80.0, stock 10).",
            "Actualiza el precio de `'perifericos'` (+10 %, redondeado a 2 decimales).",
            "Elimina los productos con `stock = 0` (Hub USB-C 7en1)."
        ],
        "starter_code": r'''-- 1) INSERT producto 7 ('Webcam 4K', 'perifericos', 80.0, 10)
-- 2) UPDATE +10% en categoria = 'perifericos'
-- 3) DELETE donde stock = 0
SELECT id, nombre, precio, stock FROM productos;
''',
        "hints": [
            "Pon el `INSERT` antes del `UPDATE` para que 'Webcam 4K' también suba a 88.0 (o actualiza después).",
            "Termina con `DELETE FROM productos WHERE stock = 0;`."
        ],
        "solution": r'''INSERT INTO productos (id, nombre, categoria, precio, stock)
VALUES (7, 'Webcam 4K', 'perifericos', 80.0, 10);

UPDATE productos
SET precio = ROUND(precio * 1.10, 2)
WHERE categoria = 'perifericos';

DELETE FROM productos
WHERE stock = 0;

SELECT id, nombre, precio, stock FROM productos ORDER BY id;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
w = query("SELECT nombre, precio, stock FROM productos WHERE id = 7")
check("Producto 7 ('Webcam 4K') insertado", len(w) == 1 and w[0][0] == "Webcam 4K", f"Fila 7: {w}")
t = query("SELECT precio FROM productos WHERE id = 1")[0][0]
check("Periféricos subieron un 10 % (Teclado 69 -> 75.9)", abs(t - 75.9) < 0.01, f"Precio teclado: {t}")
zero = query("SELECT COUNT(*) FROM productos WHERE stock = 0")[0][0]
check("Productos con stock 0 eliminados", zero == 0, f"Quedan {zero} con stock 0")
'''
    },
    {
        "id": "sql-11-ddl-create-table",
        "index": 11,
        "module": "DML, tablas y proyecto",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Diseñar tablas: CREATE TABLE y restricciones",
        "summary": "Define tablas robustas con `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK` y `DEFAULT`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Con `CREATE TABLE` (sentencia **DDL**, Data Definition Language) defines la estructura de una tabla: el nombre de cada columna, su tipo (`INTEGER` para enteros, `REAL` para decimales, `TEXT` para cadenas) y sus **restricciones**."
            },
            {
                "type": "p",
                "text": "Las restricciones hacen que sea la propia base de datos quien bloquee datos inválidos (como códigos duplicados o descuentos fuera de rango) antes de guardarlos. Además, si una columna tiene `AUTOINCREMENT` o `DEFAULT`, puedes omitirla al hacer `INSERT`."
            },
            {
                "type": "table",
                "headers": ["Restricción", "Qué garantiza", "Ejemplo"],
                "rows": [
                    ["PRIMARY KEY", "Identifica de forma única cada fila (AUTOINCREMENT genera el id solo)", "id INTEGER PRIMARY KEY AUTOINCREMENT"],
                    ["NOT NULL", "Impide dejar la columna vacía (NULL)", "codigo TEXT NOT NULL"],
                    ["UNIQUE", "Prohíbe guardar valores repetidos en esa columna", "codigo TEXT NOT NULL UNIQUE"],
                    ["CHECK (regla)", "Rechaza cualquier fila que no cumpla la condición", "descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50)"],
                    ["DEFAULT valor", "Rellena la columna automáticamente si no se indica al insertar", "activo INTEGER NOT NULL DEFAULT 1"],
                    ["FOREIGN KEY / REFERENCES", "Obliga a que el valor exista como id en otra tabla", "cliente_id INTEGER REFERENCES clientes(id)"],
                ]
            },
            {
                "type": "code",
                "label": "Tabla con restricciones e inserción múltiple",
                "code": r'''CREATE TABLE cupones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,                 -- Se genera solo: 1, 2, 3...
    codigo TEXT NOT NULL UNIQUE,                          -- Obligatorio y sin duplicados
    descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50), -- Solo entre 1 y 50
    activo INTEGER NOT NULL DEFAULT 1                     -- Vale 1 si no se indica
);

-- Omitimos id y activo porque se rellenan automáticamente
INSERT INTO cupones (codigo, descuento) VALUES
    ('BIENVENIDA', 10),
    ('VERANO20', 20);'''
            },
            {
                "type": "tip",
                "text": "Al insertar varias filas seguidas con `VALUES (...), (...);` ahorras repetir `INSERT INTO`. Revisa la pestaña «Archivos y API» para comprobar el esquema creado."
            }
        ],
        "quiz": {
            "question": "¿Qué restricción impide guardar dos usuarios con el mismo correo electrónico?",
            "options": [
                "NOT NULL",
                "UNIQUE",
                "DEFAULT"
            ],
            "answer": 1,
            "explanation": "`UNIQUE` garantiza unicidad en toda la columna (o combinación de columnas)."
        },
        "task": "Crea la tabla `cupones` con restricciones y añade 2 cupones válidos (`'BIENVENIDA'` 10 % y `'VERANO20'` 20 %).",
        "requirements": [
            "Tabla `cupones` con columnas: `id INTEGER PRIMARY KEY`, `codigo TEXT NOT NULL UNIQUE`, `descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50)`, `activo INTEGER NOT NULL DEFAULT 1`.",
            "Inserta al menos 2 cupones válidos (`'BIENVENIDA'` con 10 y `'VERANO20'` con 20)."
        ],
        "starter_code": r'''-- Crea la tabla cupones con UNIQUE y CHECK (descuento BETWEEN 1 AND 50)
-- e inserta los 2 cupones pedidos
SELECT name FROM sqlite_master WHERE type = 'table';
''',
        "hints": [
            "Usa `codigo TEXT NOT NULL UNIQUE` y `descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50)`.",
            "Inserta con `INSERT INTO cupones (codigo, descuento) VALUES ('BIENVENIDA', 10), ('VERANO20', 20);`."
        ],
        "solution": r'''CREATE TABLE cupones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT NOT NULL UNIQUE,
    descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50),
    activo INTEGER NOT NULL DEFAULT 1
);

INSERT INTO cupones (codigo, descuento) VALUES
    ('BIENVENIDA', 10),
    ('VERANO20', 20);

SELECT id, codigo, descuento, activo FROM cupones;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
import sqlite3 as _sq
tbl = query("SELECT name FROM sqlite_master WHERE type='table' AND name='cupones'")
check("Tabla 'cupones' creada", len(tbl) == 1, "No existe la tabla cupones")
cnt = query("SELECT COUNT(*) FROM cupones WHERE codigo IN ('BIENVENIDA', 'VERANO20') AND activo = 1")[0][0]
check("Contiene BIENVENIDA y VERANO20 activos por defecto", cnt == 2, f"Encontrados {cnt}")
dup_blocked = False
try:
    conn.execute("INSERT INTO cupones (codigo, descuento) VALUES ('BIENVENIDA', 15)")
except _sq.IntegrityError:
    dup_blocked = True
check("UNIQUE bloquea códigos duplicados", dup_blocked, "Permitió código duplicado")
chk_blocked = False
try:
    conn.execute("INSERT INTO cupones (codigo, descuento) VALUES ('EXCESO', 90)")
except _sq.IntegrityError:
    chk_blocked = True
check("CHECK bloquea descuento > 50", chk_blocked, "Permitió descuento 90")
'''
    },
    {
        "id": "sql-12-proyecto-analitica",
        "index": 12,
        "module": "DML, tablas y proyecto",
        "level": "Proyecto",
        "duration": "10 min",
        "title": "Proyecto final: cuadro de mando por ciudad",
        "summary": "Combina CTE (`WITH`), `LEFT JOIN`, `COALESCE`, `CASE WHEN` y agregaciones en un informe ejecutivo real.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En este proyecto final unirás todo lo aprendido en un cuadro de mando por ciudad: una CTE (`WITH`) con `LEFT JOIN` y `COALESCE` para calcular las métricas sin perder ciudades sin ventas, y una columna clasificada con `CASE WHEN`."
            },
            {
                "type": "p",
                "text": "`CASE WHEN ... THEN ... ELSE ... END` es el equivalente en SQL a un `if / elif / else`: evalúa cada condición de arriba abajo y se queda con la primera que se cumple. Y al contar clientes dentro de un `JOIN` con `pedidos`, usa siempre `COUNT(DISTINCT c.id)` para no contar doble a quien tenga varios pedidos."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace en el informe", "Ejemplo"],
                "rows": [
                    ["COUNT(DISTINCT c.id)", "Cuenta clientes únicos aunque aparezcan en varias filas del JOIN", "COUNT(DISTINCT c.id) AS clientes"],
                    ["COUNT(p.id)", "Cuenta pedidos pagados (ignora NULL en ciudades sin compras)", "COUNT(p.id) AS pedidos_pagados"],
                    ["CASE WHEN ... THEN ...", "Asigna una etiqueta según el primer umbral que se cumpla", "CASE WHEN facturacion >= 400 THEN 'Oro' ELSE 'Activa' END"],
                    ["END AS alias", "Cierra el bloque CASE y nombra la columna resultante", "END AS segmento"],
                ]
            },
            {
                "type": "code",
                "label": "Clasificar con CASE WHEN sobre una CTE",
                "code": r'''-- En la consulta final sobre la CTE 'resumen', clasificamos cada ciudad
SELECT ciudad,
       facturacion,
       CASE
           WHEN facturacion >= 400 THEN 'Oro'   -- 1. Primero el umbral más alto
           WHEN facturacion > 0 THEN 'Activa'   -- 2. Resto de ciudades con ventas
           ELSE 'Sin ventas'                    -- 3. Ciudades con facturación 0
       END AS segmento
FROM resumen
ORDER BY facturacion DESC, ciudad ASC;'''
            },
            {
                "type": "tip",
                "text": "Coloca siempre en `CASE` la condición más exigente primero (`>= 400` antes que `> 0`), porque SQL deja de comprobar ramas en cuanto una resulta verdadera."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene usar `COUNT(DISTINCT c.id)` cuando haces `JOIN` entre `clientes` y `pedidos`?",
            "options": [
                "Porque un cliente con 2 pedidos aparece en 2 filas del JOIN y `COUNT(c.id)` lo contaría doble",
                "Porque `COUNT(c.id)` no funciona con `LEFT JOIN`",
                "Para ordenar los clientes por id"
            ],
            "answer": 0,
            "explanation": "El `JOIN` multiplica las filas por pedido; `COUNT(DISTINCT c.id)` devuelve el número real de clientes únicos."
        },
        "task": "Construye un resumen por `ciudad` devolviendo exactamente: `ciudad`, `clientes` (`COUNT(DISTINCT c.id)`), `pedidos_pagados` (`COUNT(p.id)`), `facturacion` (`ROUND(COALESCE(SUM(p.total), 0), 2)`) y `segmento` (`'Oro'` si >= 400, `'Activa'` si > 0, `'Sin ventas'` si 0), ordenado por `facturacion DESC, ciudad ASC`.",
        "requirements": [
            "Columnas exactas: `ciudad`, `clientes`, `pedidos_pagados`, `facturacion`, `segmento`.",
            "Incluye todas las ciudades (incluida `Bilbao` con `facturacion = 0.0` y `segmento = 'Sin ventas'`).",
            "Cuenta clientes únicos con `COUNT(DISTINCT c.id)`."
        ],
        "starter_code": r'''-- Cuadro de mando por ciudad:
-- ciudad, clientes, pedidos_pagados, facturacion, segmento
SELECT c.ciudad
FROM clientes c
GROUP BY c.ciudad;
''',
        "hints": [
            "En una CTE `resumen` haz `LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1` y agrupa por `c.ciudad`.",
            "En el `SELECT` final añade el `CASE WHEN facturacion >= 400 THEN 'Oro' WHEN facturacion > 0 THEN 'Activa' ELSE 'Sin ventas' END AS segmento`."
        ],
        "solution": r'''WITH resumen AS (
    SELECT c.ciudad,
           COUNT(DISTINCT c.id) AS clientes,
           COUNT(p.id) AS pedidos_pagados,
           ROUND(COALESCE(SUM(p.total), 0), 2) AS facturacion
    FROM clientes c
    LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1
    GROUP BY c.ciudad
)
SELECT ciudad,
       clientes,
       pedidos_pagados,
       facturacion,
       CASE
           WHEN facturacion >= 400 THEN 'Oro'
           WHEN facturacion > 0 THEN 'Activa'
           ELSE 'Sin ventas'
       END AS segmento
FROM resumen
ORDER BY facturacion DESC, ciudad ASC;
''',
        "sandbox_sqlite": {"tienda.db": TIENDA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Columnas exactas: ciudad, clientes, pedidos_pagados, facturacion, segmento",
    [c.lower() for c in cols] == ["ciudad", "clientes", "pedidos_pagados", "facturacion", "segmento"],
    f"Columnas: {cols}")
expected = [
    ("Madrid", 2, 3, 566.0, "Oro"),
    ("Valencia", 1, 1, 168.5, "Activa"),
    ("Sevilla", 1, 1, 63.5, "Activa"),
    ("Bilbao", 1, 0, 0.0, "Sin ventas"),
]
check("Cuadro de mando exacto para las 4 ciudades (clientes únicos y segmentos)",
    rows == expected, f"Obtenido: {rows}")
'''
    },
]

PLAYGROUND_SQLITE = {"tienda.db": TIENDA_SQL}

PLAYGROUND_TEMPLATES = [
    {
        "id": "sql-ranking",
        "name": "Ranking clientes",
        "code": SQL_DEMO_CODE + "\n",
    },
    {
        "id": "sql-inventario",
        "name": "Valor inventario",
        "code": r'''SELECT categoria,
       COUNT(*) AS articulos,
       ROUND(SUM(precio * stock), 2) AS valor_eur
FROM productos
GROUP BY categoria
ORDER BY valor_eur DESC;
''',
    },
    {
        "id": "sql-sin-pedidos",
        "name": "Clientes sin compras",
        "code": r'''SELECT c.id, c.nombre, c.ciudad
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1
WHERE p.id IS NULL;
''',
    },
    {
        "id": "sql-cte",
        "name": "CTE + CASE",
        "code": r'''WITH totales AS (
    SELECT c.nombre, ROUND(COALESCE(SUM(p.total), 0), 2) AS gasto
    FROM clientes c
    LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1
    GROUP BY c.id
)
SELECT nombre, gasto,
       CASE WHEN gasto >= 200 THEN 'VIP' WHEN gasto > 0 THEN 'Regular' ELSE 'Nuevo' END AS nivel
FROM totales
ORDER BY gasto DESC;
''',
    },
]

CHEATSHEET = [
    {
        "category": "Consultas y filtros",
        "items": [
            {"label": "SELECT + ORDER + LIMIT", "code": "SELECT nombre, precio\nFROM productos\nWHERE stock > 0\nORDER BY precio DESC\nLIMIT 5;"},
            {"label": "IN, BETWEEN y LIKE", "code": "WHERE ciudad IN ('Madrid', 'Sevilla')\n  AND precio BETWEEN 20 AND 100\n  AND nombre LIKE '%Pro%';"},
            {"label": "Valores únicos", "code": "SELECT DISTINCT ciudad FROM clientes ORDER BY ciudad;"},
        ],
    },
    {
        "category": "Agregaciones",
        "items": [
            {"label": "GROUP BY + HAVING", "code": "SELECT categoria, COUNT(*) AS n, ROUND(AVG(precio), 2) AS media\nFROM productos\nGROUP BY categoria\nHAVING COUNT(*) >= 2;"},
            {"label": "COALESCE para NULL", "code": "SELECT ROUND(COALESCE(SUM(total), 0), 2) AS gasto FROM pedidos;"},
        ],
    },
    {
        "category": "JOIN y CTE",
        "items": [
            {"label": "INNER / LEFT JOIN", "code": "SELECT c.nombre, COUNT(p.id) AS n\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1\nGROUP BY c.id;"},
            {"label": "CTE con WITH", "code": "WITH top AS (\n    SELECT * FROM productos WHERE precio > 50\n)\nSELECT * FROM top ORDER BY precio DESC;"},
        ],
    },
    {
        "category": "DML y DDL",
        "items": [
            {"label": "INSERT / UPDATE / DELETE", "code": "INSERT INTO productos (id, nombre, categoria, precio, stock) VALUES (7, 'Hub', 'accesorios', 25, 10);\nUPDATE productos SET stock = stock + 5 WHERE id = 7;\nDELETE FROM productos WHERE stock = 0;"},
            {"label": "CREATE TABLE con CHECK", "code": "CREATE TABLE cupones (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    codigo TEXT NOT NULL UNIQUE,\n    descuento INTEGER NOT NULL CHECK (descuento BETWEEN 1 AND 50)\n);"},
        ],
    },
    {
        "category": "Ampliación BD: ETL, Estrella y BI",
        "items": [
            {"label": "Limpiar blancos (Blank vs NULL)", "code": "SELECT AVG(CAST(NULLIF(TRIM(nota_texto), '') AS REAL)) FROM encuestas_raw;"},
            {"label": "Evitar división por 0 (N/D)", "code": "CASE WHEN pedidos = 0 THEN 'N/D' ELSE ROUND(ingresos * 1.0 / pedidos, 2) END"},
            {"label": "Cargar dimensión sin duplicados", "code": "INSERT INTO dim_clientes\nSELECT DISTINCT cliente_id, cliente_nombre, cliente_ciudad FROM ventas_planas;"},
        ],
    },
]

MODULES.append(AMPLIACION_MODULE)
LESSONS.extend(AMPLIACION_LESSONS)
for _idx, _lesson in enumerate(LESSONS, start=1):
    _lesson["index"] = _idx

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
    "id": "sql",
    "name": "SQL (SQLite)",
    "short": "sql",
    "syntax": "sql",
    "extension": ".sql",
    "default_filename": "consulta.sql",
    "playground_filename": "laboratorio.sql",
    "status": "available",
    "runtime": "SQLite 3 real en local",
    "level_range": "De cero a analítica",
    "tagline": "SELECT, filtros, GROUP BY, JOIN, CTE, DML, Big Data, OLAP/ETL, Estrella y BI",
    "description": (
        "Domina SQL practicando contra bases SQLite 3 reales en tu equipo sin configurar servidores: "
        "consultas, filtros, agregaciones, GROUP BY/HAVING, INNER/LEFT JOIN, CTE WITH, DML/DDL "
        "y Ampliación de Bases de Datos (Big Data, OLTP/OLAP, ETL, normalización/modelo en estrella y BI/KPIs)."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 6) for l in LESSONS),
    "highlights": ["SELECT y WHERE", "GROUP BY / JOIN", "CTE y DDL", "Big Data / Hadoop", "OLTP vs OLAP / ETL", "Estrella y BI / KPIs"],
    "theme": {
        "primary": "#0D9488",
        "primaryDeep": "#0F766E",
        "accent": "#2DD4BF",
        "accentInk": "#042F2E",
        "heroStart": "#134E4A",
        "heroMid": "#0D9488",
        "heroEnd": "#0284C7",
        "badgeBg": "#0D9488",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#CCFBF1",
        "cardTint": "#E6FAF8",
        "cardBorder": "#5EEAD4",
    },
    "demo_filename": "ranking.sql",
    "demo_code": SQL_DEMO_CODE,
    "playground_files": {},
    "playground_sqlite": PLAYGROUND_SQLITE,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
