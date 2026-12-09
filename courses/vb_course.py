"""Curso interactivo de Visual Basic .NET (14 lecciones en 5 módulos).

Compila y ejecuta código real en .NET 10 con `Option Strict On`, `Option Infer On`
y `Microsoft.Data.Sqlite`: Dim/Const, Select Case, bucles, Sub/Function/ByRef,
Try/Catch, POO, LINQ nativo de VB, ficheros UTF-8, CSV, JSON, SQLite y HTTP.
"""

from __future__ import annotations

from courses.vb_runner import render_sqlite_sql_preview

VB_DEMO_CODE = r'''Imports System

Module Solucion
  Sub Main()
    Dim ver = Environment.Version.Major
    Dim ruta = {"Fundamentos", "LINQ", "SQLite"}
    Console.WriteLine($"VB.NET {ver} listo")
    For i = 0 To ruta.Length - 1
      Console.WriteLine($"  {i + 1}. {ruta(i)}")
    Next
  End Sub
End Module'''

BIBLIOTECA_SQL = """
CREATE TABLE libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    paginas INTEGER NOT NULL
);
INSERT INTO libros (titulo, autor, paginas) VALUES
    ('Código Limpio', 'Robert C. Martin', 464),
    ('Refactorización', 'Martin Fowler', 448),
    ('SQL en 10 minutos', 'Ben Forta', 240);
"""

MODULES = [
    {
        "name": "Fundamentos VB.NET",
        "accent": "pine",
        "description": "Dim/Const, Option Strict On, interpolación $\"...\", TryParse, If y Select Case con rangos.",
    },
    {
        "name": "Bucles y procedimientos",
        "accent": "cobalt",
        "description": "For/Step, For Each, Sub vs Function, parámetros Optional, ByRef y Try/Catch/Finally.",
    },
    {
        "name": "POO y LINQ",
        "accent": "indigo",
        "description": "Clases con Property ReadOnly, List/Dictionary y consultas LINQ integradas en Visual Basic.",
    },
    {
        "name": "Archivos y JSON",
        "accent": "ochre",
        "description": "Lectura/escritura UTF-8 con Using, procesamiento CSV seguro y System.Text.Json.",
    },
    {
        "name": "SQLite, HTTP y proyecto",
        "accent": "teal",
        "description": "Consultas parametrizadas en SQLite real, HttpClient y sincronización final API -> BD.",
    },
]

LESSONS = [
    # =========================================================================
    # MÓDULO 1: FUNDAMENTOS VB.NET
    # =========================================================================
    {
        "id": "vb-01-dim-interpolacion",
        "index": 1,
        "module": "Fundamentos VB.NET",
        "level": "Básico",
        "duration": "6 min",
        "title": "Variables Dim, Const e interpolación",
        "summary": "Declara variables tipadas con Dim, constantes con Const, usa Decimal para dinero y formatea con $\"...\".",
        "theory": [
            {
                "type": "p",
                "text": "Visual Basic .NET usa una sintaxis muy legible: en lugar de llaves `{}` y punto y coma `;`, los bloques se cierran con palabras claras como `End Function` o `End Sub`. Las variables se declaran con `Dim` y los valores fijos con `Const`; gracias a `Option Infer On`, puedes omitir el tipo cuando el valor inicial lo deja claro."
            },
            {
                "type": "p",
                "text": "Para trabajar con precios o dinero usa siempre el tipo `Decimal` añadiendo el sufijo `D` al número (por ejemplo `19.95D` o `1.21D`), así evitas errores de precisión decimal. Para insertar variables dentro de un texto usa cadenas interpoladas con `$\"...\"`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Dim x As Tipo", "Declara una variable (el tipo puede inferirse)", "Dim unidades As Integer = 3"],
                    ["Const NOMBRE", "Declara una constante que no puede cambiar", "Const FactorIva As Decimal = 1.21D"],
                    ["19.95D", "Sufijo D para literales Decimal (exactos para dinero)", "Dim precio As Decimal = 50D"],
                    ["$\"Texto {x}\"", "Cadena interpolada: inserta variables o expresiones", "$\"{unidades}x {producto}\""],
                    ["Math.Round(..., AwayFromZero)", "Redondea a los decimales indicados (0.005 sube)", "Math.Round(10.055D, 2, MidpointRounding.AwayFromZero)"],
                    [".ToString(\"0.00\", CultureInfo.InvariantCulture)", "Formatea con 2 decimales y punto decimal fijo", "total.ToString(\"0.00\", CultureInfo.InvariantCulture)"],
                ]
            },
            {
                "type": "code",
                "label": "Constantes, Decimal, redondeo e interpolación",
                "code": r'''Imports System
Imports System.Globalization

' Constante fija y variable Decimal (sufijo D)
Const Iva As Decimal = 0.21D
Dim precio As Decimal = 25.00D

' Redondeo comercial a 2 decimales
Dim total = Math.Round(
    precio * (1D + Iva), 2,
    MidpointRounding.AwayFromZero)

' InvariantCulture asegura punto decimal ("30.25") en cualquier idioma
Dim txt = total.ToString("0.00", CultureInfo.InvariantCulture)
Console.WriteLine($"Total: {txt} EUR")'''
            },
            {
                "type": "tip",
                "text": "En Visual Basic los nombres de variables y métodos no distinguen mayúsculas de minúsculas, pero escribirlos de forma coherente hace el código mucho más fácil de leer. Usa siempre `CultureInfo.InvariantCulture` al formatear precios para que salga punto decimal y no coma."
            }
        ],
        "quiz": {
            "question": "¿Qué sufijo indica un literal de tipo Decimal en Visual Basic .NET?",
            "options": [
                "m (19.95m)",
                "D (19.95D)",
                "f (19.95f)"
            ],
            "answer": 1,
            "explanation": "En VB.NET, D representa Decimal (en C# es m). R es Double y F es Single."
        },
        "task": "Completa CalcularTotalConIva(precioBase, unidades) y CrearEtiqueta(producto, precioBase, unidades) dentro de Module Solucion.",
        "requirements": [
            "CalcularTotalConIva(precioBase As Decimal, unidades As Integer) As Decimal calcula precioBase * unidades * 1.21D redondeado a 2 decimales con MidpointRounding.AwayFromZero.",
            "CrearEtiqueta(producto As String, precioBase As Decimal, unidades As Integer) As String devuelve \"{unidades}x {producto}: {total} EUR\" formateando total con \"0.00\" y CultureInfo.InvariantCulture."
        ],
        "starter_code": r'''Imports System
Imports System.Globalization

Public Module Solucion
    Public Function CalcularTotalConIva(precioBase As Decimal, unidades As Integer) As Decimal
        Return 0D
    End Function

    Public Function CrearEtiqueta(producto As String, precioBase As Decimal, unidades As Integer) As String
        Return ""
    End Function

    Public Sub Main()
        Console.WriteLine(CrearEtiqueta("Teclado", 50D, 2))
    End Sub
End Module
''',
        "hints": [
            "Usa Const Iva As Decimal = 1.21D y Math.Round(precioBase * unidades * Iva, 2, MidpointRounding.AwayFromZero).",
            "Formatea con total.ToString(\"0.00\", CultureInfo.InvariantCulture) dentro de $\"{unidades}x {producto}: {txt} EUR\"."
        ],
        "solution": r'''Imports System
Imports System.Globalization

Public Module Solucion
    Private Const FactorIva As Decimal = 1.21D

    Public Function CalcularTotalConIva(precioBase As Decimal, unidades As Integer) As Decimal
        Return Math.Round(precioBase * unidades * FactorIva, 2, MidpointRounding.AwayFromZero)
    End Function

    Public Function CrearEtiqueta(producto As String, precioBase As Decimal, unidades As Integer) As String
        Dim total = CalcularTotalConIva(precioBase, unidades)
        Dim totalTxt = total.ToString("0.00", CultureInfo.InvariantCulture)
        Return $"{unidades}x {producto}: {totalTxt} EUR"
    End Function

    Public Sub Main()
        Console.WriteLine(CrearEtiqueta("Teclado", 50D, 2))
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Dim t1 = CalcularTotalConIva(50D, 2)
Check("CalcularTotalConIva(50D, 2) = 121.00D", t1 = 121.00D, $"Obtenido {t1}")
Dim t2 = CalcularTotalConIva(10.05D, 3)
Check("Redondea correctamente a 2 decimales (36.48D)", t2 = 36.48D, $"Obtenido {t2}")
Dim e1 = CrearEtiqueta("Teclado", 50D, 2)
Check("CrearEtiqueta formatea con 2 decimales e InvariantCulture", e1 = "2x Teclado: 121.00 EUR", $"Obtenido '{e1}'")
'''
    },
    {
        "id": "vb-02-cadenas-option-strict",
        "index": 2,
        "module": "Fundamentos VB.NET",
        "level": "Básico",
        "duration": "6 min",
        "title": "Cadenas, Option Strict y TryParse",
        "summary": "Evita conversiones peligrosas con Option Strict On, limpia texto y convierte cadenas con Integer.TryParse.",
        "theory": [
            {
                "type": "p",
                "text": "Este entorno compila con `Option Strict On`, la buena práctica profesional en VB.NET: impide que el programa mezcle texto y números por accidente y detecta errores de tipo al compilar. Para convertir un `String` en número sin riesgo de fallos usa `Integer.TryParse`, que devuelve `True` si pudo convertirlo y guarda el resultado en tu variable."
            },
            {
                "type": "p",
                "text": "En Visual Basic, la ausencia de valor se representa con `Nothing`. Antes de manipular cualquier cadena conviene comprobar `String.IsNullOrWhiteSpace(texto)` y luego aplicar métodos de limpieza como `.Trim()`, `.Replace(...)`, `.ToUpperInvariant()`, `.Split(...)` y `String.Join(...)`."
            },
            {
                "type": "table",
                "headers": ["Elemento / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Option Strict On", "Bloquea conversiones implícitas inseguras al compilar", "Obliga a usar TryParse o CInt"],
                    ["String.IsNullOrWhiteSpace(s)", "Devuelve True si s es Nothing, vacío o solo espacios", "If String.IsNullOrWhiteSpace(s) Then Return \"\""],
                    ["Integer.TryParse(s, n)", "Intenta convertir s a Integer sin lanzar error", "Integer.TryParse(\"42\", numero)"],
                    ["s.Replace(a, b) / .ToUpperInvariant()", "Reemplaza subcadenas y pasa a mayúsculas", "s.Replace(\"_\", \"\").ToUpperInvariant()"],
                    ["s.Split(sep, RemoveEmptyEntries)", "Trocea un texto descartando huecos vacíos", "s.Split(\" \"c, StringSplitOptions.RemoveEmptyEntries)"],
                    ["String.Join(sep, partes)", "Une un array o lista de textos con un separador", "String.Join(\"-\", partes)"],
                ]
            },
            {
                "type": "code",
                "label": "Limpiar texto y convertir con TryParse",
                "code": r'''Dim entrada As String = "  42 "
Dim numero As Integer

' TryParse devuelve True si la conversión funciona y rellena "numero"
If Not String.IsNullOrWhiteSpace(entrada) AndAlso Integer.TryParse(entrada.Trim(), numero) Then
    Console.WriteLine($"Válido: {numero * 2}")
Else
    Console.WriteLine("No es un entero")
End If

' Dividir colapsando múltiples espacios (" "c es un carácter Char) y volver a unir
Dim partes = "  hola   vb  ".Split(" "c, StringSplitOptions.RemoveEmptyEntries)
Console.WriteLine(String.Join("-", partes))  ' hola-vb'''
            },
            {
                "type": "warn",
                "text": "Para concatenar cadenas en VB.NET usa `&` (o interpolación `$\"...\"`), nunca `+`: así evitas ambigüedades con sumas numéricas. Recuerda también que un carácter suelto lleva sufijo `c`, como `\" \"c`."
            }
        ],
        "quiz": {
            "question": "¿Qué ventaja aporta activar Option Strict On en Visual Basic?",
            "options": [
                "Hace que los nombres distingan mayúsculas de minúsculas",
                "Detecta en compilación conversiones implícitas inseguras y errores de tipo",
                "Permite usar variables sin declararlas con Dim"
            ],
            "answer": 1,
            "explanation": "Option Strict On evita errores silenciosos en tiempo de ejecución por conversiones automáticas entre String, Double o Integer."
        },
        "task": "Implementa NormalizarCodigo(texto As String) As String y ParsearEnteroSeguro(texto As String, defecto As Integer) As Integer.",
        "requirements": [
            "NormalizarCodigo: si es Nothing o solo espacios devuelve \"\"; en otro caso recorta bordes, pasa a mayúsculas, elimina guiones bajos y sustituye espacios por '-' (colapsando múltiples espacios).",
            "ParsearEnteroSeguro: si texto se puede convertir a Integer (ignorando espacios laterales) devuelve el entero; si es Nothing o inválido devuelve defecto."
        ],
        "starter_code": r'''Imports System

Public Module Solucion
    Public Function NormalizarCodigo(texto As String) As String
        Return ""
    End Function

    Public Function ParsearEnteroSeguro(texto As String, defecto As Integer) As Integer
        Return 0
    End Function

    Public Sub Main()
        Console.WriteLine(NormalizarCodigo("  vb_net   2026  "))
        Console.WriteLine(ParsearEnteroSeguro(" 120 ", -1))
        Console.WriteLine(ParsearEnteroSeguro("abc", -1))
    End Sub
End Module
''',
        "hints": [
            "En NormalizarCodigo usa String.IsNullOrWhiteSpace(texto), luego .Replace(\"_\", \"\").ToUpperInvariant().Split(\" \"c, StringSplitOptions.RemoveEmptyEntries) y String.Join(\"-\", partes).",
            "En ParsearEnteroSeguro declara Dim valor As Integer y usa If Integer.TryParse(texto.Trim(), valor) Then Return valor."
        ],
        "solution": r'''Imports System

Public Module Solucion
    Public Function NormalizarCodigo(texto As String) As String
        If String.IsNullOrWhiteSpace(texto) Then Return ""
        Dim limpio = texto.Replace("_", "").ToUpperInvariant()
        Dim partes = limpio.Split(New Char() {" "c, ControlChars.Tab}, StringSplitOptions.RemoveEmptyEntries)
        Return String.Join("-", partes)
    End Function

    Public Function ParsearEnteroSeguro(texto As String, defecto As Integer) As Integer
        If String.IsNullOrWhiteSpace(texto) Then Return defecto
        Dim valor As Integer
        If Integer.TryParse(texto.Trim(), valor) Then
            Return valor
        End If
        Return defecto
    End Function

    Public Sub Main()
        Console.WriteLine(NormalizarCodigo("  vb_net   2026  "))
        Console.WriteLine(ParsearEnteroSeguro(" 120 ", -1))
        Console.WriteLine(ParsearEnteroSeguro("abc", -1))
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Check("NormalizarCodigo limpia espacios, guiones bajos y mayúsculas", NormalizarCodigo("  vb_net   2026  ") = "VBNET-2026", $"Obtenido '{NormalizarCodigo("  vb_net   2026  ")}'")
Check("NormalizarCodigo con Nothing o vacío devuelve ''", NormalizarCodigo(Nothing) = "" AndAlso NormalizarCodigo("   ") = "", "Debe devolver cadena vacía")
Check("ParsearEnteroSeguro convierte ' 120 ' a 120", ParsearEnteroSeguro(" 120 ", -1) = 120, $"Obtenido {ParsearEnteroSeguro(" 120 ", -1)}")
Check("ParsearEnteroSeguro devuelve defecto con texto inválido o Nothing", ParsearEnteroSeguro("abc", -1) = -1 AndAlso ParsearEnteroSeguro(Nothing, 9) = 9, "No devolvió el valor por defecto")
'''
    },
    {
        "id": "vb-03-if-select-case",
        "index": 3,
        "module": "Fundamentos VB.NET",
        "level": "Básico",
        "duration": "7 min",
        "title": "Condicionales If y Select Case con rangos",
        "summary": "Usa AndAlso/OrElse en cortocircuito y el potente Select Case de Visual Basic con rangos To e Is.",
        "theory": [
            {
                "type": "p",
                "text": "En Visual Basic puedes tomar decisiones con `If ... Then ... ElseIf ... Else ... End If` o con `Select Case ... End Select`. `Select Case` es especialmente potente porque admite rangos inclusivos (`Case 0 To 15`), comparaciones (`Case Is >= 9`) y varias condiciones separadas por comas (`Case Is < 0, Is > 10`)."
            },
            {
                "type": "p",
                "text": "Las ramas de `Select Case` se evalúan de arriba abajo y solo se ejecuta la primera que coincida (no hace falta escribir ningún `break`). Para combinar condiciones en un `If`, usa siempre `AndAlso` y `OrElse`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Select Case x ... End Select", "Evalúa x contra varios casos en orden", "Select Case nota"],
                    ["Case a To b", "Coincide si x está entre a y b (ambos incluidos)", "Case 0 To 15"],
                    ["Case Is < 0, Is > 10", "Coincide si cumple alguna de las comparaciones", "Case Is >= 9"],
                    ["Case Else", "Rama por defecto si no coincidió ningún caso", "Case Else"],
                    ["AndAlso / OrElse", "Y / O lógicos en cortocircuito (no evalúan el segundo lado si no hace falta)", "If esVip OrElse total >= 60D Then"],
                    ["If ... ElseIf ... Else", "Condicional encadenado clásico", "ElseIf subtotal >= 30D Then"],
                ]
            },
            {
                "type": "code",
                "label": "Select Case con rangos e If con OrElse",
                "code": r'''Select Case temperatura
    Case Is < 0, Is > 50    ' Varias condiciones separadas por coma
        Return "Extrema"
    Case 0 To 15            ' Rango inclusivo (0 y 15 incluidos)
        Return "Fresco"
    Case 16 To 28
        Return "Templado"
    Case Else               ' Cualquier otro valor
        Return "Caluroso"
End Select

' OrElse detiene la evaluación si esVip ya es True
If esVip OrElse subtotal >= 60D Then
    Return 0D
ElseIf subtotal >= 30D Then
    Return 3.50D
Else
    Return 6.00D
End If'''
            },
            {
                "type": "tip",
                "text": "Prefiere siempre `AndAlso` y `OrElse` frente a `And` y `Or` para condiciones lógicas: `And` y `Or` evalúan ambos lados siempre, lo que puede provocar errores si el lado izquierdo comprobaba `Nothing`."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre And y AndAlso en Visual Basic?",
            "options": [
                "No hay ninguna diferencia",
                "AndAlso evalúa en cortocircuito; And evalúa siempre ambos lados",
                "And solo funciona con números enteros"
            ],
            "answer": 1,
            "explanation": "AndAlso detiene la evaluación si la primera condición es False, evitando por ejemplo NullReferenceException."
        },
        "task": "Implementa ClasificarNota(nota As Double) As String usando Select Case y CalcularEnvio(subtotal As Decimal, esVip As Boolean) As Decimal.",
        "requirements": [
            "ClasificarNota: fuera de [0, 10] -> \"Inválida\"; >= 9 -> \"Sobresaliente\"; >= 7 -> \"Notable\"; >= 5 -> \"Aprobado\"; resto -> \"Suspenso\".",
            "CalcularEnvio: 0D si esVip es True o subtotal >= 60D; 3.50D si subtotal >= 30D; 6.00D en otro caso."
        ],
        "starter_code": r'''Imports System

Public Module Solucion
    Public Function ClasificarNota(nota As Double) As String
        Return ""
    End Function

    Public Function CalcularEnvio(subtotal As Decimal, esVip As Boolean) As Decimal
        Return 0D
    End Function

    Public Sub Main()
        Console.WriteLine(ClasificarNota(8.5))
        Console.WriteLine(CalcularEnvio(45D, False))
    End Sub
End Module
''',
        "hints": [
            "En Select Case nota: pon primero Case Is < 0, Is > 10 para \"Inválida\", luego Case Is >= 9, Case Is >= 7, Case Is >= 5 y Case Else.",
            "En CalcularEnvio usa If esVip OrElse subtotal >= 60D Then Return 0D."
        ],
        "solution": r'''Imports System

Public Module Solucion
    Public Function ClasificarNota(nota As Double) As String
        Select Case nota
            Case Is < 0, Is > 10
                Return "Inválida"
            Case Is >= 9
                Return "Sobresaliente"
            Case Is >= 7
                Return "Notable"
            Case Is >= 5
                Return "Aprobado"
            Case Else
                Return "Suspenso"
        End Select
    End Function

    Public Function CalcularEnvio(subtotal As Decimal, esVip As Boolean) As Decimal
        If esVip OrElse subtotal >= 60D Then
            Return 0D
        ElseIf subtotal >= 30D Then
            Return 3.50D
        Else
            Return 6.00D
        End If
    End Function

    Public Sub Main()
        Console.WriteLine(ClasificarNota(8.5))
        Console.WriteLine(CalcularEnvio(45D, False))
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Check("Notas fuera de rango devuelven 'Inválida'", ClasificarNota(-1) = "Inválida" AndAlso ClasificarNota(10.5) = "Inválida", "Debe validar [0, 10]")
Check("Clasifica 9.5, 7.0, 5.0 y 4.9 correctamente",
    ClasificarNota(9.5) = "Sobresaliente" AndAlso ClasificarNota(7.0) = "Notable" AndAlso ClasificarNota(5.0) = "Aprobado" AndAlso ClasificarNota(4.9) = "Suspenso",
    $"Obtenido: {ClasificarNota(9.5)}, {ClasificarNota(7.0)}, {ClasificarNota(5.0)}, {ClasificarNota(4.9)}")
Check("VIP siempre tiene envío gratis", CalcularEnvio(10D, True) = 0D, $"Obtenido {CalcularEnvio(10D, True)}")
Check("Tramos estándar: >=60 gratis, >=30 3.50D, <30 6.00D",
    CalcularEnvio(60D, False) = 0D AndAlso CalcularEnvio(35D, False) = 3.50D AndAlso CalcularEnvio(15D, False) = 6.00D,
    "Revisa los umbrales de CalcularEnvio")
'''
    },

    # =========================================================================
    # MÓDULO 2: BUCLES Y PROCEDIMIENTOS
    # =========================================================================
    {
        "id": "vb-04-bucles-for-each",
        "index": 4,
        "module": "Bucles y procedimientos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Bucles For, Step y For Each",
        "summary": "Recorre rangos inclusivos con For ... To ... Step y colecciones con For Each.",
        "theory": [
            {
                "type": "p",
                "text": "En Visual Basic, el bucle `For i = inicio To fin` incluye siempre el límite superior (`fin`). Con `Step` puedes elegir el salto (por ejemplo `Step 2` para pares o `Step -1` para contar hacia atrás). Si `inicio` ya supera a `fin` con `Step` positivo, el bucle simplemente no se ejecuta ninguna vez."
            },
            {
                "type": "p",
                "text": "Para recorrer cualquier colección (`IEnumerable(Of String)`, arrays o listas) sin preocuparte por índices usa `For Each`. Y recuerda que para comprobar si una referencia es o no `Nothing` se usan `Is Nothing` e `IsNot Nothing` (no `=`)."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["For i = a To b Step s", "Recorre desde a hasta b (ambos incluidos) saltando de s en s", "For i As Integer = 2 To 10 Step 2"],
                    ["For Each x In col", "Recorre cada elemento de una colección sin usar índices", "For Each p In palabras"],
                    ["Is Nothing / IsNot Nothing", "Comprueba si un objeto o cadena está ausente o presente", "If p IsNot Nothing Then"],
                    ["Continue For / Exit For", "Salta a la siguiente vuelta o sale del bucle al instante", "If p = \"\" Then Continue For"],
                    ["x += n", "Suma n a la variable x y guarda el resultado", "suma += i"],
                ]
            },
            {
                "type": "code",
                "label": "For con Step y For Each seguro ante Nothing",
                "code": r'''Dim suma As Integer = 0
' Recorre 2, 4, 6, 8 y 10 (el 10 está incluido)
For i As Integer = 2 To 10 Step 2
    suma += i
Next

' Recorrer una colección ignorando elementos Nothing o vacíos
For Each item In {"VB", Nothing, "  SQL "}
    If item Is Nothing Then Continue For    ' Salta a la siguiente iteración
    Console.WriteLine($"{item.Trim()} ({item.Trim().Length} letras)")
Next'''
            },
            {
                "type": "tip",
                "text": "Usa `If palabras Is Nothing Then Return 0` al inicio de la función si la colección completa pudiera llegar como `Nothing`."
            }
        ],
        "quiz": {
            "question": "¿Cuántas veces se ejecuta `For i = 1 To 5` en Visual Basic?",
            "options": [
                "4 veces (1, 2, 3, 4)",
                "5 veces (1, 2, 3, 4, 5)",
                "6 veces (0..5)"
            ],
            "answer": 1,
            "explanation": "El límite To en Visual Basic es siempre inclusivo."
        },
        "task": "Implementa SumarParesHasta(limite As Integer) As Integer y ContarLargas(palabras As IEnumerable(Of String), minimo As Integer) As Integer.",
        "requirements": [
            "SumarParesHasta(limite): devuelve la suma de todos los números pares positivos <= limite (si limite < 2 devuelve 0).",
            "ContarLargas(palabras, minimo): cuenta cuántas cadenas no nulas tienen longitud (tras .Trim()) >= minimo."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic

Public Module Solucion
    Public Function SumarParesHasta(limite As Integer) As Integer
        Return 0
    End Function

    Public Function ContarLargas(palabras As IEnumerable(Of String), minimo As Integer) As Integer
        Return 0
    End Function

    Public Sub Main()
        Console.WriteLine(SumarParesHasta(10))
        Console.WriteLine(ContarLargas({"sol", "teclado", "  ratón ", "pc"}, 5))
    End Sub
End Module
''',
        "hints": [
            "Recorre For i As Integer = 2 To limite Step 2 y acumula suma += i.",
            "En ContarLargas usa If p IsNot Nothing AndAlso p.Trim().Length >= minimo Then total += 1."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic

Public Module Solucion
    Public Function SumarParesHasta(limite As Integer) As Integer
        Dim suma As Integer = 0
        For i As Integer = 2 To limite Step 2
            suma += i
        Next
        Return suma
    End Function

    Public Function ContarLargas(palabras As IEnumerable(Of String), minimo As Integer) As Integer
        Dim total As Integer = 0
        If palabras Is Nothing Then Return 0
        For Each p In palabras
            If p IsNot Nothing AndAlso p.Trim().Length >= minimo Then
                total += 1
            End If
        Next
        Return total
    End Function

    Public Sub Main()
        Console.WriteLine(SumarParesHasta(10))
        Console.WriteLine(ContarLargas({"sol", "teclado", "  ratón ", "pc"}, 5))
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Check("SumarParesHasta(10) = 30 (2+4+6+8+10)", SumarParesHasta(10) = 30, $"Obtenido {SumarParesHasta(10)}")
Check("SumarParesHasta(9) = 20 y con <=1 devuelve 0", SumarParesHasta(9) = 20 AndAlso SumarParesHasta(1) = 0, "Revisa límites impares y menores que 2")
Check("ContarLargas ignora espacios laterales y Nothing", ContarLargas(New String() {"sol", "teclado", "  ratón ", Nothing, "pc"}, 5) = 2, "Esperado 2")
'''
    },
    {
        "id": "vb-05-sub-function-optional",
        "index": 5,
        "module": "Bucles y procedimientos",
        "level": "Básico",
        "duration": "7 min",
        "title": "Sub, Function, Optional y ByRef",
        "summary": "Diferencia procedimientos Sub (sin retorno) de Function (con retorno), añade parámetros opcionales y modifica variables por referencia.",
        "theory": [
            {
                "type": "p",
                "text": "Visual Basic distingue dos tipos de procedimientos: un `Sub` ejecuta una acción y no devuelve ningún valor (aunque puedes escribir `Return` a secas para salir antes), mientras que una `Function` siempre declara un tipo de retorno (`As Tipo`) y devuelve un resultado con `Return valor`."
            },
            {
                "type": "p",
                "text": "Por defecto los parámetros se pasan por valor (`ByVal`): el procedimiento recibe una copia y no altera la variable original. Si marcas un parámetro con `ByRef`, modificas directamente la variable que pasó quien llamó al procedimiento. Además, con `Optional` puedes definir valores por defecto."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Sub Nombre(...)", "Procedimiento que ejecuta acciones sin devolver valor", "Public Sub AplicarBonus(...)"],
                    ["Function Nombre(...) As Tipo", "Función que calcula y devuelve un valor", "Public Function Saludar(...) As String"],
                    ["ByVal (por defecto)", "Recibe una copia; cambiarlo no afecta fuera", "incremento As Integer"],
                    ["ByRef", "Recibe la variable original; cambiarlo la modifica fuera", "ByRef puntos As Integer"],
                    ["Optional p As Tipo = val", "Parámetro opcional con valor por defecto (va al final)", "Optional tope As Integer = 100"],
                    ["If(cond, si, no)", "Expresión condicional en una línea", "If(exclamacion, \"!\", \"\")"],
                    ["Math.Min(a, b)", "Devuelve el menor de dos números (útil para topes)", "Math.Min(puntos + inc, tope)"],
                ]
            },
            {
                "type": "code",
                "label": "Function con Optional, If(...) en línea y Sub con ByRef",
                "code": r'''Public Function Etiqueta(nombre As String, Optional urgente As Boolean = False) As String
    ' If(condición, valorSi, valorNo) elige el sufijo en una línea
    Dim marca = If(urgente, "!", "")
    Return $"{nombre.Trim()}{marca}"
End Function

Public Sub Limitar(ByRef valor As Integer, incremento As Integer, Optional tope As Integer = 100)
    ' Return sin valor sale del Sub inmediatamente
    If incremento <= 0 Then Return
    valor = Math.Min(valor + incremento, tope)   ' Modifica la variable original
End Sub'''
            },
            {
                "type": "tip",
                "text": "Puedes pasar argumentos por nombre usando `:=` para saltarte otros opcionales, por ejemplo `AplicarBonus(pts, 15, tope:=200)` o `FormatearSaludo(\"Ana\", exclamacion:=True)`."
            }
        ],
        "quiz": {
            "question": "¿Cómo se declara un procedimiento que NO devuelve ningún valor en VB.NET?",
            "options": [
                "Void Nombre()",
                "Sub Nombre()",
                "Function Nombre() As None"
            ],
            "answer": 1,
            "explanation": "En VB.NET, Sub indica procedimiento sin valor de retorno y Function siempre declara un tipo de retorno."
        },
        "task": "Implementa FormatearSaludo (Function con parámetros Optional) y AplicarBonus (Sub con ByRef).",
        "requirements": [
            "FormatearSaludo(nombre As String, Optional saludo As String = \"Hola\", Optional exclamacion As Boolean = False) As String devuelve \"{saludo}, {nombre}\" (o con '!' al final si exclamacion es True).",
            "Sub AplicarBonus(ByRef puntos As Integer, incremento As Integer, Optional tope As Integer = 100): solo suma si incremento > 0 y limita el resultado final a tope."
        ],
        "starter_code": r'''Imports System

Public Module Solucion
    Public Function FormatearSaludo(nombre As String, Optional saludo As String = "Hola", Optional exclamacion As Boolean = False) As String
        Return ""
    End Function

    Public Sub AplicarBonus(ByRef puntos As Integer, incremento As Integer, Optional tope As Integer = 100)
        ' Modifica puntos respetando incremento > 0 y tope
    End Sub

    Public Sub Main()
        Console.WriteLine(FormatearSaludo("Lucía"))
        Console.WriteLine(FormatearSaludo("Lucía", "Bienvenida", True))
        Dim pts = 85
        AplicarBonus(pts, 30)
        Console.WriteLine($"Puntos: {pts}")
    End Sub
End Module
''',
        "hints": [
            "Usa If(exclamacion, \"!\", \"\") al final de la interpolación.",
            "En AplicarBonus: If incremento <= 0 Then Return; puntos = Math.Min(puntos + incremento, tope)."
        ],
        "solution": r'''Imports System

Public Module Solucion
    Public Function FormatearSaludo(nombre As String, Optional saludo As String = "Hola", Optional exclamacion As Boolean = False) As String
        Dim sufijo = If(exclamacion, "!", "")
        Return $"{saludo}, {nombre.Trim()}{sufijo}"
    End Function

    Public Sub AplicarBonus(ByRef puntos As Integer, incremento As Integer, Optional tope As Integer = 100)
        If incremento <= 0 Then Return
        puntos = Math.Min(puntos + incremento, tope)
    End Sub

    Public Sub Main()
        Console.WriteLine(FormatearSaludo("Lucía"))
        Console.WriteLine(FormatearSaludo("Lucía", "Bienvenida", True))
        Dim pts = 85
        AplicarBonus(pts, 30)
        Console.WriteLine($"Puntos: {pts}")
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Check("FormatearSaludo usa valores por defecto", FormatearSaludo("Lucía") = "Hola, Lucía", $"Obtenido '{FormatearSaludo("Lucía")}'")
Check("FormatearSaludo admite saludo y exclamación", FormatearSaludo("Ana", "Buenas", True) = "Buenas, Ana!", $"Obtenido '{FormatearSaludo("Ana", "Buenas", True)}'")
Dim p1 = 85
AplicarBonus(p1, 30)
Check("AplicarBonus modifica ByRef y respeta el tope 100", p1 = 100, $"Obtenido {p1}")
Dim p2 = 40
AplicarBonus(p2, -10)
AplicarBonus(p2, 15, tope:=200)
Check("Ignora incrementos negativos y acepta tope personalizado", p2 = 55, $"Obtenido {p2}")
'''
    },
    {
        "id": "vb-06-try-catch",
        "index": 6,
        "module": "Bucles y procedimientos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Excepciones Try/Catch y validaciones",
        "summary": "Lanza excepciones claras con Throw New y captura fallos concretos con Catch ex As ... When.",
        "theory": [
            {
                "type": "p",
                "text": "Cuando una función recibe un dato inválido (como una edad negativa), lo correcto es avisar de inmediato lanzando una excepción con `Throw New ...` (por ejemplo `ArgumentOutOfRangeException` si un número se sale del rango permitido o `ArgumentException` si un argumento no cumple una regla)."
            },
            {
                "type": "p",
                "text": "Para manejar errores previstos sin que el programa se cierre, envuelve el código en `Try ... Catch ... Finally ... End Try`: captura siempre la excepción más concreta posible y usa `Finally` para acciones que deben ejecutarse siempre, haya error o no."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Throw New ArgumentOutOfRangeException(...)", "Lanza un error indicando que un valor está fuera de rango", "Throw New ArgumentOutOfRangeException(NameOf(edad), \"Inválida\")"],
                    ["NameOf(param)", "Devuelve el nombre exacto de la variable como texto", "NameOf(edad)"],
                    ["Try ... Catch ex As Tipo", "Ejecuta el bloque y atrapa solo el tipo de error indicado", "Catch ex As FormatException"],
                    ["Finally", "Bloque que se ejecuta siempre al salir del Try", "Cerrar registros o limpiar estado"],
                    ["Math.Round(x, 2)", "Redondea un Double a 2 decimales", "Math.Round(a / b, 2)"],
                ]
            },
            {
                "type": "code",
                "label": "Validar entradas y capturar excepciones",
                "code": r'''If precio < 0D Then
    ' NameOf(precio) devuelve "precio" y se mantiene sincronizado si renombras el parámetro
    Throw New ArgumentOutOfRangeException(NameOf(precio), "No puede ser negativo.")
End If

Try
    Dim n = Integer.Parse(texto)
    Return n
Catch ex As FormatException
    ' Solo entra aquí si el texto no era un número válido
    Return 0
Finally
    ' Se ejecuta siempre, tanto si hubo excepción como si no
    Console.WriteLine("Intento finalizado")
End Try'''
            },
            {
                "type": "warn",
                "text": "En .NET, dividir un `Double` entre `0.0` NO lanza `DivideByZeroException`: devuelve `Infinity` (o `NaN`). Por eso, al dividir `Double`, comprueba antes `If b = 0.0 Then Return 0.0`."
            }
        ],
        "quiz": {
            "question": "¿Cuándo se ejecuta el bloque Finally de un Try/Catch/Finally?",
            "options": [
                "Solo cuando ocurre una excepción",
                "Solo cuando NO ocurre ninguna excepción",
                "Siempre, haya o no excepción"
            ],
            "answer": 2,
            "explanation": "Finally se ejecuta siempre al salir del bloque Try, ideal para liberar recursos o cerrar registros."
        },
        "task": "Implementa ValidarEdad(edad As Integer) As String y DividirSeguro(a As Double, b As Double) As Double.",
        "requirements": [
            "ValidarEdad(edad): si edad < 0 o edad > 120 lanza ArgumentOutOfRangeException; si edad >= 18 devuelve \"Mayor\"; si no \"Menor\".",
            "DividirSeguro(a, b): si b = 0.0 devuelve 0.0; en otro caso devuelve Math.Round(a / b, 2)."
        ],
        "starter_code": r'''Imports System

Public Module Solucion
    Public Function ValidarEdad(edad As Integer) As String
        Return ""
    End Function

    Public Function DividirSeguro(a As Double, b As Double) As Double
        Return 0.0
    End Function

    Public Sub Main()
        Console.WriteLine(ValidarEdad(22))
        Console.WriteLine(DividirSeguro(10, 3))
        Console.WriteLine(DividirSeguro(10, 0))
    End Sub
End Module
''',
        "hints": [
            "Usa If edad < 0 OrElse edad > 120 Then Throw New ArgumentOutOfRangeException(NameOf(edad), \"Edad inválida\").",
            "Recuerda que en .NET dividir Double entre 0.0 da Infinity (no lanza DivideByZeroException), así que compruébalo con If b = 0.0 Then Return 0.0."
        ],
        "solution": r'''Imports System

Public Module Solucion
    Public Function ValidarEdad(edad As Integer) As String
        If edad < 0 OrElse edad > 120 Then
            Throw New ArgumentOutOfRangeException(NameOf(edad), "La edad debe estar entre 0 y 120.")
        End If
        Return If(edad >= 18, "Mayor", "Menor")
    End Function

    Public Function DividirSeguro(a As Double, b As Double) As Double
        If b = 0.0 Then Return 0.0
        Return Math.Round(a / b, 2)
    End Function

    Public Sub Main()
        Console.WriteLine(ValidarEdad(22))
        Console.WriteLine(DividirSeguro(10, 3))
        Console.WriteLine(DividirSeguro(10, 0))
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Check("ValidarEdad(22) = 'Mayor' y ValidarEdad(12) = 'Menor'", ValidarEdad(22) = "Mayor" AndAlso ValidarEdad(12) = "Menor", "Revisa el umbral 18")
Dim lanzo As Boolean = False
Try
    ValidarEdad(-5)
Catch ex As ArgumentOutOfRangeException
    lanzo = True
End Try
Check("ValidarEdad(-5) lanza ArgumentOutOfRangeException", lanzo, "No lanzó ArgumentOutOfRangeException")
Dim lanzoAlto As Boolean = False
Try
    ValidarEdad(130)
Catch ex As ArgumentOutOfRangeException
    lanzoAlto = True
End Try
Check("ValidarEdad(130) lanza ArgumentOutOfRangeException", lanzoAlto, "No lanzó ArgumentOutOfRangeException")
Check("DividirSeguro controla b=0 y redondea a 2 decimales", DividirSeguro(10, 0) = 0.0 AndAlso DividirSeguro(10, 3) = 3.33, $"Obtenido {DividirSeguro(10, 3)}")
'''
    },

    # =========================================================================
    # MÓDULO 3: POO Y LINQ
    # =========================================================================
    {
        "id": "vb-07-clases-propiedades",
        "index": 7,
        "module": "POO y LINQ",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Clases, Property ReadOnly y constructores",
        "summary": "Encapsula estado con propiedades de solo lectura, constructor Sub New y métodos que protegen invariantes.",
        "theory": [
            {
                "type": "p",
                "text": "Una clase (`Public Class ... End Class`) agrupa datos y las operaciones que trabajan con ellos. En Visual Basic, el constructor —el método especial que se ejecuta al crear un objeto con `New`— siempre se llama `Sub New(...)` y es el lugar ideal para validar los datos iniciales."
            },
            {
                "type": "p",
                "text": "Para proteger el estado interno, expón los datos con `ReadOnly Property`: si es autoimplementada (`Public ReadOnly Property Titular As String`), solo se asigna en `Sub New`; si necesita cambiar mediante métodos de la propia clase, guárdala en un campo privado (`Private _saldo As Decimal`) y devuélvela desde un bloque `Get`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Public Class Nombre", "Define un nuevo tipo de objeto", "Public Class CuentaBancaria"],
                    ["Private _campo As Tipo", "Dato interno solo accesible dentro de la clase", "Private _saldo As Decimal"],
                    ["Public ReadOnly Property", "Propiedad que se puede leer fuera, pero no reasignar", "Public ReadOnly Property Titular As String"],
                    ["Public Sub New(...)", "Constructor que inicializa y valida el objeto", "Public Sub New(titular As String)"],
                    ["Me.Propiedad", "Se refiere al objeto actual para distinguir de parámetros", "Me.Titular = titular.Trim()"],
                    ["Dim x As New Clase(...)", "Crea una instancia llamando a Sub New", "Dim c As New CuentaBancaria(\"Elena\", 100D)"],
                ]
            },
            {
                "type": "code",
                "label": "Clase con validación en Sub New y estado encapsulado",
                "code": r'''Public Class Contador
    Private _valor As Integer                     ' Solo la clase puede modificar _valor
    Public ReadOnly Property Nombre As String     ' Solo se asigna una vez en Sub New

    Public ReadOnly Property Valor As Integer     ' Lectura pública del campo privado
        Get
            Return _valor
        End Get
    End Property

    Public Sub New(nombre As String, Optional inicial As Integer = 0)
        If String.IsNullOrWhiteSpace(nombre) Then
            Throw New ArgumentException("Nombre obligatorio.", NameOf(nombre))
        End If
        Me.Nombre = nombre.Trim()                 ' Me distingue la propiedad del parámetro
        _valor = inicial
    End Sub

    Public Sub Sumar()
        _valor += 1
    End Sub
End Class'''
            },
            {
                "type": "tip",
                "text": "La palabra clave `Me` apunta siempre a la instancia actual de la clase. Úsala cuando un parámetro del constructor tenga el mismo nombre que una propiedad (como `Me.Titular = titular`)."
            }
        ],
        "quiz": {
            "question": "¿Cómo se declara un constructor de clase en Visual Basic .NET?",
            "options": [
                "Con el mismo nombre que la clase",
                "Public Sub New(...)",
                "Public Function Init(...)"
            ],
            "answer": 1,
            "explanation": "Todos los constructores en Visual Basic se llaman Sub New."
        },
        "task": "Completa la clase Public Class CuentaBancaria con encapsulación de saldo y operaciones Depositar / Retirar.",
        "requirements": [
            "Constructor Public Sub New(titular As String, Optional saldoInicial As Decimal = 0D): lanza ArgumentException si titular está vacío o saldoInicial < 0D.",
            "Propiedades de solo lectura Titular As String y Saldo As Decimal.",
            "Depositar(cantidad As Decimal): si cantidad <= 0D lanza ArgumentOutOfRangeException; si no suma al saldo.",
            "Retirar(cantidad As Decimal) As Boolean: devuelve False si cantidad <= 0D o supera el saldo; en caso contrario descuenta y devuelve True."
        ],
        "starter_code": r'''Imports System

Public Class CuentaBancaria
    Private _saldo As Decimal

    Public ReadOnly Property Titular As String

    Public ReadOnly Property Saldo As Decimal
        Get
            Return _saldo
        End Get
    End Property

    Public Sub New(titular As String, Optional saldoInicial As Decimal = 0D)
        Me.Titular = titular
        _saldo = saldoInicial
    End Sub

    Public Sub Depositar(cantidad As Decimal)
        ' Valida cantidad > 0D y suma a _saldo
    End Sub

    Public Function Retirar(cantidad As Decimal) As Boolean
        Return False
    End Function
End Class

Public Module Solucion
    Public Sub Main()
        Dim c As New CuentaBancaria("Elena", 100D)
        c.Depositar(50D)
        Console.WriteLine($"{c.Titular}: {c.Saldo} EUR | retiro 200 -> {c.Retirar(200D)}")
    End Sub
End Module
''',
        "hints": [
            "Valida en Sub New con String.IsNullOrWhiteSpace(titular) y saldoInicial < 0D lanzando ArgumentException.",
            "En Retirar: If cantidad <= 0D OrElse cantidad > _saldo Then Return False; _saldo -= cantidad; Return True."
        ],
        "solution": r'''Imports System

Public Class CuentaBancaria
    Private _saldo As Decimal

    Public ReadOnly Property Titular As String

    Public ReadOnly Property Saldo As Decimal
        Get
            Return _saldo
        End Get
    End Property

    Public Sub New(titular As String, Optional saldoInicial As Decimal = 0D)
        If String.IsNullOrWhiteSpace(titular) Then
            Throw New ArgumentException("El titular es obligatorio.", NameOf(titular))
        End If
        If saldoInicial < 0D Then
            Throw New ArgumentException("El saldo inicial no puede ser negativo.", NameOf(saldoInicial))
        End If
        Me.Titular = titular.Trim()
        _saldo = saldoInicial
    End Sub

    Public Sub Depositar(cantidad As Decimal)
        If cantidad <= 0D Then
            Throw New ArgumentOutOfRangeException(NameOf(cantidad), "Debe ser mayor que cero.")
        End If
        _saldo += cantidad
    End Sub

    Public Function Retirar(cantidad As Decimal) As Boolean
        If cantidad <= 0D OrElse cantidad > _saldo Then Return False
        _saldo -= cantidad
        Return True
    End Function
End Class

Public Module Solucion
    Public Sub Main()
        Dim c As New CuentaBancaria("Elena", 100D)
        c.Depositar(50D)
        Console.WriteLine($"{c.Titular}: {c.Saldo} EUR | retiro 200 -> {c.Retirar(200D)}")
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Dim c As New CuentaBancaria("Elena", 100D)
c.Depositar(50D)
Check("Depositar suma correctamente al saldo (150D)", c.Saldo = 150D AndAlso c.Titular = "Elena", $"Saldo={c.Saldo}")
Check("Retirar rechaza si supera saldo o <= 0", Not c.Retirar(200D) AndAlso Not c.Retirar(-5D) AndAlso c.Saldo = 150D, $"Saldo={c.Saldo}")
Check("Retirar descuenta y devuelve True cuando hay fondos", c.Retirar(40D) AndAlso c.Saldo = 110D, $"Saldo={c.Saldo}")
Dim badInit As Boolean = False
Try
    Dim x As New CuentaBancaria("  ", 10D)
Catch ex As ArgumentException
    badInit = True
End Try
Dim badDep As Boolean = False
Try
    c.Depositar(0D)
Catch ex As ArgumentOutOfRangeException
    badDep = True
End Try
Check("Valida titular vacío y depósito <= 0 con excepciones", badInit AndAlso badDep, $"badInit={badInit}, badDep={badDep}")
'''
    },
    {
        "id": "vb-08-colecciones-diccionario",
        "index": 8,
        "module": "POO y LINQ",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "List(Of T) y Dictionary(Of K, V)",
        "summary": "Domina las colecciones genéricas de .NET en VB usando la sintaxis `(Of T)` y conteo con diccionarios.",
        "theory": [
            {
                "type": "p",
                "text": "En Visual Basic las colecciones genéricas se escriben con paréntesis y la palabra clave `Of`: `List(Of String)` para una lista ordenada que crece sola y `Dictionary(Of String, Integer)` para pares clave-valor. Para leer o escribir un elemento también se usan paréntesis: `lista(0)` o `mapa(\"vb\") = 3`."
            },
            {
                "type": "p",
                "text": "Al recorrer un diccionario con `For Each kv In mapa`, cada elemento tiene `kv.Key` (clave) y `kv.Value` (valor). Si necesitas buscar el elemento ganador u ordenar entradas, puedes usar los métodos de `System.Linq` junto con pequeñas funciones anónimas (`Function(kv) kv.Value`)."
            },
            {
                "type": "table",
                "headers": ["Sintaxis / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["List(Of T)", "Lista dinámica de elementos de tipo T", "Dim nombres As New List(Of String)()"],
                    ["Dictionary(Of K, V)", "Mapa que asocia claves únicas K con valores V", "New Dictionary(Of String, Integer)(StringComparer.Ordinal)"],
                    ["mapa.TryGetValue(k, val)", "Busca la clave k en un solo paso y guarda su valor en val", "mapa.TryGetValue(clave, actual)"],
                    ["mapa(k) = nuevoValor", "Inserta la clave k si no existe o actualiza su valor", "mapa(clave) = actual + 1"],
                    ["Function(x) expr", "Función corta en línea (lambda) para indicar por qué campo ordenar", "Function(kv) kv.Value"],
                    [".OrderByDescending(...).ThenBy(...)", "Ordena de mayor a menor y desempata por un segundo criterio", "mapa.OrderByDescending(Function(kv) kv.Value).ThenBy(Function(kv) kv.Key, StringComparer.Ordinal).First().Key"],
                ]
            },
            {
                "type": "code",
                "label": "Contar con Dictionary y ordenar con lambdas",
                "code": r'''Dim conteo As New Dictionary(Of String, Integer)(StringComparer.Ordinal)

For Each tag In {"VB", "SQL", " vb "}
    Dim clave = tag.Trim().ToLowerInvariant()
    Dim actual As Integer = 0
    conteo.TryGetValue(clave, actual)    ' Si no existe, actual sigue valiendo 0
    conteo(clave) = actual + 1
Next

' Mayor frecuencia primero; si hay empate, orden alfabético por clave
Dim top = conteo.OrderByDescending(Function(kv) kv.Value).
                 ThenBy(Function(kv) kv.Key, StringComparer.Ordinal).
                 First().Key'''
            },
            {
                "type": "tip",
                "text": "`TryGetValue` busca la clave una sola vez (evita hacer `ContainsKey` y luego volver a buscar con `mapa(clave)`). Antes de llamar a `.First()`, comprueba siempre `If mapa Is Nothing OrElse mapa.Count = 0 Then Return \"\"`."
            }
        ],
        "quiz": {
            "question": "¿Cómo se declara una lista genérica de enteros en VB.NET?",
            "options": [
                "List<Integer>",
                "List(Of Integer)",
                "List[Integer]"
            ],
            "answer": 1,
            "explanation": "VB.NET usa paréntesis y la palabra clave `Of` para argumentos genéricos."
        },
        "task": "Implementa ContarFrecuencias(palabras) y PalabraMasFrecuente(mapa).",
        "requirements": [
            "ContarFrecuencias(palabras As IEnumerable(Of String)) As Dictionary(Of String, Integer): ignora nulos/vacíos, normaliza con Trim().ToLowerInvariant() y cuenta apariciones.",
            "PalabraMasFrecuente(mapa As Dictionary(Of String, Integer)) As String: devuelve la clave con mayor frecuencia (si hay empate, la primera alfabéticamente); si está vacío devuelve \"\"."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic
Imports System.Linq

Public Module Solucion
    Public Function ContarFrecuencias(palabras As IEnumerable(Of String)) As Dictionary(Of String, Integer)
        Return New Dictionary(Of String, Integer)()
    End Function

    Public Function PalabraMasFrecuente(mapa As Dictionary(Of String, Integer)) As String
        Return ""
    End Function

    Public Sub Main()
        Dim freq = ContarFrecuencias({"VB", "sql", " vb ", "linq", "SQL", "vb"})
        For Each kv In freq
            Console.WriteLine($"{kv.Key}: {kv.Value}")
        Next
        Console.WriteLine($"Top: {PalabraMasFrecuente(freq)}")
    End Sub
End Module
''',
        "hints": [
            "Usa TryGetValue(clave, actual) y luego mapa(clave) = actual + 1.",
            "Para PalabraMasFrecuente puedes ordenar con mapa.OrderByDescending(Function(kv) kv.Value).ThenBy(Function(kv) kv.Key, StringComparer.Ordinal).First().Key."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic
Imports System.Linq

Public Module Solucion
    Public Function ContarFrecuencias(palabras As IEnumerable(Of String)) As Dictionary(Of String, Integer)
        Dim mapa As New Dictionary(Of String, Integer)(StringComparer.Ordinal)
        If palabras Is Nothing Then Return mapa
        For Each p In palabras
            If String.IsNullOrWhiteSpace(p) Then Continue For
            Dim k = p.Trim().ToLowerInvariant()
            Dim actual As Integer = 0
            mapa.TryGetValue(k, actual)
            mapa(k) = actual + 1
        Next
        Return mapa
    End Function

    Public Function PalabraMasFrecuente(mapa As Dictionary(Of String, Integer)) As String
        If mapa Is Nothing OrElse mapa.Count = 0 Then Return ""
        Return mapa.OrderByDescending(Function(kv) kv.Value).
                    ThenBy(Function(kv) kv.Key, StringComparer.Ordinal).
                    First().Key
    End Function

    Public Sub Main()
        Dim freq = ContarFrecuencias({"VB", "sql", " vb ", "linq", "SQL", "vb"})
        For Each kv In freq
            Console.WriteLine($"{kv.Key}: {kv.Value}")
        Next
        Console.WriteLine($"Top: {PalabraMasFrecuente(freq)}")
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Dim f = ContarFrecuencias(New String() {"VB", "sql", " vb ", Nothing, " ", "SQL", "vb"})
Check("ContarFrecuencias normaliza y cuenta correctamente", f.Count = 2 AndAlso f("vb") = 3 AndAlso f("sql") = 2, $"Count={f.Count}")
Check("PalabraMasFrecuente devuelve la de mayor frecuencia", PalabraMasFrecuente(f) = "vb", $"Obtenido '{PalabraMasFrecuente(f)}'")
Dim empate = New Dictionary(Of String, Integer) From {{"zeta", 2}, {"alfa", 2}, {"beta", 1}}
Check("Desempata alfabéticamente y maneja vacío", PalabraMasFrecuente(empate) = "alfa" AndAlso PalabraMasFrecuente(New Dictionary(Of String, Integer)()) = "", $"Obtenido '{PalabraMasFrecuente(empate)}'")
'''
    },
    {
        "id": "vb-09-linq-query",
        "index": 9,
        "module": "POO y LINQ",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Consultas LINQ nativas de Visual Basic",
        "summary": "Filtra, ordena y agrupa objetos en memoria con la sintaxis SQL integrada From ... Where ... Group By.",
        "theory": [
            {
                "type": "p",
                "text": "Visual Basic integra **LINQ** directamente en el lenguaje con una sintaxis muy parecida a SQL: `From ... Where ... Order By ... Select ...`. Permite filtrar, ordenar y agrupar listas de objetos en memoria sin escribir bucles manuales."
            },
            {
                "type": "p",
                "text": "Las consultas LINQ usan **ejecución diferida**: no calculan el resultado hasta que las recorres o las materializas con `.ToList()` o `.ToDictionary(...)`. Además, en VB puedes agregar totales directamente dentro de `Group ... By ... Into Suma = Sum(...)`."
            },
            {
                "type": "table",
                "headers": ["Cláusula / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["From p In coleccion", "Define la variable p para recorrer la colección", "From p In pedidos"],
                    ["Where condicion", "Filtra solo los elementos que cumplen la condición", "Where p.Pagado AndAlso p.Total >= 50D"],
                    ["Order By campo Descending", "Ordena de mayor a menor (sin Descending es ascendente)", "Order By p.Total Descending"],
                    ["Select expr", "Elige qué campo o proyección devolver", "Select p.Cliente"],
                    ["Group p By k = ... Into ...", "Agrupa por clave y calcula agregados como Sum o Count", "Group p By cli = p.Cliente Into Suma = Sum(p.Total)"],
                    [".Distinct() / .ToList()", "Elimina duplicados y convierte la consulta en List(Of T)", "(From ... Select p.Cliente).Distinct().ToList()"],
                    [".ToDictionary(fClave, fValor)", "Materializa la consulta en un Dictionary(Of K, V)", "q.ToDictionary(Function(x) x.cli, Function(x) x.Suma)"],
                ]
            },
            {
                "type": "code",
                "label": "Filtrar, quitar duplicados y agrupar con LINQ en VB",
                "code": r'''' Filtrar pagados >= 50, ordenar de mayor a menor, quitar duplicados y pasar a List
Dim vip = (From p In pedidos
           Where p.Pagado AndAlso p.Total >= 50D
           Order By p.Total Descending
           Select p.Cliente).Distinct().ToList()

' Agrupar pedidos pagados por cliente y sumar su importe
Dim porCliente = From p In pedidos
                 Where p.Pagado
                 Group p By cli = p.Cliente Into Suma = Sum(p.Total)
                 Select cli, Suma

' Convertir el resultado agrupado en Dictionary(Of String, Decimal)
Dim totales = porCliente.ToDictionary(Function(x) x.cli, Function(x) x.Suma)'''
            },
            {
                "type": "tip",
                "text": "Cuando encadenas un método como `.Distinct()` o `.ToList()` después de una consulta `From ... Select`, envuelve la consulta entre paréntesis: `(From ... Select ...).Distinct().ToList()`."
            }
        ],
        "quiz": {
            "question": "¿Qué hace `.ToList()` al final de una consulta LINQ?",
            "options": [
                "Ordena los elementos alfabéticamente",
                "Materializa la consulta diferida en una List(Of T) en memoria",
                "Elimina duplicados automáticamente"
            ],
            "answer": 1,
            "explanation": "LINQ usa ejecución diferida; llamar a ToList() o ToDictionary() ejecuta la consulta y guarda el resultado."
        },
        "task": "Con la clase Pedido dada, implementa ClientesPagadosTop(pedidos, minimo) y TotalPagadoPorCliente(pedidos) usando LINQ.",
        "requirements": [
            "ClientesPagadosTop(pedidos, minimo): devuelve List(Of String) con los clientes de pedidos Pagado=True y Total >= minimo, ordenados por Total descendente y sin duplicados (.Distinct()).",
            "TotalPagadoPorCliente(pedidos): devuelve Dictionary(Of String, Decimal) sumando solo los pedidos con Pagado=True agrupados por Cliente."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic
Imports System.Linq

Public Class Pedido
    Public Property Id As Integer
    Public Property Cliente As String
    Public Property Total As Decimal
    Public Property Pagado As Boolean
End Class

Public Module Solucion
    Public Function ClientesPagadosTop(pedidos As IEnumerable(Of Pedido), minimo As Decimal) As List(Of String)
        Return New List(Of String)()
    End Function

    Public Function TotalPagadoPorCliente(pedidos As IEnumerable(Of Pedido)) As Dictionary(Of String, Decimal)
        Return New Dictionary(Of String, Decimal)()
    End Function

    Public Sub Main()
        Dim datos = New List(Of Pedido) From {
            New Pedido With {.Id = 1, .Cliente = "Ana", .Total = 80D, .Pagado = True},
            New Pedido With {.Id = 2, .Cliente = "Luis", .Total = 120D, .Pagado = False},
            New Pedido With {.Id = 3, .Cliente = "Marta", .Total = 150D, .Pagado = True},
            New Pedido With {.Id = 4, .Cliente = "Ana", .Total = 45D, .Pagado = True}
        }
        Console.WriteLine(String.Join(", ", ClientesPagadosTop(datos, 50D)))
        For Each kv In TotalPagadoPorCliente(datos)
            Console.WriteLine($"{kv.Key}: {kv.Value} EUR")
        Next
    End Sub
End Module
''',
        "hints": [
            "En ClientesPagadosTop: (From p In pedidos Where p.Pagado AndAlso p.Total >= minimo Order By p.Total Descending Select p.Cliente).Distinct().ToList().",
            "En TotalPagadoPorCliente: agrupa los pedidos pagados con Group p By cli = p.Cliente Into suma = Sum(p.Total) y convierte con .ToDictionary(Function(x) x.cli, Function(x) x.suma)."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic
Imports System.Linq

Public Class Pedido
    Public Property Id As Integer
    Public Property Cliente As String
    Public Property Total As Decimal
    Public Property Pagado As Boolean
End Class

Public Module Solucion
    Public Function ClientesPagadosTop(pedidos As IEnumerable(Of Pedido), minimo As Decimal) As List(Of String)
        Return (From p In pedidos
                Where p.Pagado AndAlso p.Total >= minimo
                Order By p.Total Descending
                Select p.Cliente).Distinct().ToList()
    End Function

    Public Function TotalPagadoPorCliente(pedidos As IEnumerable(Of Pedido)) As Dictionary(Of String, Decimal)
        Dim q = From p In pedidos
                Where p.Pagado
                Group p By cli = p.Cliente Into Suma = Sum(p.Total)
                Select cli, Suma
        Return q.ToDictionary(Function(x) x.cli, Function(x) x.Suma)
    End Function

    Public Sub Main()
        Dim datos = New List(Of Pedido) From {
            New Pedido With {.Id = 1, .Cliente = "Ana", .Total = 80D, .Pagado = True},
            New Pedido With {.Id = 2, .Cliente = "Luis", .Total = 120D, .Pagado = False},
            New Pedido With {.Id = 3, .Cliente = "Marta", .Total = 150D, .Pagado = True},
            New Pedido With {.Id = 4, .Cliente = "Ana", .Total = 45D, .Pagado = True}
        }
        Console.WriteLine(String.Join(", ", ClientesPagadosTop(datos, 50D)))
        For Each kv In TotalPagadoPorCliente(datos)
            Console.WriteLine($"{kv.Key}: {kv.Value} EUR")
        Next
    End Sub
End Module
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
Dim datos = New List(Of Pedido) From {
    New Pedido With {.Id = 1, .Cliente = "Ana", .Total = 80D, .Pagado = True},
    New Pedido With {.Id = 2, .Cliente = "Luis", .Total = 200D, .Pagado = False},
    New Pedido With {.Id = 3, .Cliente = "Marta", .Total = 150D, .Pagado = True},
    New Pedido With {.Id = 4, .Cliente = "Marta", .Total = 60D, .Pagado = True},
    New Pedido With {.Id = 5, .Cliente = "Ana", .Total = 45D, .Pagado = True}
}
Dim top = ClientesPagadosTop(datos, 50D)
Check("ClientesPagadosTop filtra, ordena descendente y elimina duplicados", top.SequenceEqual({"Marta", "Ana"}), $"Obtenido: {String.Join(", ", top)}")
Dim tot = TotalPagadoPorCliente(datos)
Check("TotalPagadoPorCliente agrupa solo pagados", tot.Count = 2 AndAlso tot("Marta") = 210D AndAlso tot("Ana") = 125D AndAlso Not tot.ContainsKey("Luis"), $"Count={tot.Count}")
Check("Maneja lista vacía sin errores", ClientesPagadosTop(New List(Of Pedido)(), 10D).Count = 0 AndAlso TotalPagadoPorCliente(New List(Of Pedido)()).Count = 0, "Falló con lista vacía")
'''
    },

    # =========================================================================
    # MÓDULO 4: ARCHIVOS Y JSON
    # =========================================================================
    {
        "id": "vb-10-archivos-using",
        "index": 10,
        "module": "Archivos y JSON",
        "level": "Práctico",
        "duration": "7 min",
        "title": "Leer y escribir archivos UTF-8 con Using",
        "summary": "Abre y cierra streams de disco automáticamente con Using ... End Using y System.IO.",
        "theory": [
            {
                "type": "p",
                "text": "Cuando abres un archivo o una conexión a base de datos, el sistema operativo reserva un recurso que debes cerrar al terminar. En Visual Basic el bloque `Using ... End Using` garantiza que el recurso se cierra automáticamente al salir, incluso si ocurre una excepción a mitad."
            },
            {
                "type": "p",
                "text": "Para leer texto línea a línea sin cargar todo el archivo en memoria usa `File.ReadLines(ruta, Encoding.UTF8)` (comprobando antes `File.Exists(ruta)`). Para añadir líneas al final de un archivo sin borrar lo anterior, abre un `StreamWriter` con `append:=True` y `New UTF8Encoding(False)`."
            },
            {
                "type": "table",
                "headers": ["Clase / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Using r As New ... End Using", "Abre un recurso y lo cierra automáticamente al salir", "Using sw As New StreamWriter(...)"],
                    ["File.Exists(ruta)", "Comprueba si el archivo existe antes de leerlo", "If Not File.Exists(ruta) Then Return 0"],
                    ["File.ReadLines(ruta, Encoding.UTF8)", "Lee un archivo UTF-8 línea a línea bajo demanda", "For Each linea In File.ReadLines(ruta, Encoding.UTF8)"],
                    ["StreamWriter(ruta, append:=True, ...)", "Añade texto al final del archivo sin sobrescribirlo", "New StreamWriter(ruta, append:=True, encoding:=New UTF8Encoding(False))"],
                    ["New UTF8Encoding(False)", "Codificación UTF-8 sin marca BOM (máxima compatibilidad)", "encoding:=New UTF8Encoding(False)"],
                    ["s.StartsWith(prefijo)", "Comprueba si un texto empieza por un carácter o prefijo", "t.StartsWith(\"#\") OrElse t.StartsWith(\"'\")"],
                ]
            },
            {
                "type": "code",
                "label": "Leer líneas UTF-8 y añadir eventos con Using",
                "code": r'''If File.Exists("tareas.txt") Then
    ' ReadLines recorre línea a línea sin cargar el archivo entero en RAM
    For Each linea In File.ReadLines("tareas.txt", Encoding.UTF8)
        Dim t = linea.Trim()
        If String.IsNullOrEmpty(t) OrElse t.StartsWith("#") Then Continue For
        Console.WriteLine(t)
    Next
End If

' append:=True añade al final; UTF8Encoding(False) evita la marca BOM
Using sw As New StreamWriter("auditoria.log", append:=True, encoding:=New UTF8Encoding(False))
    sw.WriteLine("[INFO] Proceso completado")
End Using'''
            },
            {
                "type": "tip",
                "text": "El BOM (Byte Order Mark) son 3 bytes invisibles al inicio del archivo que algunas herramientas no esperan. Pasar `False` en `New UTF8Encoding(False)` escribe UTF-8 limpio y compatible con cualquier sistema."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene usar `New UTF8Encoding(False)` al escribir archivos de texto/JSON?",
            "options": [
                "Comprime el archivo en ZIP",
                "Escribe UTF-8 sin marca BOM, compatible con todas las herramientas",
                "Ignora tildes y la letra ñ"
            ],
            "answer": 1,
            "explanation": "Evitar el BOM (Byte Order Mark) previene problemas al leer archivos desde parsers o scripts multiplataforma."
        },
        "task": "Implementa ContarTareasValidas(ruta) leyendo tareas.txt y RegistrarEvento(ruta, nivel, mensaje) añadiendo una línea al final.",
        "requirements": [
            "ContarTareasValidas(ruta As String) As Integer: si el archivo no existe devuelve 0; cuenta líneas no vacías que NO empiecen por '#' ni \"'\" (tras Trim()).",
            "RegistrarEvento(ruta As String, nivel As String, mensaje As String): añade (append) una línea \"[{NIVEL}] {mensaje}\" en UTF-8 sin borrar las anteriores."
        ],
        "starter_code": r'''Imports System
Imports System.IO
Imports System.Text

Public Module Solucion
    Public Function ContarTareasValidas(ruta As String) As Integer
        Return 0
    End Function

    Public Sub RegistrarEvento(ruta As String, nivel As String, mensaje As String)
        ' Usa StreamWriter con append:=True dentro de Using
    End Sub

    Public Sub Main()
        Console.WriteLine($"Tareas activas: {ContarTareasValidas("tareas.txt")}")
        RegistrarEvento("auditoria.log", "info", "Revisión completada")
    End Sub
End Module
''',
        "hints": [
            "Comprueba File.Exists(ruta). Para cada línea de File.ReadLines(ruta, Encoding.UTF8), haz Dim t = linea.Trim() y descarta si String.IsNullOrEmpty(t) OrElse t.StartsWith(\"#\") OrElse t.StartsWith(\"'\").",
            "Con Using sw As New StreamWriter(ruta, True, New UTF8Encoding(False)) escribe sw.WriteLine($\"[{nivel.Trim().ToUpperInvariant()}] {mensaje.Trim()}\")."
        ],
        "solution": r'''Imports System
Imports System.IO
Imports System.Text

Public Module Solucion
    Public Function ContarTareasValidas(ruta As String) As Integer
        If Not File.Exists(ruta) Then Return 0
        Dim total As Integer = 0
        For Each linea In File.ReadLines(ruta, Encoding.UTF8)
            Dim t = linea.Trim()
            If String.IsNullOrEmpty(t) OrElse t.StartsWith("#") OrElse t.StartsWith("'") Then Continue For
            total += 1
        Next
        Return total
    End Function

    Public Sub RegistrarEvento(ruta As String, nivel As String, mensaje As String)
        Using sw As New StreamWriter(ruta, append:=True, encoding:=New UTF8Encoding(False))
            sw.WriteLine($"[{nivel.Trim().ToUpperInvariant()}] {mensaje.Trim()}")
        End Using
    End Sub

    Public Sub Main()
        Console.WriteLine($"Tareas activas: {ContarTareasValidas("tareas.txt")}")
        RegistrarEvento("auditoria.log", "info", "Revisión completada")
    End Sub
End Module
''',
        "sandbox_files": {
            "tareas.txt": "# Lista del sprint\nRevisar facturas\n' Comentario VB\n\nActualizar SQLite\nProbar API local\n"
        },
        "api_endpoints": [],
        "tests_code": r'''
Check("ContarTareasValidas('tareas.txt') = 3 (ignora vacías y comentarios)", ContarTareasValidas("tareas.txt") = 3, $"Obtenido {ContarTareasValidas("tareas.txt")}")
Check("Devuelve 0 si el archivo no existe", ContarTareasValidas("no_existe.txt") = 0, "Debe devolver 0 sin excepción")
RegistrarEvento("vb_log_test.txt", "info", "Inicio")
RegistrarEvento("vb_log_test.txt", "warn", "Disco al 80%")
Dim lineas = File.ReadAllLines("vb_log_test.txt", Encoding.UTF8)
Check("RegistrarEvento añade líneas sin sobrescribir", lineas.SequenceEqual({"[INFO] Inicio", "[WARN] Disco al 80%"}), $"Obtenido: {String.Join(" | ", lineas)}")
'''
    },
    {
        "id": "vb-11-csv-resumen",
        "index": 11,
        "module": "Archivos y JSON",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Procesar CSV y generar informe en disco",
        "summary": "Parsea ventas.csv ignorando filas corruptas con CultureInfo.InvariantCulture y persiste resumen.txt.",
        "theory": [
            {
                "type": "p",
                "text": "Un archivo CSV guarda datos en filas separadas por comas y suele tener una primera línea de cabecera que puedes saltar con `.Skip(1)`. Al procesar filas reales conviene validar siempre que la línea no esté vacía, tenga suficientes columnas y sus números se puedan parsear sin errores."
            },
            {
                "type": "p",
                "text": "Cuando un CSV trae decimales con punto (`12.50`), pasa siempre `NumberStyles.Number` y `CultureInfo.InvariantCulture` a `Decimal.TryParse`. Si usas la configuración regional de un sistema en español (donde la coma es decimal), `12.50` podría interpretarse mal como `1250`."
            },
            {
                "type": "table",
                "headers": ["Método / sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    [".Skip(1)", "Salta la primera línea (la cabecera del CSV)", "File.ReadLines(ruta, Encoding.UTF8).Skip(1)"],
                    ["linea.Split(\",\"c)", "Divide la fila por comas usando el literal Char ','", "Dim cols = linea.Split(\",\"c)"],
                    ["Decimal.TryParse(s, NumberStyles.Number, CultureInfo.InvariantCulture, v)", "Convierte decimales con punto de forma segura", "Decimal.TryParse(cols(1).Trim(), NumberStyles.Number, CultureInfo.InvariantCulture, precio)"],
                    ["Integer.TryParse(s, NumberStyles.Integer, CultureInfo.InvariantCulture, v)", "Convierte enteros de forma segura", "Integer.TryParse(cols(2).Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, uds)"],
                    ["File.WriteAllLines(ruta, lineas, enc)", "Crea o sobrescribe un archivo con un array de líneas", "File.WriteAllLines(rutaSalida, salida, New UTF8Encoding(False))"],
                ]
            },
            {
                "type": "code",
                "label": "Saltar cabecera, validar columnas y guardar resumen",
                "code": r'''For Each linea In File.ReadLines("ventas.csv", Encoding.UTF8).Skip(1)
    If String.IsNullOrWhiteSpace(linea) Then Continue For
    Dim cols = linea.Split(","c)                ' ","c es Char, no String
    If cols.Length < 3 Then Continue For

    Dim precio As Decimal
    ' InvariantCulture asegura que el punto '.' sea siempre separador decimal
    If Not Decimal.TryParse(cols(1).Trim(), NumberStyles.Number, CultureInfo.InvariantCulture, precio) Then
        Continue For
    End If
Next

' Guardar varias líneas en UTF-8 sin BOM
File.WriteAllLines("resumen.txt", {"filas=3", "total=137.00"}, New UTF8Encoding(False))'''
            },
            {
                "type": "warn",
                "text": "En VB.NET un carácter individual (`Char`) lleva el sufijo `c`: `\",\"c`. Sin la `c` es un `String` y, con `Option Strict On`, `Split` exige distinguir ambos tipos."
            }
        ],
        "quiz": {
            "question": "¿Por qué se usa `CultureInfo.InvariantCulture` al leer `12.50` de un CSV?",
            "options": [
                "Para convertir automáticamente euros a dólares",
                "Para garantizar que el punto '.' se interprete siempre como separador decimal",
                "Para acelerar la lectura del disco duro"
            ],
            "answer": 1,
            "explanation": "Evita que en un Windows en español (coma decimal) '12.50' se lea como 1250."
        },
        "task": "Implementa ResumirVentasCsv(rutaCsv, rutaSalida) As Decimal ignorando filas corruptas y guardando resumen.txt.",
        "requirements": [
            "Salta la cabecera e ignora filas vacías, con menos de 3 columnas o con precio/unidades inválidos.",
            "Calcula la suma de precio * unidades redondeada a 2 decimales y devuélvela.",
            "Escribe en rutaSalida exactamente dos líneas UTF-8: \"filas={validas}\" y \"total={total}\" (con \"0.00\" e InvariantCulture)."
        ],
        "starter_code": r'''Imports System
Imports System.Globalization
Imports System.IO
Imports System.Linq
Imports System.Text

Public Module Solucion
    Public Function ResumirVentasCsv(rutaCsv As String, rutaSalida As String) As Decimal
        Return 0D
    End Function

    Public Sub Main()
        Dim total = ResumirVentasCsv("ventas.csv", "resumen.txt")
        Console.WriteLine($"Total ventas: {total.ToString("0.00", CultureInfo.InvariantCulture)} EUR")
    End Sub
End Module
''',
        "hints": [
            "Usa File.ReadLines(rutaCsv, Encoding.UTF8).Skip(1) y Divide con linea.Split(\",\"c).",
            "Escribe con File.WriteAllLines(rutaSalida, {$\"filas={validas}\", $\"total={total.ToString(\"0.00\", CultureInfo.InvariantCulture)}\"}, New UTF8Encoding(False))."
        ],
        "solution": r'''Imports System
Imports System.Globalization
Imports System.IO
Imports System.Linq
Imports System.Text

Public Module Solucion
    Public Function ResumirVentasCsv(rutaCsv As String, rutaSalida As String) As Decimal
        Dim validas As Integer = 0
        Dim suma As Decimal = 0D

        For Each linea In File.ReadLines(rutaCsv, Encoding.UTF8).Skip(1)
            If String.IsNullOrWhiteSpace(linea) Then Continue For
            Dim cols = linea.Split(","c)
            If cols.Length < 3 Then Continue For
            Dim precio As Decimal
            Dim uds As Integer
            If Not Decimal.TryParse(cols(1).Trim(), NumberStyles.Number, CultureInfo.InvariantCulture, precio) Then Continue For
            If Not Integer.TryParse(cols(2).Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, uds) Then Continue For
            validas += 1
            suma += precio * uds
        Next

        Dim total = Math.Round(suma, 2, MidpointRounding.AwayFromZero)
        Dim salida = {
            $"filas={validas}",
            $"total={total.ToString("0.00", CultureInfo.InvariantCulture)}"
        }
        File.WriteAllLines(rutaSalida, salida, New UTF8Encoding(False))
        Return total
    End Function

    Public Sub Main()
        Dim total = ResumirVentasCsv("ventas.csv", "resumen.txt")
        Console.WriteLine($"Total ventas: {total.ToString("0.00", CultureInfo.InvariantCulture)} EUR")
    End Sub
End Module
''',
        "sandbox_files": {
            "ventas.csv": "producto,precio,unidades\nCafé,12.50,4\nTaza,9.00,5\nError,N/A,2\nFiltro,4.20,10\n"
        },
        "api_endpoints": [],
        "tests_code": r'''
Dim total = ResumirVentasCsv("ventas.csv", "vb_csv_test.txt")
Check("Calcula el total ignorando la fila corrupta (50 + 45 + 42 = 137.00D)", total = 137.00D, $"Obtenido {total}")
Dim existe = File.Exists("vb_csv_test.txt")
Dim lineas = If(existe, File.ReadAllLines("vb_csv_test.txt", Encoding.UTF8), Array.Empty(Of String)())
Check("Guarda filas=3 y total=137.00 en el archivo de salida", existe AndAlso lineas.SequenceEqual({"filas=3", "total=137.00"}), $"Contenido: {String.Join(" | ", lineas)}")
'''
    },
    {
        "id": "vb-12-json-serializacion",
        "index": 12,
        "module": "Archivos y JSON",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Leer y guardar JSON con System.Text.Json",
        "summary": "Deserializa archivos JSON reales en clases VB y exporta colecciones con WriteIndented y CamelCase.",
        "theory": [
            {
                "type": "p",
                "text": "Con `System.Text.Json` puedes convertir texto JSON en objetos de tus clases VB (**deserializar**) y volver a convertir tus objetos en texto JSON (**serializar**). Como en JSON las claves suelen venir en minúsculas (`\"precio\"`) y en VB las propiedades empiezan en mayúscula (`Precio`), activa `PropertyNameCaseInsensitive = True` al leer."
            },
            {
                "type": "p",
                "text": "Al escribir JSON para humanos o APIs, configura `WriteIndented = True` (añade saltos de línea y sangría) y `PropertyNamingPolicy = JsonNamingPolicy.CamelCase` (convierte `Nombre` en `\"nombre\"`). Para leer o guardar el archivo completo de golpe usa `File.ReadAllText` y `File.WriteAllText`."
            },
            {
                "type": "table",
                "headers": ["Clase / opción", "Qué hace", "Ejemplo"],
                "rows": [
                    ["File.ReadAllText(ruta, Encoding.UTF8)", "Lee todo el contenido del archivo como un único String", "Dim raw = File.ReadAllText(rutaJson, Encoding.UTF8)"],
                    ["JsonSerializer.Deserialize(Of T)(raw, opts)", "Convierte texto JSON en una instancia u lista de tipo T", "JsonSerializer.Deserialize(Of List(Of ProductoDto))(raw, opts)"],
                    ["JsonSerializer.Serialize(obj, opts)", "Convierte un objeto o lista a texto JSON", "JsonSerializer.Serialize(activos, opts)"],
                    ["PropertyNameCaseInsensitive = True", "Ignora mayúsculas/minúsculas al emparejar claves JSON", ".PropertyNameCaseInsensitive = True"],
                    ["WriteIndented / CamelCase", "Formatea con sangría y exporta claves en camelCase", ".PropertyNamingPolicy = JsonNamingPolicy.CamelCase"],
                    ["If(valor, respaldo)", "Si valor es Nothing, devuelve respaldo", "If(items, New List(Of ProductoDto)())"],
                    [".Where(...) / .Sum(...)", "Filtra elementos o suma un cálculo sobre cada objeto", "items.Sum(Function(p) p.Precio * p.Stock)"],
                ]
            },
            {
                "type": "code",
                "label": "Deserializar, filtrar y serializar JSON en disco",
                "code": r'''Dim opts As New JsonSerializerOptions With {
    .PropertyNameCaseInsensitive = True,           ' Acepta "nombre" para la propiedad Nombre
    .WriteIndented = True,                         ' Salida legible con saltos de línea
    .PropertyNamingPolicy = JsonNamingPolicy.CamelCase
}

Dim raw = File.ReadAllText("productos.json", Encoding.UTF8)
' Si el JSON fuera "null", If(...) evita trabajar con Nothing
Dim items = If(JsonSerializer.Deserialize(Of List(Of ProductoDto))(raw, opts), New List(Of ProductoDto)())
Dim activos = items.Where(Function(p) p.Stock > 0).ToList()

Dim json = JsonSerializer.Serialize(activos, opts)
File.WriteAllText("en_stock.json", json, New UTF8Encoding(False))'''
            },
            {
                "type": "tip",
                "text": "Puedes declarar una única instancia `Private ReadOnly _opts As New JsonSerializerOptions With {...}` en el módulo y reutilizarla en todas tus funciones."
            }
        ],
        "quiz": {
            "question": "¿Qué opción de JsonSerializerOptions permite mapear `\"precio\"` a la propiedad `Precio`?",
            "options": [
                "AllowTrailingCommas = True",
                "PropertyNameCaseInsensitive = True",
                "IgnoreReadOnlyFields = True"
            ],
            "answer": 1,
            "explanation": "PropertyNameCaseInsensitive ignora diferencias de mayúsculas/minúsculas al deserializar."
        },
        "task": "Implementa ValorInventarioJson(rutaJson) y ExportarConStock(productos, rutaSalida) usando System.Text.Json.",
        "requirements": [
            "ValorInventarioJson(rutaJson As String) As Decimal: lee productos.json, deserializa en List(Of ProductoDto) y devuelve la suma de Precio * Stock.",
            "ExportarConStock(productos As IEnumerable(Of ProductoDto), rutaSalida As String): filtra Stock > 0 y guarda el JSON indentado en camelCase."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic
Imports System.IO
Imports System.Linq
Imports System.Text
Imports System.Text.Json

Public Class ProductoDto
    Public Property Nombre As String
    Public Property Precio As Decimal
    Public Property Stock As Integer
End Class

Public Module Solucion
    Public Function ValorInventarioJson(rutaJson As String) As Decimal
        Return 0D
    End Function

    Public Sub ExportarConStock(productos As IEnumerable(Of ProductoDto), rutaSalida As String)
        ' Filtra Stock > 0 y serializa en JSON indentado camelCase
    End Sub

    Public Sub Main()
        Console.WriteLine($"Valor inventario: {ValorInventarioJson("productos.json")} EUR")
    End Sub
End Module
''',
        "hints": [
            "Usa JsonSerializer.Deserialize(Of List(Of ProductoDto))(File.ReadAllText(rutaJson, Encoding.UTF8), opts).",
            "En ExportarConStock usa .WriteIndented = True y .PropertyNamingPolicy = JsonNamingPolicy.CamelCase."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic
Imports System.IO
Imports System.Linq
Imports System.Text
Imports System.Text.Json

Public Class ProductoDto
    Public Property Nombre As String
    Public Property Precio As Decimal
    Public Property Stock As Integer
End Class

Public Module Solucion
    Private ReadOnly _opts As New JsonSerializerOptions With {
        .PropertyNameCaseInsensitive = True,
        .WriteIndented = True,
        .PropertyNamingPolicy = JsonNamingPolicy.CamelCase
    }

    Public Function ValorInventarioJson(rutaJson As String) As Decimal
        Dim raw = File.ReadAllText(rutaJson, Encoding.UTF8)
        Dim items = If(JsonSerializer.Deserialize(Of List(Of ProductoDto))(raw, _opts), New List(Of ProductoDto)())
        Return items.Sum(Function(p) p.Precio * p.Stock)
    End Function

    Public Sub ExportarConStock(productos As IEnumerable(Of ProductoDto), rutaSalida As String)
        Dim activos = productos.Where(Function(p) p.Stock > 0).ToList()
        Dim json = JsonSerializer.Serialize(activos, _opts)
        File.WriteAllText(rutaSalida, json, New UTF8Encoding(False))
    End Sub

    Public Sub Main()
        Console.WriteLine($"Valor inventario: {ValorInventarioJson("productos.json")} EUR")
        Dim raw = File.ReadAllText("productos.json", Encoding.UTF8)
        Dim items = JsonSerializer.Deserialize(Of List(Of ProductoDto))(raw, _opts)
        ExportarConStock(items, "en_stock.json")
    End Sub
End Module
''',
        "sandbox_files": {
            "productos.json": '[\n  {"nombre": "Monitor 27", "precio": 220.00, "stock": 3},\n  {"nombre": "Cable USB-C", "precio": 9.50, "stock": 0},\n  {"nombre": "Ratón Pro", "precio": 45.00, "stock": 4}\n]\n'
        },
        "api_endpoints": [],
        "tests_code": r'''
Dim valor = ValorInventarioJson("productos.json")
Check("ValorInventarioJson('productos.json') = 840.00D", valor = 840.00D, $"Obtenido {valor}")
Dim lista = New List(Of ProductoDto) From {
    New ProductoDto With {.Nombre = "A", .Precio = 10D, .Stock = 2},
    New ProductoDto With {.Nombre = "B", .Precio = 50D, .Stock = 0},
    New ProductoDto With {.Nombre = "C", .Precio = 15D, .Stock = 1}
}
ExportarConStock(lista, "vb_pedidos_test.json")
Dim raw = File.ReadAllText("vb_pedidos_test.json", Encoding.UTF8)
Check("ExportarConStock usa camelCase e indentación", raw.Contains("""nombre""") AndAlso raw.Contains(vbLf), "Falta camelCase o WriteIndented")
Dim leidos = JsonSerializer.Deserialize(Of List(Of ProductoDto))(raw, New JsonSerializerOptions With {.PropertyNameCaseInsensitive = True})
Check("Excluye productos con stock = 0 (2 elementos)", leidos IsNot Nothing AndAlso leidos.Count = 2 AndAlso leidos.All(Function(x) x.Stock > 0), "Cantidad incorrecta")
'''
    },

    # =========================================================================
    # MÓDULO 5: SQLITE, HTTP Y PROYECTO FINAL
    # =========================================================================
    {
        "id": "vb-13-sqlite-parametros",
        "index": 13,
        "module": "SQLite, HTTP y proyecto",
        "level": "Práctico",
        "duration": "9 min",
        "title": "Bases de datos SQLite con parámetros",
        "summary": "Inserta y consulta una base SQLite real (biblioteca.db) usando Microsoft.Data.Sqlite y parámetros seguros.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "Con `Microsoft.Data.Sqlite` puedes leer y modificar bases de datos SQLite reales directamente desde VB.NET. El flujo siempre sigue tres pasos dentro de bloques `Using`: abrir la conexión (`SqliteConnection`), preparar un comando (`conn.CreateCommand()`) y ejecutarlo."
            },
            {
                "type": "p",
                "text": "Nunca pegues variables dentro del texto SQL con `&` o `$\"...\"`: usa siempre parámetros (`@titulo`, `@min`) con `cmd.Parameters.AddWithValue`. Así evitas ataques de inyección SQL y manejas automáticamente comillas simples como `O'Reilly`."
            },
            {
                "type": "table",
                "headers": ["Método / objeto", "Qué hace", "Ejemplo"],
                "rows": [
                    ["New SqliteConnection(\"Data Source=...\")", "Prepara la conexión al archivo .db (luego llama a conn.Open())", "Using conn As New SqliteConnection($\"Data Source={rutaDb}\")"],
                    ["conn.CreateCommand()", "Crea un comando SQL asociado a la conexión", "Using cmd = conn.CreateCommand()"],
                    ["cmd.Parameters.AddWithValue(\"@p\", val)", "Vincula un valor seguro a un parámetro SQL", "cmd.Parameters.AddWithValue(\"@titulo\", titulo)"],
                    ["cmd.ExecuteNonQuery()", "Ejecuta sentencias sin tabla de resultado (INSERT, UPDATE, CREATE)", "cmd.ExecuteNonQuery()"],
                    ["cmd.ExecuteReader()", "Ejecuta un SELECT y devuelve un lector fila a fila", "Using reader = cmd.ExecuteReader()"],
                    ["reader.Read() / reader.GetString(0)", "Avanza a la siguiente fila y lee la columna 0 como texto", "While reader.Read() : lista.Add(reader.GetString(0))"],
                ]
            },
            {
                "type": "code",
                "label": "INSERT y SELECT parametrizados en SQLite",
                "code": r'''Using conn As New SqliteConnection("Data Source=biblioteca.db")
    conn.Open()

    ' 1) INSERT sin devolver filas: ExecuteNonQuery()
    Using cmdIns = conn.CreateCommand()
        cmdIns.CommandText = "INSERT INTO libros (titulo, autor, paginas) VALUES (@titulo, @autor, @paginas)"
        cmdIns.Parameters.AddWithValue("@titulo", "O'Reilly SQL")
        cmdIns.Parameters.AddWithValue("@autor", "M. Autor")
        cmdIns.Parameters.AddWithValue("@paginas", 320)
        cmdIns.ExecuteNonQuery()
    End Using

    ' 2) SELECT leyendo filas: ExecuteReader()
    Using cmdSel = conn.CreateCommand()
        cmdSel.CommandText = "SELECT titulo FROM libros WHERE paginas >= @min ORDER BY paginas DESC"
        cmdSel.Parameters.AddWithValue("@min", 300)
        Using reader = cmdSel.ExecuteReader()
            While reader.Read()
                Console.WriteLine(reader.GetString(0))   ' Columna 0 = titulo
            End While
        End Using
    End Using
End Using'''
            },
            {
                "type": "tip",
                "text": "Después de ejecutar tu código, abre la pestaña «Archivos y API» para inspeccionar las filas reales guardadas dentro de `biblioteca.db`."
            }
        ],
        "quiz": {
            "question": "¿Por qué debes usar `cmd.Parameters.AddWithValue` en vez de concatenar texto en SQL?",
            "options": [
                "Porque SQLite prohíbe usar comillas simples",
                "Previene inyección SQL y serializa tipos y comillas de forma segura",
                "Para que no haga falta abrir la conexión"
            ],
            "answer": 1,
            "explanation": "Los parámetros separan la estructura SQL de los datos del usuario."
        },
        "task": "Implementa InsertarLibro(rutaDb, titulo, autor, paginas) y ListarTitulosDesdePaginas(rutaDb, minPaginas) sobre biblioteca.db.",
        "requirements": [
            "InsertarLibro: inserta una fila en `libros (titulo, autor, paginas)` usando parámetros @titulo, @autor y @paginas.",
            "ListarTitulosDesdePaginas: devuelve List(Of String) con los títulos cuyo `paginas >= @min`, ordenados por `paginas DESC, titulo ASC`."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic
Imports Microsoft.Data.Sqlite

Public Module Solucion
    Public Sub InsertarLibro(rutaDb As String, titulo As String, autor As String, paginas As Integer)
        ' Abre SqliteConnection con Using e inserta con parámetros
    End Sub

    Public Function ListarTitulosDesdePaginas(rutaDb As String, minPaginas As Integer) As List(Of String)
        Return New List(Of String)()
    End Function

    Public Sub Main()
        InsertarLibro("biblioteca.db", "VB.NET Práctico", "A. Ruiz", 380)
        For Each t In ListarTitulosDesdePaginas("biblioteca.db", 300)
            Console.WriteLine($"- {t}")
        Next
    End Sub
End Module
''',
        "hints": [
            "Usa cmd.CommandText = \"INSERT INTO libros (titulo, autor, paginas) VALUES (@titulo, @autor, @paginas)\" y cmd.ExecuteNonQuery().",
            "En ListarTitulosDesdePaginas añade cmd.Parameters.AddWithValue(\"@min\", minPaginas) y lee reader.GetString(0)."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic
Imports Microsoft.Data.Sqlite

Public Module Solucion
    Public Sub InsertarLibro(rutaDb As String, titulo As String, autor As String, paginas As Integer)
        Using conn As New SqliteConnection($"Data Source={rutaDb}")
            conn.Open()
            Using cmd = conn.CreateCommand()
                cmd.CommandText = "INSERT INTO libros (titulo, autor, paginas) VALUES (@titulo, @autor, @paginas)"
                cmd.Parameters.AddWithValue("@titulo", titulo)
                cmd.Parameters.AddWithValue("@autor", autor)
                cmd.Parameters.AddWithValue("@paginas", paginas)
                cmd.ExecuteNonQuery()
            End Using
        End Using
    End Sub

    Public Function ListarTitulosDesdePaginas(rutaDb As String, minPaginas As Integer) As List(Of String)
        Dim lista As New List(Of String)()
        Using conn As New SqliteConnection($"Data Source={rutaDb}")
            conn.Open()
            Using cmd = conn.CreateCommand()
                cmd.CommandText = "SELECT titulo FROM libros WHERE paginas >= @min ORDER BY paginas DESC, titulo ASC"
                cmd.Parameters.AddWithValue("@min", minPaginas)
                Using reader = cmd.ExecuteReader()
                    While reader.Read()
                        lista.Add(reader.GetString(0))
                    End While
                End Using
            End Using
        End Using
        Return lista
    End Function

    Public Sub Main()
        InsertarLibro("biblioteca.db", "VB.NET Práctico", "A. Ruiz", 380)
        For Each t In ListarTitulosDesdePaginas("biblioteca.db", 300)
            Console.WriteLine($"- {t}")
        Next
    End Sub
End Module
''',
        "sandbox_files": {},
        "sandbox_sqlite": {"biblioteca.db": BIBLIOTECA_SQL},
        "api_endpoints": [],
        "tests_code": r'''
Using cSeed As New SqliteConnection("Data Source=vb_grade.db")
    cSeed.Open()
    Using cmd = cSeed.CreateCommand()
        cmd.CommandText = "CREATE TABLE libros (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT NOT NULL, autor TEXT NOT NULL, paginas INTEGER NOT NULL);"
        cmd.ExecuteNonQuery()
    End Using
End Using
InsertarLibro("vb_grade.db", "O'Reilly SQL", "M. Autor", 320)
InsertarLibro("vb_grade.db", "Guía Breve", "B. Autor", 120)
InsertarLibro("vb_grade.db", "Arquitectura Limpia", "R. Martin", 432)
Dim largos = ListarTitulosDesdePaginas("vb_grade.db", 300)
Check("Inserta correctamente títulos con comilla simple (parámetros seguros)", largos.Contains("O'Reilly SQL"), $"Obtenido: {String.Join(", ", largos)}")
Check("Filtra paginas >= min y ordena descendente", largos.SequenceEqual({"Arquitectura Limpia", "O'Reilly SQL"}), $"Obtenido: {String.Join(", ", largos)}")
Check("Devuelve lista vacía si ninguno alcanza el mínimo", ListarTitulosDesdePaginas("vb_grade.db", 900).Count = 0, "Debe estar vacía")
'''
    },
    {
        "id": "vb-14-proyecto-http-sqlite",
        "index": 14,
        "module": "SQLite, HTTP y proyecto",
        "level": "Proyecto",
        "duration": "12 min",
        "title": "Proyecto final: API REST + SQLite + informe",
        "summary": "Descarga libros disponibles desde la API local con Async/Await, guárdalos en SQLite con transacción y genera resumen_vb.txt.",
        "has_sqlite": True,
        "theory": [
            {
                "type": "p",
                "text": "En este proyecto final combinas todo lo aprendido: descargar JSON de una API local con `HttpClient` de forma asíncrona (`Async Function ... As Task(Of Integer)` y `Await`), deserializarlo, guardarlo en SQLite dentro de una transacción y generar un informe en disco."
            },
            {
                "type": "p",
                "text": "Cuando insertas varias filas en SQLite, envuélvelas en una **transacción** (`conn.BeginTransaction()` y `tx.Commit()`): evita escribir a disco en cada fila (es muchísimo más rápido) y garantiza atomicidad (se guardan todas o ninguna si algo falla). Usar `INSERT OR REPLACE` evita errores de clave duplicada si ejecutas la sincronización más de una vez."
            },
            {
                "type": "table",
                "headers": ["Elemento / sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["Async Function ... As Task(Of T)", "Función asíncrona que promete devolver un valor de tipo T", "Public Async Function SincronizarAsync(...) As Task(Of Integer)"],
                    ["Await _http.GetStringAsync(url)", "Descarga el cuerpo HTTP sin bloquear el programa", "Dim body = Await _http.GetStringAsync(urlApi)"],
                    ["CREATE TABLE IF NOT EXISTS ...", "Crea la tabla solo si todavía no existe", "CREATE TABLE IF NOT EXISTS libros_sync (...)"],
                    ["Using tx = conn.BeginTransaction()", "Inicia una transacción atómica (asigna cmd.Transaction = tx)", "cmd.Transaction = tx ... tx.Commit()"],
                    ["INSERT OR REPLACE INTO ...", "Inserta la fila o la actualiza si ya existe ese id", "INSERT OR REPLACE INTO libros_sync (id, ...) VALUES (@id, ...)"],
                    [".OrderBy(Function(l) l.Id).ToList()", "Ordena los objetos por Id ascendente", "libros.OrderBy(Function(l) l.Id).ToList()"],
                ]
            },
            {
                "type": "code",
                "label": "Flujo completo: GET asíncrono, transacción SQLite e informe",
                "code": r'''' 1) Descargar JSON de la API y deserializar
Dim body = Await _http.GetStringAsync(url)
Dim libros = If(JsonSerializer.Deserialize(Of List(Of LibroApi))(body, opts), New List(Of LibroApi)())
Dim ordenados = libros.OrderBy(Function(l) l.Id).ToList()

' 2) Guardar todos los libros en una sola transacción SQLite
Using tx = conn.BeginTransaction()
    Using cmd = conn.CreateCommand()
        cmd.Transaction = tx                                ' Vincula el comando a la transacción
        cmd.CommandText = "INSERT OR REPLACE INTO libros_sync (id, titulo, autor, categoria) VALUES (@id, @t, @a, @c)"
        ' ... añadir parámetros y ejecutar cmd.ExecuteNonQuery() por cada libro ...
    End Using
    tx.Commit()                                             ' Confirma todos los cambios a la vez
End Using

' 3) Escribir el informe en disco (UTF-8 sin BOM)
Dim lineas = ordenados.Select(Function(l) $"{l.Id}|{l.Titulo}|{l.Categoria}").ToArray()
File.WriteAllLines(rutaInforme, lineas, New UTF8Encoding(False))'''
            },
            {
                "type": "tip",
                "text": "Si declaras los parámetros una sola vez antes del bucle `For Each` (con `cmd.Parameters.Add(\"@id\", SqliteType.Integer)`) y solo actualizas `.Value` en cada vuelta, el bucle es más limpio y rápido."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene envolver varias inserciones SQLite dentro de una transacción?",
            "options": [
                "Es mucho más rápido y garantiza atomicidad (todo o nada)",
                "SQLite no permite hacer INSERT sin transacción manual",
                "Convierte automáticamente las columnas a mayúsculas"
            ],
            "answer": 0,
            "explanation": "Una transacción evita escribir a disco en cada fila y asegura consistencia si algo falla a mitad."
        },
        "task": "Implementa Async Function SincronizarCatalogoAsync(urlApi, rutaDb, rutaInforme) As Task(Of Integer).",
        "requirements": [
            "Descarga el JSON de urlApi con HttpClient y deserialízalo en List(Of LibroApi) (PropertyNameCaseInsensitive = True).",
            "Crea si no existe la tabla `libros_sync (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT NOT NULL, categoria TEXT NOT NULL)` en rutaDb y guarda los libros con `INSERT OR REPLACE` dentro de una transacción.",
            "Escribe en rutaInforme una línea por libro ordenada por Id ascendente: \"{id}|{titulo}|{categoria}\" (UTF-8 sin BOM) y devuelve el número de libros sincronizados."
        ],
        "starter_code": r'''Imports System
Imports System.Collections.Generic
Imports System.IO
Imports System.Linq
Imports System.Net.Http
Imports System.Text
Imports System.Text.Json
Imports System.Threading.Tasks
Imports Microsoft.Data.Sqlite

Public Class LibroApi
    Public Property Id As Integer
    Public Property Titulo As String
    Public Property Autor As String
    Public Property Categoria As String
    Public Property Disponible As Boolean
End Class

Public Module Solucion
    Public Async Function SincronizarCatalogoAsync(urlApi As String, rutaDb As String, rutaInforme As String) As Task(Of Integer)
        Await Task.CompletedTask
        Return 0
    End Function

    Public Async Function EjecutarAsync() As Task
        Dim url = "http://127.0.0.1:8765/api/mock/libros?disponible=true"
        Dim n = Await SincronizarCatalogoAsync(url, "catalogo_vb.db", "resumen_vb.txt")
        Console.WriteLine($"Sincronizados {n} libros disponibles.")
    End Function
End Module
''',
        "hints": [
            "Deserializa con New JsonSerializerOptions With {.PropertyNameCaseInsensitive = True} y ordena con libros.OrderBy(Function(l) l.Id).ToList().",
            "No olvides asignar cmd.Transaction = tx en los comandos dentro de Using tx = conn.BeginTransaction() y llamar a tx.Commit()."
        ],
        "solution": r'''Imports System
Imports System.Collections.Generic
Imports System.IO
Imports System.Linq
Imports System.Net.Http
Imports System.Text
Imports System.Text.Json
Imports System.Threading.Tasks
Imports Microsoft.Data.Sqlite

Public Class LibroApi
    Public Property Id As Integer
    Public Property Titulo As String
    Public Property Autor As String
    Public Property Categoria As String
    Public Property Disponible As Boolean
End Class

Public Module Solucion
    Private ReadOnly _http As New HttpClient()
    Private ReadOnly _jsonOpts As New JsonSerializerOptions With {
        .PropertyNameCaseInsensitive = True
    }

    Public Async Function SincronizarCatalogoAsync(urlApi As String, rutaDb As String, rutaInforme As String) As Task(Of Integer)
        Dim body = Await _http.GetStringAsync(urlApi)
        Dim libros = If(JsonSerializer.Deserialize(Of List(Of LibroApi))(body, _jsonOpts), New List(Of LibroApi)())
        Dim ordenados = libros.OrderBy(Function(l) l.Id).ToList()

        Using conn As New SqliteConnection($"Data Source={rutaDb}")
            conn.Open()
            Using cmdCreate = conn.CreateCommand()
                cmdCreate.CommandText = "CREATE TABLE IF NOT EXISTS libros_sync (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT NOT NULL, categoria TEXT NOT NULL)"
                cmdCreate.ExecuteNonQuery()
            End Using

            Using tx = conn.BeginTransaction()
                Using cmdIns = conn.CreateCommand()
                    cmdIns.Transaction = tx
                    cmdIns.CommandText = "INSERT OR REPLACE INTO libros_sync (id, titulo, autor, categoria) VALUES (@id, @titulo, @autor, @cat)"
                    Dim pId = cmdIns.Parameters.Add("@id", SqliteType.Integer)
                    Dim pTit = cmdIns.Parameters.Add("@titulo", SqliteType.Text)
                    Dim pAut = cmdIns.Parameters.Add("@autor", SqliteType.Text)
                    Dim pCat = cmdIns.Parameters.Add("@cat", SqliteType.Text)
                    For Each l In ordenados
                        pId.Value = l.Id
                        pTit.Value = l.Titulo
                        pAut.Value = l.Autor
                        pCat.Value = l.Categoria
                        cmdIns.ExecuteNonQuery()
                    Next
                End Using
                tx.Commit()
            End Using
        End Using

        Dim lineas = ordenados.Select(Function(l) $"{l.Id}|{l.Titulo}|{l.Categoria}").ToArray()
        File.WriteAllLines(rutaInforme, lineas, New UTF8Encoding(False))
        Return ordenados.Count
    End Function

    Public Async Function EjecutarAsync() As Task
        Dim url = "http://127.0.0.1:8765/api/mock/libros?disponible=true"
        Dim n = Await SincronizarCatalogoAsync(url, "catalogo_vb.db", "resumen_vb.txt")
        Console.WriteLine($"Sincronizados {n} libros disponibles.")
    End Function
End Module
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
Dim url = "http://127.0.0.1:8765/api/mock/libros?disponible=true"
Dim n = Await SincronizarCatalogoAsync(url, "vb_sync_test.db", "vb_resumen_test.txt")
Check("Sincroniza los 3 libros disponibles desde la API", n = 3, $"Obtenido {n}")
Dim n2 = Await SincronizarCatalogoAsync(url, "vb_sync_test.db", "vb_resumen_test.txt")
Dim filasDb As Long = 0
Using c As New SqliteConnection("Data Source=vb_sync_test.db")
    c.Open()
    Using cmd = c.CreateCommand()
        cmd.CommandText = "SELECT COUNT(*) FROM libros_sync"
        filasDb = Convert.ToInt64(cmd.ExecuteScalar())
    End Using
End Using
Check("INSERT OR REPLACE evita duplicados al ejecutar dos veces (3 filas en SQLite)", n2 = 3 AndAlso filasDb = 3L, $"filasDb={filasDb}")
Dim lineas = If(File.Exists("vb_resumen_test.txt"), File.ReadAllLines("vb_resumen_test.txt", Encoding.UTF8), Array.Empty(Of String)())
Check("Escribe resumen ordenado por id: {id}|{titulo}|{categoria}",
    lineas.SequenceEqual({"1|Python Fluido|python", "2|Código Limpio|arquitectura", "4|Diseñar Datos|sistemas"}),
    $"Obtenido: {String.Join(" ; ", lineas)}")
'''
    },
]

PLAYGROUND_SANDBOX_FILES = {
    "tareas.txt": "# Notas VB.NET\nPracticar LINQ\nProbar SQLite\nConsumir API local\n",
    "ventas.csv": "producto,precio,unidades\nCafé,12.50,4\nTaza,9.00,5\nFiltro,4.20,10\n",
}

PLAYGROUND_SQLITE = {
    "biblioteca.db": BIBLIOTECA_SQL,
}

PLAYGROUND_TEMPLATES = [
    {
        "id": "vb-hola",
        "name": "Inicio rápido",
        "code": r'''Dim lenguajes = {"Python", "C#", "WPF", "Kotlin", "Visual Basic"}
Console.WriteLine($"Total cursos activos: {lenguajes.Length}")
For i = 0 To lenguajes.Length - 1
    Console.WriteLine($"  {i + 1}. {lenguajes(i)}")
Next
'''
    },
    {
        "id": "vb-linq",
        "name": "LINQ + Group By",
        "code": r'''Dim ventas = {
    New With {.Cat = "Café", .Total = 50D},
    New With {.Cat = "Hogar", .Total = 45D},
    New With {.Cat = "Café", .Total = 42D}
}
Dim resumen = From v In ventas
              Group v By c = v.Cat Into Suma = Sum(v.Total)
              Order By Suma Descending
              Select c, Suma

For Each r In resumen
    Console.WriteLine($"{r.c}: {r.Suma} EUR")
Next
'''
    },
    {
        "id": "vb-sqlite",
        "name": "SQLite real",
        "code": r'''Using conn As New SqliteConnection("Data Source=biblioteca.db")
    conn.Open()
    Using cmd = conn.CreateCommand()
        cmd.CommandText = "SELECT titulo, autor, paginas FROM libros ORDER BY paginas DESC"
        Using r = cmd.ExecuteReader()
            While r.Read()
                Console.WriteLine($"{r.GetString(0)} — {r.GetString(1)} ({r.GetInt32(2)} págs.)")
            End While
        End Using
    End Using
End Using
'''
    },
    {
        "id": "vb-http",
        "name": "GET API local",
        "code": r'''Using http As New HttpClient()
    Dim body = http.GetStringAsync("http://127.0.0.1:8765/api/mock/libros?disponible=true").Result
    File.WriteAllText("libros_vb.json", body, New UTF8Encoding(False))
    Console.WriteLine($"Guardado libros_vb.json ({body.Length} caracteres)")
    Console.WriteLine(body.Substring(0, Math.Min(120, body.Length)) & "...")
End Using
'''
    },
]

CHEATSHEET = [
    {
        "category": "Variables y flujo",
        "items": [
            {"label": "Dim, Const e inferencia", "code": 'Dim edad As Integer = 24\nDim nombre = "Lucía"\nConst IVA As Decimal = 0.21D'},
            {"label": "Interpolación y concatenación", "code": 'Dim msg = $"Hola {nombre}, IVA: {IVA * 100D}%"\nDim unido = "A" & " - " & "B"'},
            {"label": "Select Case con rangos", "code": 'Select Case nota\n    Case Is >= 9 : Return "Sobresaliente"\n    Case 5 To 8.99 : Return "Aprobado"\n    Case Else : Return "Suspenso"\nEnd Select'},
            {"label": "Cortocircuito lógico", "code": 'If s IsNot Nothing AndAlso s.Length > 0 Then\n    Console.WriteLine(s)\nEnd If'},
        ],
    },
    {
        "category": "Bucles y Sub/Function",
        "items": [
            {"label": "For inclusivo con Step", "code": 'For i As Integer = 2 To 10 Step 2\n    Console.WriteLine(i)\nNext'},
            {"label": "For Each", "code": 'For Each item In lista\n    Console.WriteLine(item)\nNext'},
            {"label": "Function con Optional", "code": 'Public Function Saludar(n As String, Optional p As String = "Hola") As String\n    Return $"{p}, {n}"\nEnd Function'},
            {"label": "Sub con ByRef", "code": 'Public Sub Sumar(ByRef x As Integer, delta As Integer)\n    x += delta\nEnd Sub'},
        ],
    },
    {
        "category": "POO y colecciones",
        "items": [
            {"label": "Clase y constructor", "code": 'Public Class Usuario\n    Public ReadOnly Property Nombre As String\n    Public Sub New(nombre As String)\n        Me.Nombre = nombre\n    End Sub\nEnd Class'},
            {"label": "List y Dictionary", "code": 'Dim l As New List(Of String) From {"VB", "SQL"}\nDim m As New Dictionary(Of String, Integer) From {{"vb", 1}}'},
            {"label": "LINQ nativo de VB", "code": 'Dim q = From p In pedidos\n        Where p.Pagado\n        Group p By c = p.Cliente Into Total = Sum(p.Total)\n        Order By Total Descending'},
        ],
    },
    {
        "category": "Archivos y JSON",
        "items": [
            {"label": "StreamWriter con Using", "code": 'Using sw As New StreamWriter("log.txt", True, New UTF8Encoding(False))\n    sw.WriteLine("[INFO] OK")\nEnd Using'},
            {"label": "Decimal.TryParse seguro", "code": 'Dim v As Decimal\nDecimal.TryParse(txt, NumberStyles.Number, CultureInfo.InvariantCulture, v)'},
            {"label": "System.Text.Json", "code": 'Dim opts As New JsonSerializerOptions With {.PropertyNameCaseInsensitive = True}\nDim lista = JsonSerializer.Deserialize(Of List(Of Item))(raw, opts)'},
        ],
    },
    {
        "category": "SQLite y HTTP",
        "items": [
            {"label": "Consulta parametrizada", "code": 'Using conn As New SqliteConnection("Data Source=biblioteca.db")\n    conn.Open()\n    Using cmd = conn.CreateCommand()\n        cmd.CommandText = "SELECT titulo FROM libros WHERE paginas >= @min"\n        cmd.Parameters.AddWithValue("@min", 300)\n    End Using\nEnd Using'},
            {"label": "Transacción SQLite", "code": 'Using tx = conn.BeginTransaction()\n    cmd.Transaction = tx\n    cmd.ExecuteNonQuery()\n    tx.Commit()\nEnd Using'},
            {"label": "HttpClient GET Async", "code": 'Dim json = Await http.GetStringAsync("http://127.0.0.1:8765/api/mock/libros")'},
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
    "id": "vb",
    "name": "Visual Basic",
    "short": "vb",
    "syntax": "vb",
    "extension": ".vb",
    "default_filename": "Solucion.vb",
    "playground_filename": "Laboratorio.vb",
    "status": "available",
    "runtime": "VB.NET (.NET 10)",
    "level_range": "De cero a datos",
    "tagline": "Sintaxis clara, Option Strict, POO, LINQ nativo, archivos, JSON y SQLite",
    "description": (
        "Aprende Visual Basic .NET moderno compilando en local con .NET 10 y Option Strict On: "
        "Dim/Const, Select Case con rangos, Sub/Function/ByRef, POO, consultas LINQ nativas, "
        "archivos UTF-8, JSON, SQLite real y APIs HTTP."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 7) for l in LESSONS),
    "highlights": ["Option Strict", "Select Case", "Sub y ByRef", "LINQ nativo", "SQLite ADO.NET", "Async / HTTP"],
    "theme": {
        "primary": "#059669",
        "primaryDeep": "#047857",
        "accent": "#FBBF24",
        "accentInk": "#064E3B",
        "heroStart": "#064E3B",
        "heroMid": "#059669",
        "heroEnd": "#0D9488",
        "badgeBg": "#059669",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#D1FAE5",
        "cardTint": "#E6FAF2",
        "cardBorder": "#6EE7B7",
    },
    "demo_filename": "HolaVB.vb",
    "demo_code": VB_DEMO_CODE,
    "playground_files": PLAYGROUND_SANDBOX_FILES,
    "playground_sqlite": PLAYGROUND_SQLITE,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
