"""Curso interactivo de AL — Microsoft Dynamics 365 Business Central (14 lecciones).

Usa el intérprete determinista local + SQLite real (`courses/al_runner.py`):
codeunit, var, :=, StrSubstNo, enum, case, bucles, procedimientos con var,
List (1-based), Dictionary, table, triggers OnValidate/OnInsert, tableextension,
page/pageextension con vista previa visual SVG, Record CRUD sobre SQLite,
IntegrationEvent/EventSubscriber, HttpClient y JsonObject/JsonArray.
"""

from __future__ import annotations

from courses.al_runner import render_sqlite_sql_preview

AL_DEMO_CODE = r'''codeunit 50100 "Hola AL"
{
    trigger OnRun()
    var
        Ruta: List of [Text];
        Tema: Text;
        Paso: Integer;
    begin
        Ruta.AddRange('Tablas', 'Record', 'Eventos');
        Message('AL Business Central listo');
        foreach Tema in Ruta do begin
            Paso += 1;
            Message('  %1. %2', Paso, Tema);
        end;
    end;
}'''

BC_CUSTOMERS_SQL = """
CREATE TABLE "Customer" (
    "No." TEXT PRIMARY KEY,
    "Name" TEXT NOT NULL,
    "City" TEXT NOT NULL,
    "Credit Limit" REAL NOT NULL,
    "Blocked" INTEGER NOT NULL DEFAULT 0
);
INSERT INTO "Customer" ("No.", "Name", "City", "Credit Limit", "Blocked") VALUES
    ('C0010', 'Talleres Norte S.L.', 'Madrid', 15000.0, 0),
    ('C0020', 'Distribuciones Sur', 'Sevilla', 8000.0, 0),
    ('C0030', 'Almacenes Morosos', 'Madrid', 2000.0, 1),
    ('C0040', 'Logística Iberia', 'Valencia', 25000.0, 0),
    ('C0050', 'Soluciones Centro', 'Madrid', 12500.0, 0);
"""

BC_ITEMS_SQL = """
CREATE TABLE "Item" (
    "No." TEXT PRIMARY KEY,
    "Description" TEXT NOT NULL,
    "Unit Price" REAL NOT NULL,
    "Inventory" INTEGER NOT NULL DEFAULT 0,
    "Blocked" INTEGER NOT NULL DEFAULT 0
);
INSERT INTO "Item" ("No.", "Description", "Unit Price", "Inventory", "Blocked") VALUES
    ('ART-01', 'Teclado Mecánico', 65.0, 12, 0),
    ('ART-02', 'Monitor 27 UHD', 290.0, 5, 0),
    ('ART-03', 'Cable VGA Antiguo', 4.5, 0, 1),
    ('ART-04', 'Ratón Ergonómico', 38.0, 18, 0);
"""

BC_PLAYGROUND_SQL = BC_CUSTOMERS_SQL + "\n" + BC_ITEMS_SQL

MODULES = [
    {
        "name": "Fundamentos de AL",
        "accent": "ochre",
        "description": "Codeunits, sección var, asignación :=, StrSubstNo, Enum, case con rangos, bucles y cadenas.",
    },
    {
        "name": "Procedimientos y colecciones",
        "accent": "cobalt",
        "description": "Parámetros por valor y por referencia (var), Evaluate seguro, List (base 1) y Dictionary.",
    },
    {
        "name": "Tablas y extensiones",
        "accent": "teal",
        "description": "Declarar table con PK y DataClassification, triggers OnValidate/OnInsert y tableextension.",
    },
    {
        "name": "Páginas y Record SQLite",
        "accent": "indigo",
        "description": "Diseño de page/pageextension con vista previa visual y CRUD completo con Record.",
    },
    {
        "name": "Eventos, JSON y proyecto BC",
        "accent": "coral",
        "description": "IntegrationEvent/EventSubscriber (IsHandled), HttpClient local, JsonArray y sincronización.",
    },
]

LESSONS = [
    # =========================================================================
    # MÓDULO 1: FUNDAMENTOS DE AL
    # =========================================================================
    {
        "id": "al-01-codeunit-vars",
        "index": 1,
        "module": "Fundamentos de AL",
        "level": "Básico",
        "duration": "6 min",
        "title": "Codeunit, var, := y StrSubstNo",
        "summary": "Aprende la base de AL en Business Central: bloques begin/end, asignación :=, comillas simples y plantillas %1.",
        "theory": [
            {
                "type": "p",
                "text": "AL (Application Language) es el lenguaje de Microsoft Dynamics 365 Business Central. No distingue mayúsculas de minúsculas y organiza la lógica en objetos numerados llamados `codeunit`. Dentro de cada procedimiento las variables se declaran antes del código en una sección `var`, el bloque va entre `begin ... end;` y para devolver un resultado se usa `exit(valor);` (no existe `return`)."
            },
            {
                "type": "p",
                "text": "Fíjate bien en los signos: se asigna con `:=` y se compara con `=`; el texto literal va entre comillas simples (`'hola'`), mientras que las comillas dobles (`\"Unit Price\"`) encierran nombres de objetos o campos con espacios o puntos. Para montar textos con variables se usa `StrSubstNo` con marcadores `%1`, `%2`, `%3`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis AL", "Qué hace", "Ejemplo"],
                "rows": [
                    ["codeunit ID \"Nombre\"", "Objeto que agrupa procedimientos y lógica", "codeunit 50100 \"Facturacion\""],
                    ["trigger OnRun()", "Punto de entrada que se ejecuta al lanzar la codeunit", "trigger OnRun() begin ... end;"],
                    ["var ... begin ... end;", "Declara variables antes del cuerpo ejecutable", "var Total: Decimal; begin ... end;"],
                    [":=  y  =", "Asignar valor vs comparar igualdad", "Total := Base * 1.21;"],
                    ["exit(valor);", "Devuelve un resultado y sale del procedimiento", "exit(Total);"],
                    ["'texto' vs \"campo\"", "Cadena de texto vs nombre de objeto o campo", "Rec.\"No.\" := 'C01';"],
                    ["Round(num, 0.01)", "Redondea un Decimal al número de decimales indicado", "Round(Base * 1.21, 0.01)"],
                    ["StrSubstNo('%1', x)", "Inserta valores en una plantilla posicional", "StrSubstNo('%1x %2: %3 EUR', 2, 'Teclado', 121)"],
                ]
            },
            {
                "type": "code",
                "label": "Ejemplo básico en una Codeunit",
                "code": r'''codeunit 50100 "Ejemplo"
{
    // Los parámetros se separan con ';' y el tipo de retorno va tras ':'
    procedure CalcularIva(Base: Decimal): Decimal
    begin
        exit(Round(Base * 1.21, 0.01)); // Devuelve el importe redondeado a 2 decimales
    end;

    // OnRun se ejecuta automáticamente al pulsar «Ejecutar»
    trigger OnRun()
    var
        Total: Decimal;
    begin
        Total := CalcularIva(50);
        Message(StrSubstNo('Total: %1 EUR', Total)); // Muestra el mensaje por pantalla
    end;
}'''
            },
            {
                "type": "tip",
                "text": "En AL los parámetros de un procedimiento se separan con punto y coma (`;`), no con coma. Además, el tipo `Code[20]` convierte automáticamente el texto a mayúsculas."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre `'Cliente'` y `\"Cliente\"` en AL?",
            "options": [
                "Son idénticos, ambos crean una cadena de texto",
                "Comillas simples son literales de texto; comillas dobles encierran nombres de objetos/campos",
                "Comillas dobles solo se usan en comentarios"
            ],
            "answer": 1,
            "explanation": "En AL `'texto'` es un literal String y `\"Sales Line\"` o `\"No.\"` es un identificador con espacios o símbolos."
        },
        "task": "Completa CalcularTotalConIva(PrecioBase, Unidades) y CrearResumen(Producto, PrecioBase, Unidades) en la codeunit 50100 \"Facturacion\".",
        "requirements": [
            "CalcularTotalConIva(PrecioBase: Decimal; Unidades: Integer): Decimal devuelve Round(PrecioBase * Unidades * 1.21, 0.01).",
            "CrearResumen(Producto: Text; PrecioBase: Decimal; Unidades: Integer): Text devuelve '%1x %2: %3 EUR' usando StrSubstNo."
        ],
        "starter_code": r'''codeunit 50100 "Facturacion"
{
    procedure CalcularTotalConIva(PrecioBase: Decimal; Unidades: Integer): Decimal
    begin
        exit(0);
    end;

    procedure CrearResumen(Producto: Text; PrecioBase: Decimal; Unidades: Integer): Text
    begin
        exit('');
    end;

    trigger OnRun()
    begin
        Message(CrearResumen('Teclado', 50, 2));
    end;
}
''',
        "hints": [
            "Usa `exit(Round(PrecioBase * Unidades * 1.21, 0.01));` en CalcularTotalConIva.",
            "Declara `Total: Decimal;` en `var` y usa `exit(StrSubstNo('%1x %2: %3 EUR', Unidades, Producto, Total));`."
        ],
        "solution": r'''codeunit 50100 "Facturacion"
{
    procedure CalcularTotalConIva(PrecioBase: Decimal; Unidades: Integer): Decimal
    begin
        exit(Round(PrecioBase * Unidades * 1.21, 0.01));
    end;

    procedure CrearResumen(Producto: Text; PrecioBase: Decimal; Unidades: Integer): Text
    var
        Total: Decimal;
    begin
        Total := CalcularTotalConIva(PrecioBase, Unidades);
        exit(StrSubstNo('%1x %2: %3 EUR', Unidades, Producto, Total));
    end;

    trigger OnRun()
    begin
        Message(CrearResumen('Teclado', 50, 2));
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
t1 = rt.call("Facturacion", "CalcularTotalConIva", 50, 2)
check("CalcularTotalConIva(50, 2) = 121", abs(t1 - 121.0) < 0.001, f"Obtenido {t1}")
t2 = rt.call("Facturacion", "CalcularTotalConIva", 10.05, 3)
check("Redondea a 0.01 (36.48)", abs(t2 - 36.48) < 0.001, f"Obtenido {t2}")
res = rt.call("Facturacion", "CrearResumen", "Teclado", 50, 2)
check("CrearResumen formatea con StrSubstNo", res == "2x Teclado: 121 EUR", f"Obtenido '{res}'")
'''
    },
    {
        "id": "al-02-control-case",
        "index": 2,
        "module": "Fundamentos de AL",
        "level": "Básico",
        "duration": "7 min",
        "title": "Condicionales if, case con rangos y Enum",
        "summary": "Modela estados extensibles con `enum` y decide con `case ... of` usando rangos `..` y `::`.",
        "theory": [
            {
                "type": "p",
                "text": "Un `enum` define una lista cerrada de estados o categorías con nombre (por ejemplo, niveles de cliente o estados de un pedido), donde cada opción lleva un número y un texto visible (`Caption`). Al añadir `Extensible = true;` permites que otras extensiones de Business Central agreguen nuevos valores en el futuro sin tocar tu código."
            },
            {
                "type": "p",
                "text": "Para acceder a un valor concreto de un enum se usa el operador doble dos puntos `::` (como `\"Nivel Cliente\"::Oro` o `Nivel::Oro`). Para tomar decisiones puedes usar `if ... then ... else` o, cuando comparas varios valores o rangos numéricos (`0 .. 99`), la sentencia `case ... of ... end;`."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["enum ID \"Nombre\"", "Declara un tipo enumerado reutilizable", "enum 50100 \"Nivel Cliente\""],
                    ["Extensible = true;", "Permite añadir más valores desde otras extensiones", "Extensible = true;"],
                    ["value(n; Nombre)", "Define una opción con su índice y etiqueta", "value(2; Oro) { Caption = 'Oro'; }"],
                    ["Enum::Valor", "Referencia un miembro concreto de un enum", "\"Nivel Cliente\"::Oro"],
                    ["if ... then ... else", "Ejecuta una rama según una condición booleana", "if Compras >= 5000 then exit(...)"],
                    ["case ... of ... end;", "Compara una expresión contra valores o rangos (..)", "case Nivel of Nivel::Oro: exit(12); end;"],
                ]
            },
            {
                "type": "code",
                "label": "Enum extensible y sentencia case",
                "code": r'''enum 50100 "Estado Pedido"
{
    Extensible = true; // Permite ampliar valores en el futuro
    value(0; Abierto) { Caption = 'Abierto'; }
    value(1; Lanzado) { Caption = 'Lanzado'; }
}

// Dentro de un procedure:
case Puntos of
    0 .. 99:          // Rango inclusivo de 0 a 99
        exit('Bronce');
    100 .. 499:
        exit('Plata');
    else              // Cualquier otro valor
        exit('Oro');
end;'''
            },
            {
                "type": "warn",
                "text": "En AL NO se pone punto y coma `;` justo antes de la palabra `else` dentro de un `if ... then ... else`: escribir `exit(1); else` provoca un error de sintaxis."
            }
        ],
        "quiz": {
            "question": "¿Cómo se referencia el valor `Oro` de un enum `\"Nivel Cliente\"` en AL?",
            "options": [
                "\"Nivel Cliente\".Oro",
                "\"Nivel Cliente\"::Oro",
                "Enum(\"Nivel Cliente\", Oro)"
            ],
            "answer": 1,
            "explanation": "AL usa el operador `::` para miembros de Enum, Option y referencias de objeto (`Codeunit::...`)."
        },
        "task": "Declara el `enum 50100 \"Nivel Cliente\"` (Estandar, Plata, Oro) y completa los procedimientos `ObtenerNivel` y `DescuentoPorNivel` en `codeunit 50101 \"Tarifas\"`.",
        "requirements": [
            "El enum 50100 \"Nivel Cliente\" tiene `Extensible = true` y los valores 0=Estandar, 1=Plata y 2=Oro.",
            "ObtenerNivel(Compras: Decimal): Enum \"Nivel Cliente\" devuelve Oro si >= 5000, Plata si >= 1000 y Estandar en el resto.",
            "DescuentoPorNivel(Nivel: Enum \"Nivel Cliente\"): Decimal usa `case` para devolver 0 (Estandar), 5 (Plata) y 12 (Oro)."
        ],
        "starter_code": r'''enum 50100 "Nivel Cliente"
{
    Extensible = true;

    value(0; Estandar) { Caption = 'Estándar'; }
    value(1; Plata) { Caption = 'Plata'; }
    // Añade value(2; Oro)
}

codeunit 50101 "Tarifas"
{
    procedure ObtenerNivel(Compras: Decimal): Enum "Nivel Cliente"
    begin
        exit("Nivel Cliente"::Estandar);
    end;

    procedure DescuentoPorNivel(Nivel: Enum "Nivel Cliente"): Decimal
    begin
        exit(0);
    end;

    trigger OnRun()
    var
        N: Enum "Nivel Cliente";
    begin
        N := ObtenerNivel(2500);
        Message('Nivel: %1 (%2%% dto.)', N, DescuentoPorNivel(N));
    end;
}
''',
        "hints": [
            "Añade `value(2; Oro) { Caption = 'Oro'; }` en el enum.",
            "En DescuentoPorNivel usa `case Nivel of Nivel::Estandar: exit(0); Nivel::Plata: exit(5); Nivel::Oro: exit(12); end;`."
        ],
        "solution": r'''enum 50100 "Nivel Cliente"
{
    Extensible = true;

    value(0; Estandar) { Caption = 'Estándar'; }
    value(1; Plata) { Caption = 'Plata'; }
    value(2; Oro) { Caption = 'Oro'; }
}

codeunit 50101 "Tarifas"
{
    procedure ObtenerNivel(Compras: Decimal): Enum "Nivel Cliente"
    begin
        if Compras >= 5000 then
            exit("Nivel Cliente"::Oro)
        else
            if Compras >= 1000 then
                exit("Nivel Cliente"::Plata)
            else
                exit("Nivel Cliente"::Estandar);
    end;

    procedure DescuentoPorNivel(Nivel: Enum "Nivel Cliente"): Decimal
    begin
        case Nivel of
            Nivel::Oro:
                exit(12);
            Nivel::Plata:
                exit(5);
            else
                exit(0);
        end;
    end;

    trigger OnRun()
    var
        N: Enum "Nivel Cliente";
    begin
        N := ObtenerNivel(2500);
        Message('Nivel: %1 (%2% dto.)', N, DescuentoPorNivel(N));
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
eo = rt.enums.get("nivel cliente")
check("Enum 50100 'Nivel Cliente' extensible con 3 valores",
    eo is not None and eo["properties"].get("extensible") is True and len(eo["values"]) == 3,
    "Verifica Extensible = true y los valores Estandar, Plata y Oro")
oro = rt.call("Tarifas", "ObtenerNivel", 6000)
plata = rt.call("Tarifas", "ObtenerNivel", 1500)
est = rt.call("Tarifas", "ObtenerNivel", 200)
check("ObtenerNivel clasifica 6000=Oro, 1500=Plata, 200=Estandar",
    str(oro) == "Oro" and str(plata) == "Plata" and str(est) == "Estandar",
    f"Obtenido: {oro}, {plata}, {est}")
d_oro = rt.call("Tarifas", "DescuentoPorNivel", oro)
d_pl = rt.call("Tarifas", "DescuentoPorNivel", plata)
d_es = rt.call("Tarifas", "DescuentoPorNivel", est)
check("DescuentoPorNivel devuelve 12, 5 y 0", d_oro == 12 and d_pl == 5 and d_es == 0, f"Obtenido: {d_oro}, {d_pl}, {d_es}")
'''
    },
    {
        "id": "al-03-bucles-texto",
        "index": 3,
        "module": "Fundamentos de AL",
        "level": "Básico",
        "duration": "7 min",
        "title": "Bucles for y funciones de texto AL",
        "summary": "Usa `for ... to ... do`, `DelChr`, `UpperCase`, `CopyStr` (base 1) e `IncStr` para series de documentos.",
        "theory": [
            {
                "type": "p",
                "text": "En AL el bucle `for i := 1 to Limite do` recorre todos los enteros desde `1` hasta `Limite` **inclusive** (si el cuerpo tiene más de una línea, envuélvelo en `begin ... end;`). Para comprobar divisibilidad o números impares se usa el operador `mod` (resto de la división entera) y para acumular valores tienes `+=`."
            },
            {
                "type": "p",
                "text": "Business Central trae funciones nativas muy útiles para limpiar códigos y numerar documentos. Recuerda que en AL las posiciones de texto empiezan en **1** (no en 0): la primera letra siempre está en el índice 1."
            },
            {
                "type": "table",
                "headers": ["Sintaxis / Función", "Qué hace", "Ejemplo"],
                "rows": [
                    ["for i := 1 to N do", "Repite el bloque desde 1 hasta N inclusive", "for i := 1 to 3 do Suma += i;"],
                    ["a mod b", "Devuelve el resto de la división entera", "(i mod 2) = 1"],
                    ["CopyStr(s, pos, len)", "Extrae len caracteres desde pos (base 1)", "CopyStr('BUSINESS', 1, 4) -> 'BUSI'"],
                    ["DelChr(s, modo, chars)", "Elimina caracteres ('=' en toda la cadena, '<>' en bordes)", "DelChr(' b-12 ', '=', ' -') -> 'b12'"],
                    ["UpperCase(s)", "Convierte todo el texto a mayúsculas", "UpperCase('b12') -> 'B12'"],
                    ["IncStr(s)", "Incrementa en 1 el número final de una serie", "IncStr('FAC-009') -> 'FAC-010'"],
                ]
            },
            {
                "type": "code",
                "label": "IncStr y bucle for inclusivo",
                "code": r'''Codigo := 'PED-001';
// Recorre 1, 2 y 3 (ambos extremos incluidos)
for i := 1 to 3 do begin
    Message(Codigo);
    Codigo := IncStr(Codigo); // 'PED-001' -> 'PED-002' -> 'PED-003'
end;'''
            },
            {
                "type": "tip",
                "text": "`DelChr(Txt, '=', ' -')` elimina todos los espacios y guiones en cualquier parte de `Txt`. Si pasas `'<>'` en lugar de `'='`, solo recorta principio y final."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve `CopyStr('BUSINESS', 1, 4)` en AL?",
            "options": [
                "'USIN'",
                "'BUSI'",
                "'BUSS'"
            ],
            "answer": 1,
            "explanation": "Las cadenas en AL son 1-based: la posición 1 es la primera letra ('B')."
        },
        "task": "Implementa SumarImparesHasta(Limite), NormalizarNif(RawNif) y SiguienteSerie(Actual, Saltos) en codeunit 50102 \"TextoUtil\".",
        "requirements": [
            "SumarImparesHasta(Limite: Integer): Integer suma todos los enteros impares positivos <= Limite usando `for` y `mod`.",
            "NormalizarNif(RawNif: Text): Code[20] elimina espacios y guiones con `DelChr(..., '=', ' -')` y devuelve el resultado en mayúsculas.",
            "SiguienteSerie(Actual: Code[20]; Saltos: Integer): Code[20] aplica `IncStr` tantas veces como indique `Saltos`."
        ],
        "starter_code": r'''codeunit 50102 "TextoUtil"
{
    procedure SumarImparesHasta(Limite: Integer): Integer
    begin
        exit(0);
    end;

    procedure NormalizarNif(RawNif: Text): Code[20]
    begin
        exit('');
    end;

    procedure SiguienteSerie(Actual: Code[20]; Saltos: Integer): Code[20]
    begin
        exit(Actual);
    end;

    trigger OnRun()
    begin
        Message('Impares hasta 9: %1', SumarImparesHasta(9));
        Message('NIF: %1', NormalizarNif('  b-1234 5678 '));
        Message('Serie: %1', SiguienteSerie('FAC-008', 3));
    end;
}
''',
        "hints": [
            "En SumarImparesHasta: `for i := 1 to Limite do if (i mod 2) = 1 then Suma += i;`.",
            "En NormalizarNif: `exit(UpperCase(DelChr(RawNif, '=', ' -')));`."
        ],
        "solution": r'''codeunit 50102 "TextoUtil"
{
    procedure SumarImparesHasta(Limite: Integer): Integer
    var
        i: Integer;
        Suma: Integer;
    begin
        for i := 1 to Limite do
            if (i mod 2) = 1 then
                Suma += i;
        exit(Suma);
    end;

    procedure NormalizarNif(RawNif: Text): Code[20]
    begin
        exit(UpperCase(DelChr(RawNif, '=', ' -')));
    end;

    procedure SiguienteSerie(Actual: Code[20]; Saltos: Integer): Code[20]
    var
        i: Integer;
        Res: Code[20];
    begin
        Res := Actual;
        for i := 1 to Saltos do
            Res := IncStr(Res);
        exit(Res);
    end;

    trigger OnRun()
    begin
        Message('Impares hasta 9: %1', SumarImparesHasta(9));
        Message('NIF: %1', NormalizarNif('  b-1234 5678 '));
        Message('Serie: %1', SiguienteSerie('FAC-008', 3));
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("SumarImparesHasta(9) = 25 (1+3+5+7+9)", rt.call("TextoUtil", "SumarImparesHasta", 9) == 25, f"Obtenido {rt.call('TextoUtil', 'SumarImparesHasta', 9)}")
check("SumarImparesHasta(0) = 0", rt.call("TextoUtil", "SumarImparesHasta", 0) == 0, "Debe devolver 0")
check("NormalizarNif limpia espacios, guiones y pasa a mayúsculas", rt.call("TextoUtil", "NormalizarNif", "  b-1234 5678 ") == "B12345678", f"Obtenido '{rt.call('TextoUtil', 'NormalizarNif', '  b-1234 5678 ')}'")
check("SiguienteSerie('FAC-008', 3) = 'FAC-011'", rt.call("TextoUtil", "SiguienteSerie", "FAC-008", 3) == "FAC-011", f"Obtenido '{rt.call('TextoUtil', 'SiguienteSerie', 'FAC-008', 3)}'")
'''
    },

    # =========================================================================
    # MÓDULO 2: PROCEDIMIENTOS Y COLECCIONES
    # =========================================================================
    {
        "id": "al-04-procedures-var",
        "index": 4,
        "module": "Procedimientos y colecciones",
        "level": "Básico",
        "duration": "7 min",
        "title": "Procedimientos, parámetros var y Evaluate",
        "summary": "Modifica argumentos por referencia con `var`, valida con `Error()` y convierte texto de forma segura con `Evaluate`.",
        "theory": [
            {
                "type": "p",
                "text": "Por defecto, cuando pasas un argumento a un procedimiento en AL se entrega una **copia** (paso por valor): modificarlo dentro no cambia la variable original. Si antepones la palabra `var` al parámetro, pasa **por referencia**, de modo que cualquier cambio dentro del procedimiento actualiza directamente la variable de quien llamó."
            },
            {
                "type": "p",
                "text": "Para detener la ejecución ante un dato inválido usa `Error('mensaje %1', valor)`. Y cuando necesites convertir un texto a número sin que el programa se rompa si el texto es incorrecto, usa `Evaluate(Destino, Texto)`: devuelve `true` si la conversión funcionó (y guarda el resultado en `Destino`) o `false` si falló."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Param: Tipo", "Paso por valor (recibe una copia)", "Delta: Integer"],
                    ["var Param: Tipo", "Paso por referencia (modifica la variable original)", "var Importe: Decimal"],
                    ["Error(msg, ...)", "Detiene la ejecución y lanza un error con plantilla", "Error('Porcentaje negativo: %1', P);"],
                    ["Evaluate(Dest, Txt)", "Convierte Txt al tipo de Dest y devuelve true/false", "if Evaluate(Num, '42') then ..."],
                    ["local procedure", "Procedimiento privado visible solo en esta codeunit", "local procedure Auxiliar()"],
                ]
            },
            {
                "type": "code",
                "label": "Paso por referencia y Evaluate",
                "code": r'''// 'var Cantidad' modifica directamente la variable del llamador
procedure SumarStock(var Cantidad: Integer; Delta: Integer)
begin
    if Delta < 0 then
        Error('El incremento no puede ser negativo: %1', Delta);
    Cantidad += Delta;
end;

// Evaluate convierte sin lanzar error si el texto no es un número
if Evaluate(Numero, '42') then
    Message('Leído: %1', Numero);'''
            },
            {
                "type": "tip",
                "text": "Marca los procedimientos auxiliares internos como `local procedure` para mantener limpia la interfaz pública de tu codeunit."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si un procedimiento declara `procedure Ajustar(var Saldo: Decimal)`?",
            "options": [
                "Saldo se convierte en constante de solo lectura",
                "Los cambios hechos a Saldo dentro del procedimiento afectan a la variable original del llamador",
                "Saldo siempre se inicializa en 0 al entrar"
            ],
            "answer": 1,
            "explanation": "`var` en un parámetro de AL indica paso por referencia."
        },
        "task": "Completa `AplicarRecargo(var Importe, Porcentaje)` y `ParsearEntero(Texto, Defecto)` en `codeunit 50103 \"Conversiones\"`.",
        "requirements": [
            "AplicarRecargo(var Importe: Decimal; Porcentaje: Decimal): si Porcentaje < 0 lanza `Error(...)`; en otro caso actualiza `Importe` a `Round(Importe * (1 + Porcentaje / 100), 0.01)`.",
            "ParsearEntero(Texto: Text; Defecto: Integer): Integer devuelve el entero si `Evaluate` tiene éxito, o `Defecto` si falla."
        ],
        "starter_code": r'''codeunit 50103 "Conversiones"
{
    procedure AplicarRecargo(var Importe: Decimal; Porcentaje: Decimal)
    begin
        // Valida Porcentaje >= 0 y modifica Importe por referencia
    end;

    procedure ParsearEntero(Texto: Text; Defecto: Integer): Integer
    begin
        exit(0);
    end;

    trigger OnRun()
    var
        Precio: Decimal;
    begin
        Precio := 200;
        AplicarRecargo(Precio, 10);
        Message('Con recargo: %1 | Parse: %2', Precio, ParsearEntero('75', -1));
    end;
}
''',
        "hints": [
            "En AplicarRecargo: `if Porcentaje < 0 then Error('Porcentaje inválido'); Importe := Round(Importe * (1 + Porcentaje / 100), 0.01);`.",
            "En ParsearEntero declara `Valor: Integer;` y haz `if Evaluate(Valor, Texto) then exit(Valor); exit(Defecto);`."
        ],
        "solution": r'''codeunit 50103 "Conversiones"
{
    procedure AplicarRecargo(var Importe: Decimal; Porcentaje: Decimal)
    begin
        if Porcentaje < 0 then
            Error('El porcentaje no puede ser negativo (%1).', Porcentaje);
        Importe := Round(Importe * (1 + Porcentaje / 100), 0.01);
    end;

    procedure ParsearEntero(Texto: Text; Defecto: Integer): Integer
    var
        Valor: Integer;
    begin
        if Evaluate(Valor, Texto) then
            exit(Valor);
        exit(Defecto);
    end;

    trigger OnRun()
    var
        Precio: Decimal;
    begin
        Precio := 200;
        AplicarRecargo(Precio, 10);
        Message('Con recargo: %1 | Parse: %2', Precio, ParsearEntero('75', -1));
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
_, out = rt.call_with_refs("Conversiones", "AplicarRecargo", 200.0, 10.0)
check("AplicarRecargo modifica el parámetro var (200 + 10% = 220)", abs(out[0] - 220.0) < 0.001, f"Obtenido {out[0]}")
_, out2 = rt.call_with_refs("Conversiones", "AplicarRecargo", 19.99, 5.0)
check("Redondea correctamente a 0.01 (20.99)", abs(out2[0] - 20.99) < 0.001, f"Obtenido {out2[0]}")
lanzo = False
try:
    rt.call_with_refs("Conversiones", "AplicarRecargo", 100.0, -5.0)
except ALError:
    lanzo = True
check("Lanza Error() si el porcentaje es negativo", lanzo, "No lanzó Error()")
check("ParsearEntero convierte ' 75 ' y devuelve defecto con 'abc'",
    rt.call("Conversiones", "ParsearEntero", " 75 ", -1) == 75 and rt.call("Conversiones", "ParsearEntero", "abc", -1) == -1,
    "Revisa el uso de Evaluate")
'''
    },
    {
        "id": "al-05-list-dictionary",
        "index": 5,
        "module": "Procedimientos y colecciones",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "List of [T] y Dictionary of [K, V]",
        "summary": "Trabaja con colecciones en memoria de AL: `List` indexada desde 1, `foreach ... in` y conteos con `Dictionary`.",
        "theory": [
            {
                "type": "p",
                "text": "Para agrupar datos en memoria AL ofrece dos colecciones principales: `List of [Tipo]` (lista ordenada de tamaño dinámico que se recorre con `foreach`) y `Dictionary of [Clave, Valor]` (mapa clave → valor ideal para búsquedas rápidas y conteos). Para comprobar que un valor es distinto de otro en AL se usa el operador `<>`."
            },
            {
                "type": "p",
                "text": "En un `Dictionary`, el método `Mapa.Get(Clave, Valor)` busca la clave: si existe devuelve `true` y guarda su contenido en la variable `Valor`; si no existe devuelve `false`. Luego `Mapa.Set(Clave, NuevoValor)` inserta la clave o actualiza su valor si ya estaba."
            },
            {
                "type": "table",
                "headers": ["Colección / Método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["List of [T]", "Lista dinámica en memoria (indexada desde 1)", "Nums: List of [Decimal];"],
                    ["Lista.Add(x) / AddRange", "Añade uno o varios elementos al final", "Tags.AddRange('AL', 'SQL');"],
                    ["Lista.Get(1)", "Devuelve el elemento en la posición 1 (el primero)", "Primero := Tags.Get(1);"],
                    ["foreach x in Lista do", "Recorre cada elemento de la lista sin índices", "foreach T in Tags do ..."],
                    ["Dictionary of [K, V]", "Asociación clave -> valor sin duplicados de clave", "Mapa: Dictionary of [Text, Integer];"],
                    ["Mapa.Get(k, v)", "Devuelve true y rellena v si la clave k existe", "if not Mapa.Get(T, Actual) then Actual := 0;"],
                    ["Mapa.Set(k, v)", "Inserta o sobrescribe el valor asociado a k", "Mapa.Set(T, Actual + 1);"],
                    ["<>", "Operador distinto de (diferente)", "if Clave <> '' then ..."],
                ]
            },
            {
                "type": "code",
                "label": "foreach sobre List y conteo con Dictionary",
                "code": r'''var
    Tags: List of [Text];
    Conteo: Dictionary of [Text, Integer];
    T: Text;
    Actual: Integer;
begin
    Tags.AddRange('AL', 'SQL', 'AL');
    foreach T in Tags do begin
        // Si la clave aún no existe, empezamos el contador en 0
        if not Conteo.Get(T, Actual) then
            Actual := 0;
        Conteo.Set(T, Actual + 1); // Guarda el nuevo conteo
    end;
end;'''
            },
            {
                "type": "warn",
                "text": "Ojo con los índices en AL: `List.Get(1)` devuelve el **primer** elemento (base 1), mientras que `JsonArray.Get(0, Tok)` (que verás al final del curso) empieza en **0**."
            }
        ],
        "quiz": {
            "question": "¿Qué índice corresponde al primer elemento en `List of [Text]` de AL?",
            "options": [
                "0 (`Lista.Get(0)`)",
                "1 (`Lista.Get(1)`)",
                "-1"
            ],
            "answer": 1,
            "explanation": "Al igual que las cadenas y arrays clásicos de AL/Pascal, `List of [T]` es 1-based."
        },
        "task": "Completa `FiltrarMayores(Numeros, Minimo)` y `ContarCodigos(Codigos)` en `codeunit 50104 \"Colecciones\"`.",
        "requirements": [
            "FiltrarMayores(Numeros: List of [Decimal]; Minimo: Decimal): List of [Decimal] devuelve una nueva lista con los valores >= Minimo.",
            "ContarCodigos(Codigos: List of [Text]): Dictionary of [Text, Integer] normaliza cada código con UpperCase(DelChr(c, '<>', ' ')), ignora vacíos y cuenta ocurrencias."
        ],
        "starter_code": r'''codeunit 50104 "Colecciones"
{
    procedure FiltrarMayores(Numeros: List of [Decimal]; Minimo: Decimal): List of [Decimal]
    var
        Salida: List of [Decimal];
    begin
        exit(Salida);
    end;

    procedure ContarCodigos(Codigos: List of [Text]): Dictionary of [Text, Integer]
    var
        Mapa: Dictionary of [Text, Integer];
    begin
        exit(Mapa);
    end;

    trigger OnRun()
    var
        L: List of [Text];
        M: Dictionary of [Text, Integer];
    begin
        L.AddRange('al', ' bc ', 'AL', '', 'BC');
        M := ContarCodigos(L);
        Message('Claves distintas: %1', M.Count());
    end;
}
''',
        "hints": [
            "En FiltrarMayores usa `foreach n in Numeros do if n >= Minimo then Salida.Add(n);`.",
            "En ContarCodigos usa `if not Mapa.Get(Clave, Actual) then Actual := 0; Mapa.Set(Clave, Actual + 1);`."
        ],
        "solution": r'''codeunit 50104 "Colecciones"
{
    procedure FiltrarMayores(Numeros: List of [Decimal]; Minimo: Decimal): List of [Decimal]
    var
        Salida: List of [Decimal];
        N: Decimal;
    begin
        foreach N in Numeros do
            if N >= Minimo then
                Salida.Add(N);
        exit(Salida);
    end;

    procedure ContarCodigos(Codigos: List of [Text]): Dictionary of [Text, Integer]
    var
        Mapa: Dictionary of [Text, Integer];
        Raw: Text;
        Clave: Text;
        Actual: Integer;
    begin
        foreach Raw in Codigos do begin
            Clave := UpperCase(DelChr(Raw, '<>', ' '));
            if Clave <> '' then begin
                if not Mapa.Get(Clave, Actual) then
                    Actual := 0;
                Mapa.Set(Clave, Actual + 1);
            end;
        end;
        exit(Mapa);
    end;

    trigger OnRun()
    var
        L: List of [Text];
        M: Dictionary of [Text, Integer];
    begin
        L.AddRange('al', ' bc ', 'AL', '', 'BC');
        M := ContarCodigos(L);
        Message('Claves distintas: %1', M.Count());
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
nums = ALList()
nums.items = [10.0, 55.0, 120.0, 49.9, 50.0]
res = rt.call("Colecciones", "FiltrarMayores", nums, 50.0)
check("FiltrarMayores conserva valores >= 50", isinstance(res, ALList) and res.items == [55.0, 120.0, 50.0], f"Obtenido {res}")
tags = ALList()
tags.items = ["al", " bc ", "AL", "  ", "sql", "BC", "al"]
mp = rt.call("Colecciones", "ContarCodigos", tags)
check("ContarCodigos normaliza, ignora vacíos y cuenta",
    isinstance(mp, ALDictionary) and mp.data == {"AL": 3, "BC": 2, "SQL": 1},
    f"Obtenido {mp.data if isinstance(mp, ALDictionary) else mp}")
'''
    },

    # =========================================================================
    # MÓDULO 3: TABLAS Y EXTENSIONES
    # =========================================================================
    {
        "id": "al-06-table-campos",
        "index": 6,
        "module": "Tablas y extensiones",
        "level": "Básico",
        "duration": "7 min",
        "title": "Definir una table, keys y DataClassification",
        "summary": "Crea tu primera tabla personalizada en rango 50100 y comprueba cómo se materializa en SQLite real.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En Business Central cada tabla de base de datos se declara en código con un objeto `table`. Los objetos propios se numeran normalmente en el rango `50100..50149` para no chocar con las tablas estándar de Microsoft. Toda tabla indica una `DataClassification` (exigida por privacidad/RGPD, habitualmente `CustomerContent`) y un texto visible `Caption`."
            },
            {
                "type": "p",
                "text": "Dentro de `fields` defines cada columna con un número único, su nombre y su tipo (`Code[20]`, `Text[100]`, `Integer`, `Decimal`, `Boolean`). En `keys`, la **primera** clave definida es siempre la clave primaria (`PK`), que identifica de forma única cada fila."
            },
            {
                "type": "table",
                "headers": ["Bloque / Propiedad", "Qué hace", "Ejemplo"],
                "rows": [
                    ["table ID \"Nombre\"", "Declara una tabla nueva en la base de datos", "table 50100 \"Curso BC\""],
                    ["DataClassification", "Clasifica la sensibilidad RGPD de los datos", "DataClassification = CustomerContent;"],
                    ["Caption", "Etiqueta legible que verá el usuario en pantalla", "Caption = 'Código';"],
                    ["field(n; \"Nom\"; Tipo)", "Define una columna numerada y su tipo de dato", "field(1; \"Codigo\"; Code[20])"],
                    ["key(PK; \"Campo\")", "Primera clave: clave primaria única de la tabla", "key(PK; \"Codigo\") { Clustered = true; }"],
                    ["Clustered = true;", "Indica el orden físico de almacenamiento de la PK", "Clustered = true;"],
                ]
            },
            {
                "type": "code",
                "label": "Esqueleto oficial de una tabla AL",
                "code": r'''table 50100 "Proyecto BC"
{
    DataClassification = CustomerContent; // Requerido por RGPD en Business Central

    fields
    {
        // Cada campo lleva ID único, nombre entre comillas dobles y tipo
        field(1; "Code"; Code[20]) { Caption = 'Código'; }
        field(2; "Description"; Text[100]) { Caption = 'Descripción'; }
    }
    keys
    {
        // La primera key del bloque es siempre la clave primaria (PK)
        key(PK; "Code") { Clustered = true; }
    }
}'''
            },
            {
                "type": "tip",
                "text": "Al ejecutar este ejercicio, la tabla se crea de verdad en `bc_sandbox.db`. Ábrela en la pestaña «Archivos y API» para inspeccionar su estructura y sus filas."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la primera clave definida dentro del bloque `keys { ... }` en una tabla AL?",
            "options": [
                "Un índice secundario opcional",
                "La clave primaria (Primary Key) de la tabla",
                "Una clave foránea externa"
            ],
            "answer": 1,
            "explanation": "En AL, la primera `key(...)` del bloque `keys` es siempre la clave primaria (normalmente llamada `PK`)."
        },
        "task": "Completa `table 50100 \"Curso BC\"` con 4 campos, `DataClassification = CustomerContent;` y clave primaria `\"Codigo\"`.",
        "requirements": [
            "Propiedad de tabla `DataClassification = CustomerContent;`.",
            "Campos: 1 `\"Codigo\"` (`Code[20]`), 2 `\"Titulo\"` (`Text[100]`), 3 `\"Horas\"` (`Integer`), 4 `\"Activo\"` (`Boolean`), todos con `Caption`.",
            "Clave primaria `key(PK; \"Codigo\") { Clustered = true; }`."
        ],
        "starter_code": r'''table 50100 "Curso BC"
{
    Caption = 'Curso Business Central';
    // Añade DataClassification = CustomerContent;

    fields
    {
        field(1; "Codigo"; Code[20])
        {
            Caption = 'Código';
        }
        // Añade Titulo (Text[100]), Horas (Integer) y Activo (Boolean)
    }

    keys
    {
        key(PK; "Codigo")
        {
            Clustered = true;
        }
    }
}

codeunit 50105 "Demo Curso"
{
    trigger OnRun()
    var
        Curso: Record "Curso BC";
    begin
        Curso.Init();
        Curso."Codigo" := 'al-101';
        if Curso.Insert() then
            Message('Insertado curso: %1', Curso."Codigo");
    end;
}
''',
        "hints": [
            "Añade `DataClassification = CustomerContent;` justo debajo de `Caption`.",
            "Declara `field(2; \"Titulo\"; Text[100])`, `field(3; \"Horas\"; Integer)` y `field(4; \"Activo\"; Boolean)` cada uno con su `Caption`."
        ],
        "solution": r'''table 50100 "Curso BC"
{
    Caption = 'Curso Business Central';
    DataClassification = CustomerContent;

    fields
    {
        field(1; "Codigo"; Code[20])
        {
            Caption = 'Código';
        }
        field(2; "Titulo"; Text[100])
        {
            Caption = 'Título';
        }
        field(3; "Horas"; Integer)
        {
            Caption = 'Horas';
        }
        field(4; "Activo"; Boolean)
        {
            Caption = 'Activo';
        }
    }

    keys
    {
        key(PK; "Codigo")
        {
            Clustered = true;
        }
    }
}

codeunit 50105 "Demo Curso"
{
    trigger OnRun()
    var
        Curso: Record "Curso BC";
    begin
        Curso.Init();
        Curso."Codigo" := 'al-101';
        Curso."Titulo" := 'Introducción a AL';
        Curso."Horas" := 12;
        Curso."Activo" := true;
        if Curso.Insert() then
            Message('Insertado curso: %1 — %2 (%3 h)', Curso."Codigo", Curso."Titulo", Curso."Horas");
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
t = rt.tables.get("curso bc")
check("Existe table 50100 'Curso BC' con DataClassification = CustomerContent",
    t is not None and t["id"] == 50100 and str(t["properties"].get("dataclassification", "")).lower() == "customercontent",
    "Revisa el id 50100 y DataClassification = CustomerContent")
fmap = {f["name"].lower(): f for f in (t["fields"] if t else []) if f["kind"] == "field"}
check("Contiene los 4 campos con tipos correctos (Code, Text, Integer, Boolean)",
    set(["codigo", "titulo", "horas", "activo"]).issubset(fmap.keys())
    and fmap["codigo"]["type"]["base"] == "code"
    and fmap["titulo"]["type"]["base"] == "text"
    and fmap["horas"]["type"]["base"] == "integer"
    and fmap["activo"]["type"]["base"] == "boolean",
    f"Campos encontrados: {list(fmap.keys())}")
check("Todos los campos tienen Caption",
    all(bool(fmap.get(k, {}).get("properties", {}).get("caption")) for k in ("codigo", "titulo", "horas", "activo")),
    "Falta Caption en alguno de los 4 campos")
rec = rt.new_record("Curso BC")
rec.init_defaults()
rec.set_field("Codigo", "bc-202")
rec.set_field("Titulo", "Extensiones")
rec.set_field("Horas", 20)
rec.set_field("Activo", True)
ok = rec.insert()
check("Inserta en SQLite y Code[20] pasa a mayúsculas ('BC-202')", ok and rec.get_field("Codigo") == "BC-202", f"Codigo={rec.get_field('Codigo')}")
'''
    },
    {
        "id": "al-07-triggers-validate",
        "index": 7,
        "module": "Tablas y extensiones",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Triggers OnValidate, OnInsert y TestField",
        "summary": "Protege las reglas de negocio directamente en la tabla con `OnValidate`, `OnInsert` y `Rec.Validate(...)`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Un `trigger` es un bloque de código que se dispara automáticamente cuando ocurre algo en una tabla: `OnValidate()` (dentro de un `field`) valida un valor y recalcula campos derivados, mientras que `OnInsert()` (a nivel de tabla) se ejecuta justo antes de guardar una fila nueva. Dentro de la tabla, la variable implícita `Rec` representa siempre el registro actual."
            },
            {
                "type": "p",
                "text": "Regla de oro en Business Central: asignar directamente (`Rec.\"Precio\" := -5;`) **no** ejecuta `OnValidate()`, y llamar a `Rec.Insert()` sin parámetro **no** ejecuta `OnInsert()`. Para activar las reglas de negocio debes usar `Rec.Validate(\"Precio\", 10);` y `Rec.Insert(true);`."
            },
            {
                "type": "table",
                "headers": ["Trigger / Método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Rec", "Registro actual dentro de los triggers de una tabla", "Rec.\"Importe\" := 100;"],
                    ["trigger OnValidate()", "Se ejecuta al validar un campo (reglas y recálculos)", "if Rec.\"Precio\" < 0 then Error('...');"],
                    ["Rec.Validate(Campo, Val)", "Asigna el valor y dispara su trigger OnValidate()", "Lin.Validate(\"Precio\", 85);"],
                    ["trigger OnInsert()", "Se ejecuta antes de insertar la fila en la tabla", "Rec.TestField(\"Descripcion\");"],
                    ["Rec.Insert(true)", "Inserta la fila ejecutando OnInsert() (sin true lo omite)", "Lin.Insert(true);"],
                    ["Rec.TestField(Campo)", "Lanza error si el campo está vacío o vale 0", "Rec.TestField(\"Descripcion\");"],
                ]
            },
            {
                "type": "code",
                "label": "Recalcular importe al validar Cantidad o Precio",
                "code": r'''field(3; "Cantidad"; Decimal)
{
    trigger OnValidate()
    begin
        // Impide valores negativos antes de recalcular
        if Rec."Cantidad" < 0 then
            Error('La cantidad no puede ser negativa.');
        // Recalcula automáticamente el importe de la línea
        Rec."Importe" := Round(Rec."Cantidad" * Rec."Precio", 0.01);
    end;
}'''
            },
            {
                "type": "tip",
                "text": "Puedes marcar los campos calculados con `Editable = false;` para que el usuario no los edite a mano, y usar `Rec.TestField(\"Descripcion\");` en `OnInsert()` para exigir campos obligatorios."
            }
        ],
        "quiz": {
            "question": "¿Cómo se ejecuta el trigger `OnInsert()` de una tabla al insertar un registro?",
            "options": [
                "Rec.Insert() siempre lo ejecuta",
                "Pasando `true`: `Rec.Insert(true)`",
                "Llamando a `Rec.Commit()`"
            ],
            "answer": 1,
            "explanation": "Por defecto `Insert()`, `Modify()` y `Delete()` equivalen a `false` (no ejecutan triggers). Hay que pasar `true`."
        },
        "task": "Completa los triggers `OnValidate()` de `Cantidad` y `Precio` y el trigger `OnInsert()` de `table 50101 \"Linea Presupuesto\"`.",
        "requirements": [
            "En `Cantidad.OnValidate()`: si `< 0` lanza `Error(...)`; recalcula `Importe := Round(Cantidad * Precio, 0.01)`.",
            "En `Precio.OnValidate()`: si `< 0` lanza `Error(...)`; recalcula `Importe := Round(Cantidad * Precio, 0.01)`.",
            "En `trigger OnInsert()`: exige que `Descripcion` no esté vacía usando `Rec.TestField(\"Descripcion\")`."
        ],
        "starter_code": r'''table 50101 "Linea Presupuesto"
{
    DataClassification = CustomerContent;

    fields
    {
        field(1; "Linea"; Integer) { Caption = 'Línea'; }
        field(2; "Descripcion"; Text[100]) { Caption = 'Descripción'; }
        field(3; "Cantidad"; Decimal)
        {
            Caption = 'Cantidad';
            trigger OnValidate()
            begin
                // Valida >= 0 y recalcula Importe
            end;
        }
        field(4; "Precio"; Decimal)
        {
            Caption = 'Precio unitario';
            trigger OnValidate()
            begin
                // Valida >= 0 y recalcula Importe
            end;
        }
        field(5; "Importe"; Decimal) { Caption = 'Importe'; Editable = false; }
    }

    keys
    {
        key(PK; "Linea") { Clustered = true; }
    }

    trigger OnInsert()
    begin
        // Comprueba Descripcion con TestField
    end;
}

codeunit 50106 "Test Linea"
{
    trigger OnRun()
    var
        Lin: Record "Linea Presupuesto";
    begin
        Lin.Init();
        Lin."Linea" := 10000;
        Lin."Descripcion" := 'Consultoría BC';
        Lin.Validate("Precio", 85);
        Lin.Validate("Cantidad", 4);
        Lin.Insert(true);
        Message('Línea %1 -> Importe: %2 EUR', Lin."Linea", Lin."Importe");
    end;
}
''',
        "hints": [
            "Dentro de ambos `OnValidate()` comprueba `if Rec.\"Cantidad\" < 0 then Error('...');` y luego `Rec.\"Importe\" := Round(Rec.\"Cantidad\" * Rec.\"Precio\", 0.01);`.",
            "En `trigger OnInsert()` escribe `Rec.TestField(\"Descripcion\");`."
        ],
        "solution": r'''table 50101 "Linea Presupuesto"
{
    DataClassification = CustomerContent;

    fields
    {
        field(1; "Linea"; Integer) { Caption = 'Línea'; }
        field(2; "Descripcion"; Text[100]) { Caption = 'Descripción'; }
        field(3; "Cantidad"; Decimal)
        {
            Caption = 'Cantidad';
            trigger OnValidate()
            begin
                if Rec."Cantidad" < 0 then
                    Error('La cantidad no puede ser negativa.');
                Rec."Importe" := Round(Rec."Cantidad" * Rec."Precio", 0.01);
            end;
        }
        field(4; "Precio"; Decimal)
        {
            Caption = 'Precio unitario';
            trigger OnValidate()
            begin
                if Rec."Precio" < 0 then
                    Error('El precio no puede ser negativo.');
                Rec."Importe" := Round(Rec."Cantidad" * Rec."Precio", 0.01);
            end;
        }
        field(5; "Importe"; Decimal) { Caption = 'Importe'; Editable = false; }
    }

    keys
    {
        key(PK; "Linea") { Clustered = true; }
    }

    trigger OnInsert()
    begin
        Rec.TestField("Descripcion");
    end;
}

codeunit 50106 "Test Linea"
{
    trigger OnRun()
    var
        Lin: Record "Linea Presupuesto";
    begin
        Lin.Init();
        Lin."Linea" := 10000;
        Lin."Descripcion" := 'Consultoría BC';
        Lin.Validate("Precio", 85);
        Lin.Validate("Cantidad", 4);
        Lin.Insert(true);
        Message('Línea %1 -> Importe: %2 EUR', Lin."Linea", Lin."Importe");
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
r = rt.new_record("Linea Presupuesto")
r.init_defaults()
r.set_field("Linea", 20000)
r.set_field("Descripcion", "Licencia")
r.set_field("Precio", 19.5)
rt.run_field_validate(r, "Precio")
r.set_field("Cantidad", 3)
rt.run_field_validate(r, "Cantidad")
check("Validate recalcula Importe (19.5 * 3 = 58.5)", abs(r.get_field("Importe") - 58.5) < 0.001, f"Obtenido {r.get_field('Importe')}")

neg_q = False
try:
    r.set_field("Cantidad", -2)
    rt.run_field_validate(r, "Cantidad")
except ALError:
    neg_q = True
check("Cantidad negativa lanza Error en OnValidate", neg_q, "No rechazó cantidad negativa")

neg_p = False
try:
    r.set_field("Precio", -10)
    rt.run_field_validate(r, "Precio")
except ALError:
    neg_p = True
check("Precio negativo lanza Error en OnValidate", neg_p, "No rechazó precio negativo")

empty_desc = False
try:
    r2 = rt.new_record("Linea Presupuesto")
    r2.init_defaults()
    r2.set_field("Linea", 30000)
    r2.insert(run_trigger=True)
except ALError:
    empty_desc = True
check("OnInsert exige Descripcion con TestField", empty_desc, "Permitió insertar con Descripcion vacía")
'''
    },
    {
        "id": "al-08-tableextension",
        "index": 8,
        "module": "Tablas y extensiones",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Extender tablas con tableextension",
        "summary": "En Business Central nunca se modifica el código base: amplía la tabla estándar `Customer` con `tableextension`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En Business Central **nunca** modificas directamente las tablas estándar de Microsoft (como `\"Customer\"` o `\"Item\"`), porque una actualización del ERP borraría tus cambios. Para añadir columnas nuevas a una tabla existente declaras un objeto `tableextension` con `extends \"Tabla Base\"`."
            },
            {
                "type": "p",
                "text": "Los campos que añades en una extensión deben usar tu rango de IDs (`50100..50149`), llevar `Caption` y `DataClassification`, y empezar por un prefijo corto propio (como `MYA ` o `APP `) para no chocar con los nombres de otras extensiones. Igual que en una tabla normal, cada campo puede incluir su propio `trigger OnValidate()` (recuerda envolver entre paréntesis cada condición cuando combines con `or` o `and`)."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["tableextension ID ... extends", "Añade campos y lógica a una tabla estándar sin tocarla", "tableextension 50100 \"Ext\" extends \"Customer\""],
                    ["field(50100; \"APP ...\"; Tipo)", "Declara un campo nuevo dentro del rango personalizado", "field(50100; \"APP Puntos\"; Integer)"],
                    ["Prefijo (APP / MYA)", "Evita colisiones de nombre con otras extensiones", "\"APP Dto. Extra\""],
                    ["DataClassification", "Clasificación RGPD obligatoria en el campo añadido", "DataClassification = CustomerContent;"],
                    ["(cond1) or (cond2)", "Combina condiciones booleanas en AL (paréntesis obligatorios)", "if (X < 0) or (X > 30) then Error('...');"],
                ]
            },
            {
                "type": "code",
                "label": "Ampliar la tabla estándar Customer",
                "code": r'''tableextension 50100 "MYA Customer Ext" extends "Customer"
{
    fields
    {
        // ID en rango 50100+ y prefijo propio 'MYA ' para evitar colisiones
        field(50100; "MYA VIP"; Boolean)
        {
            Caption = 'Cliente VIP';
            DataClassification = CustomerContent;
        }
    }
}'''
            },
            {
                "type": "tip",
                "text": "Fíjate en la pestaña «Archivos y API»: al ejecutar, la tabla real `Customer` de `bc_sandbox.db` recibe automáticamente las columnas nuevas y puedes leerlas y modificarlas desde cualquier `Record \"Customer\"`."
            }
        ],
        "quiz": {
            "question": "¿Por qué se recomienda añadir un prefijo (como `MYA `) a los campos de una `tableextension`?",
            "options": [
                "Es obligatorio para poder usar SQLite",
                "Evita conflictos de nombre con Microsoft y otras extensiones instaladas",
                "Acelera las consultas SQL un 50 %"
            ],
            "answer": 1,
            "explanation": "Dos extensiones que añadan un campo llamado igual (p. ej. `Puntos`) sobre `Customer` colisionan al publicar en el mismo tenant."
        },
        "task": "Crea `tableextension 50100 \"Customer Fidelidad\" extends \"Customer\"` añadiendo dos campos en rango 50100+ y validando el rango del descuento.",
        "requirements": [
            "Extiende la tabla `\"Customer\"` (`extends \"Customer\"`).",
            "Campo `50100` `\"APP Puntos\"` (`Integer`) con `Caption` y `DataClassification`.",
            "Campo `50101` `\"APP Dto. Extra\"` (`Decimal`) cuyo `trigger OnValidate()` lance `Error(...)` si es `< 0` o `> 30`."
        ],
        "starter_code": r'''tableextension 50100 "Customer Fidelidad" extends "Customer"
{
    fields
    {
        field(50100; "APP Puntos"; Integer)
        {
            Caption = 'Puntos fidelidad';
            DataClassification = CustomerContent;
        }
        // Añade field(50101; "APP Dto. Extra"; Decimal) con OnValidate() entre 0 y 30
    }
}

codeunit 50107 "Demo Ext"
{
    trigger OnRun()
    var
        Cust: Record "Customer";
    begin
        if Cust.Get('C0010') then begin
            Cust."APP Puntos" := 250;
            Cust.Modify();
            Message('%1 -> %2 puntos', Cust."Name", Cust."APP Puntos");
        end;
    end;
}
''',
        "hints": [
            "Añade `field(50101; \"APP Dto. Extra\"; Decimal)` con `Caption = 'Descuento extra (%)';` y `DataClassification = CustomerContent;`.",
            "En su `trigger OnValidate()` comprueba `if (Rec.\"APP Dto. Extra\" < 0) or (Rec.\"APP Dto. Extra\" > 30) then Error('El descuento debe estar entre 0 y 30%%.');`."
        ],
        "solution": r'''tableextension 50100 "Customer Fidelidad" extends "Customer"
{
    fields
    {
        field(50100; "APP Puntos"; Integer)
        {
            Caption = 'Puntos fidelidad';
            DataClassification = CustomerContent;
        }
        field(50101; "APP Dto. Extra"; Decimal)
        {
            Caption = 'Descuento extra (%)';
            DataClassification = CustomerContent;
            trigger OnValidate()
            begin
                if (Rec."APP Dto. Extra" < 0) or (Rec."APP Dto. Extra" > 30) then
                    Error('El descuento extra debe estar entre 0 y 30%.');
            end;
        }
    }
}

codeunit 50107 "Demo Ext"
{
    trigger OnRun()
    var
        Cust: Record "Customer";
    begin
        if Cust.Get('C0010') then begin
            Cust."APP Puntos" := 250;
            Cust.Validate("APP Dto. Extra", 10);
            Cust.Modify();
            Message('%1 -> %2 pts, %3% dto.', Cust."Name", Cust."APP Puntos", Cust."APP Dto. Extra");
        end;
    end;
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bc_sandbox.db": BC_CUSTOMERS_SQL},
        "api_endpoints": [],
        "tests_code": r'''
exts = [e for e in rt.table_extensions if (e.get("extends") or "").lower() == "customer"]
check("Declara tableextension sobre 'Customer'", len(exts) >= 1, "Debe extender \"Customer\"")
fmap = {f["name"].lower(): f for e in exts for f in e["fields"] if f["kind"] == "field"}
check("Define APP Puntos (50100, Integer) y APP Dto. Extra (50101, Decimal)",
    "app puntos" in fmap and "app dto. extra" in fmap
    and fmap["app puntos"]["id"] == 50100 and fmap["app puntos"]["type"]["base"] == "integer"
    and fmap["app dto. extra"]["id"] == 50101 and fmap["app dto. extra"]["type"]["base"] == "decimal",
    f"Campos encontrados: {list(fmap.keys())}")
c = rt.new_record("Customer")
c.get_by_pk(["C0020"])
c.set_field("APP Dto. Extra", 15)
rt.run_field_validate(c, "APP Dto. Extra")
bad = False
try:
    c.set_field("APP Dto. Extra", 45)
    rt.run_field_validate(c, "APP Dto. Extra")
except ALError:
    bad = True
check("OnValidate acepta 15 y rechaza 45 (> 30)", bad, "No lanzó Error con descuento 45")
'''
    },

    # =========================================================================
    # MÓDULO 4: PÁGINAS Y CONSULTAS RECORD
    # =========================================================================
    {
        "id": "al-09-page-list-card",
        "index": 9,
        "module": "Páginas y Record SQLite",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Diseñar una page Card con vista previa",
        "summary": "Declara `layout`, `area(Content)`, `group`, `field` con `ApplicationArea = All` y `actions`, y mírala en vivo.",
        "has_preview": True,
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En Business Central las pantallas (`page`) se declaran describiendo su estructura de datos, sin colocar píxeles a mano. Indicas `PageType` (`Card` para una ficha individual o `List` para una lista de varias filas) y `SourceTable` (la tabla que muestra). Después declaras los campos dentro de `layout { area(Content) { ... } }` y los botones en `actions { area(Processing) { ... } }`."
            },
            {
                "type": "p",
                "text": "Dentro de `area(Content)` usas `group(General)` para secciones desplegables en una ficha `Card`, o `repeater(...)` para mostrar filas en formato tabla en una `List`. Cada `field(\"Nombre\"; Rec.\"Campo\")` debe llevar `ApplicationArea = All;` (para ser visible) y `ToolTip` (texto de ayuda); en los botones, `Promoted = true;` los destaca en la barra principal."
            },
            {
                "type": "table",
                "headers": ["Propiedad / Bloque", "Qué hace", "Ejemplo"],
                "rows": [
                    ["PageType", "Tipo de pantalla: Card (ficha), List (tabla), Document", "PageType = Card;"],
                    ["SourceTable", "Tabla de base de datos vinculada a la página", "SourceTable = \"Customer\";"],
                    ["group(Nombre)", "Sección de campos en una ficha Card (FastTab)", "group(General) { ... }"],
                    ["repeater(Nombre)", "Rejilla de múltiples filas en una página List", "repeater(Lineas) { ... }"],
                    ["field(\"Nom\"; Rec.\"Campo\")", "Enlaza un control visual con un campo de la tabla", "field(\"Name\"; Rec.\"Name\")"],
                    ["ApplicationArea = All;", "Hace visible el campo o botón en todas las áreas", "ApplicationArea = All;"],
                    ["ToolTip / Editable = false;", "Texto de ayuda al pasar el ratón / campo solo lectura", "Editable = false;"],
                    ["action(Nom) / Promoted", "Botón en actions con trigger OnAction() y destacado", "Promoted = true;"],
                ]
            },
            {
                "type": "code",
                "label": "Reglas obligatorias en una Page moderna",
                "code": r'''field("Name"; Rec."Name")
{
    ApplicationArea = All; // Sin esto el campo puede quedar oculto
    ToolTip = 'Indica el nombre comercial del cliente.'; // Ayuda contextual
}

// Dentro de actions { area(Processing) { ... } }:
action(VerFicha)
{
    Caption = 'Ver resumen';
    ApplicationArea = All;
    Promoted = true; // Destaca el botón en la barra superior
    trigger OnAction()
    begin
        Message(Rec."Name");
    end;
}'''
            },
            {
                "type": "tip",
                "text": "Pulsa «Ejecutar» para abrir la vista previa estilo Business Central y ver al instante cómo quedan tus campos y botones."
            }
        ],
        "quiz": {
            "question": "¿Qué contenedor se usa en `layout` para mostrar varias filas en formato tabla en una `PageType = List`?",
            "options": [
                "group(General)",
                "repeater(Control1)",
                "stackpanel(Rows)"
            ],
            "answer": 1,
            "explanation": "`repeater` renderiza una rejilla de registros en páginas List/ListPart; `group` crea FastTabs de ficha en Card."
        },
        "task": "Completa `page 50100 \"Ficha Cliente Mini\"` (Card sobre `Customer`) con 4 campos en el grupo `General` (con `ApplicationArea = All` y `ToolTip`) y una acción promocionada.",
        "requirements": [
            "`PageType = Card;`, `SourceTable = \"Customer\";` y `UsageCategory = None;` (o `Documents`).",
            "Dentro de `group(General)` incluye al menos 4 `field`: `No.`, `Name`, `City` y `Credit Limit`, todos con `ApplicationArea = All` y `ToolTip`.",
            "Campo `No.` marcado con `Editable = false;`.",
            "En `actions { area(Processing) { ... } }` incluye la acción `MostrarResumen` con `Caption`, `ApplicationArea = All;` y `Promoted = true;`."
        ],
        "starter_code": r'''page 50100 "Ficha Cliente Mini"
{
    PageType = Card;
    SourceTable = "Customer";
    Caption = 'Ficha de cliente';
    ApplicationArea = All;

    layout
    {
        area(Content)
        {
            group(General)
            {
                Caption = 'General';

                field("No."; Rec."No.")
                {
                    ApplicationArea = All;
                    ToolTip = 'Código único del cliente.';
                }
                // Añade Name, City y Credit Limit con ApplicationArea y ToolTip
            }
        }
    }

    actions
    {
        area(Processing)
        {
            // Añade action(MostrarResumen) promocionada
        }
    }
}
''',
        "hints": [
            "Pon `Editable = false;` dentro de `field(\"No.\"; Rec.\"No.\")` y añade los `field` para `Name`, `City` y `Credit Limit`.",
            "Dentro de `area(Processing)` declara `action(MostrarResumen) { Caption = 'Ver resumen'; ApplicationArea = All; Promoted = true; trigger OnAction() begin Message(Rec.\"Name\"); end; }`."
        ],
        "solution": r'''page 50100 "Ficha Cliente Mini"
{
    PageType = Card;
    SourceTable = "Customer";
    Caption = 'Ficha de cliente';
    ApplicationArea = All;

    layout
    {
        area(Content)
        {
            group(General)
            {
                Caption = 'General';

                field("No."; Rec."No.")
                {
                    Caption = 'Nº cliente';
                    ApplicationArea = All;
                    Editable = false;
                    ToolTip = 'Código único del cliente.';
                }
                field("Name"; Rec."Name")
                {
                    Caption = 'Nombre';
                    ApplicationArea = All;
                    ToolTip = 'Razón social o nombre comercial.';
                }
                field("City"; Rec."City")
                {
                    Caption = 'Ciudad';
                    ApplicationArea = All;
                    ToolTip = 'Ciudad de facturación del cliente.';
                }
                field("Credit Limit"; Rec."Credit Limit")
                {
                    Caption = 'Límite de crédito';
                    ApplicationArea = All;
                    ToolTip = 'Importe máximo permitido en EUR.';
                }
            }
        }
    }

    actions
    {
        area(Processing)
        {
            action(MostrarResumen)
            {
                Caption = 'Ver resumen';
                ApplicationArea = All;
                Promoted = true;
                ToolTip = 'Muestra los datos básicos del cliente.';

                trigger OnAction()
                begin
                    Message('%1 (%2)', Rec."Name", Rec."City");
                end;
            }
        }
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bc_sandbox.db": BC_CUSTOMERS_SQL},
        "api_endpoints": [],
        "tests_code": r'''
p = rt.pages.get("ficha cliente mini")
check("Define page 50100 Card sobre Customer",
    p is not None and str(p["properties"].get("pagetype", "")).lower() == "card"
    and str(p["properties"].get("sourcetable", "")).lower() == "customer",
    "Verifica PageType = Card y SourceTable = \"Customer\"")
flds = walk_nodes(p["layout"], {"field"}) if p else []
fmap = {f["name"].lower(): f for f in flds}
req = ("no.", "name", "city", "credit limit")
check("Incluye los 4 campos (No., Name, City, Credit Limit)",
    all(k in fmap for k in req), f"Campos actuales: {list(fmap.keys())}")
check("Todos los campos tienen ApplicationArea = All y ToolTip",
    all(str(fmap.get(k, {}).get("properties", {}).get("applicationarea", "")).lower() == "all"
        and bool(fmap.get(k, {}).get("properties", {}).get("tooltip")) for k in req),
    "Revisa ApplicationArea = All y ToolTip en cada campo")
check("El campo No. tiene Editable = false",
    fmap.get("no.", {}).get("properties", {}).get("editable") is False,
    "Añade Editable = false; al campo No.")
acts = walk_nodes(p["actions"], {"action"}) if p else []
amap = {a["name"].lower(): a for a in acts}
check("Acción MostrarResumen con Promoted = true y ApplicationArea = All",
    "mostrarresumen" in amap and amap["mostrarresumen"]["properties"].get("promoted") is True
    and str(amap["mostrarresumen"]["properties"].get("applicationarea", "")).lower() == "all",
    "Añade action(MostrarResumen) con Promoted = true")
check("Genera vista previa SVG de Business Central", bool(preview_image and preview_image.startswith("data:image/svg+xml;base64,")), "No se generó vista previa")
'''
    },
    {
        "id": "al-10-pageextension",
        "index": 10,
        "module": "Páginas y Record SQLite",
        "level": "Práctico",
        "duration": "7 min",
        "title": "Personalizar pantallas con pageextension",
        "summary": "Inserta campos y botones en `Customer Card` usando `addafter` y `addlast` sin tocar la página estándar.",
        "has_preview": True,
        "theory": [
            {
                "type": "p",
                "text": "Igual que `tableextension` añade columnas a una tabla estándar, una `pageextension` te permite inyectar campos y botones nuevos en pantallas estándar de Business Central (como `\"Customer Card\"`) sin tocar el código de Microsoft."
            },
            {
                "type": "p",
                "text": "Para indicar dónde colocar tus controles nuevos usas **anclas** sobre elementos ya existentes de la página original: `addafter(\"Name\")` los inserta justo debajo de `Name`, `addlast(Processing)` añade un botón al final de las acciones de proceso, y `modify(\"City\")` cambia propiedades de un control existente."
            },
            {
                "type": "table",
                "headers": ["Directiva", "Qué hace", "Ejemplo"],
                "rows": [
                    ["pageextension ID ... extends", "Extiende una página estándar existente", "pageextension 50100 \"Ext\" extends \"Customer Card\""],
                    ["addafter(\"Control\")", "Inserta campos o acciones justo después del control", "addafter(\"Name\") { field(...) }"],
                    ["addbefore(\"Control\")", "Inserta campos o acciones justo antes del control", "addbefore(\"City\") { field(...) }"],
                    ["addfirst(Contenedor)", "Inserta al principio de un grupo o área", "addfirst(General) { field(...) }"],
                    ["addlast(Contenedor)", "Inserta al final de un grupo o área de acciones", "addlast(Processing) { action(...) }"],
                    ["modify(\"Control\")", "Modifica propiedades de un control ya existente", "modify(\"City\") { Visible = false; }"],
                ]
            },
            {
                "type": "code",
                "label": "Anclar un campo después de Name",
                "code": r'''pageextension 50100 "Customer Card Ext" extends "Customer Card"
{
    layout
    {
        // Coloca el campo justo debajo del campo estándar "Name"
        addafter("Name")
        {
            field("APP Puntos"; Rec."APP Puntos")
            {
                ApplicationArea = All;
                ToolTip = 'Puntos acumulados por el cliente.';
            }
        }
    }
}'''
            },
            {
                "type": "tip",
                "text": "En la vista previa verás resaltados en ámbar con borde discontinuo los campos y botones inyectados por tu extensión."
            }
        ],
        "quiz": {
            "question": "¿Qué palabra clave inserta un campo justo debajo de `\"Name\"` en una `pageextension`?",
            "options": [
                "insertbelow(\"Name\")",
                "addafter(\"Name\")",
                "append(\"Name\")"
            ],
            "answer": 1,
            "explanation": "Las directivas de posicionamiento en AL son `addfirst`, `addlast`, `addbefore`, `addafter` y `modify`."
        },
        "task": "Completa `pageextension 50100 \"Customer Card Fidelidad\" extends \"Customer Card\"` insertando dos campos tras `Name` y una acción en `Processing`.",
        "requirements": [
            "En `layout`, usa `addafter(\"Name\")` para añadir `\"APP Puntos\"` y `\"APP Dto. Extra\"` con `ApplicationArea = All;` y `ToolTip`.",
            "En `actions`, usa `addlast(Processing)` para añadir la acción `RecalcularPuntos` con `Caption` y `ApplicationArea = All;`."
        ],
        "starter_code": r'''pageextension 50100 "Customer Card Fidelidad" extends "Customer Card"
{
    layout
    {
        addafter("Name")
        {
            // Añade APP Puntos y APP Dto. Extra
        }
    }

    actions
    {
        // Usa addlast(Processing) para añadir action(RecalcularPuntos)
    }
}
''',
        "hints": [
            "Dentro de `addafter(\"Name\")` añade `field(\"APP Puntos\"; Rec.\"APP Puntos\") { ApplicationArea = All; ToolTip = '...'; }` y lo mismo para `\"APP Dto. Extra\"`.",
            "En `actions` escribe `addlast(Processing) { action(RecalcularPuntos) { Caption = 'Recalcular puntos'; ApplicationArea = All; } }`."
        ],
        "solution": r'''pageextension 50100 "Customer Card Fidelidad" extends "Customer Card"
{
    layout
    {
        addafter("Name")
        {
            field("APP Puntos"; Rec."APP Puntos")
            {
                Caption = 'Puntos fidelidad';
                ApplicationArea = All;
                ToolTip = 'Saldo actual de puntos del programa.';
            }
            field("APP Dto. Extra"; Rec."APP Dto. Extra")
            {
                Caption = 'Descuento extra (%)';
                ApplicationArea = All;
                ToolTip = 'Porcentaje adicional aplicable (0-30%).';
            }
        }
    }

    actions
    {
        addlast(Processing)
        {
            action(RecalcularPuntos)
            {
                Caption = 'Recalcular puntos';
                ApplicationArea = All;
                Promoted = true;
                ToolTip = 'Actualiza los puntos según el histórico.';

                trigger OnAction()
                begin
                    Message('Puntos recalculados.');
                end;
            }
        }
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
exts = [e for e in rt.page_extensions if (e.get("extends") or "").lower() == "customer card"]
check("Extiende 'Customer Card'", len(exts) == 1, "Verifica extends \"Customer Card\"")
pe = exts[0] if exts else None
add_afters = [n for n in walk_nodes(pe["layout"], {"addafter"}) if n["name"].lower() == "name"] if pe else []
flds = walk_nodes(add_afters[0]["children"], {"field"}) if add_afters else []
fmap = {f["name"].lower(): f for f in flds}
check("addafter(\"Name\") contiene APP Puntos y APP Dto. Extra con ToolTip",
    "app puntos" in fmap and "app dto. extra" in fmap
    and bool(fmap["app puntos"]["properties"].get("tooltip"))
    and bool(fmap["app dto. extra"]["properties"].get("tooltip")),
    f"Campos en addafter: {list(fmap.keys())}")
add_lasts = [n for n in walk_nodes(pe["actions"], {"addlast"}) if n["name"].lower() == "processing"] if pe else []
acts = walk_nodes(add_lasts[0]["children"], {"action"}) if add_lasts else []
check("addlast(Processing) añade action(RecalcularPuntos)",
    any(a["name"].lower() == "recalcularpuntos" for a in acts),
    "Falta action(RecalcularPuntos) dentro de addlast(Processing)")
check("Genera vista previa visual de la extensión", bool(preview_image), "Sin vista previa")
'''
    },
    {
        "id": "al-11-record-crud",
        "index": 11,
        "module": "Páginas y Record SQLite",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Consultas Record: SetRange, SetFilter y FindSet",
        "summary": "Filtra y recorre la tabla real `Customer` en SQLite usando el patrón estándar `if FindSet() then repeat ... until Next() = 0`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En AL no escribes consultas SQL a mano: declaras una variable `Record \"Customer\"` que representa una consulta y un cursor sobre esa tabla. Primero aplicas filtros con `SetRange` (igualdad exacta o rango) o `SetFilter` (expresiones como `'>=%1'`, `'<>0'` o `'Madrid|Sevilla'`), y luego lees, cuentas o sumas los registros que cumplen esos filtros."
            },
            {
                "type": "p",
                "text": "Para recorrer varios registros usa siempre el patrón estándar `if Cust.FindSet() then repeat ... until Cust.Next() = 0;` (`FindSet()` carga el conjunto completo para iterar, mientras que `FindFirst()` solo trae la primera fila —equivale a `TOP 1`—). Si solo necesitas contar o sumar un campo numérico, usa `Count()` o `CalcSums(...)` sin necesidad de bucle."
            },
            {
                "type": "table",
                "headers": ["Método Record", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Reset()", "Limpia todos los filtros previos de la variable Record", "Cust.Reset();"],
                    ["SetRange(Campo, Val)", "Filtra por igualdad exacta (o entre Min y Max)", "Cust.SetRange(\"City\", 'Madrid');"],
                    ["SetFilter(Campo, Expr, ...)", "Filtra con operadores (>=, <>, |, *) y %1", "Cust.SetFilter(\"Credit Limit\", '>=%1', 15000);"],
                    ["Count()", "Devuelve cuántos registros cumplen el filtro actual", "exit(Cust.Count());"],
                    ["CalcSums(Campo)", "Suma la columna en las filas filtradas y guarda el total en Rec.Campo", "Cust.CalcSums(\"Credit Limit\");"],
                    ["FindSet() + Next()", "Carga varias filas y avanza de una en una hasta devolver 0", "if Cust.FindSet() then repeat ... until Cust.Next() = 0;"],
                    ["FindFirst()", "Lee solo el primer registro (TOP 1); no usar para bucles", "if Cust.FindFirst() then ..."],
                ]
            },
            {
                "type": "code",
                "label": "Patrón clásico de lectura Record en AL",
                "code": r'''Cust.Reset();                        // Borra filtros anteriores
Cust.SetRange("City", 'Madrid');     // Ciudad = 'Madrid'
Cust.SetRange("Blocked", false);     // Solo clientes activos
if Cust.FindSet() then               // ¿Hay al menos un resultado?
    repeat
        Total += Cust."Credit Limit";
    until Cust.Next() = 0;           // Avanza hasta que no queden más filas'''
            },
            {
                "type": "tip",
                "text": "Para sumar un campo numérico sin escribir bucle, llama a `Cust.CalcSums(\"Credit Limit\");` y después lee el resultado directamente en `Cust.\"Credit Limit\"`."
            }
        ],
        "quiz": {
            "question": "¿Por qué debes usar `FindSet()` en vez de `FindFirst()` para recorrer varios registros?",
            "options": [
                "FindFirst() siempre devuelve solo la fila superior (TOP 1); FindSet() prepara el conjunto para iterar con Next()",
                "FindFirst() borra los registros al leerlos",
                "FindSet() ignora todos los filtros"
            ],
            "answer": 0,
            "explanation": "En Business Central `FindFirst()` traduce a `SELECT TOP (1)` optimizado para leer un único registro."
        },
        "task": "Completa `ContarActivosPorCiudad`, `TotalCreditoActivo` y `ListarClientesGrandes` en `codeunit 50108 \"Consultas Cliente\"` sobre `bc_sandbox.db`.",
        "requirements": [
            "ContarActivosPorCiudad(Ciudad: Text): Integer cuenta los clientes de esa ciudad con `Blocked = false`.",
            "TotalCreditoActivo(): Decimal suma `Credit Limit` de todos los clientes no bloqueados (`CalcSums` o `FindSet`).",
            "ListarClientesGrandes(MinCredito: Decimal): List of [Text] devuelve los `Name` de clientes activos con `Credit Limit >= MinCredito` (usando `SetFilter`)."
        ],
        "starter_code": r'''codeunit 50108 "Consultas Cliente"
{
    procedure ContarActivosPorCiudad(Ciudad: Text): Integer
    begin
        exit(0);
    end;

    procedure TotalCreditoActivo(): Decimal
    begin
        exit(0);
    end;

    procedure ListarClientesGrandes(MinCredito: Decimal): List of [Text]
    var
        Nombres: List of [Text];
    begin
        exit(Nombres);
    end;

    trigger OnRun()
    begin
        Message('Activos Madrid: %1', ContarActivosPorCiudad('Madrid'));
        Message('Crédito activo total: %1 EUR', TotalCreditoActivo());
    end;
}
''',
        "hints": [
            "Usa `Cust.SetRange(\"City\", Ciudad); Cust.SetRange(\"Blocked\", false); exit(Cust.Count());`.",
            "En ListarClientesGrandes aplica `Cust.SetFilter(\"Credit Limit\", '>=%1', MinCredito);` y recorre con `if Cust.FindSet() then repeat Nombres.Add(Cust.\"Name\"); until Cust.Next() = 0;`."
        ],
        "solution": r'''codeunit 50108 "Consultas Cliente"
{
    procedure ContarActivosPorCiudad(Ciudad: Text): Integer
    var
        Cust: Record "Customer";
    begin
        Cust.SetRange("City", Ciudad);
        Cust.SetRange("Blocked", false);
        exit(Cust.Count());
    end;

    procedure TotalCreditoActivo(): Decimal
    var
        Cust: Record "Customer";
    begin
        Cust.SetRange("Blocked", false);
        Cust.CalcSums("Credit Limit");
        exit(Cust."Credit Limit");
    end;

    procedure ListarClientesGrandes(MinCredito: Decimal): List of [Text]
    var
        Cust: Record "Customer";
        Nombres: List of [Text];
    begin
        Cust.SetRange("Blocked", false);
        Cust.SetFilter("Credit Limit", '>=%1', MinCredito);
        if Cust.FindSet() then
            repeat
                Nombres.Add(Cust."Name");
            until Cust.Next() = 0;
        exit(Nombres);
    end;

    trigger OnRun()
    begin
        Message('Activos Madrid: %1', ContarActivosPorCiudad('Madrid'));
        Message('Crédito activo total: %1 EUR', TotalCreditoActivo());
    end;
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bc_sandbox.db": BC_CUSTOMERS_SQL},
        "api_endpoints": [],
        "tests_code": r'''
check("Madrid tiene 2 clientes activos (excluye el bloqueado)", rt.call("Consultas Cliente", "ContarActivosPorCiudad", "Madrid") == 2, f"Obtenido {rt.call('Consultas Cliente', 'ContarActivosPorCiudad', 'Madrid')}")
tot = rt.call("Consultas Cliente", "TotalCreditoActivo")
check("TotalCreditoActivo = 60500 (15000+8000+25000+12500)", abs(tot - 60500.0) < 0.01, f"Obtenido {tot}")
big = rt.call("Consultas Cliente", "ListarClientesGrandes", 15000)
check("ListarClientesGrandes(15000) devuelve Talleres Norte y Logística Iberia",
    isinstance(big, ALList) and set(big.items) == {"Talleres Norte S.L.", "Logística Iberia"},
    f"Obtenido {big}")
'''
    },
    {
        "id": "al-12-record-modify",
        "index": 12,
        "module": "Páginas y Record SQLite",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Escritura Record: Init, Insert, Modify, DeleteAll",
        "summary": "Inserta, actualiza precios por porcentaje y limpia artículos obsoletos en la tabla real `Item`.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Con una variable `Record` también creas, modificas y borras filas en la base de datos. Para buscar un registro por su clave primaria usa `Rec.Get(Codigo)` (devuelve `true` si existe y lo carga en memoria). Antes de dar de alta un registro nuevo llama siempre a `Rec.Init()` para inicializar sus campos a valores por defecto y evitar arrastrar datos de una lectura anterior."
            },
            {
                "type": "p",
                "text": "Combinar `if Item.Get(No) then ... Item.Modify() else ... Item.Init(); ... Item.Insert();` implementa un **upsert** limpio (actualiza si ya existe, inserta si es nuevo). Para borrar de golpe todos los registros que cumplen un filtro usa `DeleteAll()`; si necesitas saber cuántos vas a borrar, guarda `Count()` justo antes."
            },
            {
                "type": "table",
                "headers": ["Método Record", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Rec.Get(PK)", "Busca una fila por su clave primaria y devuelve true/false", "if Item.Get('ART-01') then ..."],
                    ["Rec.Init()", "Reinicia los campos no clave a sus valores por defecto", "Item.Init();"],
                    ["Rec.Insert()", "Guarda un registro nuevo en la tabla", "Item.Insert();"],
                    ["Rec.Modify()", "Guarda los cambios del registro actualmente cargado", "Item.Modify();"],
                    ["Rec.DeleteAll()", "Elimina todos los registros que cumplen los filtros activos", "Item.DeleteAll();"],
                    ["Rec.Count()", "Cuenta cuántas filas coinciden (útil antes de DeleteAll)", "Borrados := Item.Count();"],
                ]
            },
            {
                "type": "code",
                "label": "Upsert idiomático en AL",
                "code": r'''if Item.Get(No) then begin
    // El artículo ya existe: actualizamos sus datos
    Item."Unit Price" := Precio;
    Item.Modify();
end else begin
    // No existe: inicializamos limpio e insertamos
    Item.Init();
    Item."No." := No;
    Item."Description" := Desc;
    Item."Unit Price" := Precio;
    Item.Insert();
end;'''
            },
            {
                "type": "warn",
                "text": "Nunca llames a `Rec.DeleteAll()` sin comprobar antes que has aplicado los filtros `SetRange` / `SetFilter` adecuados, o vaciarías la tabla entera."
            }
        ],
        "quiz": {
            "question": "¿Para qué sirve `Item.Init()` antes de dar de alta un registro?",
            "options": [
                "Abre la conexión SQLite",
                "Reinicializa los campos (no clave) a sus valores por defecto",
                "Borra todos los registros existentes"
            ],
            "answer": 1,
            "explanation": "`Init()` evita arrastrar valores residuales de una lectura anterior en la misma variable Record."
        },
        "task": "Completa `GuardarArticulo`, `SubirPreciosActivos` y `PurgarBloqueadosSinStock` en `codeunit 50109 \"Gestion Almacen\"`.",
        "requirements": [
            "GuardarArticulo(No: Code[20]; Desc: Text[100]; Precio: Decimal; Stock: Integer): hace upsert (Modify si existe `Get(No)`, Insert si no).",
            "SubirPreciosActivos(Porcentaje: Decimal): Integer incrementa `Unit Price` (`Round(..., 0.01)`) en los artículos con `Blocked = false` y devuelve cuántos actualizó.",
            "PurgarBloqueadosSinStock(): Integer elimina con `DeleteAll()` los artículos con `Blocked = true` y `Inventory = 0`, devolviendo cuántos borró."
        ],
        "starter_code": r'''codeunit 50109 "Gestion Almacen"
{
    procedure GuardarArticulo(No: Code[20]; Desc: Text[100]; Precio: Decimal; Stock: Integer)
    begin
        // Upsert sobre Record "Item"
    end;

    procedure SubirPreciosActivos(Porcentaje: Decimal): Integer
    begin
        exit(0);
    end;

    procedure PurgarBloqueadosSinStock(): Integer
    begin
        exit(0);
    end;

    trigger OnRun()
    begin
        GuardarArticulo('ART-05', 'Hub USB-C', 29.9, 15);
        Message('Eliminados obsoletos: %1', PurgarBloqueadosSinStock());
    end;
}
''',
        "hints": [
            "En PurgarBloqueadosSinStock guarda `N := Item.Count();` justo antes de llamar a `Item.DeleteAll();` y devuelve `N`.",
            "En SubirPreciosActivos recorre `Item.SetRange(\"Blocked\", false);` con `FindSet()` y actualiza `Item.\"Unit Price\" := Round(Item.\"Unit Price\" * (1 + Porcentaje / 100), 0.01); Item.Modify();`."
        ],
        "solution": r'''codeunit 50109 "Gestion Almacen"
{
    procedure GuardarArticulo(No: Code[20]; Desc: Text[100]; Precio: Decimal; Stock: Integer)
    var
        Item: Record "Item";
    begin
        if Item.Get(No) then begin
            Item."Description" := Desc;
            Item."Unit Price" := Precio;
            Item."Inventory" := Stock;
            Item.Modify();
        end else begin
            Item.Init();
            Item."No." := No;
            Item."Description" := Desc;
            Item."Unit Price" := Precio;
            Item."Inventory" := Stock;
            Item."Blocked" := false;
            Item.Insert();
        end;
    end;

    procedure SubirPreciosActivos(Porcentaje: Decimal): Integer
    var
        Item: Record "Item";
        Editados: Integer;
    begin
        Item.SetRange("Blocked", false);
        if Item.FindSet() then
            repeat
                Item."Unit Price" := Round(Item."Unit Price" * (1 + Porcentaje / 100), 0.01);
                Item.Modify();
                Editados += 1;
            until Item.Next() = 0;
        exit(Editados);
    end;

    procedure PurgarBloqueadosSinStock(): Integer
    var
        Item: Record "Item";
        Borrados: Integer;
    begin
        Item.SetRange("Blocked", true);
        Item.SetRange("Inventory", 0);
        Borrados := Item.Count();
        Item.DeleteAll();
        exit(Borrados);
    end;

    trigger OnRun()
    begin
        GuardarArticulo('ART-05', 'Hub USB-C', 29.9, 15);
        Message('Eliminados obsoletos: %1', PurgarBloqueadosSinStock());
    end;
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"bc_sandbox.db": BC_ITEMS_SQL},
        "api_endpoints": [],
        "tests_code": r'''
rt.call("Gestion Almacen", "GuardarArticulo", "ART-99", "Webcam HD", 50.0, 10)
rt.call("Gestion Almacen", "GuardarArticulo", "ART-99", "Webcam 4K", 80.0, 7)
rec = rt.new_record("Item")
check("GuardarArticulo inserta y actualiza sin duplicar (upsert)",
    rec.get_by_pk(["ART-99"]) and rec.get_field("Description") == "Webcam 4K" and rec.get_field("Unit Price") == 80.0,
    f"Fila ART-99: {rec.values}")
n_up = rt.call("Gestion Almacen", "SubirPreciosActivos", 10.0)
rec.get_by_pk(["ART-01"])
check("SubirPreciosActivos sube 10% a activos (ART-01: 65 -> 71.5)",
    n_up >= 4 and abs(rec.get_field("Unit Price") - 71.5) < 0.01,
    f"editados={n_up}, ART-01={rec.get_field('Unit Price')}")
# Verificar purga con un bloqueado adicional
b_item = rt.new_record("Item")
b_item.init_defaults()
b_item.set_field("No.", "OLD-1")
b_item.set_field("Description", "Obsoleto")
b_item.set_field("Unit Price", 1.0)
b_item.set_field("Inventory", 0)
b_item.set_field("Blocked", True)
b_item.insert()
del_n = rt.call("Gestion Almacen", "PurgarBloqueadosSinStock")
check("PurgarBloqueadosSinStock borra bloqueados con stock 0 y respeta activos",
    del_n >= 1 and not rec.get_by_pk(["OLD-1"]) and rec.get_by_pk(["ART-01"]),
    f"borrados={del_n}")
'''
    },

    # =========================================================================
    # MÓDULO 5: EVENTOS, JSON Y PROYECTO FINAL BC
    # =========================================================================
    {
        "id": "al-13-eventos-subscriber",
        "index": 13,
        "module": "Eventos, JSON y proyecto BC",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "IntegrationEvent y EventSubscriber (IsHandled)",
        "summary": "Desacopla extensiones en Business Central usando publicación/suscripción de eventos y el patrón `IsHandled`.",
        "theory": [
            {
                "type": "p",
                "text": "Los eventos permiten que una extensión personalice el comportamiento de otra codeunit sin editar su código (patrón publicación/suscripción). El **publicador** declara un procedimiento vacío anotado con `[IntegrationEvent(false, false)]` —su cuerpo `begin end;` siempre va vacío porque solo define la firma— y lo llama en el punto donde quiere permitir personalización."
            },
            {
                "type": "p",
                "text": "En otra codeunit, cualquier **suscriptor** anotado con `[EventSubscriber(...)]` se ejecuta automáticamente cuando se dispara ese evento. Con el patrón `IsHandled`, el publicador pasa `var IsHandled: Boolean` (y parámetros de salida por referencia como `var Coste: Decimal`): si el suscriptor resuelve el caso, pone `IsHandled := true;` y el publicador hace `if IsHandled then exit(Coste);` para saltarse la lógica estándar."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["[IntegrationEvent(false, false)]", "Declara un punto de extensión (cuerpo siempre vacío)", "[IntegrationEvent(false, false)] local procedure OnBefore..."],
                    ["[EventSubscriber(...)]", "Conecta un procedimiento a un evento de otro objeto", "[EventSubscriber(ObjectType::Codeunit, Codeunit::\"Motor\", 'OnBefore...', '', false, false)]"],
                    ["var Coste: Decimal", "Parámetro por referencia que el suscriptor puede modificar", "Coste := 0;"],
                    ["var IsHandled: Boolean", "Bandera para avisar al publicador de que el caso ya está resuelto", "IsHandled := true;"],
                    ["if IsHandled then exit(...)", "Evita que el publicador ejecute la tarifa o lógica por defecto", "if IsHandled then exit(Coste);"],
                ]
            },
            {
                "type": "code",
                "label": "Patrón IsHandled en Business Central",
                "code": r'''// 1. Publicador: firma vacía que dispara el evento
[IntegrationEvent(false, false)]
local procedure OnBeforeCalcularEnvio(Importe: Decimal; var Coste: Decimal; var IsHandled: Boolean)
begin
end;

// 2. Suscriptor (en otra codeunit): intercepta y sustituye el cálculo
[EventSubscriber(ObjectType::Codeunit, Codeunit::"Motor Envios", 'OnBeforeCalcularEnvio', '', false, false)]
local procedure EnvioGratisVip(Importe: Decimal; var Coste: Decimal; var IsHandled: Boolean)
begin
    if Importe >= 100 then begin
        Coste := 0;
        IsHandled := true; // Indica al publicador que no aplique la tarifa estándar
    end;
end;'''
            },
            {
                "type": "tip",
                "text": "Si el suscriptor cambia `IsHandled := true;`, el publicador debe comprobar `if IsHandled then exit(Coste);` justo después de llamar al evento para no sobrescribir el resultado."
            }
        ],
        "quiz": {
            "question": "¿Por qué el cuerpo de un procedimiento `[IntegrationEvent]` debe ir siempre vacío (`begin end;`)?",
            "options": [
                "Porque AL prohíbe código en el publicador: solo sirve como contrato de firma para los suscriptores",
                "Para ahorrar memoria RAM en el servidor",
                "Porque se rellena automáticamente en SQL Server"
            ],
            "answer": 0,
            "explanation": "Un `IntegrationEvent` declara la firma; la lógica real la ejecutan los `EventSubscriber` registrados."
        },
        "task": "Conecta el suscriptor en `codeunit 50111 \"Promo BlackFriday\"` al evento `OnBeforeCalcularEnvio` de `codeunit 50110 \"Motor Envios\"`.",
        "requirements": [
            "En `Motor Envios`, `CalcularEnvio` dispara `OnBeforeCalcularEnvio` y si `IsHandled` es `true` devuelve `Coste` inmediatamente; si no devuelve `9.95`.",
            "En `Promo BlackFriday`, añade el atributo `[EventSubscriber(ObjectType::Codeunit, Codeunit::\"Motor Envios\", 'OnBeforeCalcularEnvio', '', false, false)]`.",
            "El suscriptor fija `Coste := 0` e `IsHandled := true` cuando `EsSocio = true` o `Importe >= 80`."
        ],
        "starter_code": r'''codeunit 50110 "Motor Envios"
{
    procedure CalcularEnvio(Importe: Decimal; EsSocio: Boolean): Decimal
    var
        Coste: Decimal;
        IsHandled: Boolean;
    begin
        OnBeforeCalcularEnvio(Importe, EsSocio, Coste, IsHandled);
        // Comprueba IsHandled antes de aplicar la tarifa estándar 9.95
        exit(9.95);
    end;

    [IntegrationEvent(false, false)]
    local procedure OnBeforeCalcularEnvio(Importe: Decimal; EsSocio: Boolean; var Coste: Decimal; var IsHandled: Boolean)
    begin
    end;

    trigger OnRun()
    begin
        Message('Normal 40 EUR -> %1', CalcularEnvio(40, false));
        Message('Normal 120 EUR -> %1', CalcularEnvio(120, false));
        Message('Socio 20 EUR -> %1', CalcularEnvio(20, true));
    end;
}

codeunit 50111 "Promo BlackFriday"
{
    // Añade [EventSubscriber(...)] y la lógica de envío gratis
    local procedure AplicarEnvioGratis(Importe: Decimal; EsSocio: Boolean; var Coste: Decimal; var IsHandled: Boolean)
    begin
    end;
}
''',
        "hints": [
            "En `CalcularEnvio` añade `if IsHandled then exit(Coste);` justo debajo de la llamada al evento.",
            "Anota `AplicarEnvioGratis` con `[EventSubscriber(ObjectType::Codeunit, Codeunit::\"Motor Envios\", 'OnBeforeCalcularEnvio', '', false, false)]` y comprueba `if EsSocio or (Importe >= 80) then begin Coste := 0; IsHandled := true; end;`."
        ],
        "solution": r'''codeunit 50110 "Motor Envios"
{
    procedure CalcularEnvio(Importe: Decimal; EsSocio: Boolean): Decimal
    var
        Coste: Decimal;
        IsHandled: Boolean;
    begin
        OnBeforeCalcularEnvio(Importe, EsSocio, Coste, IsHandled);
        if IsHandled then
            exit(Coste);
        exit(9.95);
    end;

    [IntegrationEvent(false, false)]
    local procedure OnBeforeCalcularEnvio(Importe: Decimal; EsSocio: Boolean; var Coste: Decimal; var IsHandled: Boolean)
    begin
    end;

    trigger OnRun()
    begin
        Message('Normal 40 EUR -> %1', CalcularEnvio(40, false));
        Message('Normal 120 EUR -> %1', CalcularEnvio(120, false));
        Message('Socio 20 EUR -> %1', CalcularEnvio(20, true));
    end;
}

codeunit 50111 "Promo BlackFriday"
{
    [EventSubscriber(ObjectType::Codeunit, Codeunit::"Motor Envios", 'OnBeforeCalcularEnvio', '', false, false)]
    local procedure AplicarEnvioGratis(Importe: Decimal; EsSocio: Boolean; var Coste: Decimal; var IsHandled: Boolean)
    begin
        if EsSocio or (Importe >= 80) then begin
            Coste := 0;
            IsHandled := true;
        end;
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("Suscriptor registrado con [EventSubscriber] a OnBeforeCalcularEnvio",
    any(s["event_name"] == "onbeforecalcularenvio" for s in rt.subscribers),
    "Falta el atributo [EventSubscriber(ObjectType::Codeunit, Codeunit::\"Motor Envios\", 'OnBeforeCalcularEnvio', '', false, false)]")
check("Pedido normal de 40 EUR paga tarifa estándar (9.95)",
    abs(rt.call("Motor Envios", "CalcularEnvio", 40, False) - 9.95) < 0.001,
    f"Obtenido {rt.call('Motor Envios', 'CalcularEnvio', 40, False)}")
check("Pedido >= 80 EUR activa envío gratis (0) vía evento",
    rt.call("Motor Envios", "CalcularEnvio", 120, False) == 0,
    f"Obtenido {rt.call('Motor Envios', 'CalcularEnvio', 120, False)}")
check("Socio con pedido de 20 EUR activa envío gratis (0) vía evento",
    rt.call("Motor Envios", "CalcularEnvio", 20, True) == 0,
    f"Obtenido {rt.call('Motor Envios', 'CalcularEnvio', 20, True)}")
'''
    },
    {
        "id": "al-14-proyecto-http-json",
        "index": 14,
        "module": "Eventos, JSON y proyecto BC",
        "level": "Proyecto",
        "duration": "12 min",
        "title": "Proyecto final: HttpClient + JsonArray → Record",
        "summary": "Consume la API REST local real con `HttpClient`, parsea `JsonArray`/`JsonObject` y sincroniza `table \"Libro BC\"` en SQLite.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Para conectar Business Central con APIs REST externas, AL incluye tipos nativos de HTTP y JSON. Con `HttpClient.Get(Url, Resp)` lanzas la petición y recibes un `HttpResponseMessage`; siempre comprueba `Resp.IsSuccessStatusCode()` antes de leer el cuerpo de texto con `Resp.Content().ReadAs(Body)`."
            },
            {
                "type": "p",
                "text": "Cuando la API devuelve una lista JSON (`[ {...}, {...} ]`), la cargas con `JArr.ReadFrom(Body)` en un `JsonArray` (sus índices empiezan en **0**, aunque lo más cómodo es recorrerlo con `foreach Tok in JArr do`). Cada elemento llega como `JsonToken`: lo conviertes a objeto con `Tok.AsObject()`, extraes cada clave con `JObj.Get('clave', ValTok)` y lees el tipo final con `.AsValue().AsText()` o `.AsInteger()`."
            },
            {
                "type": "table",
                "headers": ["Tipo / Método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Client.Get(Url, Resp)", "Lanza una petición HTTP GET y rellena Resp", "Client.Get(Url, Resp);"],
                    ["Resp.IsSuccessStatusCode()", "Devuelve true si el código HTTP es 2xx (200, 201...)", "if not Resp.IsSuccessStatusCode() then Error(...);"],
                    ["Resp.Content().ReadAs(Body)", "Lee el cuerpo de la respuesta y lo guarda en Body", "Resp.Content().ReadAs(Body);"],
                    ["JArr.ReadFrom(Body)", "Parsea un texto JSON de lista en un JsonArray (base 0)", "JArr.ReadFrom(Body);"],
                    ["Tok.AsObject()", "Convierte un JsonToken en un JsonObject", "JObj := Tok.AsObject();"],
                    ["JObj.Get('clave', ValTok)", "Extrae el campo JSON en un JsonToken", "JObj.Get('titulo', ValTok);"],
                    ["ValTok.AsValue().AsText()", "Lee el valor final como Text (o AsInteger() para enteros)", "Titulo := ValTok.AsValue().AsText();"],
                ]
            },
            {
                "type": "code",
                "label": "GET HTTP + leer propiedades JSON en AL",
                "code": r'''Client.Get(Url, Resp);                       // Petición HTTP GET
if not Resp.IsSuccessStatusCode() then       // Verifica estado 2xx
    Error('Error HTTP %1', Resp.HttpStatusCode());
Resp.Content().ReadAs(Body);                 // Extrae el texto JSON
JArr.ReadFrom(Body);                         // Parsea la lista JSON
foreach Tok in JArr do begin
    JObj := Tok.AsObject();                  // Cada elemento es un objeto JSON
    JObj.Get('titulo', ValTok);              // Lee la propiedad 'titulo'
    Titulo := ValTok.AsValue().AsText();     // Convierte a Text (o AsInteger())
end;'''
            },
            {
                "type": "tip",
                "text": "Haz la sincronización **idempotente**: si `Libro.Get(Id)` existe haz `Modify()`, y si no `Init()` + `Insert()`. Así puedes ejecutar el proceso varias veces sin crear duplicados."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la secuencia correcta en AL para leer el texto JSON de un `HttpResponseMessage`?",
            "options": [
                "Body := Resp.ReadAsText();",
                "Resp.Content().ReadAs(Body);",
                "Json.Download(Resp, Body);"
            ],
            "answer": 1,
            "explanation": "`Resp.Content().ReadAs(Body)` rellena la variable `Body` (pasada por referencia)."
        },
        "task": "Implementa `SincronizarLibros(Url: Text): Integer` en `codeunit 50112 \"Sync Libros\"` descargando los libros disponibles de la API local y guardándolos en `table 50110 \"Libro BC\"`.",
        "requirements": [
            "Realiza un `Client.Get(Url, Resp)` y lanza `Error(...)` si `not Resp.IsSuccessStatusCode()`.",
            "Lee el cuerpo con `Resp.Content().ReadAs(Body)` y parsea con `JArr.ReadFrom(Body)`.",
            "Para cada objeto extrae `id` (Integer), `titulo` (Text), `autor` (Text) y `categoria` (Code[30]), y haz upsert en `Record \"Libro BC\"`.",
            "Devuelve el número total de libros sincronizados (3 disponibles)."
        ],
        "starter_code": r'''table 50110 "Libro BC"
{
    DataClassification = CustomerContent;

    fields
    {
        field(1; "Id"; Integer) { Caption = 'Id'; }
        field(2; "Titulo"; Text[150]) { Caption = 'Título'; }
        field(3; "Autor"; Text[100]) { Caption = 'Autor'; }
        field(4; "Categoria"; Code[30]) { Caption = 'Categoría'; }
    }

    keys
    {
        key(PK; "Id") { Clustered = true; }
    }
}

codeunit 50112 "Sync Libros"
{
    procedure SincronizarLibros(Url: Text): Integer
    begin
        exit(0);
    end;

    trigger OnRun()
    var
        Total: Integer;
    begin
        Total := SincronizarLibros('http://127.0.0.1:8765/api/mock/libros?disponible=true');
        Message('Sincronizados %1 libros en tabla "Libro BC".', Total);
    end;
}
''',
        "hints": [
            "Declara `Client: HttpClient; Resp: HttpResponseMessage; Body: Text; JArr: JsonArray; Tok: JsonToken; JObj: JsonObject; FieldTok: JsonToken; Libro: Record \"Libro BC\";`.",
            "Extrae cada campo con `JObj.Get('titulo', FieldTok); Tit := FieldTok.AsValue().AsText();` y usa `if Libro.Get(IdVal) then ... Modify() else ... Insert();`."
        ],
        "solution": r'''table 50110 "Libro BC"
{
    DataClassification = CustomerContent;

    fields
    {
        field(1; "Id"; Integer) { Caption = 'Id'; }
        field(2; "Titulo"; Text[150]) { Caption = 'Título'; }
        field(3; "Autor"; Text[100]) { Caption = 'Autor'; }
        field(4; "Categoria"; Code[30]) { Caption = 'Categoría'; }
    }

    keys
    {
        key(PK; "Id") { Clustered = true; }
    }
}

codeunit 50112 "Sync Libros"
{
    procedure SincronizarLibros(Url: Text): Integer
    var
        Client: HttpClient;
        Resp: HttpResponseMessage;
        Body: Text;
        JArr: JsonArray;
        Tok: JsonToken;
        JObj: JsonObject;
        ValTok: JsonToken;
        Libro: Record "Libro BC";
        IdVal: Integer;
        Count: Integer;
    begin
        Client.Get(Url, Resp);
        if not Resp.IsSuccessStatusCode() then
            Error('Error HTTP %1 al consultar %2', Resp.HttpStatusCode(), Url);

        Resp.Content().ReadAs(Body);
        if not JArr.ReadFrom(Body) then
            Error('La respuesta no es un JsonArray válido.');

        foreach Tok in JArr do begin
            JObj := Tok.AsObject();
            JObj.Get('id', ValTok);
            IdVal := ValTok.AsValue().AsInteger();

            if not Libro.Get(IdVal) then begin
                Libro.Init();
                Libro."Id" := IdVal;
                Libro.Insert();
            end;

            JObj.Get('titulo', ValTok);
            Libro."Titulo" := ValTok.AsValue().AsText();
            JObj.Get('autor', ValTok);
            Libro."Autor" := ValTok.AsValue().AsText();
            JObj.Get('categoria', ValTok);
            Libro."Categoria" := ValTok.AsValue().AsText();
            Libro.Modify();
            Count += 1;
        end;
        exit(Count);
    end;

    trigger OnRun()
    var
        Total: Integer;
    begin
        Total := SincronizarLibros('http://127.0.0.1:8765/api/mock/libros?disponible=true');
        Message('Sincronizados %1 libros en tabla "Libro BC".', Total);
    end;
}
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/libros?disponible=true",
                "description": "Devuelve los 3 libros disponibles del catálogo local en JSON."
            }
        ],
        "tests_code": r'''
url = "http://127.0.0.1:8765/api/mock/libros?disponible=true"
n1 = rt.call("Sync Libros", "SincronizarLibros", url)
check("Sincroniza los 3 libros disponibles desde la API", n1 == 3, f"Obtenido {n1}")
n2 = rt.call("Sync Libros", "SincronizarLibros", url)
rows = rt.query_sql('SELECT "Id", "Titulo", "Categoria" FROM "Libro BC" ORDER BY "Id"')
check("Idempotente: 2 llamadas mantienen 3 filas sin duplicar",
    n2 == 3 and len(rows) == 3, f"n2={n2}, filas={len(rows)}")
check("Guarda títulos y Code[30] en mayúsculas (PYTHON, ARQUITECTURA, SISTEMAS)",
    rows == [(1, "Python Fluido", "PYTHON"), (2, "Código Limpio", "ARQUITECTURA"), (4, "Diseñar Datos", "SISTEMAS")],
    f"Filas: {rows}")
err404 = False
try:
    rt.call("Sync Libros", "SincronizarLibros", "http://127.0.0.1:8765/api/mock/clima?ciudad=Atlantis")
except ALError:
    err404 = True
check("Lanza Error() si la API devuelve HTTP 404", err404, "No comprobó IsSuccessStatusCode()")
'''
    },
]

PLAYGROUND_SANDBOX_FILES = {}
PLAYGROUND_SQLITE = {"bc_sandbox.db": BC_PLAYGROUND_SQL}

PLAYGROUND_TEMPLATES = [
    {
        "id": "al-hola",
        "name": "Inicio rápido",
        "code": r'''var
    Codigo: Code[20];
    i: Integer;
begin
    Codigo := 'FAC-001';
    for i := 1 to 4 do begin
        Message('Documento %1: %2', i, Codigo);
        Codigo := IncStr(Codigo);
    end;
end;
'''
    },
    {
        "id": "al-record",
        "name": "Record + SQLite",
        "code": r'''var
    Cust: Record "Customer";
begin
    Cust.SetRange("Blocked", false);
    Cust.SetFilter("Credit Limit", '>=10000');
    Message('Clientes activos >= 10.000 EUR: %1', Cust.Count());
    if Cust.FindSet() then
        repeat
            Message('  %1 | %2 (%3) -> %4 EUR', Cust."No.", Cust."Name", Cust."City", Cust."Credit Limit");
        until Cust.Next() = 0;
    Cust.CalcSums("Credit Limit");
    Message('Total crédito: %1 EUR', Cust."Credit Limit");
end;
'''
    },
    {
        "id": "al-page",
        "name": "Page List (visual)",
        "code": r'''page 50150 "Lista Clientes Lab"
{
    PageType = List;
    SourceTable = "Customer";
    Caption = 'Clientes activos';
    ApplicationArea = All;

    layout
    {
        area(Content)
        {
            repeater(Lineas)
            {
                field("No."; Rec."No.") { Caption = 'Nº'; ApplicationArea = All; }
                field("Name"; Rec."Name") { Caption = 'Nombre'; ApplicationArea = All; }
                field("City"; Rec."City") { Caption = 'Ciudad'; ApplicationArea = All; }
                field("Credit Limit"; Rec."Credit Limit") { Caption = 'Crédito'; ApplicationArea = All; }
            }
        }
    }

    actions
    {
        area(Processing)
        {
            action(Nuevo) { Caption = 'Nuevo cliente'; ApplicationArea = All; Promoted = true; }
            action(Exportar) { Caption = 'Exportar'; ApplicationArea = All; }
        }
    }
}
'''
    },
    {
        "id": "al-http",
        "name": "HttpClient + JSON",
        "code": r'''var
    Client: HttpClient;
    Resp: HttpResponseMessage;
    Body: Text;
    JObj: JsonObject;
    Tok: JsonToken;
begin
    Client.Get('http://127.0.0.1:8765/api/mock/clima?ciudad=Madrid', Resp);
    Resp.Content().ReadAs(Body);
    JObj.ReadFrom(Body);
    JObj.Get('temp_c', Tok);
    Message('HTTP %1 -> Madrid: %2 °C', Resp.HttpStatusCode(), Tok.AsValue().AsInteger());
    Message('JSON: %1', Body);
end;
'''
    },
]

CHEATSHEET = [
    {
        "category": "Variables y texto",
        "items": [
            {"label": "Asignación vs comparación", "code": "Total := Base * 1.21;\nif Total = 121 then\n    Message('Exacto');"},
            {"label": "Plantillas StrSubstNo", "code": "Txt := StrSubstNo('%1x %2 = %3 EUR', Uds, Prod, Total);"},
            {"label": "Texto AL (base 1)", "code": "CopyStr('BUSINESS', 1, 4) // 'BUSI'\nDelChr('  a-b ', '=', ' -') // 'ab'\nIncStr('FAC-009') // 'FAC-010'"},
            {"label": "Evaluate seguro", "code": "if Evaluate(Num, '42') then\n    Message('OK: %1', Num);"},
        ],
    },
    {
        "category": "Control y colecciones",
        "items": [
            {"label": "case con rangos", "code": "case Nota of\n    9 .. 10: exit('Sobresaliente');\n    5 .. 8: exit('Aprobado');\n    else exit('Suspenso');\nend;"},
            {"label": "Enum extensible", "code": "enum 50100 \"Nivel\"\n{\n    Extensible = true;\n    value(0; Base) { }\n    value(1; VIP) { }\n}"},
            {"label": "List (base 1) y foreach", "code": "L.AddRange('A', 'B');\nPrimero := L.Get(1);\nforeach X in L do Message(X);"},
            {"label": "Dictionary", "code": "if not Mapa.Get(Clave, Val) then Val := 0;\nMapa.Set(Clave, Val + 1);"},
        ],
    },
    {
        "category": "Tablas y triggers",
        "items": [
            {"label": "Campo con OnValidate", "code": "field(3; \"Precio\"; Decimal)\n{\n    Caption = 'Precio';\n    trigger OnValidate()\n    begin\n        if Rec.\"Precio\" < 0 then Error('Negativo');\n    end;\n}"},
            {"label": "TestField obligatorio", "code": "Rec.TestField(\"Name\");\nRec.TestField(\"Blocked\", false);"},
            {"label": "tableextension", "code": "tableextension 50100 \"Cust Ext\" extends \"Customer\"\n{\n    fields { field(50100; \"APP VIP\"; Boolean) { } }\n}"},
        ],
    },
    {
        "category": "Páginas (UI)",
        "items": [
            {"label": "Campo Card / List", "code": "field(\"Name\"; Rec.\"Name\")\n{\n    ApplicationArea = All;\n    ToolTip = 'Nombre del cliente.';\n}"},
            {"label": "pageextension", "code": "layout { addafter(\"Name\") { field(...) { } } }\nactions { addlast(Processing) { action(...) { } } }"},
        ],
    },
    {
        "category": "Record, Eventos y HTTP",
        "items": [
            {"label": "Bucle FindSet", "code": "Cust.SetRange(\"City\", 'Madrid');\nif Cust.FindSet() then\n    repeat\n        Total += Cust.\"Credit Limit\";\n    until Cust.Next() = 0;"},
            {"label": "SetFilter y CalcSums", "code": "Cust.SetFilter(\"Credit Limit\", '>=%1', 10000);\nCust.CalcSums(\"Credit Limit\");"},
            {"label": "EventSubscriber", "code": "[EventSubscriber(ObjectType::Codeunit, Codeunit::\"Motor\", 'OnBeforeRun', '', false, false)]\nlocal procedure MiSub(var IsHandled: Boolean)\nbegin end;"},
            {"label": "HttpClient + JsonArray", "code": "Client.Get(Url, Resp);\nResp.Content().ReadAs(Body);\nJArr.ReadFrom(Body); // 0-based"},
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
        item = {k: v for k, v in l.items() if k not in ("tests_code", "sandbox_sqlite", "preload_al")}
        sf = dict(item.get("sandbox_files", {}))
        for db_name, sql_script in (l.get("sandbox_sqlite") or {}).items():
            sf[db_name] = render_sqlite_sql_preview(sql_script)
        item["sandbox_files"] = sf
        public_lessons.append(item)

    pg_files = dict(PLAYGROUND_SANDBOX_FILES)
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
    "id": "al",
    "name": "AL (Business Central)",
    "short": "al",
    "syntax": "al",
    "extension": ".al",
    "default_filename": "Objeto.al",
    "playground_filename": "Laboratorio.al",
    "status": "available",
    "runtime": "Intérprete AL + SQLite local",
    "level_range": "Dynamics 365 BC",
    "tagline": "Codeunits, tablas, extensiones, páginas con vista previa, Record, eventos y JSON",
    "description": (
        "Domina AL de Microsoft Dynamics 365 Business Central en un entorno local instantáneo con SQLite real: "
        "codeunits, enums, tablas y triggers OnValidate, tableextension, page y pageextension con vista previa visual, "
        "consultas Record, EventSubscriber y HttpClient + JSON."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 7) for l in LESSONS),
    "highlights": ["Codeunit y Enum", "Table + Triggers", "Table/PageExt", "Vista previa BC", "Record SQLite", "EventSubscriber"],
    "theme": {
        "primary": "#B45309",
        "primaryDeep": "#92400E",
        "accent": "#FBBF24",
        "accentInk": "#451A03",
        "heroStart": "#451A03",
        "heroMid": "#B45309",
        "heroEnd": "#0F766E",
        "badgeBg": "#B45309",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#FEF3C7",
        "cardTint": "#FEF5E7",
        "cardBorder": "#FCD34D",
    },
    "demo_filename": "HolaAL.al",
    "demo_code": AL_DEMO_CODE,
    "playground_files": PLAYGROUND_SANDBOX_FILES,
    "playground_sqlite": PLAYGROUND_SQLITE,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
