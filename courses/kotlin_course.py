"""Curso interactivo de Kotlin 2.2 (14 lecciones en 5 módulos).

Compila y ejecuta código real en JVM 21 con `kotlinx.coroutines` incluido:
val/var, Null Safety, when, extensiones, scope functions, data/sealed classes,
colecciones funcionales, archivos UTF-8, corrutinas suspend/async y APIs HTTP.
"""

from __future__ import annotations

from courses.kotlin_android_lessons import ANDROID_LESSONS, ANDROID_MODULES, POO_TIPOS_LESSON

KOTLIN_DEMO_CODE = r'''import kotlinx.coroutines.*

data class Tema(val id: Int, val nombre: String)

fun main() = runBlocking {
    val ruta = listOf("Nulls", "Sealed", "Corrutinas")
    val ver = async { KotlinVersion.CURRENT }
    println("Kotlin ${ver.await()} + Coroutines listo")
    ruta.mapIndexed { i, t -> Tema(i + 1, t) }
        .forEach { println("  ${it.id}. ${it.nombre}") }
}'''

MODULES = [
    {
        "name": "Fundamentos y Null Safety",
        "accent": "coral",
        "description": "Inmutabilidad con val, plantillas de texto, seguridad ante nulos (?., ?:) y expresiones when.",
    },
    {
        "name": "Funciones idiomáticas",
        "accent": "ochre",
        "description": "Parámetros por defecto, validaciones con require, funciones de extensión y scope functions.",
    },
    {
        "name": "Clases y colecciones",
        "accent": "indigo",
        "description": "data class con copy(), sealed interface exhaustivo y transformaciones funcionales.",
    },
    {
        "name": "Ficheros y datos",
        "accent": "teal",
        "description": "Lectura UTF-8 con java.io.File, escritura appendText y procesamiento de tablas CSV.",
    },
    {
        "name": "Corrutinas y APIs",
        "accent": "maritime",
        "description": "Programación asíncrona real con suspend/async, HttpClient y proyecto final paralelo.",
    },
]

LESSONS = [
    # =========================================================================
    # MÓDULO 1: FUNDAMENTOS Y NULL SAFETY
    # =========================================================================
    {
        "id": "kt-01-val-templates",
        "index": 1,
        "module": "Fundamentos y Null Safety",
        "level": "Básico",
        "duration": "6 min",
        "title": "Variables val/var y plantillas de texto",
        "summary": "Prioriza valores inmutables con val, aprovecha la inferencia de tipos y formatea con $ y ${}.",
        "theory": [
            {
                "type": "p",
                "text": "Kotlin distingue entre referencias inmutables (val, de solo lectura, como const/final) y mutables (var). Por convención usa siempre val salvo que necesites reasignar la variable. No hace falta punto y coma al final de línea."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Significado", "Ejemplo"],
                "rows": [
                    ["val", "Referencia inmutable (preferida)", "val iva = 0.21"],
                    ["var", "Referencia reasignable", "var contador = 0"],
                    ["$nombre", "Inserta variable en un String", "\"Hola, $nombre\""],
                    ["${expr}", "Evalúa cualquier expresión en String", "\"Total: ${a * b}\""],
                ]
            },
            {
                "type": "code",
                "label": "Función de expresión única y redondeo",
                "code": 'import kotlin.math.roundToInt\n\nval producto = "Teclado"\nval precio = 49.90\nprintln("$producto cuesta $precio EUR")\n\nfun redondear2(x: Double): Double =\n    (x * 100.0).roundToInt() / 100.0'
            },
            {
                "type": "tip",
                "text": "Si el compilador te muestra «val cannot be reassigned», te está protegiendo de una mutación accidental."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre val y var en Kotlin?",
            "options": [
                "val solo guarda números y var solo guarda texto",
                "val no se puede reasignar tras inicializarse; var sí permite reasignación",
                "var es obligatorio dentro de todas las funciones"
            ],
            "answer": 1,
            "explanation": "Preferir val hace el código más predecible y seguro en concurrencia."
        },
        "task": "Completa totalConIva(precioBase, unidades) y crearResumen(producto, precioBase, unidades).",
        "requirements": [
            "totalConIva(precioBase: Double, unidades: Int): Double calcula precioBase * unidades * 1.21 redondeado a 2 decimales.",
            "crearResumen(producto: String, precioBase: Double, unidades: Int): String devuelve exactamente: \"{unidades}x {producto}: {total} EUR\" usando plantillas $."
        ],
        "starter_code": '''import kotlin.math.roundToInt

fun totalConIva(precioBase: Double, unidades: Int): Double {
    return 0.0
}

fun crearResumen(producto: String, precioBase: Double, unidades: Int): String {
    return ""
}

fun main() {
    println(crearResumen("Teclado", 50.0, 2))
}
''',
        "hints": [
            "Redondea a 2 decimales con ((precioBase * unidades * 1.21) * 100.0).roundToInt() / 100.0.",
            "En crearResumen llama a val total = totalConIva(precioBase, unidades) y devuelve \"${unidades}x $producto: $total EUR\"."
        ],
        "solution": '''import kotlin.math.roundToInt

fun totalConIva(precioBase: Double, unidades: Int): Double {
    val bruto = precioBase * unidades * 1.21
    return (bruto * 100.0).roundToInt() / 100.0
}

fun crearResumen(producto: String, precioBase: Double, unidades: Int): String {
    val total = totalConIva(precioBase, unidades)
    return "${unidades}x $producto: $total EUR"
}

fun main() {
    println(crearResumen("Teclado", 50.0, 2))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("totalConIva(50.0, 2) == 121.0", totalConIva(50.0, 2) == 121.0, "Obtenido ${totalConIva(50.0, 2)}")
check("Redondeo a 2 decimales: totalConIva(19.99, 1) == 24.19", totalConIva(19.99, 1) == 24.19, "Obtenido ${totalConIva(19.99, 1)}")
val res = crearResumen("Ratón", 20.0, 3)
check("crearResumen sigue el formato '{unidades}x {producto}: {total} EUR'", res == "3x Ratón: 72.6 EUR", "Obtenido '$res'")
'''
    },
    {
        "id": "kt-02-null-safety",
        "index": 2,
        "module": "Fundamentos y Null Safety",
        "level": "Básico",
        "duration": "7 min",
        "title": "Null Safety: Tipo?, ?. y operador Elvis ?:",
        "summary": "Elimina el NullPointerException desde el compilador con tipos anulables y valores por defecto.",
        "theory": [
            {
                "type": "p",
                "text": "En Kotlin un String normal NUNCA puede ser null. Si un valor puede faltar (por ejemplo un campo opcional de una API), debes declararlo explícitamente con ? (String?). El compilador te obliga a manejar el nulo con llamada segura (?.) y operador Elvis (?:)."
            },
            {
                "type": "code",
                "label": "Encadenar ?. y ?:",
                "code": 'val apodo: String? = null\n\n// Si apodo es null, apodo?.trim() devuelve null y Elvis aporta "Invitado"\nval visible: String = apodo?.trim()?.ifEmpty { null } ?: "Invitado"\nprintln(visible)  // Invitado'
            },
            {
                "type": "warn",
                "text": "Evita el operador !! (not-null assertion): desactiva la seguridad de Kotlin y lanza NullPointerException si llega un null."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve val n = texto?.length ?: 0 cuando texto es null?",
            "options": [
                "Lanza NullPointerException",
                "null",
                "0"
            ],
            "answer": 2,
            "explanation": "?. devuelve null al encontrar un receptor nulo, y ?: sustituye ese null por 0."
        },
        "task": "Implementa saludarSeguro(nombre: String?) y dominioEmail(email: String?) usando ?. y ?: sin usar !!.",
        "requirements": [
            "saludarSeguro(nombre: String?): si nombre es null o solo espacios, devuelve \"Hola, invitado\"; si no, \"Hola, {nombre.trim()}\".",
            "dominioEmail(email: String?): devuelve la parte después de '@' en minúsculas y sin espacios, o \"desconocido\" si es null o no contiene '@'."
        ],
        "starter_code": '''fun saludarSeguro(nombre: String?): String {
    return ""
}

fun dominioEmail(email: String?): String {
    return ""
}

fun main() {
    println(saludarSeguro("  Elena "))
    println(saludarSeguro(null))
    println(dominioEmail("Ana@Empresa.ES"))
    println(dominioEmail("invalido"))
}
''',
        "hints": [
            "En saludarSeguro: val limpio = nombre?.trim()?.takeIf { it.isNotEmpty() } ?: \"invitado\".",
            "En dominioEmail: comprueba que contenga '@' y usa substringAfter('@').trim().lowercase()."
        ],
        "solution": '''fun saludarSeguro(nombre: String?): String {
    val limpio = nombre?.trim()?.takeIf { it.isNotEmpty() } ?: "invitado"
    return "Hola, $limpio"
}

fun dominioEmail(email: String?): String {
    val limpio = email?.trim()?.lowercase() ?: return "desconocido"
    if ('@' !in limpio) return "desconocido"
    return limpio.substringAfter('@').takeIf { it.isNotEmpty() } ?: "desconocido"
}

fun main() {
    println(saludarSeguro("  Elena "))
    println(saludarSeguro(null))
    println(dominioEmail("Ana@Empresa.ES"))
    println(dominioEmail("invalido"))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("saludarSeguro limpia espacios", saludarSeguro("  Elena ") == "Hola, Elena", "Obtenido '${saludarSeguro("  Elena ")}'")
check("saludarSeguro maneja null y blanco", saludarSeguro(null) == "Hola, invitado" && saludarSeguro("   ") == "Hola, invitado", "null='${saludarSeguro(null)}'")
check("dominioEmail extrae dominio en minúsculas", dominioEmail("Ana@Empresa.ES ") == "empresa.es", "Obtenido '${dominioEmail("Ana@Empresa.ES ")}'")
check("dominioEmail devuelve 'desconocido' si es null o no tiene '@'",
    dominioEmail(null) == "desconocido" && dominioEmail("sin_arroba") == "desconocido" && dominioEmail("ana@") == "desconocido",
    "Revisa los casos null, sin '@' y dominio vacío.")
'''
    },
    {
        "id": "kt-03-when-rangos",
        "index": 3,
        "module": "Fundamentos y Null Safety",
        "level": "Básico",
        "duration": "6 min",
        "title": "Expresiones when y rangos",
        "summary": "Sustituye cadenas largas de if/else y switch por when, que devuelve valores directamente.",
        "theory": [
            {
                "type": "p",
                "text": "En Kotlin tanto if como when son expresiones: devuelven un valor que puedes asignar o retornar directamente. Con el operador in puedes comprobar rangos inclusivos (0.0..4.99) o listas de valores."
            },
            {
                "type": "code",
                "label": "when como expresión con rangos",
                "code": 'fun tarifaEnvio(pesoKg: Double): Int = when {\n    pesoKg <= 0 -> 0\n    pesoKg <= 2.0 -> 4\n    pesoKg <= 10.0 -> 9\n    else -> 15\n}'
            },
            {
                "type": "tip",
                "text": "También puedes usar rangos con ..< (rango semiabierto, exclusivo por la derecha): nota in 5.0..<7.0 incluye 5.0 y excluye 7.0."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre 1..5 y 1..<5 en Kotlin?",
            "options": [
                "1..5 incluye el 5; 1..<5 llega hasta 4 (excluye el 5)",
                "Son exactamente iguales",
                "1..<5 cuenta hacia atrás"
            ],
            "answer": 0,
            "explanation": "..< es el operador moderno de rango abierto por la derecha (reemplaza a until)."
        },
        "task": "Implementa clasificarNota(nota: Double): String usando when.",
        "requirements": [
            "Si nota < 0.0 o nota > 10.0 devuelve \"Invalida\".",
            "Menor que 5.0 -> \"Suspenso\".",
            "Desde 5.0 hasta < 7.0 -> \"Aprobado\".",
            "Desde 7.0 hasta < 9.0 -> \"Notable\".",
            "Desde 9.0 hasta 10.0 (incluido) -> \"Sobresaliente\"."
        ],
        "starter_code": '''fun clasificarNota(nota: Double): String = when {
    else -> ""
}

fun main() {
    listOf(-1.0, 4.5, 5.0, 7.8, 9.5, 10.0).forEach {
        println("$it -> ${clasificarNota(it)}")
    }
}
''',
        "hints": [
            "Pon primero nota < 0.0 || nota > 10.0 -> \"Invalida\".",
            "Usa nota < 5.0, nota < 7.0, nota < 9.0 y else -> \"Sobresaliente\"."
        ],
        "solution": '''fun clasificarNota(nota: Double): String = when {
    nota < 0.0 || nota > 10.0 -> "Invalida"
    nota < 5.0 -> "Suspenso"
    nota < 7.0 -> "Aprobado"
    nota < 9.0 -> "Notable"
    else -> "Sobresaliente"
}

fun main() {
    listOf(-1.0, 4.5, 5.0, 7.8, 9.5, 10.0).forEach {
        println("$it -> ${clasificarNota(it)}")
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("Fuera de rango devuelve 'Invalida'", clasificarNota(-0.1) == "Invalida" && clasificarNota(10.5) == "Invalida", "Revisa < 0 y > 10.")
check("< 5.0 -> 'Suspenso'", clasificarNota(0.0) == "Suspenso" && clasificarNota(4.99) == "Suspenso", "Obtenido '${clasificarNota(4.99)}'")
check("5.0..<7.0 -> 'Aprobado'", clasificarNota(5.0) == "Aprobado" && clasificarNota(6.9) == "Aprobado", "Obtenido '${clasificarNota(5.0)}'")
check("7.0..<9.0 -> 'Notable'", clasificarNota(7.0) == "Notable" && clasificarNota(8.9) == "Notable", "Obtenido '${clasificarNota(7.0)}'")
check("9.0..10.0 -> 'Sobresaliente'", clasificarNota(9.0) == "Sobresaliente" && clasificarNota(10.0) == "Sobresaliente", "Obtenido '${clasificarNota(10.0)}'")
'''
    },

    # =========================================================================
    # MÓDULO 2: FUNCIONES IDIOMÁTICAS
    # =========================================================================
    {
        "id": "kt-04-funciones",
        "index": 4,
        "module": "Funciones idiomáticas",
        "level": "Básico",
        "duration": "6 min",
        "title": "Parámetros por defecto y require()",
        "summary": "Evita sobrecargas innecesarias con argumentos por defecto, nombrados y precondiciones limpias.",
        "theory": [
            {
                "type": "p",
                "text": "Kotlin permite dar valores por defecto a cualquier parámetro y llamar usando el nombre del argumento (calcularDescuento(precio = 80.0, porcentaje = 25)). Además, la función estándar require(condicion) { \"mensaje\" } lanza IllegalArgumentException si falla una precondición."
            },
            {
                "type": "code",
                "label": "Validar argumentos con require()",
                "code": 'fun reservar(plazas: Int, tarifa: Double = 12.0): Double {\n    require(plazas > 0) { "Debes reservar al menos 1 plaza" }\n    require(tarifa >= 0.0) { "La tarifa no puede ser negativa" }\n    return plazas * tarifa\n}'
            },
            {
                "type": "tip",
                "text": "La lambda de require(...) { \"mensaje\" } solo se evalúa cuando la condición falla, evitando construir textos innecesarios."
            }
        ],
        "quiz": {
            "question": "¿Qué excepción lanza require(x > 0) cuando x vale -5?",
            "options": [
                "NullPointerException",
                "IllegalArgumentException",
                "NumberFormatException"
            ],
            "answer": 1,
            "explanation": "require() valida argumentos lanzando IllegalArgumentException; check() valida estados lanzando IllegalStateException."
        },
        "task": "Implementa calcularDescuento(precio: Double, porcentaje: Double = 10.0): Double validando ambos argumentos con require().",
        "requirements": [
            "Usa require(precio >= 0.0) y require(porcentaje in 0.0..100.0).",
            "El parámetro porcentaje tiene valor por defecto 10.0.",
            "Devuelve el precio descontado redondeado a 2 decimales."
        ],
        "starter_code": '''import kotlin.math.roundToInt

fun calcularDescuento(precio: Double, porcentaje: Double = 10.0): Double {
    return 0.0
}

fun main() {
    println(calcularDescuento(100.0))
    println(calcularDescuento(precio = 80.0, porcentaje = 25.0))
}
''',
        "hints": [
            "Valida con require(precio >= 0.0) y require(porcentaje in 0.0..100.0).",
            "Calcula ((precio * (1.0 - porcentaje / 100.0)) * 100.0).roundToInt() / 100.0."
        ],
        "solution": '''import kotlin.math.roundToInt

fun calcularDescuento(precio: Double, porcentaje: Double = 10.0): Double {
    require(precio >= 0.0) { "El precio no puede ser negativo" }
    require(porcentaje in 0.0..100.0) { "El porcentaje debe estar entre 0 y 100" }
    return (precio * (1.0 - porcentaje / 100.0) * 100.0).roundToInt() / 100.0
}

fun main() {
    println(calcularDescuento(100.0))
    println(calcularDescuento(precio = 80.0, porcentaje = 25.0))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("Por defecto aplica 10%: calcularDescuento(100.0) == 90.0", calcularDescuento(100.0) == 90.0, "Obtenido ${calcularDescuento(100.0)}")
check("Descuento personalizado: (80.0, 25.0) == 60.0", calcularDescuento(80.0, 25.0) == 60.0, "Obtenido ${calcularDescuento(80.0, 25.0)}")
check("Redondeo exacto: (19.99, 15.0) == 16.99", calcularDescuento(19.99, 15.0) == 16.99, "Obtenido ${calcularDescuento(19.99, 15.0)}")
val badPct = try { calcularDescuento(50.0, 120.0); false } catch (_: IllegalArgumentException) { true }
val badPrice = try { calcularDescuento(-1.0, 10.0); false } catch (_: IllegalArgumentException) { true }
check("Lanza IllegalArgumentException ante precio negativo o porcentaje > 100", badPct && badPrice, "Usa require(...).")
'''
    },
    {
        "id": "kt-05-extensiones",
        "index": 5,
        "module": "Funciones idiomáticas",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Funciones de extensión",
        "summary": "Añade métodos propios a clases existentes como String o Int sin heredar de ellas.",
        "theory": [
            {
                "type": "p",
                "text": "Una función de extensión permite escribir \"Hola Mundo\".aSlug() como si fuera un método nativo de String. Dentro de la función, this es el valor receptor (y se puede omitir al llamar a sus métodos)."
            },
            {
                "type": "code",
                "label": "Extender String y Int",
                "code": 'fun String.contarPalabras(): Int =\n    trim().split(Regex("\\\\s+")).count { it.isNotEmpty() }\n\nfun Int.esPar(): Boolean = this % 2 == 0\n\nprintln("Kotlin es genial".contarPalabras())  // 3\nprintln(42.esPar())                           // true'
            },
            {
                "type": "tip",
                "text": "Gran parte de la biblioteca estándar de Kotlin (.filter, .map, .readText, .lowercase) está construida como funciones de extensión sobre Java."
            }
        ],
        "quiz": {
            "question": "¿Modifican realmente las funciones de extensión el bytecode de la clase String?",
            "options": [
                "Sí, recompilan la clase java.lang.String",
                "No; en JVM se compilan como métodos estáticos que reciben el objeto como primer parámetro",
                "Solo funcionan en clases propias, no en String"
            ],
            "answer": 1,
            "explanation": "Las extensiones se resuelven estáticamente y son completamente seguras e interoperables con Java."
        },
        "task": "Define dos funciones de extensión: String.aSlug(): String y String.ocultarParcial(): String.",
        "requirements": [
            "String.aSlug(): pasa a minúsculas, elimina ',', '.', '!' y '?', divide por espacios múltiples y une con '-'.",
            "String.ocultarParcial(): si la longitud es <= 4 devuelve tantos '*' como caracteres; si es > 4 enmascara todo con '*' salvo los últimos 4 caracteres (ej. \"12345678\" -> \"****5678\")."
        ],
        "starter_code": '''fun String.aSlug(): String {
    return ""
}

fun String.ocultarParcial(): String {
    return ""
}

fun main() {
    println("  Hola, Kotlin Moderno! ".aSlug())
    println("4532019283745678".ocultarParcial())
}
''',
        "hints": [
            "En aSlug(): lowercase().replace(Regex(\"[,.!?]\"), \"\").trim().split(Regex(\"\\\\s+\")).filter { it.isNotEmpty() }.joinToString(\"-\").",
            "En ocultarParcial(): if (length <= 4) \"*\".repeat(length) else \"*\".repeat(length - 4) + takeLast(4)."
        ],
        "solution": r'''fun String.aSlug(): String =
    this.lowercase()
        .replace(Regex("[,.!?]"), "")
        .trim()
        .split(Regex("\\s+"))
        .filter { it.isNotEmpty() }
        .joinToString("-")

fun String.ocultarParcial(): String =
    if (length <= 4) "*".repeat(length)
    else "*".repeat(length - 4) + takeLast(4)

fun main() {
    println("  Hola, Kotlin Moderno! ".aSlug())
    println("4532019283745678".ocultarParcial())
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("aSlug limpia espacios, mayúsculas y signos", "  Hola, Kotlin Moderno! ".aSlug() == "hola-kotlin-moderno", "Obtenido '${"  Hola, Kotlin Moderno! ".aSlug()}'")
check("aSlug elimina puntos e interrogaciones", "Version 2.2?".aSlug() == "version-22", "Obtenido '${"Version 2.2?".aSlug()}'")
check("aSlug en blanco devuelve ''", "   ".aSlug() == "", "Obtenido '${"   ".aSlug()}'")
check("ocultarParcial deja solo los 4 últimos", "12345678".ocultarParcial() == "****5678", "Obtenido '${"12345678".ocultarParcial()}'")
check("ocultarParcial oculta todo si length <= 4", "123".ocultarParcial() == "***" && "abcd".ocultarParcial() == "****", "Obtenido '${"123".ocultarParcial()}'")
'''
    },
    {
        "id": "kt-06-scope",
        "index": 6,
        "module": "Funciones idiomáticas",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Scope functions: let, apply y also",
        "summary": "Encadena transformaciones, nulos y configuración de objetos con el estilo propio de Kotlin.",
        "theory": [
            {
                "type": "p",
                "text": "Kotlin incluye funciones de alcance muy usadas en Android y backend. Las tres más frecuentes en el día a día son let, apply y also."
            },
            {
                "type": "table",
                "headers": ["Función", "Referencia", "Qué devuelve", "Uso típico"],
                "rows": [
                    ["let", "it", "Resultado de la lambda", "Ejecutar algo solo si x != null (x?.let { ... })"],
                    ["apply", "this", "El propio objeto", "Configurar propiedades al construir un objeto"],
                    ["also", "it", "El propio objeto", "Efectos secundarios (logs, auditoría) en medio de una cadena"],
                ]
            },
            {
                "type": "code",
                "label": "Configurar con apply y transformar con let",
                "code": 'val cfg = ConfigConexion().apply {\n    host = "127.0.0.1"\n    puerto = 5432\n}\nval texto = token?.let { "Bearer $it" } ?: "Sin token"'
            },
            {
                "type": "tip",
                "text": "No anides varios let/apply seguidos si reduce la legibilidad: un if claro siempre gana a tres it anidados."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve la función apply { ... }?",
            "options": [
                "Unit siempre",
                "El propio objeto receptor ya configurado",
                "La última línea de la lambda"
            ],
            "answer": 1,
            "explanation": "apply configura con this y devuelve el mismo objeto; ideal para inicializar objetos mutables."
        },
        "task": "Usa apply y let para implementar construirConfig(host, puerto, ssl) y cabeceraAuth(token).",
        "requirements": [
            "construirConfig(host: String, puerto: Int, ssl: Boolean): ConfigCliente crea y devuelve un ConfigCliente configurado con apply.",
            "cabeceraAuth(token: String?): String? usa ?.trim()?.takeIf { it.isNotEmpty() }?.let { \"Bearer $it\" } (devuelve null si token es null o vacío)."
        ],
        "starter_code": '''class ConfigCliente {
    var host: String = "localhost"
    var puerto: Int = 80
    var usarSsl: Boolean = false
    fun urlBase(): String = "${if (usarSsl) "https" else "http"}://$host:$puerto"
}

fun construirConfig(host: String, puerto: Int, ssl: Boolean): ConfigCliente {
    return ConfigCliente()
}

fun cabeceraAuth(token: String?): String? {
    return null
}

fun main() {
    println(construirConfig("api.local", 8443, true).urlBase())
    println(cabeceraAuth("abc123"))
}
''',
        "hints": [
            "ConfigCliente().apply { this.host = host; this.puerto = puerto; this.usarSsl = ssl }.",
            "token?.trim()?.takeIf { it.isNotEmpty() }?.let { \"Bearer $it\" }."
        ],
        "solution": '''class ConfigCliente {
    var host: String = "localhost"
    var puerto: Int = 80
    var usarSsl: Boolean = false
    fun urlBase(): String = "${if (usarSsl) "https" else "http"}://$host:$puerto"
}

fun construirConfig(host: String, puerto: Int, ssl: Boolean): ConfigCliente =
    ConfigCliente().apply {
        this.host = host
        this.puerto = puerto
        this.usarSsl = ssl
    }

fun cabeceraAuth(token: String?): String? =
    token?.trim()?.takeIf { it.isNotEmpty() }?.let { "Bearer $it" }

fun main() {
    println(construirConfig("api.local", 8443, true).urlBase())
    println(cabeceraAuth("abc123"))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val c = construirConfig("api.local", 8443, true)
check("construirConfig rellena host, puerto y usarSsl", c.urlBase() == "https://api.local:8443", "Obtenido '${c.urlBase()}'")
val c2 = construirConfig("127.0.0.1", 8765, false)
check("Funciona también con HTTP", c2.urlBase() == "http://127.0.0.1:8765", "Obtenido '${c2.urlBase()}'")
check("cabeceraAuth antepone 'Bearer ' limpiando espacios", cabeceraAuth("  xyz ") == "Bearer xyz", "Obtenido '${cabeceraAuth("  xyz ")}'")
check("cabeceraAuth devuelve null ante null o blanco", cabeceraAuth(null) == null && cabeceraAuth("   ") == null, "Debe devolver null.")
'''
    },

    # =========================================================================
    # MÓDULO 3: CLASES Y COLECCIONES
    # =========================================================================
    {
        "id": "kt-07-data-class",
        "index": 7,
        "module": "Clases y colecciones",
        "level": "Básico",
        "duration": "6 min",
        "title": "data class, copy() y desestructuración",
        "summary": "Crea modelos inmutables concisos con equals, hashCode, toString y copy generados automáticamente.",
        "theory": [
            {
                "type": "p",
                "text": "Una data class en Kotlin es el equivalente directo a un record de C#. Genera equals(), hashCode(), toString(), copy() y las funciones componentN() que permiten desestructurar sus campos."
            },
            {
                "type": "code",
                "label": "copy() y desestructuración",
                "code": 'data class Usuario(val id: Int, val nombre: String, val activo: Boolean = true)\n\nval u1 = Usuario(1, "Elena")\nval u2 = u1.copy(activo = false)     // copia inmutable\nval (id, nombre) = u1                // desestructuración\nprintln("$id -> $nombre (igual=${u1 == u2})")'
            },
            {
                "type": "tip",
                "text": "Usa val en todas las propiedades de tus data class para que funcionen de forma predecible en Jetpack Compose, Sets y claves de Map."
            }
        ],
        "quiz": {
            "question": "Dada data class Punto(val x: Int, val y: Int), ¿qué devuelve Punto(2, 3) == Punto(2, 3)?",
            "options": [
                "false, porque son dos instancias distintas en memoria",
                "true, porque data class compara estructuralmente por sus propiedades",
                "Error de compilación"
            ],
            "answer": 1,
            "explanation": "El compilador genera equals() y hashCode() comparando los valores del constructor primario."
        },
        "task": "Con data class Articulo(val id: Int, val nombre: String, val precio: Double, val stock: Int), implementa aplicarRebaja y reponerStock devolviendo copias con copy().",
        "requirements": [
            "aplicarRebaja(a: Articulo, porcentaje: Double): Articulo devuelve una copia con precio rebajado y redondeado a 2 decimales (valida porcentaje in 0.0..100.0 con require).",
            "reponerStock(a: Articulo, cantidad: Int): Articulo devuelve una copia sumando cantidad al stock (valida cantidad > 0 con require)."
        ],
        "starter_code": '''import kotlin.math.roundToInt

data class Articulo(val id: Int, val nombre: String, val precio: Double, val stock: Int)

fun aplicarRebaja(a: Articulo, porcentaje: Double): Articulo {
    return a
}

fun reponerStock(a: Articulo, cantidad: Int): Articulo {
    return a
}

fun main() {
    val orig = Articulo(1, "Monitor", 200.0, 5)
    println(aplicarRebaja(orig, 15.0))
    println(reponerStock(orig, 10))
}
''',
        "hints": [
            "val nuevo = (a.precio * (1.0 - porcentaje / 100.0) * 100.0).roundToInt() / 100.0; return a.copy(precio = nuevo).",
            "return a.copy(stock = a.stock + cantidad)."
        ],
        "solution": '''import kotlin.math.roundToInt

data class Articulo(val id: Int, val nombre: String, val precio: Double, val stock: Int)

fun aplicarRebaja(a: Articulo, porcentaje: Double): Articulo {
    require(porcentaje in 0.0..100.0) { "Porcentaje inválido" }
    val nuevoPrecio = (a.precio * (1.0 - porcentaje / 100.0) * 100.0).roundToInt() / 100.0
    return a.copy(precio = nuevoPrecio)
}

fun reponerStock(a: Articulo, cantidad: Int): Articulo {
    require(cantidad > 0) { "La cantidad debe ser positiva" }
    return a.copy(stock = a.stock + cantidad)
}

fun main() {
    val orig = Articulo(1, "Monitor", 200.0, 5)
    println(aplicarRebaja(orig, 15.0))
    println(reponerStock(orig, 10))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val a = Articulo(1, "Monitor", 200.0, 5)
val reb = aplicarRebaja(a, 15.0)
check("aplicarRebaja devuelve copia con precio 170.0 y conserva resto", reb == Articulo(1, "Monitor", 170.0, 5) && a.precio == 200.0, "Obtenido $reb")
val rep = reponerStock(a, 7)
check("reponerStock suma unidades inmutablemente", rep == Articulo(1, "Monitor", 200.0, 12), "Obtenido $rep")
val err = try { reponerStock(a, 0); false } catch (_: IllegalArgumentException) { true }
check("Valida cantidad > 0 con IllegalArgumentException", err, "Usa require(cantidad > 0).")
'''
    },
    {
        "id": "kt-08-sealed-class",
        "index": 8,
        "module": "Clases y colecciones",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "sealed interface y when exhaustivo",
        "summary": "Modela estados de UI o resultados de red sin estados imposibles, verificado por el compilador.",
        "theory": [
            {
                "type": "p",
                "text": "Es uno de los patrones más queridos de Kotlin (esencial en Android/Compose y backends). Un sealed interface restringe todas sus implementaciones posibles al mismo paquete. Así, un when no necesita else y el compilador te avisa si olvidas tratar un estado nuevo."
            },
            {
                "type": "code",
                "label": "Smart cast automático dentro de when",
                "code": 'sealed interface Resultado {\n    data object Cargando : Resultado\n    data class Exito(val datos: List<String>) : Resultado\n    data class Error(val mensaje: String) : Resultado\n}\n\nfun describir(r: Resultado): String = when (r) {\n    Resultado.Cargando -> "Cargando..."\n    is Resultado.Exito -> "${r.datos.size} elementos"\n    is Resultado.Error -> "Fallo: ${r.mensaje}"\n}'
            },
            {
                "type": "tip",
                "text": "Fíjate en el smart cast: tras `is Resultado.Error`, Kotlin ya sabe que `r` tiene la propiedad `.mensaje` sin hacer cast manual."
            }
        ],
        "quiz": {
            "question": "¿Por qué data object es ideal para el estado Cargando dentro de un sealed interface?",
            "options": [
                "Porque crea millones de instancias distintas",
                "Porque es un singleton sin datos con toString() legible",
                "Porque permite heredar de String"
            ],
            "answer": 1,
            "explanation": "Al no llevar parámetros, una única instancia singleton ahorra memoria y ofrece toString()/equals() limpios."
        },
        "task": "Completa la función describirEstado(estado: EstadoUi): String manejando exhaustivamente las 3 variantes de EstadoUi.",
        "requirements": [
            "EstadoUi.Cargando -> \"Cargando datos...\"",
            "EstadoUi.Exito -> si items está vacío devuelve \"Sin resultados\"; si no, \"Mostrando {n} elementos\".",
            "EstadoUi.Fallo -> \"Error {codigo}: {mensaje}\"."
        ],
        "starter_code": '''sealed interface EstadoUi {
    data object Cargando : EstadoUi
    data class Exito(val items: List<String>) : EstadoUi
    data class Fallo(val codigo: Int, val mensaje: String) : EstadoUi
}

fun describirEstado(estado: EstadoUi): String = when (estado) {
    EstadoUi.Cargando -> ""
    is EstadoUi.Exito -> ""
    is EstadoUi.Fallo -> ""
}

fun main() {
    println(describirEstado(EstadoUi.Cargando))
    println(describirEstado(EstadoUi.Exito(listOf("A", "B"))))
    println(describirEstado(EstadoUi.Fallo(404, "No encontrado")))
}
''',
        "hints": [
            "En is EstadoUi.Exito usa if (estado.items.isEmpty()) \"Sin resultados\" else \"Mostrando ${estado.items.size} elementos\".",
            "En is EstadoUi.Fallo devuelve \"Error ${estado.codigo}: ${estado.mensaje}\"."
        ],
        "solution": '''sealed interface EstadoUi {
    data object Cargando : EstadoUi
    data class Exito(val items: List<String>) : EstadoUi
    data class Fallo(val codigo: Int, val mensaje: String) : EstadoUi
}

fun describirEstado(estado: EstadoUi): String = when (estado) {
    EstadoUi.Cargando -> "Cargando datos..."
    is EstadoUi.Exito ->
        if (estado.items.isEmpty()) "Sin resultados"
        else "Mostrando ${estado.items.size} elementos"
    is EstadoUi.Fallo -> "Error ${estado.codigo}: ${estado.mensaje}"
}

fun main() {
    println(describirEstado(EstadoUi.Cargando))
    println(describirEstado(EstadoUi.Exito(listOf("A", "B"))))
    println(describirEstado(EstadoUi.Fallo(404, "No encontrado")))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
check("Estado Cargando", describirEstado(EstadoUi.Cargando) == "Cargando datos...", "Obtenido '${describirEstado(EstadoUi.Cargando)}'")
check("Exito vacío -> 'Sin resultados'", describirEstado(EstadoUi.Exito(emptyList())) == "Sin resultados", "Obtenido '${describirEstado(EstadoUi.Exito(emptyList()))}'")
check("Exito con elementos -> 'Mostrando N elementos'", describirEstado(EstadoUi.Exito(listOf("X", "Y", "Z"))) == "Mostrando 3 elementos", "Obtenido '${describirEstado(EstadoUi.Exito(listOf("X", "Y", "Z")))}'")
check("Fallo -> 'Error codigo: mensaje'", describirEstado(EstadoUi.Fallo(500, "Caído")) == "Error 500: Caído", "Obtenido '${describirEstado(EstadoUi.Fallo(500, "Caído"))}'")
'''
    },
    {
        "id": "kt-09-colecciones",
        "index": 9,
        "module": "Clases y colecciones",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Colecciones funcionales: filter, map y groupBy",
        "summary": "Transforma y agrupa listas inmutables de forma declarativa (el equivalente a LINQ en Kotlin).",
        "theory": [
            {
                "type": "p",
                "text": "En Kotlin listOf() y mapOf() son de solo lectura por defecto (si necesitas mutarlas usas mutableListOf() / mutableMapOf()). Sus operadores funcionales permiten encadenar filtros, ordenaciones y agrupaciones sin bucles verbosos."
            },
            {
                "type": "code",
                "label": "groupBy + mapValues + sumOf",
                "code": 'val porCliente: Map<String, Double> = pedidos\n    .filter { it.pagado }\n    .groupBy { it.cliente }\n    .mapValues { (_, lista) -> lista.sumOf { it.importe } }'
            },
            {
                "type": "tip",
                "text": "Cuando una lambda tiene un único parámetro, Kotlin te regala el nombre implícito `it`."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre listOf(1, 2, 3) y mutableListOf(1, 2, 3)?",
            "options": [
                "listOf es de solo lectura (no tiene .add()); mutableListOf sí permite añadir y eliminar",
                "mutableListOf no se puede ordenar",
                "listOf solo admite enteros"
            ],
            "answer": 0,
            "explanation": "Separar List (solo lectura) de MutableList protege tus datos contra modificaciones accidentales."
        },
        "task": "Implementa topPagados(pedidos, limite) y totalesPorCliente(pedidos) usando operadores funcionales.",
        "requirements": [
            "topPagados(pedidos: List<Pedido>, limite: Int): List<String> filtra pagado == true, ordena por importe descendente, toma limite y devuelve los nombres de cliente.",
            "totalesPorCliente(pedidos: List<Pedido>): Map<String, Double> agrupa los pedidos pagados por cliente y suma sus importes redondeados a 2 decimales."
        ],
        "starter_code": '''import kotlin.math.roundToInt

data class Pedido(val cliente: String, val importe: Double, val pagado: Boolean)

fun topPagados(pedidos: List<Pedido>, limite: Int): List<String> {
    return emptyList()
}

fun totalesPorCliente(pedidos: List<Pedido>): Map<String, Double> {
    return emptyMap()
}

fun main() {
    val muestra = listOf(
        Pedido("Ana", 45.5, true),
        Pedido("Luis", 300.0, false),
        Pedido("Marta", 120.0, true),
        Pedido("Ana", 14.5, true),
    )
    println(topPagados(muestra, 2))
    println(totalesPorCliente(muestra))
}
''',
        "hints": [
            "pedidos.filter { it.pagado }.sortedByDescending { it.importe }.take(limite).map { it.cliente }.",
            "En totalesPorCliente usa groupBy { it.cliente }.mapValues { (_, ps) -> (ps.sumOf { it.importe } * 100.0).roundToInt() / 100.0 }."
        ],
        "solution": '''import kotlin.math.roundToInt

data class Pedido(val cliente: String, val importe: Double, val pagado: Boolean)

fun topPagados(pedidos: List<Pedido>, limite: Int): List<String> =
    pedidos
        .filter { it.pagado }
        .sortedByDescending { it.importe }
        .take(limite)
        .map { it.cliente }

fun totalesPorCliente(pedidos: List<Pedido>): Map<String, Double> =
    pedidos
        .filter { it.pagado }
        .groupBy { it.cliente }
        .mapValues { (_, ps) -> (ps.sumOf { it.importe } * 100.0).roundToInt() / 100.0 }

fun main() {
    val muestra = listOf(
        Pedido("Ana", 45.5, true),
        Pedido("Luis", 300.0, false),
        Pedido("Marta", 120.0, true),
        Pedido("Ana", 14.5, true),
    )
    println(topPagados(muestra, 2))
    println(totalesPorCliente(muestra))
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val muestra = listOf(
    Pedido("Ana", 45.5, true),
    Pedido("Luis", 300.0, false),
    Pedido("Marta", 120.0, true),
    Pedido("Ana", 14.5, true),
)
check("topPagados devuelve [Marta, Ana]", topPagados(muestra, 2) == listOf("Marta", "Ana"), "Obtenido ${topPagados(muestra, 2)}")
check("totalesPorCliente agrupa solo pagados", totalesPorCliente(muestra) == mapOf("Ana" to 60.0, "Marta" to 120.0), "Obtenido ${totalesPorCliente(muestra)}")
check("Redondea 0.1 + 0.2 == 0.3", totalesPorCliente(listOf(Pedido("A", 0.1, true), Pedido("A", 0.2, true))) == mapOf("A" to 0.3), "Recuerda redondear a 2 decimales.")
'''
    },

    # =========================================================================
    # MÓDULO 4: FICHEROS Y DATOS
    # =========================================================================
    {
        "id": "kt-10-leer-archivos",
        "index": 10,
        "module": "Ficheros y datos",
        "level": "Práctico",
        "duration": "7 min",
        "title": "Leer archivos UTF-8 con java.io.File",
        "summary": "Aprovecha las extensiones idiomáticas de Kotlin sobre File (readLines, useLines) con cierre automático.",
        "theory": [
            {
                "type": "p",
                "text": "Kotlin convierte la lectura de archivos de Java en una sola línea limpia usando UTF-8 por defecto. File(ruta).readLines() lee archivos pequeños y File(ruta).useLines { seq -> ... } hace streaming cerrando automáticamente el recurso (equivalente a with open / using)."
            },
            {
                "type": "code",
                "label": "Leer y filtrar con useLines",
                "code": 'import java.io.File\n\nval limpias = File("tareas.txt").useLines { lineas ->\n    lineas.map { it.trim() }\n          .filter { it.isNotEmpty() }\n          .toList()\n}'
            },
            {
                "type": "tip",
                "text": "Abre la pestaña «Archivos y API» para ver el archivo real tareas.txt de tu carpeta de trabajo."
            }
        ],
        "quiz": {
            "question": "¿Por qué useLines { ... } es mejor que readLines() para archivos de varios cientos de megas?",
            "options": [
                "Porque cifra el archivo",
                "Porque procesa una línea a la vez como Sequence sin cargar todo el archivo en memoria",
                "Porque ignora comentarios automáticamente"
            ],
            "answer": 1,
            "explanation": "useLines abre el BufferedReader, te pasa una Sequence perezosa y lo cierra al salir del bloque."
        },
        "task": "Implementa cargarTareas(ruta: String): List<String> leyendo tareas.txt y omitiendo líneas vacías y comentarios (#).",
        "requirements": [
            "Si el archivo no existe (!file.exists()), devuelve emptyList().",
            "Aplica trim() a cada línea en UTF-8.",
            "Descarta líneas vacías y las que empiecen por '#'."
        ],
        "starter_code": '''import java.io.File

fun cargarTareas(ruta: String): List<String> {
    return emptyList()
}

fun main() {
    cargarTareas("tareas.txt").forEach { println("- $it") }
}
''',
        "hints": [
            "val f = File(ruta); if (!f.exists()) return emptyList()",
            "f.readLines(Charsets.UTF_8).map { it.trim() }.filter { it.isNotEmpty() && !it.startsWith(\"#\") }"
        ],
        "solution": '''import java.io.File

fun cargarTareas(ruta: String): List<String> {
    val file = File(ruta)
    if (!file.exists()) return emptyList()
    return file.useLines(Charsets.UTF_8) { seq ->
        seq.map { it.trim() }
            .filter { it.isNotEmpty() && !it.startsWith("#") }
            .toList()
    }
}

fun main() {
    cargarTareas("tareas.txt").forEach { println("- $it") }
}
''',
        "sandbox_files": {
            "tareas.txt": "# Sprint actual\nRepasar Null Safety\n\n  Probar corrutinas async  \n# Opcional\nConectar cliente HTTP\n"
        },
        "api_endpoints": [],
        "tests_code": r'''
val esp = listOf("Repasar Null Safety", "Probar corrutinas async", "Conectar cliente HTTP")
val r = cargarTareas("tareas.txt")
check("Lee tareas.txt limpiando espacios, vacías y comentarios", r == esp, "Obtenido $r")
check("Archivo inexistente devuelve lista vacía", cargarTareas("no_existe_kt.txt").isEmpty(), "Debe devolver emptyList().")
'''
    },
    {
        "id": "kt-11-escribir-csv",
        "index": 11,
        "module": "Ficheros y datos",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Escribir archivos y resumir CSV",
        "summary": "Parsea ventas.csv con toDoubleOrNull() / toIntOrNull() y guarda un informe con writeText y appendText.",
        "theory": [
            {
                "type": "p",
                "text": "A diferencia de C# donde debes preocuparte de la coma regional en decimal.Parse, toDoubleOrNull() en Kotlin siempre usa punto decimal y devuelve null en lugar de lanzar excepción si la celda está corrupta."
            },
            {
                "type": "code",
                "label": "writeText (sobrescribe) vs appendText (añade)",
                "code": 'import java.io.File\n\nFile("diario.txt").appendText("[INFO] Nueva entrada\\n", Charsets.UTF_8)\nFile("resumen.txt").writeText("Total: 150.0 EUR\\n", Charsets.UTF_8)'
            },
            {
                "type": "tip",
                "text": "Pulsa «Ejecutar» y comprueba en «Archivos y API» cómo aparece resumen.txt con etiqueta «Nuevo»."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve \"abc\".toIntOrNull() en Kotlin?",
            "options": [
                "0",
                "Lanza NumberFormatException",
                "null"
            ],
            "answer": 2,
            "explanation": "Las funciones *OrNull() se combinan de maravilla con `?: continue` o `mapNotNull`."
        },
        "task": "Implementa resumirVentas(rutaCsv: String, rutaSalida: String): Double que lea ventas.csv (producto,precio,unidades), calcule el total válido y escriba el resumen en rutaSalida.",
        "requirements": [
            "Salta la cabecera e ignora filas vacías o corruptas usando toDoubleOrNull() y toIntOrNull().",
            "Redondea el total a 2 decimales y devuélvelo.",
            "Guarda en rutaSalida exactamente dos líneas: \"filas={validas}\" y \"total={total}\" (separadas por \\n)."
        ],
        "starter_code": '''import java.io.File
import kotlin.math.roundToInt

fun resumirVentas(rutaCsv: String, rutaSalida: String): Double {
    return 0.0
}

fun main() {
    val total = resumirVentas("ventas.csv", "resumen.txt")
    println("Total ventas: $total EUR")
}
''',
        "hints": [
            "Usa File(rutaCsv).readLines().drop(1) para saltar la cabecera.",
            "Divide con split(',') y comprueba val precio = cols[1].trim().toDoubleOrNull() ?: continue."
        ],
        "solution": r'''import java.io.File
import kotlin.math.roundToInt

fun resumirVentas(rutaCsv: String, rutaSalida: String): Double {
    var validas = 0
    var suma = 0.0
    for (linea in File(rutaCsv).readLines(Charsets.UTF_8).drop(1)) {
        val cols = linea.split(',')
        if (cols.size < 3) continue
        val precio = cols[1].trim().toDoubleOrNull() ?: continue
        val uds = cols[2].trim().toIntOrNull() ?: continue
        validas++
        suma += precio * uds
    }
    val total = (suma * 100.0).roundToInt() / 100.0
    File(rutaSalida).writeText("filas=$validas\ntotal=$total\n", Charsets.UTF_8)
    return total
}

fun main() {
    val total = resumirVentas("ventas.csv", "resumen.txt")
    println("Total ventas: $total EUR")
}
''',
        "sandbox_files": {
            "ventas.csv": "producto,precio,unidades\nCafé,12.50,4\nTaza,9.00,5\nError,N/A,2\nFiltro,4.20,10\n"
        },
        "api_endpoints": [],
        "tests_code": r'''
val total = resumirVentas("ventas.csv", "resumen_test.json")
check("Calcula el total ignorando la fila corrupta (50 + 45 + 42 = 137.0)", total == 137.0, "Obtenido $total")
val f = java.io.File("resumen_test.json")
check("Escribe filas=3 y total=137.0 en el archivo de salida",
    f.exists() && f.readLines().map { it.trim() } == listOf("filas=3", "total=137.0"),
    if (f.exists()) "Contenido: ${f.readText()}" else "No se creó el archivo.")
'''
    },

    # =========================================================================
    # MÓDULO 5: CORRUTINAS Y APIS HTTP
    # =========================================================================
    {
        "id": "kt-12-corrutinas-suspend",
        "index": 12,
        "module": "Corrutinas y APIs",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "Corrutinas reales: suspend, async y await",
        "summary": "Lanza tareas en paralelo sin bloquear hilos usando kotlinx.coroutines y concurrencia estructurada.",
        "theory": [
            {
                "type": "p",
                "text": "Las corrutinas son hilos ligerísimos de Kotlin. Una función marcada con suspend puede pausarse (por ejemplo con delay() o esperando una API) sin bloquear el hilo. Dentro de coroutineScope { ... }, async { ... } lanza trabajo concurrente y .await() recoge su resultado."
            },
            {
                "type": "code",
                "label": "Ejecutar dos llamadas en paralelo con async",
                "code": 'import kotlinx.coroutines.*\n\nsuspend fun cargarPerfil(): Pair<String, Int> = coroutineScope {\n    val nombreDef = async { delay(100); "Elena" }\n    val puntosDef = async { delay(100); 420 }\n    // Ambas tardan ~100 ms en total, NO 200 ms\n    nombreDef.await() to puntosDef.await()\n}'
            },
            {
                "type": "warn",
                "text": "Si llamas a async { ... }.await() en la misma línea una tras otra, las ejecutas en serie en vez de en paralelo. Lanza primero ambos async y haz await() después."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene usar delay(100) en vez de Thread.sleep(100) dentro de una corrutina?",
            "options": [
                "delay() suspende la corrutina liberando el hilo para otras tareas; Thread.sleep() bloquea el hilo entero",
                "Thread.sleep() no existe en JVM",
                "delay() es en segundos y sleep() en milisegundos"
            ],
            "answer": 0,
            "explanation": "Suspender sin bloquear permite miles de corrutinas activas sobre muy pocos hilos."
        },
        "task": "Implementa cargarResumenParalelo(obtenerA, obtenerB) que ejecute ambas lambdas suspend EN PARALELO dentro de coroutineScope y devuelva la suma de sus resultados.",
        "requirements": [
            "Usa coroutineScope { ... } con dos bloques async.",
            "Ejecuta ambas lambdas concurrentemente (la prueba comprueba que dos tareas de 150 ms terminen en menos de 260 ms en total).",
            "Devuelve a.await() + b.await()."
        ],
        "starter_code": '''import kotlinx.coroutines.*
import kotlin.system.measureTimeMillis

suspend fun cargarResumenParalelo(
    obtenerA: suspend () -> Int,
    obtenerB: suspend () -> Int,
): Int {
    // Lanza obtenerA y obtenerB en paralelo con coroutineScope + async
    return 0
}

fun main() = runBlocking {
    val ms = measureTimeMillis {
        val total = cargarResumenParalelo(
            obtenerA = { delay(150); 25 },
            obtenerB = { delay(150); 17 },
        )
        println("Total: $total")
    }
    println("Tiempo: $ms ms")
}
''',
        "hints": [
            "Envuelve el cuerpo en coroutineScope { val d1 = async { obtenerA() }; val d2 = async { obtenerB() }; d1.await() + d2.await() }.",
            "Lanza los dos async ANTES de llamar a await()."
        ],
        "solution": '''import kotlinx.coroutines.*
import kotlin.system.measureTimeMillis

suspend fun cargarResumenParalelo(
    obtenerA: suspend () -> Int,
    obtenerB: suspend () -> Int,
): Int = coroutineScope {
    val defA = async { obtenerA() }
    val defB = async { obtenerB() }
    defA.await() + defB.await()
}

fun main() = runBlocking {
    val ms = measureTimeMillis {
        val total = cargarResumenParalelo(
            obtenerA = { delay(150); 25 },
            obtenerB = { delay(150); 17 },
        )
        println("Total: $total")
    }
    println("Tiempo: $ms ms")
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val t0 = System.nanoTime()
val suma = cargarResumenParalelo(
    obtenerA = { delay(160); 30 },
    obtenerB = { delay(160); 12 },
)
val elapsed = (System.nanoTime() - t0) / 1_000_000L
check("Devuelve la suma correcta (30 + 12 = 42)", suma == 42, "Obtenido $suma")
check("Ejecuta realmente en paralelo (< 280 ms para dos delay(160))", elapsed < 280, "Tardó ${elapsed} ms (parece secuencial; lanza ambos async antes de await).")
'''
    },
    {
        "id": "kt-13-http-get",
        "index": 13,
        "module": "Corrutinas y APIs",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Peticiones HTTP GET con HttpClient",
        "summary": "Consulta la API REST local usando java.net.http.HttpClient (integrado en JDK 21) sin librerías externas.",
        "theory": [
            {
                "type": "p",
                "text": "Al correr sobre JDK 21, Kotlin tiene acceso directo a java.net.http.HttpClient: limpio, moderno y con soporte de códigos HTTP y cabeceras. Para no bloquear hilos en una app con corrutinas, envuélvelo en withContext(Dispatchers.IO)."
            },
            {
                "type": "code",
                "label": "GET HTTP en Kotlin con JDK 21",
                "code": 'import java.net.URI\nimport java.net.http.HttpClient\nimport java.net.http.HttpRequest\nimport java.net.http.HttpResponse\n\nval client = HttpClient.newHttpClient()\nval req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:8765/api/mock/libros"))\n    .GET().build()\nval resp = client.send(req, HttpResponse.BodyHandlers.ofString())\nprintln("HTTP ${resp.statusCode()}: ${resp.body()}")'
            },
            {
                "type": "tip",
                "text": "Puedes probar la API local desde la pestaña «Archivos y API» antes de lanzar tu código."
            }
        ],
        "quiz": {
            "question": "¿En qué Dispatcher de corrutinas conviene ejecutar llamadas HTTP o lectura de disco bloqueantes?",
            "options": [
                "Dispatchers.Main",
                "Dispatchers.IO",
                "Dispatchers.Unconfined"
            ],
            "answer": 1,
            "explanation": "Dispatchers.IO mantiene un pool optimizado para operaciones de entrada/salida (red, archivos, BD)."
        },
        "task": "Implementa consultarEndpoint(url: String): Pair<Int, String> y contarLibrosDisponibles(): Int consultando http://127.0.0.1:8765/api/mock/libros?disponible=true.",
        "requirements": [
            "consultarEndpoint(url) hace un GET real y devuelve Pair(statusCode, body).",
            "contarLibrosDisponibles() consulta http://127.0.0.1:8765/api/mock/libros?disponible=true y cuenta cuántos objetos contienen \"titulo\" (pista: Regex(\"\\\"titulo\\\"\\\\s*:\").findAll(body).count())."
        ],
        "starter_code": '''import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

fun consultarEndpoint(url: String): Pair<Int, String> {
    return 0 to ""
}

fun contarLibrosDisponibles(): Int {
    return 0
}

fun main() {
    val (status, body) = consultarEndpoint("http://127.0.0.1:8765/api/mock/libros?disponible=true")
    println("HTTP $status -> ${contarLibrosDisponibles()} disponibles")
    println(body.take(140) + "...")
}
''',
        "hints": [
            "Usa HttpClient.newHttpClient().send(req, HttpResponse.BodyHandlers.ofString(Charsets.UTF_8)).",
            "Devuelve resp.statusCode() to resp.body()."
        ],
        "solution": r'''import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

private val http = HttpClient.newHttpClient()

fun consultarEndpoint(url: String): Pair<Int, String> {
    val req = HttpRequest.newBuilder(URI.create(url)).GET().build()
    val resp = http.send(req, HttpResponse.BodyHandlers.ofString(Charsets.UTF_8))
    return resp.statusCode() to resp.body()
}

fun contarLibrosDisponibles(): Int {
    val (status, body) = consultarEndpoint("http://127.0.0.1:8765/api/mock/libros?disponible=true")
    if (status != 200) return 0
    return Regex("\"titulo\"\\s*:").findAll(body).count()
}

fun main() {
    val (status, body) = consultarEndpoint("http://127.0.0.1:8765/api/mock/libros?disponible=true")
    println("HTTP $status -> ${contarLibrosDisponibles()} disponibles")
    println(body.take(140) + "...")
}
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/libros?disponible=true",
                "description": "Devuelve los 3 libros disponibles del catálogo en JSON."
            }
        ],
        "tests_code": r'''
val (st, body) = consultarEndpoint("http://127.0.0.1:8765/api/mock/libros")
check("consultarEndpoint devuelve HTTP 200 y cuerpo JSON", st == 200 && body.contains("Python Fluido"), "status=$st")
val (st404, _) = consultarEndpoint("http://127.0.0.1:8765/api/mock/clima?ciudad=Atlantis")
check("Devuelve código 404 sin lanzar excepción", st404 == 404, "Obtenido status=$st404")
val n = contarLibrosDisponibles()
check("contarLibrosDisponibles() == 3", n == 3, "Esperado 3, obtenido $n")
'''
    },
    {
        "id": "kt-14-proyecto-final",
        "index": 14,
        "module": "Corrutinas y APIs",
        "level": "Proyecto",
        "duration": "12 min",
        "title": "Proyecto final: clima en paralelo + sealed + archivo",
        "summary": "Combina todo Kotlin: corrutinas async en Dispatchers.IO, sealed interface, HttpClient y escritura en disco.",
        "theory": [
            {
                "type": "p",
                "text": "Vas a construir un pequeño servicio real idiomático en Kotlin: recibe una lista de ciudades, consulta /api/mock/clima?ciudad=... en paralelo con async(Dispatchers.IO), codificando tildes con URLEncoder.encode(ciudad, UTF_8), modela cada resultado con un sealed interface y guarda el informe final en clima_reporte.txt."
            },
            {
                "type": "code",
                "label": "map + async + awaitAll()",
                "code": 'val resultados = coroutineScope {\n    ciudades.map { ciudad ->\n        async(Dispatchers.IO) { consultarUna(ciudad) }\n    }.awaitAll()\n}'
            },
            {
                "type": "tip",
                "text": "awaitAll() espera a todas las corrutinas en paralelo y conserva el mismo orden que la lista original de ciudades."
            }
        ],
        "quiz": {
            "question": "¿Mantiene ciudades.map { async { ... } }.awaitAll() el orden original de las ciudades?",
            "options": [
                "No, las devuelve en orden aleatorio según cuál responda antes",
                "Sí, devuelve los resultados en el mismo orden que la lista de Deferred",
                "Las ordena alfabéticamente"
            ],
            "answer": 1,
            "explanation": "Aunque las peticiones se ejecutan en paralelo y acaben en distinto momento, awaitAll() respeta el orden de la lista."
        },
        "task": "Implementa consultarClimasYGuardar(ciudades: List<String>, rutaArchivo: String): List<ResultadoClima>.",
        "requirements": [
            "Consulta cada ciudad en paralelo contra http://127.0.0.1:8765/api/mock/clima?ciudad=... codificando con URLEncoder.encode(ciudad, Charsets.UTF_8).",
            "Si responde 200, extrae temp_c (Int) y devuelve ResultadoClima.Ok(ciudad, tempC).",
            "Si responde 404 (u otro código != 200), devuelve ResultadoClima.NoEncontrada(ciudad).",
            "Escribe una línea por resultado en rutaArchivo: \"{ciudad}: {tempC}C\" para Ok y \"{ciudad}: N/D\" para NoEncontrada, y devuelve la lista."
        ],
        "starter_code": '''import java.io.File
import java.net.URI
import java.net.URLEncoder
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse
import kotlinx.coroutines.*

sealed interface ResultadoClima {
    data class Ok(val ciudad: String, val tempC: Int) : ResultadoClima
    data class NoEncontrada(val ciudad: String) : ResultadoClima
}

suspend fun consultarClimasYGuardar(
    ciudades: List<String>,
    rutaArchivo: String,
): List<ResultadoClima> {
    return emptyList()
}

fun main() = runBlocking {
    val res = consultarClimasYGuardar(listOf("Madrid", "Málaga", "Atlantis"), "clima_reporte.txt")
    res.forEach { println(it) }
}
''',
        "hints": [
            "Extrae temp_c del JSON con Regex(\"\\\"temp_c\\\"\\\\s*:\\\\s*(-?\\\\d+)\").find(body)?.groupValues?.get(1)?.toInt().",
            "Genera las líneas con when (r) { is ResultadoClima.Ok -> \"${r.ciudad}: ${r.tempC}C\"; is ResultadoClima.NoEncontrada -> \"${r.ciudad}: N/D\" }."
        ],
        "solution": r'''import java.io.File
import java.net.URI
import java.net.URLEncoder
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse
import kotlinx.coroutines.*

sealed interface ResultadoClima {
    data class Ok(val ciudad: String, val tempC: Int) : ResultadoClima
    data class NoEncontrada(val ciudad: String) : ResultadoClima
}

private val climaHttp = HttpClient.newHttpClient()
private val tempRegex = Regex("\"temp_c\"\\s*:\\s*(-?\\d+)")

suspend fun consultarClimasYGuardar(
    ciudades: List<String>,
    rutaArchivo: String,
): List<ResultadoClima> = coroutineScope {
    val resultados = ciudades.map { ciudad ->
        async(Dispatchers.IO) {
            val encoded = URLEncoder.encode(ciudad, Charsets.UTF_8)
            val url = "http://127.0.0.1:8765/api/mock/clima?ciudad=$encoded"
            val req = HttpRequest.newBuilder(URI.create(url)).GET().build()
            val resp = climaHttp.send(req, HttpResponse.BodyHandlers.ofString(Charsets.UTF_8))
            if (resp.statusCode() == 200) {
                val temp = tempRegex.find(resp.body())?.groupValues?.get(1)?.toIntOrNull()
                if (temp != null) ResultadoClima.Ok(ciudad, temp)
                else ResultadoClima.NoEncontrada(ciudad)
            } else {
                ResultadoClima.NoEncontrada(ciudad)
            }
        }
    }.awaitAll()

    val texto = resultados.joinToString("\n") { r ->
        when (r) {
            is ResultadoClima.Ok -> "${r.ciudad}: ${r.tempC}C"
            is ResultadoClima.NoEncontrada -> "${r.ciudad}: N/D"
        }
    }
    File(rutaArchivo).writeText(if (texto.isEmpty()) "" else "$texto\n", Charsets.UTF_8)
    resultados
}

fun main() = runBlocking {
    val res = consultarClimasYGuardar(listOf("Madrid", "Málaga", "Atlantis"), "clima_reporte.txt")
    res.forEach { println(it) }
}
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/clima?ciudad=Málaga",
                "description": "Ciudades válidas: Madrid (22), Bilbao (16), Valencia (25), Sevilla (29), Málaga (26). Otras -> 404."
            }
        ],
        "tests_code": r'''
val res = consultarClimasYGuardar(listOf("Madrid", "Málaga", "Atlantis"), "nota_test.json")
check("Devuelve 3 resultados en orden original", res.size == 3, "Obtenido ${res.size}")
check("Madrid=22, Málaga=26 (con tilde) y Atlantis=NoEncontrada",
    res == listOf(ResultadoClima.Ok("Madrid", 22), ResultadoClima.Ok("Málaga", 26), ResultadoClima.NoEncontrada("Atlantis")),
    "Obtenido $res")
val f = java.io.File("nota_test.json")
val lineas = if (f.exists()) f.readLines(Charsets.UTF_8) else emptyList()
check("Persiste el informe formateado en disco",
    lineas == listOf("Madrid: 22C", "Málaga: 26C", "Atlantis: N/D"),
    "En disco: $lineas")
'''
    },
]

PLAYGROUND_SANDBOX_FILES = {
    "tareas.txt": "Aprender Kotlin\nDominar Null Safety\nLanzar corrutinas\n",
    "ventas.csv": "producto,precio,unidades\nCafé,12.50,4\nTaza,9.00,5\nFiltro,4.20,10\n",
}

PLAYGROUND_TEMPLATES = [
    {
        "id": "kt-hola",
        "name": "Inicio rápido",
        "code": r'''data class Lenguaje(val nombre: String, val anio: Int)

fun main() {
    val lista = listOf(Lenguaje("Python", 1991), Lenguaje("C#", 2000), Lenguaje("Kotlin", 2011))
    lista.sortedByDescending { it.anio }
        .forEach { println("${it.nombre} (${it.anio})") }
}
'''
    },
    {
        "id": "kt-corrutinas",
        "name": "Corrutinas async",
        "code": r'''import kotlinx.coroutines.*
import kotlin.system.measureTimeMillis

fun main() = runBlocking {
    val ms = measureTimeMillis {
        val a = async { delay(120); "Usuarios cargados" }
        val b = async { delay(120); "Pedidos cargados" }
        println(a.await())
        println(b.await())
    }
    println("Completado en paralelo en $ms ms")
}
'''
    },
    {
        "id": "kt-sealed",
        "name": "Sealed + when",
        "code": r'''sealed interface Respuesta {
    data class Ok(val valor: Int) : Respuesta
    data class Error(val motivo: String) : Respuesta
}

fun main() {
    val casos = listOf(Respuesta.Ok(42), Respuesta.Error("Sin permisos"))
    for (c in casos) {
        val msg = when (c) {
            is Respuesta.Ok -> "Resultado: ${c.valor}"
            is Respuesta.Error -> "Fallo: ${c.motivo}"
        }
        println(msg)
    }
}
'''
    },
    {
        "id": "kt-http",
        "name": "API local + File",
        "code": r'''import java.io.File
import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

fun main() {
    val req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:8765/api/mock/libros")).GET().build()
    val resp = HttpClient.newHttpClient().send(req, HttpResponse.BodyHandlers.ofString())
    File("libros.json").writeText(resp.body())
    println("HTTP ${resp.statusCode()} — guardado en libros.json (${resp.body().length} bytes)")
}
'''
    },
]

CHEATSHEET = [
    {
        "category": "Null Safety y when",
        "items": [
            {"label": "Llamada segura y Elvis", "code": 'val nombre = usuario?.nombre?.trim() ?: "Invitado"'},
            {"label": "Solo si no es null (let)", "code": 'token?.let { println("Bearer $it") }'},
            {"label": "when con rangos", "code": 'when (nota) {\n    in 0.0..<5.0 -> "Suspenso"\n    in 5.0..10.0 -> "Aprobado"\n    else -> "Inválida"\n}'},
            {"label": "Validar argumentos", "code": 'require(precio >= 0.0) { "Precio negativo" }'},
        ],
    },
    {
        "category": "Clases modernas",
        "items": [
            {"label": "data class y copy()", "code": 'data class Producto(val id: Int, val precio: Double)\nval p2 = p1.copy(precio = 29.9)'},
            {"label": "sealed interface", "code": 'sealed interface Estado {\n    data object Cargando : Estado\n    data class Ok(val n: Int) : Estado\n}'},
            {"label": "Función de extensión", "code": 'fun String.esLargo(): Boolean = length > 10'},
            {"label": "Configurar con apply", "code": 'val cfg = Config().apply { puerto = 8080 }'},
        ],
    },
    {
        "category": "Colecciones",
        "items": [
            {"label": "filter, sort y map", "code": 'lista.filter { it.activo }\n     .sortedByDescending { it.total }\n     .map { it.nombre }'},
            {"label": "Agrupar y sumar", "code": 'pedidos.groupBy { it.cliente }\n       .mapValues { (_, l) -> l.sumOf { it.total } }'},
            {"label": "Conversión segura", "code": 'val n = texto.toIntOrNull() ?: 0'},
        ],
    },
    {
        "category": "Ficheros",
        "items": [
            {"label": "Leer en streaming", "code": 'File("datos.txt").useLines { it.toList() }'},
            {"label": "Escribir y añadir", "code": 'File("out.txt").writeText("Hola\\n")\nFile("log.txt").appendText("[INFO] OK\\n")'},
        ],
    },
    {
        "category": "Corrutinas y HTTP",
        "items": [
            {"label": "Paralelo con async", "code": 'coroutineScope {\n    val a = async { tarea1() }\n    val b = async { tarea2() }\n    a.await() + b.await()\n}'},
            {"label": "Lote con awaitAll()", "code": 'items.map { async(Dispatchers.IO) { cargar(it) } }.awaitAll()'},
            {"label": "GET con HttpClient", "code": 'val req = HttpRequest.newBuilder(URI.create(url)).GET().build()\nval res = HttpClient.newHttpClient().send(req, BodyHandlers.ofString())'},
        ],
    },
    {
        "category": "Jetpack Compose, Nav 3 y ViewModel",
        "items": [
            {"label": "Estado con remember", "code": 'var texto by remember { mutableStateOf("") }\nOutlinedTextField(value = texto, onValueChange = { texto = it })'},
            {"label": "LazyColumn con key", "code": 'LazyColumn {\n    items(lista, key = { it.id }) { item -> Text(item.nombre) }\n}'},
            {"label": "Navigation 3 + entryProvider", "code": 'val backStack = rememberNavBackStack(HomeKey)\nNavDisplay(backStack = backStack, entryProvider = entryProvider {\n    entry<HomeKey> { Text("Inicio") }\n})'},
            {"label": "ViewModel + StateFlow", "code": 'private val _uiState = MutableStateFlow(UiState())\nval uiState: StateFlow<UiState> = _uiState.asStateFlow()'},
            {"label": "Side Effects", "code": 'LaunchedEffect(id) { cargar(id) }\nDisposableEffect(id) { abrir(); onDispose { cerrar() } }'},
        ],
    },
]

MODULES.extend(ANDROID_MODULES)
_insert_pos = next((i + 1 for i, l in enumerate(LESSONS) if l["id"] == "kt-08-sealed-class"), len(LESSONS))
LESSONS.insert(_insert_pos, POO_TIPOS_LESSON)
LESSONS.extend(ANDROID_LESSONS)
for _idx, _lesson in enumerate(LESSONS, start=1):
    _lesson["index"] = _idx


def get_public_curriculum():
    lessons = [{k: v for k, v in l.items() if k != "tests_code"} for l in LESSONS]
    return {
        "modules": MODULES,
        "lessons": lessons,
        "playground": {
            "files": PLAYGROUND_SANDBOX_FILES,
            "templates": PLAYGROUND_TEMPLATES,
        },
        "cheatsheet": CHEATSHEET,
    }


def get_lesson_by_id(lesson_id: str):
    for l in LESSONS:
        if l["id"] == lesson_id:
            return l
    return None


COURSE = {
    "id": "kotlin",
    "name": "Kotlin",
    "short": "kt",
    "syntax": "kotlin",
    "extension": ".kt",
    "default_filename": "Main.kt",
    "playground_filename": "Laboratorio.kt",
    "status": "available",
    "runtime": "Kotlin 2.2 (JVM 21)",
    "level_range": "Kotlin + Jetpack Compose",
    "tagline": "Null Safety, POO, corrutinas, Jetpack Compose, Navigation 3, ViewModel y Side Effects",
    "description": (
        "Aprende Kotlin moderno y Android con Jetpack Compose compilando en local con JDK 21: "
        "Null Safety, POO, data/sealed classes, colecciones, corrutinas, @Composable, Modifiers, "
        "Scaffold, State Hoisting, LazyColumn, Navigation 3 (entryProvider), ViewModel/StateFlow y Side Effects."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 7) for l in LESSONS),
    "highlights": ["Null Safety", "Jetpack Compose", "State Hoisting", "LazyColumn", "Navigation 3", "ViewModel / StateFlow"],
    "theme": {
        "primary": "#E11D48",
        "primaryDeep": "#BE123C",
        "accent": "#FBBF24",
        "accentInk": "#111A2E",
        "heroStart": "#881337",
        "heroMid": "#E11D48",
        "heroEnd": "#EA580C",
        "badgeBg": "#E11D48",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#FFE4E6",
        "cardTint": "#FFE8EE",
        "cardBorder": "#FCA5BA",
    },
    "demo_filename": "HolaKotlin.kt",
    "demo_code": KOTLIN_DEMO_CODE,
    "playground_files": PLAYGROUND_SANDBOX_FILES,
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
