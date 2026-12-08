"""Curso interactivo de C# orientado a Acceso a Datos (16 lecciones en 5 módulos).

Cubre modelos con record, colecciones, LINQ, ficheros y streams UTF-8, CSV con
CultureInfo.InvariantCulture, System.Text.Json, LINQ to XML (XDocument),
ADO.NET con SQLite real (Microsoft.Data.Sqlite), consultas parametrizadas,
transacciones ACID, patrón Repositorio y consumo de APIs REST con HttpClient.
"""

from __future__ import annotations

CSHARP_DEMO_CODE = r'''using Microsoft.Data.Sqlite;

var temas = new[] { "LINQ", "CSV", "JSON", "SQLite" };
Console.WriteLine($".NET {Environment.Version} listo");

using SqliteConnection db = new("Data Source=:memory:");
db.Open();
using var cmd = db.CreateCommand();
cmd.CommandText = "SELECT sqlite_version();";
var ver = cmd.ExecuteScalar();
Console.WriteLine($"SQLite integrado: v{ver}");

for (int i = 0; i < temas.Length; i++)
    Console.WriteLine($"  {i + 1}. {temas[i]}");'''

MODULES = [
    {
        "name": "Base C# y modelos",
        "accent": "indigo",
        "description": "Tipos de valor y referencia, records inmutables, colecciones genéricas y consultas LINQ.",
    },
    {
        "name": "Ficheros y streams",
        "accent": "ochre",
        "description": "Lectura segura con using, StreamReader/StreamWriter, rutas con Path y CSV sin fallos regionales.",
    },
    {
        "name": "JSON y XML",
        "accent": "teal",
        "description": "Serialización moderna con System.Text.Json y consultas LINQ to XML con XDocument.",
    },
    {
        "name": "SQLite y ADO.NET",
        "accent": "coral",
        "description": "Conexiones reales, SqliteDataReader, parámetros anti-SQLi, CRUD, transacciones ACID y Repositorio.",
    },
    {
        "name": "APIs REST y proyecto",
        "accent": "maritime",
        "description": "Consumo HTTP con HttpClient y proyecto final sincronizando API REST, SQLite y JSON.",
    },
]

BIBLIOTECA_SQL = """
CREATE TABLE libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio REAL NOT NULL,
    disponible INTEGER NOT NULL
);
INSERT INTO libros (titulo, autor, categoria, precio, disponible) VALUES
    ('C# en profundidad', 'Jon Skeet', 'csharp', 42.50, 1),
    ('Clean Architecture', 'Robert C. Martin', 'arquitectura', 36.00, 1),
    ('SQL Práctico', 'Alan Beaulieu', 'datos', 29.90, 0),
    ('Designing Data-Intensive Apps', 'Martin Kleppmann', 'datos', 48.00, 1),
    ('CLR via C#', 'Jeffrey Richter', 'csharp', 51.00, 0);
"""

ALMACEN_SQL = """
CREATE TABLE articulos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    stock INTEGER NOT NULL,
    precio REAL NOT NULL
);
INSERT INTO articulos (nombre, stock, precio) VALUES
    ('Monitor 27', 8, 249.99),
    ('Teclado USB', 15, 34.50),
    ('Ratón óptico', 0, 18.00);
"""

BANCO_SQL = """
CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    titular TEXT NOT NULL,
    saldo REAL NOT NULL
);
INSERT INTO cuentas (id, titular, saldo) VALUES
    (1, 'Elena', 500.00),
    (2, 'Marcos', 120.00),
    (3, 'Lucía', 50.00);
"""

CRM_SQL = """
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    activo INTEGER NOT NULL DEFAULT 1
);
INSERT INTO clientes (nombre, email, activo) VALUES
    ('Ana Ruiz', 'ana@empresa.es', 1),
    ('Luis Gómez', 'luis@empresa.es', 1),
    ('Sofía Pérez', 'sofia@empresa.es', 0);
"""

LESSONS = [
    # =========================================================================
    # MÓDULO 1: BASE C# Y MODELOS
    # =========================================================================
    {
        "id": "cs-01-records",
        "index": 1,
        "module": "Base C# y modelos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Modelos de datos con record y decimal",
        "summary": "Representa filas, DTOs y entidades de forma concisa con records inmutables y precisión financiera.",
        "theory": [
            {
                "type": "p",
                "text": "En acceso a datos casi todo gira en torno a modelos (DTOs o entidades) que representan una fila de una tabla, una línea CSV o un objeto JSON. Desde C# 9, record define propiedades inmutables, constructor, comparación por valor y ToString() en una sola línea."
            },
            {
                "type": "table",
                "headers": ["Tipo C#", "Uso en acceso a datos", "Ejemplo", "Nota clave"],
                "rows": [
                    ["int / long", "Claves primarias y contadores", "42", "INTEGER en SQLite"],
                    ["decimal", "Precios, importes, saldos", "19.95m", "Usa siempre sufijo m para dinero"],
                    ["string", "Textos, rutas, SQL", "\"Elena\"", "Comillas dobles obligatorias"],
                    ["bool", "Indicadores activo/disponible", "true / false", "0/1 en SQLite"],
                ]
            },
            {
                "type": "code",
                "label": "Definir un record y copiarlo con with",
                "code": 'public record Cliente(int Id, string Nombre, bool Activo);\n\nvar c1 = new Cliente(1, "Elena", true);\n// Copia inmutable cambiando solo una propiedad\nvar c2 = c1 with { Activo = false };\nConsole.WriteLine($"{c1.Nombre}: activo={c1.Activo}");'
            },
            {
                "type": "warn",
                "text": "Evita double o float para dinero en C#. El tipo decimal evita imprecisiones binarias como 0.1 + 0.2 = 0.30000000000000004."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene usar decimal en lugar de double para guardar precios e importes?",
            "options": [
                "Porque ocupa menos memoria",
                "Porque representa fracciones decimales con exactitud sin errores de coma flotante binaria",
                "Porque double no admite números negativos"
            ],
            "answer": 1,
            "explanation": "decimal usa base 10 internamente, ideal para importes, IVA y saldos contables."
        },
        "task": "Completa los métodos en Solucion usando el record Producto(int Id, string Nombre, decimal Precio, int Stock).",
        "requirements": [
            "ValorInventario(Producto p) devuelve p.Precio * p.Stock redondeado a 2 decimales con Math.Round(..., 2).",
            "AplicarIva(Producto p, decimal porcentaje = 21m) devuelve un NUEVO Producto (usando with) con el precio incrementado y redondeado a 2 decimales.",
            "FormatearFicha(Producto p) devuelve exactamente: \"#{Id} {Nombre} ({Stock} uds)\"."
        ],
        "starter_code": '''public record Producto(int Id, string Nombre, decimal Precio, int Stock);

public static class Solucion
{
    public static decimal ValorInventario(Producto p)
    {
        return 0m;
    }

    public static Producto AplicarIva(Producto p, decimal porcentaje = 21m)
    {
        return p;
    }

    public static string FormatearFicha(Producto p)
    {
        return "";
    }

    public static void Ejecutar()
    {
        var p = new Producto(1, "Teclado", 50.00m, 3);
        Console.WriteLine(FormatearFicha(p));
        Console.WriteLine($"Valor: {ValorInventario(p)} EUR");
        Console.WriteLine($"Con IVA: {AplicarIva(p).Precio} EUR");
    }
}
''',
        "hints": [
            "Para redondear: Math.Round(p.Precio * p.Stock, 2).",
            "Para clonar un record cambiando Precio: return p with { Precio = Math.Round(p.Precio * (1m + porcentaje / 100m), 2) };"
        ],
        "solution": '''public record Producto(int Id, string Nombre, decimal Precio, int Stock);

public static class Solucion
{
    public static decimal ValorInventario(Producto p)
    {
        return Math.Round(p.Precio * p.Stock, 2);
    }

    public static Producto AplicarIva(Producto p, decimal porcentaje = 21m)
    {
        var nuevoPrecio = Math.Round(p.Precio * (1m + porcentaje / 100m), 2);
        return p with { Precio = nuevoPrecio };
    }

    public static string FormatearFicha(Producto p)
    {
        return $"#{p.Id} {p.Nombre} ({p.Stock} uds)";
    }

    public static void Ejecutar()
    {
        var p = new Producto(1, "Teclado", 50.00m, 3);
        Console.WriteLine(FormatearFicha(p));
        Console.WriteLine($"Valor: {ValorInventario(p)} EUR");
        Console.WriteLine($"Con IVA: {AplicarIva(p).Precio} EUR");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var p = new Producto(7, "Monitor", 120.50m, 4);
var v = Solucion.ValorInventario(p);
check("ValorInventario calcula Precio * Stock", v == 482.00m, $"Esperado 482.00, obtenido {v}");

var conIva = Solucion.AplicarIva(new Producto(1, "Cable", 10.00m, 2));
check("AplicarIva usa 21% por defecto sin mutar el original", conIva.Precio == 12.10m && conIva.Nombre == "Cable", $"Obtenido Precio={conIva.Precio}");

var conIva10 = Solucion.AplicarIva(new Producto(2, "Libro", 19.99m, 1), 10m);
check("AplicarIva redondea correctamente con porcentaje propio", conIva10.Precio == 21.99m, $"Esperado 21.99, obtenido {conIva10.Precio}");

var ficha = Solucion.FormatearFicha(p);
check("FormatearFicha devuelve '#Id Nombre (Stock uds)'", ficha == "#7 Monitor (4 uds)", $"Obtenido '{ficha}'");
'''
    },
    {
        "id": "cs-02-colecciones",
        "index": 2,
        "module": "Base C# y modelos",
        "level": "Básico",
        "duration": "7 min",
        "title": "Listas, diccionarios y TryGetValue",
        "summary": "Agrupa y resume registros en memoria con List<T> y Dictionary<string, decimal> sin KeyNotFoundException.",
        "theory": [
            {
                "type": "p",
                "text": "Al cargar miles de filas desde un archivo o base de datos, List<T> y Dictionary<TKey, TValue> son tus herramientas básicas. A diferencia de Python .get(), en C# se usa TryGetValue(clave, out var actual) para consultar sin lanzar excepciones."
            },
            {
                "type": "code",
                "label": "Acumular totales en Dictionary",
                "code": 'var totales = new Dictionary<string, decimal>(StringComparer.OrdinalIgnoreCase);\n\nforeach (var m in movimientos)\n{\n    totales.TryGetValue(m.Categoria, out var previo);\n    totales[m.Categoria] = previo + m.Importe;\n}'
            },
            {
                "type": "tip",
                "text": "Normalizar las claves con .Trim().ToLowerInvariant() garantiza que \"Comida\" y \"comida\" se agrupen en la misma entrada."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre en C# si lees dict[\"clave\"] cuando esa clave no existe en un Dictionary?",
            "options": [
                "Devuelve null automáticamente",
                "Devuelve 0",
                "Lanza una excepción KeyNotFoundException"
            ],
            "answer": 2,
            "explanation": "El indexador lanza KeyNotFoundException; usa TryGetValue o GetValueOrDefault para lecturas seguras."
        },
        "task": "Implementa TotalesPorCategoria(List<Movimiento> movimientos) que sume los importes positivos agrupados por categoría en minúsculas.",
        "requirements": [
            "Normaliza la categoría con .Trim().ToLowerInvariant().",
            "Ignora movimientos con Importe <= 0 o categoría vacía.",
            "Redondea cada total acumulado a 2 decimales con Math.Round(..., 2)."
        ],
        "starter_code": '''public record Movimiento(string Categoria, decimal Importe);

public static class Solucion
{
    public static Dictionary<string, decimal> TotalesPorCategoria(List<Movimiento> movimientos)
    {
        var resultado = new Dictionary<string, decimal>();
        // Agrupa los importes > 0 por categoría normalizada
        return resultado;
    }

    public static void Ejecutar()
    {
        var lista = new List<Movimiento>
        {
            new("Nube", 24.50m),
            new("nube ", 15.50m),
            new("Licencias", 49.90m),
            new("Devolucion", -10m),
        };
        foreach (var par in TotalesPorCategoria(lista))
            Console.WriteLine($"{par.Key}: {par.Value} EUR");
    }
}
''',
        "hints": [
            "Usa var cat = (m.Categoria ?? \"\").Trim().ToLowerInvariant(); y descarta si string.IsNullOrEmpty(cat) o m.Importe <= 0.",
            "Con resultado.TryGetValue(cat, out var actual); resultado[cat] = Math.Round(actual + m.Importe, 2);"
        ],
        "solution": '''public record Movimiento(string Categoria, decimal Importe);

public static class Solucion
{
    public static Dictionary<string, decimal> TotalesPorCategoria(List<Movimiento> movimientos)
    {
        var resultado = new Dictionary<string, decimal>();
        foreach (var m in movimientos)
        {
            var cat = (m.Categoria ?? "").Trim().ToLowerInvariant();
            if (string.IsNullOrEmpty(cat) || m.Importe <= 0m)
                continue;

            resultado.TryGetValue(cat, out var actual);
            resultado[cat] = Math.Round(actual + m.Importe, 2);
        }
        return resultado;
    }

    public static void Ejecutar()
    {
        var lista = new List<Movimiento>
        {
            new("Nube", 24.50m),
            new("nube ", 15.50m),
            new("Licencias", 49.90m),
            new("Devolucion", -10m),
        };
        foreach (var par in TotalesPorCategoria(lista))
            Console.WriteLine($"{par.Key}: {par.Value} EUR");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var datos = new List<Movimiento>
{
    new("Nube", 24.50m),
    new("  nube ", 15.50m),
    new("Licencias", 49.90m),
    new("Licencias", -5.00m),
    new("   ", 100m),
};
var r = Solucion.TotalesPorCategoria(datos);
check("Agrupa ignorando mayúsculas y espacios", r.ContainsKey("nube") && r["nube"] == 40.00m, $"Obtenido nube={r.GetValueOrDefault("nube")}");
check("Ignora importes <= 0", r.ContainsKey("licencias") && r["licencias"] == 49.90m, $"Obtenido licencias={r.GetValueOrDefault("licencias")}");
check("Descarta categorías vacías", r.Count == 2, $"Esperadas 2 claves, obtenidas {r.Count}");
check("Lista vacía devuelve diccionario vacío", Solucion.TotalesPorCategoria(new()).Count == 0, "Debe devolver diccionario vacío.");
'''
    },
    {
        "id": "cs-03-linq",
        "index": 3,
        "module": "Base C# y modelos",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Consultas LINQ sobre colecciones",
        "summary": "Filtra, ordena y proyecta datos en memoria con el mismo vocabulario que Entity Framework.",
        "theory": [
            {
                "type": "p",
                "text": "LINQ (Language Integrated Query) es uno de los superpoderes de C#. Te permite escribir consultas declarativas con expresiones lambda (x => ...) que funcionan igual sobre listas en memoria, documentos XML y bases de datos con Entity Framework."
            },
            {
                "type": "table",
                "headers": ["Método LINQ", "Equivalente SQL", "Qué devuelve"],
                "rows": [
                    ["Where(x => ...)", "WHERE", "Elementos que cumplen la condición"],
                    ["Select(x => ...)", "SELECT", "Proyección / transformación de campos"],
                    ["OrderByDescending(...)", "ORDER BY ... DESC", "Secuencia ordenada de mayor a menor"],
                    ["Take(n)", "LIMIT n", "Los primeros n elementos"],
                    ["Sum(x => ...)", "SUM(...)", "Total numérico"],
                ]
            },
            {
                "type": "code",
                "label": "Encadenar operadores LINQ",
                "code": 'var topNombres = pedidos\n    .Where(p => p.Pagado && p.Total >= 50m)\n    .OrderByDescending(p => p.Total)\n    .Take(3)\n    .Select(p => p.Cliente)\n    .ToList();'
            },
            {
                "type": "tip",
                "text": "LINQ tiene ejecución diferida: la consulta no se materializa hasta que llamas a .ToList(), .Count(), .Sum() o la recorres con foreach."
            }
        ],
        "quiz": {
            "question": "¿Para qué sirve .ToList() al final de una consulta LINQ?",
            "options": [
                "Ordena los elementos alfabéticamente",
                "Ejecuta la consulta y materializa el resultado en una List<T> concreta",
                "Elimina elementos duplicados"
            ],
            "answer": 1,
            "explanation": "Sin .ToList() (o similar), LINQ solo guarda la definición de la consulta (IEnumerable<T>) y se re-evaluaría en cada recorrido."
        },
        "task": "Implementa dos consultas LINQ sobre una lista de RegistroPedido: TopClientesPagados y TotalIngresosPagados.",
        "requirements": [
            "TopClientesPagados(List<RegistroPedido> pedidos, int limite): filtra solo Pagado == true, ordena por Total descendente, toma como máximo 'limite' y devuelve List<string> con el nombre del Cliente.",
            "TotalIngresosPagados(List<RegistroPedido> pedidos): devuelve la suma decimal de Total de todos los pedidos con Pagado == true (0m si no hay ninguno)."
        ],
        "starter_code": '''public record RegistroPedido(int Id, string Cliente, decimal Total, bool Pagado);

public static class Solucion
{
    public static List<string> TopClientesPagados(List<RegistroPedido> pedidos, int limite)
    {
        return new List<string>();
    }

    public static decimal TotalIngresosPagados(List<RegistroPedido> pedidos)
    {
        return 0m;
    }

    public static void Ejecutar()
    {
        var datos = new List<RegistroPedido>
        {
            new(1, "Ana", 120m, true),
            new(2, "Luis", 500m, false),
            new(3, "Marta", 260m, true),
            new(4, "Diego", 90m, true),
        };
        Console.WriteLine(string.Join(", ", TopClientesPagados(datos, 2)));
        Console.WriteLine($"Total: {TotalIngresosPagados(datos)} EUR");
    }
}
''',
        "hints": [
            "Encadena pedidos.Where(p => p.Pagado).OrderByDescending(p => p.Total).Take(limite).Select(p => p.Cliente).ToList().",
            "Para la suma usa pedidos.Where(p => p.Pagado).Sum(p => p.Total)."
        ],
        "solution": '''public record RegistroPedido(int Id, string Cliente, decimal Total, bool Pagado);

public static class Solucion
{
    public static List<string> TopClientesPagados(List<RegistroPedido> pedidos, int limite)
    {
        return pedidos
            .Where(p => p.Pagado)
            .OrderByDescending(p => p.Total)
            .Take(limite)
            .Select(p => p.Cliente)
            .ToList();
    }

    public static decimal TotalIngresosPagados(List<RegistroPedido> pedidos)
    {
        return pedidos.Where(p => p.Pagado).Sum(p => p.Total);
    }

    public static void Ejecutar()
    {
        var datos = new List<RegistroPedido>
        {
            new(1, "Ana", 120m, true),
            new(2, "Luis", 500m, false),
            new(3, "Marta", 260m, true),
            new(4, "Diego", 90m, true),
        };
        Console.WriteLine(string.Join(", ", TopClientesPagados(datos, 2)));
        Console.WriteLine($"Total: {TotalIngresosPagados(datos)} EUR");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var datos = new List<RegistroPedido>
{
    new(1, "Ana", 120.50m, true),
    new(2, "Luis", 999.00m, false),
    new(3, "Marta", 260.00m, true),
    new(4, "Diego", 90.25m, true),
};
var top2 = Solucion.TopClientesPagados(datos, 2);
check("TopClientesPagados filtra pagados, ordena descendente y respeta limite",
    top2.SequenceEqual(new[] { "Marta", "Ana" }),
    $"Esperado [Marta, Ana], obtenido [{string.Join(", ", top2)}]");

var total = Solucion.TotalIngresosPagados(datos);
check("TotalIngresosPagados suma solo pedidos pagados", total == 470.75m, $"Esperado 470.75, obtenido {total}");

check("Funciona con lista vacía",
    Solucion.TopClientesPagados(new(), 3).Count == 0 && Solucion.TotalIngresosPagados(new()) == 0m,
    "Debe devolver lista vacía y 0m.");
'''
    },

    # =========================================================================
    # MÓDULO 2: FICHEROS Y STREAMS
    # =========================================================================
    {
        "id": "cs-04-leer-texto",
        "index": 4,
        "module": "Ficheros y streams",
        "level": "Básico",
        "duration": "7 min",
        "title": "Leer ficheros con StreamReader y using",
        "summary": "Abre archivos de texto reales en UTF-8 liberando siempre los recursos del sistema con using var.",
        "theory": [
            {
                "type": "p",
                "text": "En .NET todo objeto que accede a archivos o conexiones implementa IDisposable. Escribir using var lector = new StreamReader(...) garantiza que .Dispose() cierre el archivo automáticamente al salir del método, incluso si ocurre una excepción (equivalente a with open en Python)."
            },
            {
                "type": "code",
                "label": "Lectura eficiente línea a línea con StreamReader",
                "code": 'using System.Text;\n\nusing var lector = new StreamReader("clientes.txt", Encoding.UTF8);\nwhile (lector.ReadLine() is string linea)\n{\n    var limpia = linea.Trim();\n    if (limpia.Length > 0)\n        Console.WriteLine(limpia);\n}'
            },
            {
                "type": "tip",
                "text": "Para archivos pequeños File.ReadLines(ruta, Encoding.UTF8) también lee en streaming sin cargar todo el archivo de golpe en RAM. Inspecciona clientes.txt en «Archivos y API»."
            }
        ],
        "quiz": {
            "question": "¿Qué diferencia hay entre File.ReadAllLines() y File.ReadLines()?",
            "options": [
                "ReadAllLines carga todas las líneas en un array en memoria; ReadLines las va leyendo de forma perezosa una a una",
                "ReadLines solo lee la primera línea",
                "Son idénticos en uso de memoria"
            ],
            "answer": 0,
            "explanation": "Con archivos grandes (cientos de MB), ReadLines() o StreamReader evitan saturar la RAM."
        },
        "task": "Implementa LeerClientes(string ruta) para leer clientes.txt en UTF-8 devolviendo una List<string> limpia sin líneas vacías ni comentarios '#'.",
        "requirements": [
            "Si el archivo no existe (File.Exists(ruta) == false), devuelve una lista vacía sin lanzar excepción.",
            "Limpia espacios alrededor de cada línea con .Trim().",
            "Descarta líneas vacías y líneas que empiecen por '#'."
        ],
        "starter_code": '''using System.Text;

public static class Solucion
{
    public static List<string> LeerClientes(string ruta)
    {
        var clientes = new List<string>();
        // Comprueba si existe, lee en UTF-8 con StreamReader y filtra
        return clientes;
    }

    public static void Ejecutar()
    {
        foreach (var c in LeerClientes("clientes.txt"))
            Console.WriteLine($"- {c}");
    }
}
''',
        "hints": [
            "Al inicio: if (!File.Exists(ruta)) return clientes;",
            "Usa using var sr = new StreamReader(ruta, Encoding.UTF8); y dentro del while comprueba !string.IsNullOrEmpty(limpia) && !limpia.StartsWith('#')."
        ],
        "solution": '''using System.Text;

public static class Solucion
{
    public static List<string> LeerClientes(string ruta)
    {
        var clientes = new List<string>();
        if (!File.Exists(ruta))
            return clientes;

        using var sr = new StreamReader(ruta, Encoding.UTF8);
        while (sr.ReadLine() is string linea)
        {
            var limpia = linea.Trim();
            if (limpia.Length > 0 && !limpia.StartsWith('#'))
                clientes.Add(limpia);
        }
        return clientes;
    }

    public static void Ejecutar()
    {
        foreach (var c in LeerClientes("clientes.txt"))
            Console.WriteLine($"- {c}");
    }
}
''',
        "sandbox_files": {
            "clientes.txt": "# Exportación semanal de clientes\nAna Ruiz\n\n   Carlos Peña  \n# Cuenta inactiva\nMaría López\n\n"
        },
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var res = Solucion.LeerClientes("clientes.txt");
var esp = new[] { "Ana Ruiz", "Carlos Peña", "María López" };
check("Lee clientes.txt en UTF-8 limpiando vacías, espacios y comentarios",
    res.SequenceEqual(esp),
    $"Esperado [{string.Join(", ", esp)}], obtenido [{string.Join(", ", res)}]");

var vacio = Solucion.LeerClientes("no_existe_123.txt");
check("Si el archivo no existe devuelve lista vacía sin fallar", vacio != null && vacio.Count == 0, "Debe devolver lista vacía.");
'''
    },
    {
        "id": "cs-05-escribir-logs",
        "index": 5,
        "module": "Ficheros y streams",
        "level": "Práctico",
        "duration": "7 min",
        "title": "Escribir logs con StreamWriter y Path",
        "summary": "Crea directorios si faltan, combina rutas multiplataforma y añade registros sin sobrescribir.",
        "theory": [
            {
                "type": "p",
                "text": "Nunca concatenes rutas a mano con \"\\\\\" o \"/\". Usa Path.Combine(carpeta, archivo) para que tu código funcione en Windows y Linux. Para añadir líneas al final de un fichero pasa append: true a StreamWriter."
            },
            {
                "type": "code",
                "label": "Añadir línea en modo append con UTF-8",
                "code": 'using System.Text;\n\nvar dir = Path.GetDirectoryName(ruta);\nif (!string.IsNullOrEmpty(dir))\n    Directory.CreateDirectory(dir);\n\nusing var sw = new StreamWriter(ruta, append: true, Encoding.UTF8);\nsw.WriteLine("[INFO] Proceso finalizado");'
            },
            {
                "type": "tip",
                "text": "Pulsa «Ejecutar» y abre la pestaña «Archivos y API»: verás auditoria.log marcado como «Modificado» con tu nueva entrada al final."
            }
        ],
        "quiz": {
            "question": "¿Qué hace el segundo argumento de new StreamWriter(ruta, append: true)?",
            "options": [
                "Borra el archivo antes de escribir",
                "Conserva el contenido previo y añade las nuevas líneas al final",
                "Comprime el archivo en formato GZip"
            ],
            "answer": 1,
            "explanation": "Con append: true el puntero se coloca al final sin truncar el historial existente."
        },
        "task": "Implementa RegistrarEvento(string ruta, string nivel, string mensaje) para añadir una entrada formateada a auditoria.log sin borrar lo previo.",
        "requirements": [
            "Si la ruta incluye un subdirectorio que no existe, créalo con Directory.CreateDirectory(...).",
            "Abre el archivo en modo append: true con Encoding.UTF8.",
            "Escribe exactamente: \"[NIVEL] mensaje\" (nivel en mayúsculas con ToUpperInvariant())."
        ],
        "starter_code": '''using System.Text;

public static class Solucion
{
    public static void RegistrarEvento(string ruta, string nivel, string mensaje)
    {
        // Crea carpeta si hace falta y añade "[NIVEL] mensaje"
    }

    public static void Ejecutar()
    {
        RegistrarEvento("auditoria.log", "info", "Importación completada");
        Console.WriteLine(File.ReadAllText("auditoria.log"));
    }
}
''',
        "hints": [
            "var dir = Path.GetDirectoryName(ruta); if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);",
            "using var sw = new StreamWriter(ruta, append: true, Encoding.UTF8); sw.WriteLine($\"[{nivel.Trim().ToUpperInvariant()}] {mensaje}\");"
        ],
        "solution": '''using System.Text;

public static class Solucion
{
    public static void RegistrarEvento(string ruta, string nivel, string mensaje)
    {
        var dir = Path.GetDirectoryName(ruta);
        if (!string.IsNullOrEmpty(dir))
            Directory.CreateDirectory(dir);

        using var sw = new StreamWriter(ruta, append: true, new UTF8Encoding(false));
        sw.WriteLine($"[{nivel.Trim().ToUpperInvariant()}] {mensaje}");
    }

    public static void Ejecutar()
    {
        RegistrarEvento("auditoria.log", "info", "Importación completada");
        Console.WriteLine(File.ReadAllText("auditoria.log"));
    }
}
''',
        "sandbox_files": {
            "auditoria.log": "[INFO] Arranque del servicio\n"
        },
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
File.WriteAllText("log_test.log", "[INFO] Previa\n");
Solucion.RegistrarEvento("log_test.log", "warn", "Memoria al 80%");
Solucion.RegistrarEvento("log_test.log", "error", "Timeout SQL");
var lineas = File.ReadAllLines("log_test.log");
check("Conserva líneas previas y añade con formato [NIVEL] mensaje",
    lineas.SequenceEqual(new[] { "[INFO] Previa", "[WARN] Memoria al 80%", "[ERROR] Timeout SQL" }),
    $"Obtenido: [{string.Join(" | ", lineas)}]");

var rutaSub = Path.Combine("subcarpeta_logs", "app.log");
Solucion.RegistrarEvento(rutaSub, "info", "Directorio creado");
check("Crea directorios intermedios si no existen",
    File.Exists(rutaSub) && File.ReadAllText(rutaSub).Trim() == "[INFO] Directorio creado",
    "No se creó la subcarpeta o el contenido no coincide.");
'''
    },
    {
        "id": "cs-06-csv",
        "index": 6,
        "module": "Ficheros y streams",
        "level": "Práctico",
        "duration": "9 min",
        "title": "Parsear CSV con CultureInfo.InvariantCulture",
        "summary": "Evita el fallo clásico de Windows en español al convertir decimales con punto ('18.90') desde CSV.",
        "theory": [
            {
                "type": "p",
                "text": "En Windows configurado en español, decimal.Parse(\"18.90\") interpreta el punto como separador de miles y devuelve 1890 en vez de 18,90. Al leer CSV, XML o APIs, pasa SIEMPRE CultureInfo.InvariantCulture."
            },
            {
                "type": "code",
                "label": "Conversión segura independiente del idioma del PC",
                "code": 'using System.Globalization;\n\nvar partes = "Pluma,18.90,5".Split(\',\');\nvar nombre = partes[0].Trim();\nvar precio = decimal.Parse(partes[1], CultureInfo.InvariantCulture);\nvar stock = int.Parse(partes[2], CultureInfo.InvariantCulture);'
            },
            {
                "type": "warn",
                "text": "Olvidar CultureInfo.InvariantCulture es uno de los bugs más caros en producción en aplicaciones .NET en España y Latinoamérica."
            }
        ],
        "quiz": {
            "question": "¿Qué puede pasar si ejecutas decimal.Parse(\"4.50\") sin CultureInfo en un Windows en español?",
            "options": [
                "Devuelve siempre 4.5",
                "Puede interpretar el punto como separador de miles y devolver 450",
                "No compila en .NET 10"
            ],
            "answer": 1,
            "explanation": "En cultura es-ES el separador decimal es la coma; CultureInfo.InvariantCulture garantiza el punto decimal."
        },
        "task": "Implementa CargarCsv(string ruta) que lea productos.csv (cabecera: nombre,precio,stock) y devuelva List<ItemCsv>.",
        "requirements": [
            "Salta la primera línea (cabecera) e ignora líneas vacías.",
            "Usa CultureInfo.InvariantCulture al parsear precio (decimal) y stock (int).",
            "Si una fila está mal formada (menos de 3 columnas o número inválido), omítela con TryParse sin romper el proceso."
        ],
        "starter_code": '''using System.Globalization;
using System.Text;

public record ItemCsv(string Nombre, decimal Precio, int Stock);

public static class Solucion
{
    public static List<ItemCsv> CargarCsv(string ruta)
    {
        var items = new List<ItemCsv>();
        // Lee productos.csv saltando la cabecera y usando TryParse + InvariantCulture
        return items;
    }

    public static void Ejecutar()
    {
        foreach (var it in CargarCsv("productos.csv"))
            Console.WriteLine($"{it.Nombre} -> {it.Precio} EUR ({it.Stock})");
    }
}
''',
        "hints": [
            "Con File.ReadLines(ruta, Encoding.UTF8).Skip(1) saltas directamente la cabecera.",
            "Valida decimal.TryParse(cols[1], NumberStyles.Number, CultureInfo.InvariantCulture, out var precio)."
        ],
        "solution": '''using System.Globalization;
using System.Text;

public record ItemCsv(string Nombre, decimal Precio, int Stock);

public static class Solucion
{
    public static List<ItemCsv> CargarCsv(string ruta)
    {
        var items = new List<ItemCsv>();
        foreach (var linea in File.ReadLines(ruta, Encoding.UTF8).Skip(1))
        {
            if (string.IsNullOrWhiteSpace(linea))
                continue;
            var cols = linea.Split(',');
            if (cols.Length < 3)
                continue;

            var nombre = cols[0].Trim();
            if (decimal.TryParse(cols[1].Trim(), NumberStyles.Number, CultureInfo.InvariantCulture, out var precio)
                && int.TryParse(cols[2].Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, out var stock))
            {
                items.Add(new ItemCsv(nombre, precio, stock));
            }
        }
        return items;
    }

    public static void Ejecutar()
    {
        foreach (var it in CargarCsv("productos.csv"))
            Console.WriteLine($"{it.Nombre} -> {it.Precio} EUR ({it.Stock})");
    }
}
''',
        "sandbox_files": {
            "productos.csv": "nombre,precio,stock\nCuaderno A5,4.50,20\nPluma,18.90,5\nFilaCorrupta,N/A,3\nLámpara,32.00,4\n"
        },
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var items = Solucion.CargarCsv("productos.csv");
check("Carga las 3 filas válidas e ignora la corrupta", items.Count == 3, $"Esperadas 3 filas, obtenidas {items.Count}");
if (items.Count == 3)
{
    check("Parsea decimales con punto correctamente (4.50 y 18.90)",
        items[0].Precio == 4.50m && items[1].Precio == 18.90m && items[2].Precio == 32.00m,
        $"Precios obtenidos: {items[0].Precio}, {items[1].Precio}, {items[2].Precio}");
    check("Conserva nombres UTF-8 y stocks enteros",
        items[2].Nombre == "Lámpara" && items[0].Stock == 20,
        $"Obtenido: {items[2].Nombre}, stock={items[0].Stock}");
}
'''
    },

    # =========================================================================
    # MÓDULO 3: JSON Y XML
    # =========================================================================
    {
        "id": "cs-07-json-leer",
        "index": 7,
        "module": "JSON y XML",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Deserializar JSON con System.Text.Json",
        "summary": "Convierte archivos JSON en objetos fuertemente tipados de C# sin librerías externas.",
        "theory": [
            {
                "type": "p",
                "text": "System.Text.Json viene integrado en .NET y es muy rápido. Como en JSON las claves suelen ir en camelCase (\"totalEur\") y en C# las propiedades van en PascalCase (TotalEur), activa siempre PropertyNameCaseInsensitive = true."
            },
            {
                "type": "code",
                "label": "Leer una lista de records desde JSON",
                "code": 'using System.Text.Json;\n\nvar json = File.ReadAllText("pedidos.json");\nvar opciones = new JsonSerializerOptions { PropertyNameCaseInsensitive = true };\nvar pedidos = JsonSerializer.Deserialize<List<PedidoJson>>(json, opciones) ?? new();'
            },
            {
                "type": "tip",
                "text": "Si una clave JSON tiene un nombre diferente al de tu propiedad C# (por ejemplo \"es_vip\"), puedes mapearla con [JsonPropertyName(\"es_vip\")]."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si deserializas {\"nombre\": \"Ana\"} en record Usuario(string Nombre) sin PropertyNameCaseInsensitive?",
            "options": [
                "Funciona siempre sin distinción de mayúsculas",
                "Nombre queda null porque System.Text.Json distingue mayúsculas por defecto",
                "Convierte la propiedad a minúsculas"
            ],
            "answer": 1,
            "explanation": "Por defecto System.Text.Json es sensible a mayúsculas/minúsculas; activa PropertyNameCaseInsensitive = true."
        },
        "task": "Implementa ImporteEntregados(string rutaJson) que lea pedidos.json y devuelva la suma decimal de los pedidos con Estado == \"entregado\" (sin distinguir mayúsculas).",
        "requirements": [
            "Deserializa el JSON en List<PedidoDto> usando PropertyNameCaseInsensitive = true.",
            "Filtra los pedidos cuyo Estado sea \"entregado\" (OrdinalIgnoreCase).",
            "Devuelve la suma de Total redondeada a 2 decimales."
        ],
        "starter_code": '''using System.Text.Json;

public record PedidoDto(int Id, string Cliente, decimal Total, string Estado);

public static class Solucion
{
    public static decimal ImporteEntregados(string rutaJson)
    {
        // Lee rutaJson, deserializa y suma los pedidos con estado "entregado"
        return 0m;
    }

    public static void Ejecutar()
    {
        Console.WriteLine($"Total entregados: {ImporteEntregados("pedidos.json")} EUR");
    }
}
''',
        "hints": [
            "Crea var opts = new JsonSerializerOptions { PropertyNameCaseInsensitive = true };",
            "Compara con string.Equals(p.Estado, \"entregado\", StringComparison.OrdinalIgnoreCase)."
        ],
        "solution": '''using System.Text.Json;

public record PedidoDto(int Id, string Cliente, decimal Total, string Estado);

public static class Solucion
{
    public static decimal ImporteEntregados(string rutaJson)
    {
        var json = File.ReadAllText(rutaJson);
        var opts = new JsonSerializerOptions { PropertyNameCaseInsensitive = true };
        var lista = JsonSerializer.Deserialize<List<PedidoDto>>(json, opts) ?? new();
        var suma = lista
            .Where(p => string.Equals(p.Estado, "entregado", StringComparison.OrdinalIgnoreCase))
            .Sum(p => p.Total);
        return Math.Round(suma, 2);
    }

    public static void Ejecutar()
    {
        Console.WriteLine($"Total entregados: {ImporteEntregados("pedidos.json")} EUR");
    }
}
''',
        "sandbox_files": {
            "pedidos.json": "[\n  {\"id\": 101, \"cliente\": \"Ana\", \"total\": 84.50, \"estado\": \"entregado\"},\n  {\"id\": 102, \"cliente\": \"Luis\", \"total\": 120.00, \"estado\": \"pendiente\"},\n  {\"id\": 103, \"cliente\": \"Sofía\", \"total\": 45.25, \"estado\": \"Entregado\"},\n  {\"id\": 104, \"cliente\": \"Raúl\", \"total\": 19.90, \"estado\": \"cancelado\"}\n]\n"
        },
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var total = Solucion.ImporteEntregados("pedidos.json");
check("Deserializa camelCase y suma solo los pedidos entregados (84.50 + 45.25)",
    total == 129.75m,
    $"Esperado 129.75, obtenido {total}");

File.WriteAllText("vacio.json", "[]");
check("Array JSON vacío devuelve 0", Solucion.ImporteEntregados("vacio.json") == 0m, "Debe devolver 0.");
'''
    },
    {
        "id": "cs-08-json-escribir",
        "index": 8,
        "module": "JSON y XML",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Exportar informes JSON en camelCase",
        "summary": "Serializa objetos C# a archivos JSON legibles, indentados y con tildes intactas.",
        "theory": [
            {
                "type": "p",
                "text": "Al exportar JSON desde .NET, JsonSerializerOptions te permite activar WriteIndented = true para que sea legible, PropertyNamingPolicy = JsonNamingPolicy.CamelCase para respetar el estándar JSON y JavaScriptEncoder.UnsafeRelaxedJsonEscaping para conservar tildes sin escaparlas."
            },
            {
                "type": "code",
                "label": "Guardar JSON indentado en camelCase",
                "code": 'using System.Text.Encodings.Web;\nusing System.Text.Json;\n\nvar opciones = new JsonSerializerOptions\n{\n    WriteIndented = true,\n    PropertyNamingPolicy = JsonNamingPolicy.CamelCase,\n    Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping,\n};\nvar texto = JsonSerializer.Serialize(informe, opciones);\nFile.WriteAllText("resumen.json", texto);'
            },
            {
                "type": "tip",
                "text": "Tras pulsar «Ejecutar», abre «Archivos y API» para comprobar el contenido exacto del nuevo archivo resumen.json."
            }
        ],
        "quiz": {
            "question": "¿Qué hace PropertyNamingPolicy = JsonNamingPolicy.CamelCase al serializar TotalProductos?",
            "options": [
                "Lo convierte en total_productos",
                "Lo convierte en totalProductos",
                "Lo convierte en TOTALPRODUCTOS"
            ],
            "answer": 1,
            "explanation": "CamelCase pasa la primera letra a minúscula (TotalProductos -> totalProductos)."
        },
        "task": "Implementa ExportarResumen(List<VentaItem> ventas, string rutaSalida) que calcule el resumen, lo escriba en JSON indentado en camelCase y lo devuelva.",
        "requirements": [
            "Calcula TotalLineas (número de elementos), UnidadesTotales (suma de Unidades) e ImporteTotal (suma de Precio * Unidades redondeada a 2 decimales).",
            "Serializa el record ResumenVentas en rutaSalida con WriteIndented = true y JsonNamingPolicy.CamelCase.",
            "Devuelve el ResumenVentas generado."
        ],
        "starter_code": '''using System.Text.Json;

public record VentaItem(string Producto, decimal Precio, int Unidades);
public record ResumenVentas(int TotalLineas, int UnidadesTotales, decimal ImporteTotal);

public static class Solucion
{
    public static ResumenVentas ExportarResumen(List<VentaItem> ventas, string rutaSalida)
    {
        // Calcula métricas, serializa a rutaSalida en camelCase e indentado y devuelve el record
        return new ResumenVentas(0, 0, 0m);
    }

    public static void Ejecutar()
    {
        var ventas = new List<VentaItem>
        {
            new("Café", 12.50m, 4),
            new("Taza", 8.00m, 6),
        };
        var r = ExportarResumen(ventas, "resumen.json");
        Console.WriteLine(r);
    }
}
''',
        "hints": [
            "var importe = Math.Round(ventas.Sum(v => v.Precio * v.Unidades), 2);",
            "Serializa con PropertyNamingPolicy = JsonNamingPolicy.CamelCase y WriteIndented = true."
        ],
        "solution": '''using System.Text.Encodings.Web;
using System.Text.Json;

public record VentaItem(string Producto, decimal Precio, int Unidades);
public record ResumenVentas(int TotalLineas, int UnidadesTotales, decimal ImporteTotal);

public static class Solucion
{
    public static ResumenVentas ExportarResumen(List<VentaItem> ventas, string rutaSalida)
    {
        var resumen = new ResumenVentas(
            TotalLineas: ventas.Count,
            UnidadesTotales: ventas.Sum(v => v.Unidades),
            ImporteTotal: Math.Round(ventas.Sum(v => v.Precio * v.Unidades), 2)
        );

        var opts = new JsonSerializerOptions
        {
            WriteIndented = true,
            PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
            Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping,
        };
        File.WriteAllText(rutaSalida, JsonSerializer.Serialize(resumen, opts));
        return resumen;
    }

    public static void Ejecutar()
    {
        var ventas = new List<VentaItem>
        {
            new("Café", 12.50m, 4),
            new("Taza", 8.00m, 6),
        };
        var r = ExportarResumen(ventas, "resumen.json");
        Console.WriteLine(r);
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var muestra = new List<VentaItem>
{
    new("Café", 12.50m, 4),
    new("Taza", 8.25m, 2),
};
var r = Solucion.ExportarResumen(muestra, "test_resumen.json");
check("Calcula TotalLineas=2, UnidadesTotales=6, ImporteTotal=66.50",
    r.TotalLineas == 2 && r.UnidadesTotales == 6 && r.ImporteTotal == 66.50m,
    $"Obtenido {r}");
check("Crea el archivo JSON en disco", File.Exists("test_resumen.json"), "No existe test_resumen.json");
if (File.Exists("test_resumen.json"))
{
    var txt = File.ReadAllText("test_resumen.json");
    check("Serializa en camelCase e indentado",
        txt.Contains("\"totalLineas\"") && txt.Contains("\"unidadesTotales\"") && txt.Contains("\"importeTotal\"") && txt.Contains("\n"),
        $"JSON generado:\n{txt}");
}
'''
    },
    {
        "id": "cs-09-xml-linq",
        "index": 9,
        "module": "JSON y XML",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Leer y consultar XML con XDocument",
        "summary": "Combina LINQ con System.Xml.Linq para extraer elementos y atributos de documentos XML.",
        "theory": [
            {
                "type": "p",
                "text": "En entornos empresariales y facturación (facturas electrónicas, feeds, configuraciones .NET) el formato XML sigue muy vivo. XDocument (LINQ to XML) permite recorrer nodos con .Descendants(\"etiqueta\"), leer subelementos con (string)e.Element(\"...\") y atributos con (string)e.Attribute(\"...\")."
            },
            {
                "type": "code",
                "label": "Consultar nodos XML con XDocument",
                "code": 'using System.Xml.Linq;\n\nvar doc = XDocument.Load("catalogo.xml");\nvar titulos = doc.Descendants("curso")\n    .Where(x => (string)x.Attribute("nivel") == "basico")\n    .Select(x => (string)x.Element("titulo"))\n    .ToList();'
            },
            {
                "type": "tip",
                "text": "Hacer cast directo (decimal)nodo.Element(\"precio\") en LINQ to XML ya usa formato invariante (punto decimal) automáticamente."
            }
        ],
        "quiz": {
            "question": "¿Qué método de XDocument devuelve todos los elementos descendientes con un nombre dado?",
            "options": [
                "doc.FindAll()",
                "doc.Descendants(\"nombre\")",
                "doc.GetTags(\"nombre\")"
            ],
            "answer": 1,
            "explanation": "Descendants(\"nombre\") recorre el árbol XML y devuelve un IEnumerable<XElement> listo para usar con LINQ."
        },
        "task": "Inspecciona catalogo.xml y escribe CursosActivos(string rutaXml, decimal precioMaximo) devolviendo los títulos de cursos con atributo activo=\"true\" y precio <= precioMaximo, ordenados alfabéticamente.",
        "requirements": [
            "Carga el archivo con XDocument.Load(rutaXml).",
            "Filtra los nodos <curso> donde el atributo activo sea true ((bool?)e.Attribute(\"activo\") == true).",
            "Filtra donde <precio> <= precioMaximo y devuelve los <titulo> ordenados alfabéticamente."
        ],
        "starter_code": '''using System.Xml.Linq;

public static class Solucion
{
    public static List<string> CursosActivos(string rutaXml, decimal precioMaximo)
    {
        // Consulta catalogo.xml con XDocument y LINQ
        return new List<string>();
    }

    public static void Ejecutar()
    {
        foreach (var t in CursosActivos("catalogo.xml", 40m))
            Console.WriteLine($"- {t}");
    }
}
''',
        "hints": [
            "Usa doc.Descendants(\"curso\").Where(c => (bool?)c.Attribute(\"activo\") == true && (decimal)c.Element(\"precio\") <= precioMaximo).",
            "Termina con .Select(c => (string)c.Element(\"titulo\")).OrderBy(t => t).ToList()."
        ],
        "solution": '''using System.Xml.Linq;

public static class Solucion
{
    public static List<string> CursosActivos(string rutaXml, decimal precioMaximo)
    {
        var doc = XDocument.Load(rutaXml);
        return doc.Descendants("curso")
            .Where(c => (bool?)c.Attribute("activo") == true
                     && (decimal)c.Element("precio") <= precioMaximo)
            .Select(c => ((string)c.Element("titulo")).Trim())
            .OrderBy(t => t, StringComparer.Ordinal)
            .ToList();
    }

    public static void Ejecutar()
    {
        foreach (var t in CursosActivos("catalogo.xml", 40m))
            Console.WriteLine($"- {t}");
    }
}
''',
        "sandbox_files": {
            "catalogo.xml": "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<catalogo>\n  <curso id=\"1\" activo=\"true\">\n    <titulo>SQL Esencial</titulo>\n    <precio>29.90</precio>\n  </curso>\n  <curso id=\"2\" activo=\"false\">\n    <titulo>XML Legacy</titulo>\n    <precio>15.00</precio>\n  </curso>\n  <curso id=\"3\" activo=\"true\">\n    <titulo>C# y ADO.NET</titulo>\n    <precio>39.00</precio>\n  </curso>\n  <curso id=\"4\" activo=\"true\">\n    <titulo>Arquitectura Distribuida</titulo>\n    <precio>65.00</precio>\n  </curso>\n</catalogo>\n"
        },
        "sandbox_sqlite": {},
        "api_endpoints": [],
        "tests_code": r'''
var r1 = Solucion.CursosActivos("catalogo.xml", 40m);
check("Filtra activo='true' y precio <= 40 ordenados alfabéticamente",
    r1.SequenceEqual(new[] { "C# y ADO.NET", "SQL Esencial" }),
    $"Esperado [C# y ADO.NET, SQL Esencial], obtenido [{string.Join(", ", r1)}]");

var r2 = Solucion.CursosActivos("catalogo.xml", 100m);
check("Con precioMaximo=100 sigue excluyendo inactivos",
    r2.Count == 3 && !r2.Contains("XML Legacy"),
    $"Obtenido [{string.Join(", ", r2)}]");
'''
    },

    # =========================================================================
    # MÓDULO 4: SQLITE Y ADO.NET (BASES DE DATOS REALES)
    # =========================================================================
    {
        "id": "cs-10-sqlite-select",
        "index": 10,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "9 min",
        "title": "Conectar a SQLite y leer con SqliteDataReader",
        "summary": "Abre una base de datos SQLite real con Microsoft.Data.Sqlite y mapea filas a records de C#.",
        "theory": [
            {
                "type": "p",
                "text": "ADO.NET es la base de todo acceso a bases de datos en .NET (Dapper y Entity Framework funcionan por encima). El flujo siempre sigue tres objetos desechables con using var: Connection -> Command -> DataReader."
            },
            {
                "type": "code",
                "label": "Leer filas de biblioteca.db con SqliteDataReader",
                "code": 'using Microsoft.Data.Sqlite;\n\nusing var conn = new SqliteConnection("Data Source=biblioteca.db");\nconn.Open();\n\nusing var cmd = conn.CreateCommand();\ncmd.CommandText = "SELECT id, titulo, precio FROM libros ORDER BY id";\n\nusing var reader = cmd.ExecuteReader();\nwhile (reader.Read())\n{\n    int id = reader.GetInt32(0);\n    string titulo = reader.GetString(1);\n    decimal precio = reader.GetDecimal(2);\n    Console.WriteLine($"{id}: {titulo} ({precio} EUR)");\n}'
            },
            {
                "type": "tip",
                "text": "Abre la pestaña «Archivos y API» a la derecha: hemos incluido un visor automático de tablas SQLite para que inspecciones el contenido real de biblioteca.db."
            }
        ],
        "quiz": {
            "question": "¿Qué método de SqliteCommand se usa para ejecutar una consulta SELECT que devuelve varias filas?",
            "options": [
                "ExecuteNonQuery()",
                "ExecuteReader()",
                "ExecuteUpdate()"
            ],
            "answer": 1,
            "explanation": "ExecuteReader() devuelve un cursor de solo lectura (SqliteDataReader); ExecuteScalar() un único valor y ExecuteNonQuery() filas afectadas."
        },
        "task": "Implementa ObtenerLibrosDisponibles(string dbPath) para consultar biblioteca.db y devolver los libros con disponible = 1 ordenados por titulo ascendente.",
        "requirements": [
            "Conecta usando $\"Data Source={dbPath}\" y using var.",
            "Consulta id, titulo, autor y precio de la tabla libros donde disponible = 1, ordenados por titulo ASC.",
            "Mapea cada fila a un record LibroDb(int Id, string Titulo, string Autor, decimal Precio)."
        ],
        "starter_code": '''using Microsoft.Data.Sqlite;

public record LibroDb(int Id, string Titulo, string Autor, decimal Precio);

public static class Solucion
{
    public static List<LibroDb> ObtenerLibrosDisponibles(string dbPath)
    {
        var lista = new List<LibroDb>();
        // Abre SqliteConnection, ejecuta el SELECT y lee con SqliteDataReader
        return lista;
    }

    public static void Ejecutar()
    {
        foreach (var l in ObtenerLibrosDisponibles("biblioteca.db"))
            Console.WriteLine($"{l.Titulo} - {l.Autor} ({l.Precio} EUR)");
    }
}
''',
        "hints": [
            "SQL: SELECT id, titulo, autor, precio FROM libros WHERE disponible = 1 ORDER BY titulo ASC",
            "Dentro de while (reader.Read()): lista.Add(new LibroDb(reader.GetInt32(0), reader.GetString(1), reader.GetString(2), reader.GetDecimal(3)));"
        ],
        "solution": '''using Microsoft.Data.Sqlite;

public record LibroDb(int Id, string Titulo, string Autor, decimal Precio);

public static class Solucion
{
    public static List<LibroDb> ObtenerLibrosDisponibles(string dbPath)
    {
        var lista = new List<LibroDb>();
        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();

        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT id, titulo, autor, precio
            FROM libros
            WHERE disponible = 1
            ORDER BY titulo ASC;";

        using var reader = cmd.ExecuteReader();
        while (reader.Read())
        {
            lista.Add(new LibroDb(
                reader.GetInt32(0),
                reader.GetString(1),
                reader.GetString(2),
                reader.GetDecimal(3)
            ));
        }
        return lista;
    }

    public static void Ejecutar()
    {
        foreach (var l in ObtenerLibrosDisponibles("biblioteca.db"))
            Console.WriteLine($"{l.Titulo} - {l.Autor} ({l.Precio} EUR)");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "biblioteca.db": BIBLIOTECA_SQL
        },
        "api_endpoints": [],
        "tests_code": r'''
var res = Solucion.ObtenerLibrosDisponibles("biblioteca.db");
check("Devuelve los 3 libros con disponible = 1", res.Count == 3, $"Esperados 3, obtenidos {res.Count}");
var titulos = res.Select(x => x.Titulo).ToList();
var esperado = new[] { "C# en profundidad", "Clean Architecture", "Designing Data-Intensive Apps" };
check("Ordenados alfabéticamente por titulo",
    titulos.SequenceEqual(esperado),
    $"Esperado [{string.Join(", ", esperado)}], obtenido [{string.Join(", ", titulos)}]");
if (res.Count == 3)
{
    check("Mapea autor y precio correctamente",
        res[0].Autor == "Jon Skeet" && res[0].Precio == 42.50m,
        $"Obtenido autor={res[0].Autor}, precio={res[0].Precio}");
}
'''
    },
    {
        "id": "cs-11-sqlite-parametros",
        "index": 11,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Consultas parametrizadas (seguridad SQL)",
        "summary": "Pasa filtros externos con @parametros para bloquear inyección SQL y evitar errores con comillas.",
        "theory": [
            {
                "type": "p",
                "text": "Regla de oro del acceso a datos: JAMÁS interpoles valores del usuario dentro de una cadena SQL ($\"WHERE categoria = '{cat}'\"). Si alguien introduce \"' OR '1'='1\", alteraría la consulta y expondría toda la base de datos."
            },
            {
                "type": "code",
                "label": "Parámetros seguros con AddWithValue",
                "code": 'using var cmd = conn.CreateCommand();\ncmd.CommandText = @"\n    SELECT titulo FROM libros\n    WHERE categoria = @cat AND precio <= @max\n    ORDER BY precio ASC;";\ncmd.Parameters.AddWithValue("@cat", categoria);\ncmd.Parameters.AddWithValue("@max", precioMax);'
            },
            {
                "type": "warn",
                "text": "La prueba automática de esta lección lanzará un intento de inyección SQL (\"' OR '1'='1\") contra tu método para verificar que usas parámetros de verdad."
            }
        ],
        "quiz": {
            "question": "¿Por qué las consultas parametrizadas previenen la inyección SQL?",
            "options": [
                "Porque cifran toda la base de datos",
                "Porque el motor SQL separa la estructura de la consulta de los datos del parámetro",
                "Porque eliminan automáticamente los espacios del texto"
            ],
            "answer": 1,
            "explanation": "El valor del parámetro se trata siempre como un literal de dato, nunca como código SQL ejecutable."
        },
        "task": "Implementa BuscarPorCategoriaYPrecio(string dbPath, string categoria, decimal precioMax) en biblioteca.db usando parámetros @categoria y @precioMax.",
        "requirements": [
            "Usa cmd.Parameters.AddWithValue para ambos filtros (sin concatenar strings en el SQL).",
            "Devuelve List<string> con los títulos cuya categoria coincida exactamente y precio <= precioMax.",
            "Ordena los títulos por precio ascendente."
        ],
        "starter_code": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static List<string> BuscarPorCategoriaYPrecio(string dbPath, string categoria, decimal precioMax)
    {
        var titulos = new List<string>();
        // Consulta biblioteca.db con @categoria y @precioMax
        return titulos;
    }

    public static void Ejecutar()
    {
        var r = BuscarPorCategoriaYPrecio("biblioteca.db", "datos", 50m);
        Console.WriteLine(string.Join(" | ", r));
    }
}
''',
        "hints": [
            "SQL: SELECT titulo FROM libros WHERE categoria = @categoria AND precio <= @precioMax ORDER BY precio ASC",
            "Pasa cmd.Parameters.AddWithValue(\"@categoria\", categoria) y cmd.Parameters.AddWithValue(\"@precioMax\", precioMax)."
        ],
        "solution": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static List<string> BuscarPorCategoriaYPrecio(string dbPath, string categoria, decimal precioMax)
    {
        var titulos = new List<string>();
        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();

        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT titulo
            FROM libros
            WHERE categoria = @categoria AND precio <= @precioMax
            ORDER BY precio ASC;";
        cmd.Parameters.AddWithValue("@categoria", categoria);
        cmd.Parameters.AddWithValue("@precioMax", precioMax);

        using var reader = cmd.ExecuteReader();
        while (reader.Read())
            titulos.Add(reader.GetString(0));
        return titulos;
    }

    public static void Ejecutar()
    {
        var r = BuscarPorCategoriaYPrecio("biblioteca.db", "datos", 50m);
        Console.WriteLine(string.Join(" | ", r));
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "biblioteca.db": BIBLIOTECA_SQL
        },
        "api_endpoints": [],
        "tests_code": r'''
var r1 = Solucion.BuscarPorCategoriaYPrecio("biblioteca.db", "datos", 50m);
check("Filtra categoría 'datos' con precio <= 50 ordenados por precio",
    r1.SequenceEqual(new[] { "SQL Práctico", "Designing Data-Intensive Apps" }),
    $"Obtenido [{string.Join(", ", r1)}]");

var r2 = Solucion.BuscarPorCategoriaYPrecio("biblioteca.db", "csharp", 45m);
check("Filtra categoría 'csharp' con precio <= 45",
    r2.SequenceEqual(new[] { "C# en profundidad" }),
    $"Obtenido [{string.Join(", ", r2)}]");

var sqli = Solucion.BuscarPorCategoriaYPrecio("biblioteca.db", "' OR '1'='1", 999m);
check("Resiste inyección SQL (\"' OR '1'='1\" devuelve lista vacía)",
    sqli.Count == 0,
    $"Vulnerable a SQL Injection: devolvió {sqli.Count} filas.");
'''
    },
    {
        "id": "cs-12-sqlite-crud",
        "index": 12,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "10 min",
        "title": "CRUD con ExecuteNonQuery y last_insert_rowid()",
        "summary": "Inserta registros recuperando el id autogenerado, actualiza stock y borra filas de forma segura.",
        "theory": [
            {
                "type": "p",
                "text": "Para operaciones que modifican datos (INSERT, UPDATE, DELETE), cmd.ExecuteNonQuery() devuelve el número de filas afectadas (int). Para obtener el ID autogenerado tras un INSERT en SQLite, añade SELECT last_insert_rowid(); y usa ExecuteScalar()."
            },
            {
                "type": "code",
                "label": "Insertar y recuperar el ID recién creado",
                "code": 'cmd.CommandText = @"\n    INSERT INTO articulos (nombre, stock, precio)\n    VALUES (@nombre, @stock, @precio);\n    SELECT last_insert_rowid();";\ncmd.Parameters.AddWithValue("@nombre", nombre);\ncmd.Parameters.AddWithValue("@stock", stock);\ncmd.Parameters.AddWithValue("@precio", precio);\nlong nuevoId = (long)cmd.ExecuteScalar();'
            },
            {
                "type": "tip",
                "text": "Comprueba siempre almacen.db en «Archivos y API» después de pulsar «Ejecutar» para ver las filas insertadas y borradas en tiempo real."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve cmd.ExecuteNonQuery() al ejecutar un DELETE?",
            "options": [
                "Un bool indicando éxito",
                "El número entero de filas eliminadas",
                "El texto de las filas borradas"
            ],
            "answer": 1,
            "explanation": "ExecuteNonQuery() devuelve cuántas filas fueron insertadas, actualizadas o eliminadas."
        },
        "task": "Completa las tres operaciones CRUD sobre la tabla articulos(id, nombre, stock, precio) de almacen.db.",
        "requirements": [
            "InsertarArticulo(dbPath, nombre, stock, precio): inserta el artículo con parámetros y devuelve el id generado (long).",
            "ActualizarStock(dbPath, id, nuevoStock): actualiza stock del id dado y devuelve true si existía (filas afectadas > 0).",
            "EliminarSinStock(dbPath): borra todos los artículos con stock <= 0 y devuelve cuántas filas se eliminaron (int)."
        ],
        "starter_code": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static long InsertarArticulo(string dbPath, string nombre, int stock, decimal precio)
    {
        return 0;
    }

    public static bool ActualizarStock(string dbPath, long id, int nuevoStock)
    {
        return false;
    }

    public static int EliminarSinStock(string dbPath)
    {
        return 0;
    }

    public static void Ejecutar()
    {
        var id = InsertarArticulo("almacen.db", "Webcam HD", 6, 59.90m);
        Console.WriteLine($"Insertado con id={id}");
        Console.WriteLine($"Actualizado: {ActualizarStock("almacen.db", id, 10)}");
        Console.WriteLine($"Eliminados sin stock: {EliminarSinStock("almacen.db")}");
    }
}
''',
        "hints": [
            "En InsertarArticulo usa INSERT ...; SELECT last_insert_rowid(); con Convert.ToInt64(cmd.ExecuteScalar()).",
            "En ActualizarStock devuelve cmd.ExecuteNonQuery() > 0; en EliminarSinStock devuelve cmd.ExecuteNonQuery()."
        ],
        "solution": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static long InsertarArticulo(string dbPath, string nombre, int stock, decimal precio)
    {
        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            INSERT INTO articulos (nombre, stock, precio)
            VALUES (@nombre, @stock, @precio);
            SELECT last_insert_rowid();";
        cmd.Parameters.AddWithValue("@nombre", nombre);
        cmd.Parameters.AddWithValue("@stock", stock);
        cmd.Parameters.AddWithValue("@precio", precio);
        return Convert.ToInt64(cmd.ExecuteScalar());
    }

    public static bool ActualizarStock(string dbPath, long id, int nuevoStock)
    {
        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "UPDATE articulos SET stock = @stock WHERE id = @id;";
        cmd.Parameters.AddWithValue("@stock", nuevoStock);
        cmd.Parameters.AddWithValue("@id", id);
        return cmd.ExecuteNonQuery() > 0;
    }

    public static int EliminarSinStock(string dbPath)
    {
        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "DELETE FROM articulos WHERE stock <= 0;";
        return cmd.ExecuteNonQuery();
    }

    public static void Ejecutar()
    {
        var id = InsertarArticulo("almacen.db", "Webcam HD", 6, 59.90m);
        Console.WriteLine($"Insertado con id={id}");
        Console.WriteLine($"Actualizado: {ActualizarStock("almacen.db", id, 10)}");
        Console.WriteLine($"Eliminados sin stock: {EliminarSinStock("almacen.db")}");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "almacen.db": ALMACEN_SQL
        },
        "api_endpoints": [],
        "tests_code": r'''
var testDb = "almacen_grade.db";
using (var c = new SqliteConnection($"Data Source={testDb}"))
{
    c.Open();
    using var s = c.CreateCommand();
    s.CommandText = "CREATE TABLE articulos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, stock INTEGER, precio REAL); INSERT INTO articulos (nombre, stock, precio) VALUES ('A', 5, 10), ('B', 0, 20), ('C', 0, 30);";
    s.ExecuteNonQuery();
}
var newId = Solucion.InsertarArticulo(testDb, "Hub USB", 4, 25.50m);
check("InsertarArticulo devuelve el nuevo id (> 3)", newId == 4, $"Obtenido id={newId}");
check("ActualizarStock devuelve true si existe y false si no",
    Solucion.ActualizarStock(testDb, newId, 12) && !Solucion.ActualizarStock(testDb, 999, 1),
    "Revisa el retorno de ExecuteNonQuery() > 0.");
var borrados = Solucion.EliminarSinStock(testDb);
check("EliminarSinStock borra exactamente los 2 artículos con stock <= 0", borrados == 2, $"Esperado 2, borrados {borrados}");
'''
    },
    {
        "id": "cs-13-sqlite-transacciones",
        "index": 13,
        "module": "SQLite y ADO.NET",
        "level": "Intermedio",
        "duration": "10 min",
        "title": "Transacciones ACID (Commit y Rollback)",
        "summary": "Garantiza que varias escrituras SQL se apliquen todas juntas o ninguna cuando algo falla.",
        "theory": [
            {
                "type": "p",
                "text": "Imagina una transferencia bancaria: restas 200 EUR de la cuenta A y luego ocurre un error antes de sumarlos a la cuenta B. Sin transacción el dinero desaparecería. Con conn.BeginTransaction() agrupas ambas sentencias en una unidad atómica: o haces tx.Commit() al final, o tx.Rollback() revierte todo."
            },
            {
                "type": "code",
                "label": "Patrón seguro de transacción en ADO.NET",
                "code": 'using var tx = conn.BeginTransaction();\ntry\n{\n    using var cmd = conn.CreateCommand();\n    cmd.Transaction = tx;\n    cmd.CommandText = "UPDATE cuentas SET saldo = saldo - @imp WHERE id = @id";\n    ...\n    tx.Commit();\n}\ncatch\n{\n    tx.Rollback();\n    throw;\n}'
            },
            {
                "type": "tip",
                "text": "Asigna siempre cmd.Transaction = tx a cada comando que participe en la transacción."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si sales de un bloque using var tx = conn.BeginTransaction() sin llamar a tx.Commit()?",
            "options": [
                "Los cambios se confirman automáticamente",
                "La transacción se revierte (rollback automático) al hacer Dispose",
                "La tabla se elimina"
            ],
            "answer": 1,
            "explanation": "Si ocurre una excepción antes de Commit(), Dispose() deshace los cambios pendientes manteniendo la coherencia."
        },
        "task": "Implementa TransferirSaldo(string dbPath, int origenId, int destinoId, decimal importe) sobre banco.db usando una transacción real.",
        "requirements": [
            "Si importe <= 0 o origenId == destinoId, lanza ArgumentException.",
            "Dentro de BeginTransaction(), comprueba que la cuenta origen existe y tiene saldo >= importe; si no, haz Rollback() y devuelve false.",
            "Descuenta importe de origenId y súmalo a destinoId. Si destinoId no existe (0 filas actualizadas), haz Rollback() y devuelve false (sin dejar descontado el origen!).",
            "Si todo va bien, haz Commit() y devuelve true."
        ],
        "starter_code": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static bool TransferirSaldo(string dbPath, int origenId, int destinoId, decimal importe)
    {
        // Valida argumentos y realiza la transferencia dentro de BeginTransaction()
        return false;
    }

    public static void Ejecutar()
    {
        Console.WriteLine($"OK Elena -> Marcos (100): {TransferirSaldo("banco.db", 1, 2, 100m)}");
        Console.WriteLine($"Sin saldo Lucía -> Elena (999): {TransferirSaldo("banco.db", 3, 1, 999m)}");
    }
}
''',
        "hints": [
            "En SQLite puedes descontar de forma segura con UPDATE cuentas SET saldo = saldo - @imp WHERE id = @origen AND saldo >= @imp; si ExecuteNonQuery() == 0, haz tx.Rollback() y return false.",
            "Después ejecuta UPDATE cuentas SET saldo = saldo + @imp WHERE id = @destino; si ExecuteNonQuery() == 0, haz tx.Rollback() y return false. Si no, tx.Commit(); return true;."
        ],
        "solution": '''using Microsoft.Data.Sqlite;

public static class Solucion
{
    public static bool TransferirSaldo(string dbPath, int origenId, int destinoId, decimal importe)
    {
        if (importe <= 0m || origenId == destinoId)
            throw new ArgumentException("Importe o cuentas inválidas.");

        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        using var tx = conn.BeginTransaction();

        using var debit = conn.CreateCommand();
        debit.Transaction = tx;
        debit.CommandText = "UPDATE cuentas SET saldo = saldo - @imp WHERE id = @origen AND saldo >= @imp;";
        debit.Parameters.AddWithValue("@imp", importe);
        debit.Parameters.AddWithValue("@origen", origenId);
        if (debit.ExecuteNonQuery() == 0)
        {
            tx.Rollback();
            return false;
        }

        using var credit = conn.CreateCommand();
        credit.Transaction = tx;
        credit.CommandText = "UPDATE cuentas SET saldo = saldo + @imp WHERE id = @destino;";
        credit.Parameters.AddWithValue("@imp", importe);
        credit.Parameters.AddWithValue("@destino", destinoId);
        if (credit.ExecuteNonQuery() == 0)
        {
            tx.Rollback();
            return false;
        }

        tx.Commit();
        return true;
    }

    public static void Ejecutar()
    {
        Console.WriteLine($"OK Elena -> Marcos (100): {TransferirSaldo("banco.db", 1, 2, 100m)}");
        Console.WriteLine($"Sin saldo Lucía -> Elena (999): {TransferirSaldo("banco.db", 3, 1, 999m)}");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "banco.db": BANCO_SQL
        },
        "api_endpoints": [],
        "tests_code": r'''
var db = "banco_grade.db";
using (var c = new SqliteConnection($"Data Source={db}"))
{
    c.Open();
    using var s = c.CreateCommand();
    s.CommandText = "CREATE TABLE cuentas (id INTEGER PRIMARY KEY, titular TEXT, saldo REAL); INSERT INTO cuentas VALUES (1,'A',500),(2,'B',100);";
    s.ExecuteNonQuery();
}

decimal LeerSaldo(int id)
{
    using var c = new SqliteConnection($"Data Source={db}");
    c.Open();
    using var cmd = c.CreateCommand();
    cmd.CommandText = "SELECT saldo FROM cuentas WHERE id = @id";
    cmd.Parameters.AddWithValue("@id", id);
    return Convert.ToDecimal(cmd.ExecuteScalar());
}

bool ok = Solucion.TransferirSaldo(db, 1, 2, 150m);
check("Transferencia válida mueve el saldo (350 y 250)", ok && LeerSaldo(1) == 350m && LeerSaldo(2) == 250m, $"ok={ok}, s1={LeerSaldo(1)}, s2={LeerSaldo(2)}");

bool sinSaldo = Solucion.TransferirSaldo(db, 1, 2, 900m);
check("Sin saldo devuelve false y deja saldos intactos", !sinSaldo && LeerSaldo(1) == 350m && LeerSaldo(2) == 250m, $"s1={LeerSaldo(1)}, s2={LeerSaldo(2)}");

bool destinoMal = Solucion.TransferirSaldo(db, 1, 999, 100m);
check("Si destino no existe hace Rollback (no desaparece dinero del origen)", !destinoMal && LeerSaldo(1) == 350m, $"¡El origen cambió a {LeerSaldo(1)}! Falta Rollback.");

bool lanzo = false;
try { Solucion.TransferirSaldo(db, 1, 2, -20m); } catch (ArgumentException) { lanzo = true; }
check("Lanza ArgumentException si importe <= 0 o misma cuenta", lanzo, "No lanzó ArgumentException.");
'''
    },
    {
        "id": "cs-14-repositorio",
        "index": 14,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "11 min",
        "title": "Patrón Repositorio con interfaz",
        "summary": "Desacopla tu lógica de negocio del SQL encapsulando el acceso a datos detrás de IClienteRepository.",
        "theory": [
            {
                "type": "p",
                "text": "En aplicaciones reales no se reparten sentencias SQL por botones o controladores. El patrón Repositorio define una interfaz (IClienteRepository) con operaciones de dominio (ObtenerActivos, BuscarPorId, Crear) e implementa el SQL en una única clase (ClienteRepository)."
            },
            {
                "type": "code",
                "label": "Constructor que recibe la cadena de conexión",
                "code": 'public class ClienteRepository : IClienteRepository\n{\n    private readonly string _connStr;\n    public ClienteRepository(string dbPath) => _connStr = $"Data Source={dbPath}";\n\n    private SqliteConnection Abrir()\n    {\n        var c = new SqliteConnection(_connStr);\n        c.Open();\n        return c;\n    }\n}'
            },
            {
                "type": "tip",
                "text": "Gracias a la interfaz, en el futuro podrías cambiar SQLite por SQL Server o PostgreSQL sin tocar el resto del programa."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la principal ventaja del patrón Repositorio?",
            "options": [
                "Hace que no haga falta escribir SQL nunca",
                "Centraliza el acceso a datos y desacopla la lógica de negocio de la base de datos concreta",
                "Sustituye a las transacciones ACID"
            ],
            "answer": 1,
            "explanation": "Al depender de una interfaz, el código de negocio es más limpio, mantenible y fácil de probar."
        },
        "task": "Implementa ClienteRepository : IClienteRepository contra la tabla clientes(id, nombre, email, activo) de crm.db.",
        "requirements": [
            "ObtenerActivos(): devuelve List<Cliente> donde activo = 1, ordenados por nombre ASC.",
            "BuscarPorId(long id): devuelve el Cliente correspondiente o null si no existe.",
            "Crear(string nombre, string email): inserta con activo = 1 y devuelve el nuevo Cliente con su id asignado."
        ],
        "starter_code": '''using Microsoft.Data.Sqlite;

public record Cliente(long Id, string Nombre, string Email, bool Activo);

public interface IClienteRepository
{
    List<Cliente> ObtenerActivos();
    Cliente BuscarPorId(long id);
    Cliente Crear(string nombre, string email);
}

public class ClienteRepository : IClienteRepository
{
    private readonly string _connStr;

    public ClienteRepository(string dbPath)
    {
        _connStr = $"Data Source={dbPath}";
    }

    public List<Cliente> ObtenerActivos()
    {
        return new List<Cliente>();
    }

    public Cliente BuscarPorId(long id)
    {
        return null;
    }

    public Cliente Crear(string nombre, string email)
    {
        return null;
    }
}

public static class Solucion
{
    public static void Ejecutar()
    {
        IClienteRepository repo = new ClienteRepository("crm.db");
        var nuevo = repo.Crear("Nuria Vega", "nuria@empresa.es");
        Console.WriteLine($"Creado: {nuevo}");
        foreach (var c in repo.ObtenerActivos())
            Console.WriteLine($"- {c.Nombre} ({c.Email})");
    }
}
''',
        "hints": [
            "En BuscarPorId usa if (!reader.Read()) return null; y recuerda convertir activo con reader.GetInt32(3) == 1.",
            "En Crear usa INSERT INTO clientes (nombre, email, activo) VALUES (@n, @e, 1); SELECT last_insert_rowid(); y devuelve new Cliente(id, nombre, email, true)."
        ],
        "solution": '''using Microsoft.Data.Sqlite;

public record Cliente(long Id, string Nombre, string Email, bool Activo);

public interface IClienteRepository
{
    List<Cliente> ObtenerActivos();
    Cliente BuscarPorId(long id);
    Cliente Crear(string nombre, string email);
}

public class ClienteRepository : IClienteRepository
{
    private readonly string _connStr;

    public ClienteRepository(string dbPath)
    {
        _connStr = $"Data Source={dbPath}";
    }

    private SqliteConnection Abrir()
    {
        var conn = new SqliteConnection(_connStr);
        conn.Open();
        return conn;
    }

    public List<Cliente> ObtenerActivos()
    {
        var lista = new List<Cliente>();
        using var conn = Abrir();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT id, nombre, email, activo FROM clientes WHERE activo = 1 ORDER BY nombre ASC;";
        using var r = cmd.ExecuteReader();
        while (r.Read())
            lista.Add(new Cliente(r.GetInt64(0), r.GetString(1), r.GetString(2), r.GetInt32(3) == 1));
        return lista;
    }

    public Cliente BuscarPorId(long id)
    {
        using var conn = Abrir();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT id, nombre, email, activo FROM clientes WHERE id = @id;";
        cmd.Parameters.AddWithValue("@id", id);
        using var r = cmd.ExecuteReader();
        if (!r.Read()) return null;
        return new Cliente(r.GetInt64(0), r.GetString(1), r.GetString(2), r.GetInt32(3) == 1);
    }

    public Cliente Crear(string nombre, string email)
    {
        using var conn = Abrir();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            INSERT INTO clientes (nombre, email, activo)
            VALUES (@nombre, @email, 1);
            SELECT last_insert_rowid();";
        cmd.Parameters.AddWithValue("@nombre", nombre);
        cmd.Parameters.AddWithValue("@email", email);
        var id = Convert.ToInt64(cmd.ExecuteScalar());
        return new Cliente(id, nombre, email, true);
    }
}

public static class Solucion
{
    public static void Ejecutar()
    {
        IClienteRepository repo = new ClienteRepository("crm.db");
        var nuevo = repo.Crear("Nuria Vega", "nuria@empresa.es");
        Console.WriteLine($"Creado: {nuevo}");
        foreach (var c in repo.ObtenerActivos())
            Console.WriteLine($"- {c.Nombre} ({c.Email})");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "crm.db": CRM_SQL
        },
        "api_endpoints": [],
        "tests_code": r'''
var db = "crm_grade.db";
using (var c = new SqliteConnection($"Data Source={db}"))
{
    c.Open();
    using var s = c.CreateCommand();
    s.CommandText = "CREATE TABLE clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, email TEXT UNIQUE, activo INTEGER); INSERT INTO clientes (nombre,email,activo) VALUES ('Ana','a@x.es',1),('Carlos','c@x.es',0),('Berta','b@x.es',1);";
    s.ExecuteNonQuery();
}
IClienteRepository repo = new ClienteRepository(db);
var activos = repo.ObtenerActivos();
check("ObtenerActivos devuelve solo activos ordenados por nombre",
    activos.Select(x => x.Nombre).SequenceEqual(new[] { "Ana", "Berta" }),
    $"Obtenido [{string.Join(", ", activos.Select(x => x.Nombre))}]");

var creado = repo.Crear("David", "d@x.es");
check("Crear inserta y devuelve Cliente con id > 0", creado != null && creado.Id == 4 && creado.Activo, $"Obtenido {creado}");

var hallado = creado != null ? repo.BuscarPorId(creado.Id) : null;
check("BuscarPorId encuentra el registro recién insertado", hallado != null && hallado.Email == "d@x.es", $"Obtenido {hallado}");
check("BuscarPorId devuelve null si no existe", repo.BuscarPorId(999) == null, "Debe devolver null.");
'''
    },
    {
        "id": "cs-14b-adonet-async",
        "index": 15,
        "module": "SQLite y ADO.NET",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "ADO.NET asíncrono: Task, DbDataReader y Task.FromResult",
        "summary": "Convierte consultas y repositorios ADO.NET a async/await con OpenAsync, ExecuteReaderAsync, DbDataReader y versión en memoria.",
        "theory": [
            {
                "type": "p",
                "text": "En acceso a datos casi todo el tiempo es espera de red o disco. Con async y await el hilo queda libre mientras la BD responde: void pasa a Task, int a Task<int> y List<T> a Task<List<T>>, y los métodos terminan en Async. Recuerda: dos await seguidos tardan lo mismo que en síncrono; solo ganas tiempo con Task.WhenAll en operaciones independientes (y cada consulta simultánea necesita su propia conexión)."
            },
            {
                "type": "code",
                "title": "De síncrono a asíncrono con DbDataReader y Task.FromResult",
                "code": r'''using System.Data.Common;
using Microsoft.Data.Sqlite;

public async Task<List<Profesor>> GetAllAsync()
{
    var lista = new List<Profesor>();
    using var conn = new SqliteConnection(_connStr);
    await conn.OpenAsync();
    using var cmd = conn.CreateCommand();
    cmd.CommandText = "SELECT id, nombre, email FROM profesores ORDER BY id";
    using DbDataReader reader = await cmd.ExecuteReaderAsync();
    while (await reader.ReadAsync())
    {
        lista.Add(new Profesor(
            Convert.ToInt32(reader["id"]),
            reader["nombre"].ToString() ?? "",
            reader["email"].ToString() ?? ""
        ));
    }
    return lista;
}

// En un repositorio en memoria no hay nada que esperar: sin async, devuelve Task.FromResult
public Task<List<Profesor>> GetAllInMemoryAsync()
    => Task.FromResult(new List<Profesor>(_profesores));'''
            },
            {
                "type": "callout",
                "variant": "tip",
                "title": "DbDataReader y MapToEntity",
                "text": "ExecuteReaderAsync() devuelve Task<DbDataReader> (necesita using System.Data.Common;). Los métodos de mapeo como MapToEntity no esperan a nada, así que siguen siendo síncronos normales."
            }
        ],
        "quiz": {
            "question": "¿Por qué dos líneas `await ConsultaAAsync(); await ConsultaBAsync();` seguidas tardan prácticamente lo mismo que su versión síncrona?",
            "options": [
                "Porque el segundo await no empieza hasta que termina el primero; async libera el hilo, no ejecuta en paralelo salvo que uses Task.WhenAll",
                "Porque SQLite no soporta async/await",
                "Porque Task.FromResult bloquea el hilo principal",
                "Porque DbDataReader solo lee una fila por segundo"
            ],
            "answer": 0,
            "explanation": "await libera el hilo durante la espera, pero mantiene la ejecución secuencial. Para lanzar esperas independientes a la vez se usa Task.WhenAll (cada consulta con su propia conexión)."
        },
        "task": "Implementa ProfesorRepoAsync sobre academia.db usando OpenAsync(), ExecuteScalarAsync(), ExecuteReaderAsync() con DbDataReader y ReadAsync(), más InMemoryProfesorRepo usando Task.FromResult sin async.",
        "requirements": [
            "ProfesorRepoAsync.ContarAsync(): devuelve Task<int> usando OpenAsync() y ExecuteScalarAsync().",
            "ProfesorRepoAsync.GetAllAsync(): devuelve Task<List<Profesor>> ordenados por id usando DbDataReader y ReadAsync().",
            "InMemoryProfesorRepo.GetAllAsync(): devuelve una copia en Task<List<Profesor>> con Task.FromResult (sin async)."
        ],
        "hints": [
            "Añade using System.Data.Common; para declarar `using DbDataReader reader = await cmd.ExecuteReaderAsync();`.",
            "En ContarAsync usa `return Convert.ToInt32(await cmd.ExecuteScalarAsync());` y en InMemoryProfesorRepo usa `return Task.FromResult(new List<Profesor>(_datos));`."
        ],
        "sandbox_sqlite": {
            "academia.db": """
                CREATE TABLE profesores (
                    id INTEGER PRIMARY KEY,
                    nombre TEXT NOT NULL,
                    email TEXT NOT NULL
                );
                INSERT INTO profesores VALUES
                    (1, 'Laura Méndez', 'laura@academia.es'),
                    (2, 'James O''Connor', 'james@academia.es'),
                    (3, 'Claire Dubois', 'claire@academia.es');
            """
        },
        "starter_code": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public record Profesor(int Id, string Nombre, string Email);

public class ProfesorRepoAsync
{
    private readonly string _connStr;
    public ProfesorRepoAsync(string dbPath) => _connStr = $"Data Source={dbPath}";

    public async Task<int> ContarAsync()
    {
        // TODO: OpenAsync + ExecuteScalarAsync
        return 0;
    }

    public async Task<List<Profesor>> GetAllAsync()
    {
        // TODO: OpenAsync + ExecuteReaderAsync (DbDataReader) + ReadAsync ordenados por id
        return new List<Profesor>();
    }
}

public class InMemoryProfesorRepo
{
    private readonly List<Profesor> _datos;
    public InMemoryProfesorRepo(List<Profesor> inicial) => _datos = inicial;

    public Task<List<Profesor>> GetAllAsync()
    {
        // TODO: devolver copia con Task.FromResult (sin async)
        return Task.FromResult(new List<Profesor>());
    }
}''',
        "solution": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public record Profesor(int Id, string Nombre, string Email);

public class ProfesorRepoAsync
{
    private readonly string _connStr;
    public ProfesorRepoAsync(string dbPath) => _connStr = $"Data Source={dbPath}";

    public async Task<int> ContarAsync()
    {
        using var conn = new SqliteConnection(_connStr);
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT COUNT(*) FROM profesores";
        return Convert.ToInt32(await cmd.ExecuteScalarAsync());
    }

    public async Task<List<Profesor>> GetAllAsync()
    {
        var lista = new List<Profesor>();
        using var conn = new SqliteConnection(_connStr);
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT id, nombre, email FROM profesores ORDER BY id";
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            lista.Add(new Profesor(
                Convert.ToInt32(reader["id"]),
                reader["nombre"].ToString() ?? "",
                reader["email"].ToString() ?? ""
            ));
        }
        return lista;
    }
}

public class InMemoryProfesorRepo
{
    private readonly List<Profesor> _datos;
    public InMemoryProfesorRepo(List<Profesor> inicial) => _datos = inicial;

    public Task<List<Profesor>> GetAllAsync()
    {
        return Task.FromResult(new List<Profesor>(_datos));
    }
}''',
        "tests_code": r'''
var repo = new ProfesorRepoAsync("academia.db");
int total = await repo.ContarAsync();
check("ContarAsync devuelve 3 profesores de academia.db", total == 3, $"Obtenido {total}");

var lista = await repo.GetAllAsync();
check("GetAllAsync devuelve los 3 profesores ordenados por id",
    lista.Count == 3 && lista[0].Nombre == "Laura Méndez" && lista[2].Email == "claire@academia.es",
    $"Count={lista.Count}, Primero={lista.FirstOrDefault()?.Nombre}");

var mem = new InMemoryProfesorRepo(lista);
var copia = await mem.GetAllAsync();
check("InMemoryProfesorRepo devuelve copia con Task.FromResult",
    copia.Count == 3 && !ReferenceEquals(copia, lista),
    $"Count={copia.Count}, mismaReferencia={ReferenceEquals(copia, lista)}");
'''
    },
    {
        "id": "cs-14c-relaciones-n1-1n",
        "index": 16,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "11 min",
        "title": "Relaciones N:1 (INNER JOIN) y 1:N (LEFT JOIN + Dictionary)",
        "summary": "Mapea una fila a dos objetos con alias tabla_columna y agrupa filas repetidas 1:N con Dictionary y DBNull.Value.",
        "theory": [
            {
                "type": "p",
                "text": "En una relación N:1 (muchos cursos tienen un profesor), la entidad Curso guarda ProfesorId y además la propiedad anulable Profesor? Profesor. Al hacer INNER JOIN entre cursos y profesores, ambas tablas tienen id y nombre: usa siempre alias tabla_columna (c.id AS curso_id, p.nombre AS profesor_nombre) porque sin alias reader[\"nombre\"] leería la primera columna sin avisar."
            },
            {
                "type": "code",
                "title": "1:N con LEFT JOIN, Dictionary<int, Profesor> y DBNull.Value",
                "code": r'''// LEFT JOIN incluye profesores sin cursos (sus columnas curso_* llegan como DBNull.Value)
var profesores = new List<Profesor>();
var porId = new Dictionary<int, Profesor>();

while (await reader.ReadAsync())
{
    int profId = Convert.ToInt32(reader["profesor_id"]);
    if (!porId.ContainsKey(profId))
    {
        var p = new Profesor { Id = profId, Nombre = reader["profesor_nombre"].ToString() ?? "" };
        profesores.Add(p);
        porId[profId] = p;
    }
    if (reader["curso_id"] != DBNull.Value)
    {
        porId[profId].Cursos.Add(new Curso { Id = Convert.ToInt32(reader["curso_id"]), Nombre = reader["curso_nombre"].ToString() ?? "", ProfesorId = profId });
    }
}'''
            },
            {
                "type": "callout",
                "variant": "warn",
                "title": "Forma 1 (1 consulta + Dictionary) vs Forma 2 (2 consultas / problema 1+N)",
                "text": "Para traer toda la lista de profesores con sus cursos usa Forma 1 (1 sola consulta LEFT JOIN + Dictionary): evita repetir profesores y evita el problema de 1 + N consultas. Para traer un solo profesor por id, 2 consultas separadas (GetByIdAsync + cursos WHERE profesor_id = @id) son más simples."
            }
        ],
        "quiz": {
            "question": "En una consulta 1:N `profesores LEFT JOIN cursos`, ¿por qué debemos comprobar `reader[\"curso_id\"] != DBNull.Value` antes de añadir un Curso?",
            "options": [
                "Porque los profesores sin cursos salen en la consulta con las columnas de curso a NULL (DBNull.Value en ADO.NET)",
                "Porque LEFT JOIN solo devuelve filas si curso_id es nulo",
                "Porque Dictionary no acepta enteros negativos",
                "Porque ExecuteReaderAsync convierte los 0 en DBNull"
            ],
            "answer": 0,
            "explanation": "LEFT JOIN conserva al profesor aunque no tenga ningún curso asociado (como Hans Weber), rellenando las columnas de la tabla derecha con NULL, que en ADO.NET llega como DBNull.Value."
        },
        "task": "Implementa dos métodos asíncronos sobre academia.db: GetCursosConProfesorAsync (N:1 con INNER JOIN y alias tabla_columna) y GetProfesoresConCursosAsync (1:N con LEFT JOIN, Dictionary<int, Profesor> y comprobación DBNull.Value para incluir a Hans Weber con 0 cursos).",
        "requirements": [
            "GetCursosConProfesorAsync(string db): devuelve List<Curso> ordenados por c.id, cada uno con su objeto Profesor relleno.",
            "GetProfesoresConCursosAsync(string db): devuelve List<Profesor> ordenados por p.id sin duplicados, cada uno con su lista Cursos.",
            "Hans Weber (id 4, sin cursos) debe aparecer en GetProfesoresConCursosAsync con Cursos.Count == 0 (requiere LEFT JOIN + DBNull.Value)."
        ],
        "hints": [
            "Usa alias explícitos en ambos SELECT: `c.id AS curso_id, c.nombre AS curso_nombre, p.id AS profesor_id, p.nombre AS profesor_nombre`.",
            "En GetProfesoresConCursosAsync usa `LEFT JOIN cursos c ON c.profesor_id = p.id ORDER BY p.id, c.id` y un `Dictionary<int, Profesor>` para no duplicar a James O'Connor."
        ],
        "sandbox_sqlite": {
            "academia.db": """
                CREATE TABLE profesores (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
                CREATE TABLE cursos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, profesor_id INTEGER NOT NULL REFERENCES profesores(id));
                INSERT INTO profesores VALUES (1, 'Laura Méndez'), (2, 'James O''Connor'), (3, 'Claire Dubois'), (4, 'Hans Weber');
                INSERT INTO cursos VALUES
                    (1, 'Inglés básico', 2),
                    (2, 'Inglés intermedio', 2),
                    (3, 'Francés básico', 3),
                    (4, 'Conversación', 1);
            """
        },
        "starter_code": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public class Profesor
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public List<Curso> Cursos { get; } = new();
}

public class Curso
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int ProfesorId { get; set; }
    public Profesor Profesor { get; set; }
}

public static class AcademiaQueries
{
    public static async Task<List<Curso>> GetCursosConProfesorAsync(string db)
    {
        // TODO: INNER JOIN cursos c + profesores p con alias tabla_columna
        return new List<Curso>();
    }

    public static async Task<List<Profesor>> GetProfesoresConCursosAsync(string db)
    {
        // TODO: LEFT JOIN profesores p + cursos c, agrupar con Dictionary<int, Profesor> y DBNull.Value
        return new List<Profesor>();
    }
}''',
        "solution": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public class Profesor
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public List<Curso> Cursos { get; } = new();
}

public class Curso
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int ProfesorId { get; set; }
    public Profesor Profesor { get; set; }
}

public static class AcademiaQueries
{
    public static async Task<List<Curso>> GetCursosConProfesorAsync(string db)
    {
        var cursos = new List<Curso>();
        using var conn = new SqliteConnection($"Data Source={db}");
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT c.id AS curso_id, c.nombre AS curso_nombre,
                   p.id AS profesor_id, p.nombre AS profesor_nombre
            FROM cursos c
            INNER JOIN profesores p ON c.profesor_id = p.id
            ORDER BY c.id";
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            var prof = new Profesor
            {
                Id = Convert.ToInt32(reader["profesor_id"]),
                Nombre = reader["profesor_nombre"].ToString() ?? ""
            };
            cursos.Add(new Curso
            {
                Id = Convert.ToInt32(reader["curso_id"]),
                Nombre = reader["curso_nombre"].ToString() ?? "",
                ProfesorId = prof.Id,
                Profesor = prof
            });
        }
        return cursos;
    }

    public static async Task<List<Profesor>> GetProfesoresConCursosAsync(string db)
    {
        var lista = new List<Profesor>();
        var porId = new Dictionary<int, Profesor>();
        using var conn = new SqliteConnection($"Data Source={db}");
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT p.id AS profesor_id, p.nombre AS profesor_nombre,
                   c.id AS curso_id, c.nombre AS curso_nombre
            FROM profesores p
            LEFT JOIN cursos c ON c.profesor_id = p.id
            ORDER BY p.id, c.id";
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            int profId = Convert.ToInt32(reader["profesor_id"]);
            if (!porId.ContainsKey(profId))
            {
                var p = new Profesor
                {
                    Id = profId,
                    Nombre = reader["profesor_nombre"].ToString() ?? ""
                };
                lista.Add(p);
                porId[profId] = p;
            }
            if (reader["curso_id"] != DBNull.Value)
            {
                porId[profId].Cursos.Add(new Curso
                {
                    Id = Convert.ToInt32(reader["curso_id"]),
                    Nombre = reader["curso_nombre"].ToString() ?? "",
                    ProfesorId = profId
                });
            }
        }
        return lista;
    }
}''',
        "tests_code": r'''
var cursos = await AcademiaQueries.GetCursosConProfesorAsync("academia.db");
check("N:1 devuelve 4 cursos con su objeto Profesor enlazado",
    cursos.Count == 4 && cursos[0].Nombre == "Inglés básico" && cursos[0].Profesor?.Nombre == "James O'Connor",
    $"Count={cursos.Count}, C0={cursos.FirstOrDefault()?.Nombre}/{cursos.FirstOrDefault()?.Profesor?.Nombre}");

var profs = await AcademiaQueries.GetProfesoresConCursosAsync("academia.db");
check("1:N devuelve 4 profesores sin duplicados",
    profs.Count == 4,
    $"Profesores devueltos: {profs.Count} (esperado 4).");

var james = profs.FirstOrDefault(p => p.Id == 2);
check("James O'Connor agrupa sus 2 cursos en una sola instancia",
    james != null && james.Cursos.Count == 2,
    $"Cursos de James: {james?.Cursos.Count ?? -1}");

var hans = profs.FirstOrDefault(p => p.Id == 4);
check("Hans Weber (sin cursos) aparece con Cursos.Count == 0 gracias a LEFT JOIN + DBNull.Value",
    hans != null && hans.Cursos.Count == 0,
    hans == null ? "Falta Hans Weber (usa LEFT JOIN)." : $"Cursos de Hans: {hans.Cursos.Count}");
'''
    },
    {
        "id": "cs-14d-relaciones-11-nm-agregados",
        "index": 17,
        "module": "SQLite y ADO.NET",
        "level": "Práctico",
        "duration": "12 min",
        "title": "Relaciones 1:1, N:M con datos, agregados y autorrelación",
        "summary": "Modela 1:1 (FK UNIQUE + objeto anulable), N:M con clase intermedia Matricula (decimal? Nota) y agregados COUNT(col) sin trampas.",
        "theory": [
            {
                "type": "p",
                "text": "Una relación 1:1 en BD es una FK con UNIQUE (en carnets, alumno_id es FK y UNIQUE; sin UNIQUE sería 1:N) y en C# es una propiedad anulable (Carnet? Carnet). Con LEFT JOIN sale una sola fila por alumno: no hace falta diccionario, solo comprobar DBNull.Value antes de instanciar Carnet."
            },
            {
                "type": "code",
                "title": "N:M con datos (Matricula), agregados COUNT(col) y autorrelación",
                "code": r'''// 1) N:M con datos (nota puede ser NULL -> decimal?): dos INNER JOIN y prefijo m.alumno_id en WHERE
SELECT c.nombre AS curso_nombre, m.nota
FROM matriculas m
INNER JOIN cursos c ON m.curso_id = c.id
WHERE m.alumno_id = @id;

// 2) Agregado con LEFT JOIN: usa COUNT(m.alumno_id), NO COUNT(*)
//    Con LEFT JOIN un curso sin alumnos tiene 1 fila con NULL -> COUNT(*) daría 1, COUNT(m.alumno_id) da 0
SELECT c.nombre AS curso_nombre, COUNT(m.alumno_id) AS numero_alumnos
FROM cursos c
LEFT JOIN matriculas m ON m.curso_id = c.id
GROUP BY c.id, c.nombre;

// 3) Autorrelación (coordinador de un profesor es otro profesor): misma tabla con 2 alias
SELECT p.nombre, co.nombre AS coordinador
FROM profesores p
LEFT JOIN profesores co ON p.coordinador_id = co.id;'''
            },
            {
                "type": "callout",
                "variant": "warn",
                "title": "Padre e hijos: transacciones y orden de borrado",
                "text": "Al insertar un padre y sus hijos con varios INSERT seguidos, si falla el segundo la BD queda a medias salvo que los envuelvas en una transacción. Al borrar, la FK impide borrar un curso que aún tiene matrículas: borra primero las matrículas hijas y después el curso padre."
            }
        ],
        "quiz": {
            "question": "Al contar alumnos por curso con `FROM cursos c LEFT JOIN matriculas m ON m.curso_id = c.id GROUP BY c.id`, ¿por qué debemos usar `COUNT(m.alumno_id)` en vez de `COUNT(*)`?",
            "options": [
                "Porque un curso sin matrículas genera una fila con NULL en m.alumno_id: COUNT(*) daría 1, mientras COUNT(m.alumno_id) ignora NULL y devuelve 0",
                "Porque COUNT(*) no está permitido con LEFT JOIN",
                "Porque COUNT(m.alumno_id) elimina alumnos repetidos automáticamente",
                "Porque COUNT(*) devuelve un texto en vez de entero"
            ],
            "answer": 0,
            "explanation": "COUNT(*) cuenta filas (incluida la fila rellena con NULL que produce LEFT JOIN); COUNT(columna) solo cuenta valores no nulos y devuelve 0 cuando no hay hijos."
        },
        "task": "Sobre academia.db, implementa tres consultas asíncronas: GetAlumnosConCarnetAsync (1:1 con LEFT JOIN y DBNull.Value), GetMatriculasDeAlumnoAsync (N:M leyendo decimal? Nota nullable) y GetResumenCursosAsync (agregado con LEFT JOIN y COUNT(m.alumno_id) para que cursos sin alumnos devuelvan 0).",
        "requirements": [
            "GetAlumnosConCarnetAsync(string db): devuelve los 3 alumnos ordenados por id; el alumno sin carnet tiene Carnet == null.",
            "GetMatriculasDeAlumnoAsync(string db, int alumnoId): devuelve List<MatriculaInfo> ordenadas por curso_id; las notas NULL llegan como null en decimal?.",
            "GetResumenCursosAsync(string db): devuelve List<ResumenCurso> ordenados por curso_id; el curso sin matrículas debe tener NumeroAlumnos == 0."
        ],
        "hints": [
            "Para leer decimal? nullable: `reader[\"nota\"] == DBNull.Value ? (decimal?)null : Convert.ToDecimal(reader[\"nota\"], CultureInfo.InvariantCulture)`.",
            "En GetResumenCursosAsync usa `LEFT JOIN matriculas m ON m.curso_id = c.id` y `COUNT(m.alumno_id) AS numero_alumnos`."
        ],
        "sandbox_sqlite": {
            "academia.db": """
                CREATE TABLE alumnos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
                CREATE TABLE carnets (id INTEGER PRIMARY KEY, codigo TEXT NOT NULL, alumno_id INTEGER NOT NULL UNIQUE REFERENCES alumnos(id));
                CREATE TABLE cursos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
                CREATE TABLE matriculas (
                    alumno_id INTEGER NOT NULL REFERENCES alumnos(id),
                    curso_id INTEGER NOT NULL REFERENCES cursos(id),
                    nota REAL NULL,
                    PRIMARY KEY (alumno_id, curso_id)
                );
                INSERT INTO alumnos VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Carla');
                INSERT INTO carnets VALUES (10, 'CAR-001', 1), (11, 'CAR-002', 2);
                INSERT INTO cursos VALUES (1, 'Inglés B1'), (2, 'Francés A1'), (3, 'Alemán A1');
                INSERT INTO matriculas VALUES (1, 1, 8.5), (1, 2, NULL), (2, 1, 7.0);
            """
        },
        "starter_code": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Globalization;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public record Carnet(int Id, string Codigo);
public class Alumno { public int Id { get; set; } public string Nombre { get; set; } = ""; public Carnet Carnet { get; set; } }
public record MatriculaInfo(string CursoNombre, decimal? Nota);
public record ResumenCurso(string CursoNombre, int NumeroAlumnos);

public static class RelacionesAvanzadas
{
    public static async Task<List<Alumno>> GetAlumnosConCarnetAsync(string db)
    {
        // TODO: 1:1 con LEFT JOIN alumnos + carnets y DBNull.Value
        return new List<Alumno>();
    }

    public static async Task<List<MatriculaInfo>> GetMatriculasDeAlumnoAsync(string db, int alumnoId)
    {
        // TODO: N:M matriculas INNER JOIN cursos WHERE m.alumno_id = @id (Nota puede ser NULL)
        return new List<MatriculaInfo>();
    }

    public static async Task<List<ResumenCurso>> GetResumenCursosAsync(string db)
    {
        // TODO: LEFT JOIN cursos + matriculas + GROUP BY + COUNT(m.alumno_id)
        return new List<ResumenCurso>();
    }
}''',
        "solution": r'''using System;
using System.Collections.Generic;
using System.Data.Common;
using System.Globalization;
using System.Threading.Tasks;
using Microsoft.Data.Sqlite;

public record Carnet(int Id, string Codigo);
public class Alumno { public int Id { get; set; } public string Nombre { get; set; } = ""; public Carnet Carnet { get; set; } }
public record MatriculaInfo(string CursoNombre, decimal? Nota);
public record ResumenCurso(string CursoNombre, int NumeroAlumnos);

public static class RelacionesAvanzadas
{
    public static async Task<List<Alumno>> GetAlumnosConCarnetAsync(string db)
    {
        var lista = new List<Alumno>();
        using var conn = new SqliteConnection($"Data Source={db}");
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT a.id AS alumno_id, a.nombre AS alumno_nombre,
                   k.id AS carnet_id, k.codigo AS carnet_codigo
            FROM alumnos a
            LEFT JOIN carnets k ON k.alumno_id = a.id
            ORDER BY a.id";
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            var al = new Alumno
            {
                Id = Convert.ToInt32(reader["alumno_id"]),
                Nombre = reader["alumno_nombre"].ToString() ?? ""
            };
            if (reader["carnet_id"] != DBNull.Value)
            {
                al.Carnet = new Carnet(
                    Convert.ToInt32(reader["carnet_id"]),
                    reader["carnet_codigo"].ToString() ?? ""
                );
            }
            lista.Add(al);
        }
        return lista;
    }

    public static async Task<List<MatriculaInfo>> GetMatriculasDeAlumnoAsync(string db, int alumnoId)
    {
        var lista = new List<MatriculaInfo>();
        using var conn = new SqliteConnection($"Data Source={db}");
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT c.nombre AS curso_nombre, m.nota
            FROM matriculas m
            INNER JOIN cursos c ON m.curso_id = c.id
            WHERE m.alumno_id = @id
            ORDER BY c.id";
        cmd.Parameters.AddWithValue("@id", alumnoId);
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            decimal? nota = reader["nota"] == DBNull.Value
                ? null
                : Convert.ToDecimal(reader["nota"], CultureInfo.InvariantCulture);
            lista.Add(new MatriculaInfo(reader["curso_nombre"].ToString() ?? "", nota));
        }
        return lista;
    }

    public static async Task<List<ResumenCurso>> GetResumenCursosAsync(string db)
    {
        var lista = new List<ResumenCurso>();
        using var conn = new SqliteConnection($"Data Source={db}");
        await conn.OpenAsync();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            SELECT c.nombre AS curso_nombre, COUNT(m.alumno_id) AS numero_alumnos
            FROM cursos c
            LEFT JOIN matriculas m ON m.curso_id = c.id
            GROUP BY c.id, c.nombre
            ORDER BY c.id";
        using DbDataReader reader = await cmd.ExecuteReaderAsync();
        while (await reader.ReadAsync())
        {
            lista.Add(new ResumenCurso(
                reader["curso_nombre"].ToString() ?? "",
                Convert.ToInt32(reader["numero_alumnos"])
            ));
        }
        return lista;
    }
}''',
        "tests_code": r'''
var alumnos = await RelacionesAvanzadas.GetAlumnosConCarnetAsync("academia.db");
check("1:1 devuelve 3 alumnos: Ana y Bruno con Carnet, Carla con Carnet == null",
    alumnos.Count == 3 && alumnos[0].Carnet?.Codigo == "CAR-001" && alumnos[2].Carnet == null,
    $"Count={alumnos.Count}, CarlaCarnet={alumnos.ElementAtOrDefault(2)?.Carnet}");

var mats = await RelacionesAvanzadas.GetMatriculasDeAlumnoAsync("academia.db", 1);
check("N:M devuelve 2 matrículas de Ana (8.5 y null en curso sin nota)",
    mats.Count == 2 && mats[0].Nota == 8.5m && mats[1].Nota == null,
    $"Count={mats.Count}, Notas=[{string.Join(", ", mats.Select(m => m.Nota?.ToString() ?? "null"))}]");

var res = await RelacionesAvanzadas.GetResumenCursosAsync("academia.db");
check("Agregado LEFT JOIN + COUNT(m.alumno_id): Inglés=2, Francés=1, Alemán=0",
    res.Count == 3 && res[0].NumeroAlumnos == 2 && res[1].NumeroAlumnos == 1 && res[2].NumeroAlumnos == 0,
    $"Resumen=[{string.Join(", ", res.Select(r => $"{r.CursoNombre}:{r.NumeroAlumnos}"))}]");
'''
    },

    # =========================================================================
    # MÓDULO 5: APIS REST Y PROYECTO FINAL
    # =========================================================================
    {
        "id": "cs-15-httpclient",
        "index": 15,
        "module": "APIs REST y proyecto",
        "level": "Práctico",
        "duration": "9 min",
        "title": "Consumir APIs REST con HttpClient y async/await",
        "summary": "Consulta la API REST local de forma asíncrona y deserializa JSON directamente a records C#.",
        "theory": [
            {
                "type": "p",
                "text": "En .NET moderno el acceso a datos remotos se hace con HttpClient junto a async/await para no bloquear hilos mientras llega la respuesta de red. El método GetFromJsonAsync<T> (de System.Net.Http.Json) descarga y deserializa en una sola línea."
            },
            {
                "type": "code",
                "label": "GET asíncrono contra la API local",
                "code": 'using System.Net.Http.Json;\n\nprivate static readonly HttpClient Http = new();\nvar libros = await Http.GetFromJsonAsync<List<LibroApi>>(\n    "http://127.0.0.1:8765/api/mock/libros"\n);'
            },
            {
                "type": "tip",
                "text": "Reutiliza una instancia static readonly HttpClient en vez de crear una nueva en cada llamada para evitar agotar sockets en producción."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene usar GetFromJsonAsync con async/await al consultar APIs?",
            "options": [
                "Porque convierte HTTP en FTP",
                "Porque evita bloquear el hilo mientras espera la respuesta de red y deserializa JSON con insensibilidad a mayúsculas",
                "Porque funciona sin URL"
            ],
            "answer": 1,
            "explanation": "GetFromJsonAsync usa por defecto opciones web (case-insensitive) y libera el hilo durante la espera de red."
        },
        "task": "Implementa ObtenerTitulosDisponiblesAsync() consultando http://127.0.0.1:8765/api/mock/libros y devolviendo los títulos donde Disponible == true.",
        "requirements": [
            "Consulta la URL con HttpClient de forma asíncrona.",
            "Deserializa en List<LibroApi> (Id, Titulo, Autor, Categoria, Disponible).",
            "Devuelve List<string> con el Titulo solo de los libros disponibles."
        ],
        "starter_code": '''using System.Net.Http.Json;

public record LibroApi(int Id, string Titulo, string Autor, string Categoria, bool Disponible);

public static class Solucion
{
    private static readonly HttpClient Http = new();
    private const string Url = "http://127.0.0.1:8765/api/mock/libros";

    public static async Task<List<string>> ObtenerTitulosDisponiblesAsync()
    {
        await Task.CompletedTask;
        return new List<string>();
    }

    public static void Ejecutar()
    {
        var titulos = ObtenerTitulosDisponiblesAsync().GetAwaiter().GetResult();
        foreach (var t in titulos)
            Console.WriteLine($"- {t}");
    }
}
''',
        "hints": [
            "var libros = await Http.GetFromJsonAsync<List<LibroApi>>(Url) ?? new();",
            "Devuelve libros.Where(l => l.Disponible).Select(l => l.Titulo).ToList();"
        ],
        "solution": '''using System.Net.Http.Json;

public record LibroApi(int Id, string Titulo, string Autor, string Categoria, bool Disponible);

public static class Solucion
{
    private static readonly HttpClient Http = new();
    private const string Url = "http://127.0.0.1:8765/api/mock/libros";

    public static async Task<List<string>> ObtenerTitulosDisponiblesAsync()
    {
        var libros = await Http.GetFromJsonAsync<List<LibroApi>>(Url) ?? new();
        return libros
            .Where(l => l.Disponible)
            .Select(l => l.Titulo)
            .ToList();
    }

    public static void Ejecutar()
    {
        var titulos = ObtenerTitulosDisponiblesAsync().GetAwaiter().GetResult();
        foreach (var t in titulos)
            Console.WriteLine($"- {t}");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/libros",
                "description": "Catálogo de libros en JSON compartido por el servidor local."
            }
        ],
        "tests_code": r'''
var res = await Solucion.ObtenerTitulosDisponiblesAsync();
var esperado = new[] { "Python Fluido", "Código Limpio", "Diseñar Datos" };
check("Consulta la API REST real y filtra los libros disponibles",
    res.SequenceEqual(esperado),
    $"Esperado [{string.Join(", ", esperado)}], obtenido [{string.Join(", ", res)}]");
'''
    },
    {
        "id": "cs-16-proyecto-sync",
        "index": 16,
        "module": "APIs REST y proyecto",
        "level": "Proyecto",
        "duration": "14 min",
        "title": "Proyecto final: sincronizar API -> SQLite -> JSON",
        "summary": "Integra todo el curso: descarga datos de la API REST, guárdalos en una base SQLite con transacción y exporta un reporte JSON.",
        "theory": [
            {
                "type": "p",
                "text": "Este flujo ETL (Extraer, Transformar, Cargar) es el día a día del acceso a datos profesional: consumes un servicio REST externo, persiste una copia local en SQLite usando INSERT OR REPLACE dentro de una transacción para que sea idempotente (puedes ejecutarla varias veces sin duplicados) y generas un informe JSON de auditoría."
            },
            {
                "type": "code",
                "label": "Upsert idempotente en SQLite",
                "code": 'CREATE TABLE IF NOT EXISTS libros (\n    id INTEGER PRIMARY KEY,\n    titulo TEXT NOT NULL,\n    autor TEXT NOT NULL,\n    disponible INTEGER NOT NULL\n);\nINSERT OR REPLACE INTO libros (id, titulo, autor, disponible)\nVALUES (@id, @titulo, @autor, @disp);'
            },
            {
                "type": "tip",
                "text": "Al ejecutar tu proyecto final, abre «Archivos y API»: verás tanto la base sync.db con todas sus filas como reporte_sync.json recién creados."
            }
        ],
        "quiz": {
            "question": "¿Por qué usamos INSERT OR REPLACE dentro de una transacción al sincronizar desde una API?",
            "options": [
                "Para duplicar los registros en cada sincronización",
                "Para acelerar la carga en lote y evitar errores si re-ejecutamos la sincronización",
                "Porque SQLite no soporta INSERT normal"
            ],
            "answer": 1,
            "explanation": "La transacción hace la carga atómica y muy rápida, e INSERT OR REPLACE vuelve idempotente el proceso."
        },
        "task": "Implementa SincronizarCatalogoAsync(string dbPath, string reporteJsonPath) que descargue http://127.0.0.1:8765/api/mock/libros, cree la tabla libros en dbPath, guarde todos los libros dentro de una transacción y exporte ReporteSync a reporteJsonPath.",
        "requirements": [
            "Descarga todos los libros desde http://127.0.0.1:8765/api/mock/libros con HttpClient.",
            "Crea en dbPath la tabla libros (id INTEGER PRIMARY KEY, titulo TEXT, autor TEXT, disponible INTEGER) si no existe.",
            "Inserta o reemplaza todos los libros con parámetros dentro de una transacción (Commit).",
            "Guarda ReporteSync(TotalSincronizados, Disponibles) en reporteJsonPath (JSON indentado camelCase) y devuélvelo."
        ],
        "starter_code": '''using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.Data.Sqlite;

public record LibroRemoto(int Id, string Titulo, string Autor, string Categoria, bool Disponible);
public record ReporteSync(int TotalSincronizados, int Disponibles);

public static class Solucion
{
    private static readonly HttpClient Http = new();
    private const string Url = "http://127.0.0.1:8765/api/mock/libros";

    public static async Task<ReporteSync> SincronizarCatalogoAsync(string dbPath, string reporteJsonPath)
    {
        await Task.CompletedTask;
        return new ReporteSync(0, 0);
    }

    public static void Ejecutar()
    {
        var rep = SincronizarCatalogoAsync("sync.db", "reporte_sync.json").GetAwaiter().GetResult();
        Console.WriteLine($"Sincronizados: {rep.TotalSincronizados}, disponibles: {rep.Disponibles}");
    }
}
''',
        "hints": [
            "Convierte bool a entero para SQLite con l.Disponible ? 1 : 0.",
            "Usa CREATE TABLE IF NOT EXISTS libros (...) y un bucle dentro de using var tx = conn.BeginTransaction(); con INSERT OR REPLACE INTO libros ...."
        ],
        "solution": '''using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.Data.Sqlite;

public record LibroRemoto(int Id, string Titulo, string Autor, string Categoria, bool Disponible);
public record ReporteSync(int TotalSincronizados, int Disponibles);

public static class Solucion
{
    private static readonly HttpClient Http = new();
    private const string Url = "http://127.0.0.1:8765/api/mock/libros";

    public static async Task<ReporteSync> SincronizarCatalogoAsync(string dbPath, string reporteJsonPath)
    {
        var libros = await Http.GetFromJsonAsync<List<LibroRemoto>>(Url) ?? new();

        using var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        using var tx = conn.BeginTransaction();

        using (var ddl = conn.CreateCommand())
        {
            ddl.Transaction = tx;
            ddl.CommandText = @"
                CREATE TABLE IF NOT EXISTS libros (
                    id INTEGER PRIMARY KEY,
                    titulo TEXT NOT NULL,
                    autor TEXT NOT NULL,
                    disponible INTEGER NOT NULL
                );";
            ddl.ExecuteNonQuery();
        }

        using (var ins = conn.CreateCommand())
        {
            ins.Transaction = tx;
            ins.CommandText = @"
                INSERT OR REPLACE INTO libros (id, titulo, autor, disponible)
                VALUES (@id, @titulo, @autor, @disp);";
            var pId = ins.Parameters.Add("@id", SqliteType.Integer);
            var pTit = ins.Parameters.Add("@titulo", SqliteType.Text);
            var pAut = ins.Parameters.Add("@autor", SqliteType.Text);
            var pDisp = ins.Parameters.Add("@disp", SqliteType.Integer);

            foreach (var l in libros)
            {
                pId.Value = l.Id;
                pTit.Value = l.Titulo;
                pAut.Value = l.Autor;
                pDisp.Value = l.Disponible ? 1 : 0;
                ins.ExecuteNonQuery();
            }
        }
        tx.Commit();

        var reporte = new ReporteSync(libros.Count, libros.Count(l => l.Disponible));
        var opts = new JsonSerializerOptions
        {
            WriteIndented = true,
            PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
        };
        File.WriteAllText(reporteJsonPath, JsonSerializer.Serialize(reporte, opts));
        return reporte;
    }

    public static void Ejecutar()
    {
        var rep = SincronizarCatalogoAsync("sync.db", "reporte_sync.json").GetAwaiter().GetResult();
        Console.WriteLine($"Sincronizados: {rep.TotalSincronizados}, disponibles: {rep.Disponibles}");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/libros",
                "description": "Fuente remota de libros (5 registros, 3 disponibles)."
            }
        ],
        "tests_code": r'''
var rep = await Solucion.SincronizarCatalogoAsync("sync_test.db", "reporte_test.json");
check("Devuelve ReporteSync(5, 3)", rep.TotalSincronizados == 5 && rep.Disponibles == 3, $"Obtenido {rep}");

// Ejecuta una segunda vez para validar idempotencia (sin duplicados ni fallo PK)
var rep2 = await Solucion.SincronizarCatalogoAsync("sync_test.db", "reporte_test.json");
long countDb = 0;
if (File.Exists("sync_test.db"))
{
    using var c = new SqliteConnection("Data Source=sync_test.db");
    c.Open();
    using var cmd = c.CreateCommand();
    cmd.CommandText = "SELECT COUNT(*) FROM libros;";
    countDb = Convert.ToInt64(cmd.ExecuteScalar());
}
check("Persiste los 5 libros en SQLite y es idempotente al re-ejecutar", countDb == 5 && rep2.TotalSincronizados == 5, $"Filas en tabla libros: {countDb}");

bool jsonOk = File.Exists("reporte_test.json")
    && File.ReadAllText("reporte_test.json").Contains("\"totalSincronizados\"")
    && File.ReadAllText("reporte_test.json").Contains("\"disponibles\"");
check("Exporta el reporte JSON en camelCase", jsonOk, "Falta reporte_test.json o las claves camelCase.");
'''
    },
]

PLAYGROUND_SANDBOX_FILES = {
    "clientes.txt": "Ana Ruiz\nCarlos Peña\nMaría López\n",
    "productos.csv": "nombre,precio,stock\nCuaderno A5,4.50,20\nPluma,18.90,5\nLámpara,32.00,4\n",
}

PLAYGROUND_SANDBOX_SQLITE = {
    "biblioteca.db": BIBLIOTECA_SQL,
}

PLAYGROUND_TEMPLATES = [
    {
        "id": "cs-hola",
        "name": "Inicio rápido LINQ",
        "code": r'''// Laboratorio libre de C# (.NET 10) con SQLite real incluido
var precios = new[] { 12.50m, 45.00m, 8.90m, 32.00m, 64.20m };

var caros = precios
    .Where(p => p >= 20m)
    .OrderByDescending(p => p)
    .ToList();

Console.WriteLine($"Productos >= 20 EUR: {string.Join(", ", caros)}");
Console.WriteLine($"Suma total: {caros.Sum()} EUR");
'''
    },
    {
        "id": "cs-sqlite",
        "name": "Consultar SQLite",
        "code": r'''using Microsoft.Data.Sqlite;

using var conn = new SqliteConnection("Data Source=biblioteca.db");
conn.Open();

using var cmd = conn.CreateCommand();
cmd.CommandText = "SELECT id, titulo, autor, precio FROM libros WHERE disponible = 1 ORDER BY precio;";

using var reader = cmd.ExecuteReader();
while (reader.Read())
{
    Console.WriteLine($"#{reader.GetInt32(0)} {reader.GetString(1)} ({reader.GetString(2)}) -> {reader.GetDecimal(3)} EUR");
}
'''
    },
    {
        "id": "cs-csv-json",
        "name": "CSV a JSON",
        "code": r'''using System.Globalization;
using System.Text.Json;

var filas = File.ReadLines("productos.csv").Skip(1)
    .Select(l => l.Split(','))
    .Select(c => new
    {
        nombre = c[0],
        precio = decimal.Parse(c[1], CultureInfo.InvariantCulture),
        stock = int.Parse(c[2], CultureInfo.InvariantCulture),
    })
    .ToList();

var json = JsonSerializer.Serialize(filas, new JsonSerializerOptions { WriteIndented = true });
File.WriteAllText("salida.json", json);
Console.WriteLine(json);
'''
    },
    {
        "id": "cs-api",
        "name": "HttpClient API local",
        "code": r'''using System.Net.Http.Json;
using System.Text.Json;

using var http = new HttpClient();
var json = await http.GetStringAsync("http://127.0.0.1:8765/api/mock/libros");
using var doc = JsonDocument.Parse(json);

foreach (var el in doc.RootElement.EnumerateArray())
{
    var titulo = el.GetProperty("titulo").GetString();
    var disp = el.GetProperty("disponible").GetBoolean() ? "Disponible" : "Prestado";
    Console.WriteLine($"- {titulo} [{disp}]");
}
'''
    },
]

CHEATSHEET = [
    {
        "category": "Modelos y LINQ",
        "items": [
            {"label": "Record inmutable + with", "code": 'public record Producto(int Id, string Nombre, decimal Precio);\nvar p2 = p1 with { Precio = 29.90m };'},
            {"label": "Filtrar, ordenar y proyectar", "code": 'lista.Where(x => x.Activo)\n     .OrderByDescending(x => x.Precio)\n     .Select(x => x.Nombre)\n     .ToList();'},
            {"label": "Dictionary seguro", "code": 'dict.TryGetValue(clave, out var actual);\ndict[clave] = actual + importe;'},
            {"label": "Redondeo decimal", "code": 'Math.Round(precio * 1.21m, 2)'},
        ],
    },
    {
        "category": "Ficheros y CSV",
        "items": [
            {"label": "Leer líneas UTF-8", "code": 'using var sr = new StreamReader(ruta, Encoding.UTF8);\nwhile (sr.ReadLine() is string l) { ... }'},
            {"label": "Añadir línea (append)", "code": 'using var sw = new StreamWriter(ruta, append: true, Encoding.UTF8);\nsw.WriteLine("[INFO] Guardado");'},
            {"label": "Rutas seguras", "code": 'var ruta = Path.Combine("datos", "app.log");\nDirectory.CreateDirectory(Path.GetDirectoryName(ruta)!);'},
            {"label": "Decimal con punto", "code": 'decimal.TryParse(txt, NumberStyles.Number,\n    CultureInfo.InvariantCulture, out var val)'},
        ],
    },
    {
        "category": "JSON y XML",
        "items": [
            {"label": "Deserializar JSON", "code": 'var opts = new JsonSerializerOptions { PropertyNameCaseInsensitive = true };\nvar data = JsonSerializer.Deserialize<List<Dto>>(json, opts);'},
            {"label": "Serializar camelCase", "code": 'var opts = new JsonSerializerOptions {\n    WriteIndented = true,\n    PropertyNamingPolicy = JsonNamingPolicy.CamelCase\n};\nFile.WriteAllText("out.json", JsonSerializer.Serialize(obj, opts));'},
            {"label": "Consultar XDocument", "code": 'var doc = XDocument.Load("catalogo.xml");\nvar nodos = doc.Descendants("curso")\n    .Where(x => (bool?)x.Attribute("activo") == true);'},
        ],
    },
    {
        "category": "SQLite ADO.NET",
        "items": [
            {"label": "SELECT con DataReader", "code": 'using var conn = new SqliteConnection($"Data Source={db}");\nconn.Open();\nusing var cmd = conn.CreateCommand();\ncmd.CommandText = "SELECT id, titulo FROM libros";\nusing var r = cmd.ExecuteReader();\nwhile (r.Read()) { r.GetInt32(0); r.GetString(1); }'},
            {"label": "Parámetro seguro", "code": 'cmd.CommandText = "SELECT * FROM libros WHERE id = @id";\ncmd.Parameters.AddWithValue("@id", id);'},
            {"label": "INSERT + último ID", "code": 'cmd.CommandText = "INSERT INTO t (n) VALUES (@n); SELECT last_insert_rowid();";\nlong id = Convert.ToInt64(cmd.ExecuteScalar());'},
            {"label": "Transacción ACID", "code": 'using var tx = conn.BeginTransaction();\ncmd.Transaction = tx;\n// ... comandos ...\ntx.Commit(); // o tx.Rollback();'},
        ],
    },
    {
        "category": "HttpClient REST",
        "items": [
            {"label": "GET deserializado", "code": 'using System.Net.Http.Json;\nvar lista = await Http.GetFromJsonAsync<List<Dto>>(url);'},
            {"label": "POST con JSON", "code": 'var resp = await Http.PostAsJsonAsync(url, nuevoObjeto);\nresp.EnsureSuccessStatusCode();'},
        ],
    },
]


_SQLITE_PREVIEW_CACHE: dict[str, str] = {}


def _cached_sql_preview(sql: str) -> str:
    if sql not in _SQLITE_PREVIEW_CACHE:
        from courses.csharp_runner import render_sqlite_sql_preview
        _SQLITE_PREVIEW_CACHE[sql] = render_sqlite_sql_preview(sql)
    return _SQLITE_PREVIEW_CACHE[sql]


def get_public_curriculum():
    lessons = []
    for raw in LESSONS:
        pub = {k: v for k, v in raw.items() if k not in ("tests_code", "sandbox_sqlite")}
        files = dict(raw.get("sandbox_files", {}))
        for db_name, sql in (raw.get("sandbox_sqlite") or {}).items():
            files[db_name] = _cached_sql_preview(sql)
        pub["sandbox_files"] = files
        if raw.get("sandbox_sqlite"):
            pub["has_sqlite"] = True
        lessons.append(pub)

    pg_files = dict(PLAYGROUND_SANDBOX_FILES)
    for db_name, sql in PLAYGROUND_SANDBOX_SQLITE.items():
        pg_files[db_name] = _cached_sql_preview(sql)

    return {
        "modules": MODULES,
        "lessons": lessons,
        "playground": {
            "files": pg_files,
            "templates": PLAYGROUND_TEMPLATES,
        },
        "cheatsheet": CHEATSHEET,
    }


def get_lesson_by_id(lesson_id: str):
    for lesson in LESSONS:
        if lesson["id"] == lesson_id:
            return lesson
    return None


for _idx, _lesson in enumerate(LESSONS, start=1):
    _lesson["index"] = _idx


COURSE = {
    "id": "csharp",
    "name": "C#",
    "short": "c#",
    "syntax": "csharp",
    "extension": ".cs",
    "default_filename": "Program.cs",
    "playground_filename": "Laboratorio.cs",
    "status": "available",
    "runtime": ".NET 10 + SQLite",
    "level_range": "Acceso a datos",
    "tagline": "LINQ, ficheros, CSV, JSON, XML, SQLite (ADO.NET) y APIs REST",
    "description": (
        "Curso práctico de C# orientado a acceso a datos: records, LINQ, streams UTF-8, "
        "serialización JSON/XML, bases de datos SQLite reales con parámetros y transacciones ACID, "
        "patrón Repositorio y HttpClient."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 8) for l in LESSONS),
    "highlights": ["Records y LINQ", "Streams y CSV", "JSON y XML", "SQLite ADO.NET", "Transacciones", "Repositorio", "HttpClient"],
    "theme": {
        "primary": "#7C3AED",
        "primaryDeep": "#5B21B6",
        "accent": "#10B981",
        "accentInk": "#052E16",
        "heroStart": "#3B0764",
        "heroMid": "#6D28D9",
        "heroEnd": "#0E7490",
        "badgeBg": "#5B21B6",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#DDD6FE",
        "cardTint": "#F3ECFF",
        "cardBorder": "#C9B3FB",
    },
    "demo_filename": "HolaDatos.cs",
    "demo_code": CSHARP_DEMO_CODE,
    "playground_files": PLAYGROUND_SANDBOX_FILES,
    "playground_sqlite": PLAYGROUND_SANDBOX_SQLITE,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
