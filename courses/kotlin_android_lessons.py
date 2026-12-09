"""Lecciones adicionales de Kotlin POO/Tipos + Android Studio, Jetpack Compose,
Navigation 3, ViewModel y Side Effects (módulos 01–07 de desarrollo Android).
"""

from __future__ import annotations

POO_TIPOS_LESSON = {
    "id": "kt-08b-poo-sistema-tipos",
    "index": 9,
    "module": "Clases y colecciones",
    "level": "Intermedio",
    "duration": "8 min",
    "title": "POO en Kotlin y sistema de tipos (open, object, is/as?)",
    "summary": "Domina clases abiertas, interfaces, singletons con object/companion object y smart casts con is y as?.",
    "theory": [
        {
            "type": "p",
            "text": "En Kotlin todas las clases son cerradas (`final`) por defecto: nadie puede heredar de ellas salvo que pongas `open` delante de la clase y de los métodos que quieras sobreescribir con `override`. Además, `object` crea un *singleton* (una única instancia compartida en toda la app) y `companion object` sirve para funciones que pertenecen a la clase (como `AlertaSistema.critica(...)`), sin tener que crear un objeto antes."
        },
        {
            "type": "table",
            "headers": ["Concepto", "Sintaxis", "Qué hace en la práctica"],
            "rows": [
                ["Herencia explícita", "open class Base / override fun", "Permite que otra clase herede y cambie un método"],
                ["Singleton", "object Config { ... }", "Crea un objeto único accesible desde cualquier sitio"],
                ["Fábrica de clase", "companion object { fun crear(...) }", "Métodos que se llaman sobre la clase: Clase.crear(...)"],
                ["Smart cast (is)", "if (x is String) x.length", "Comprueba el tipo y te deja usar sus propiedades sin convertirlo"],
                ["Cast seguro (as?)", "val n = x as? Int ?: 0", "Intenta convertir al tipo; si no coincide, devuelve null en vez de fallar"],
                ["Any / Unit / Nothing", "Any (cualquier tipo), Unit (sin retorno)", "Any es el padre de todos los tipos (como Object)"],
            ],
        },
        {
            "type": "code",
            "label": "Herencia, companion object y smart cast",
            "code": (
                'interface Descriptible { fun describir(): String }\n\n'
                'open class Dispositivo(val nombre: String) : Descriptible {\n'
                '    override fun describir() = "Dispositivo: $nombre"\n'
                '}\n\n'
                'class Movil(nombre: String, val androidApi: Int) : Dispositivo(nombre) {\n'
                '    override fun describir() = "$nombre (API $androidApi)"\n'
                '    companion object {\n'
                '        fun pixelDefault() = Movil("Pixel", 35)\n'
                '    }\n'
                '}\n\n'
                'fun extraerApi(obj: Any): Int = when (obj) {\n'
                '    is Movil -> obj.androidApi   // smart cast automático\n'
                '    else -> -1\n'
                '}'
            ),
        },
        {
            "type": "tip",
            "text": "En un `when`, pon siempre las subclases (como `is Movil`) ANTES que su clase padre (`is Dispositivo`), porque un `Movil` también es un `Dispositivo` y entraría en la primera rama que coincida."
        },
    ],
    "quiz": {
        "question": "¿Por qué en Kotlin una clase normal no se puede heredar sin añadir la palabra clave open?",
        "options": [
            "Porque Kotlin no soporta herencia de clases",
            "Porque las clases son final por defecto (diseñar para herencia o prohibirla)",
            "Porque solo las data class pueden heredarse",
        ],
        "answer": 1,
        "explanation": "En Kotlin las clases son final por defecto; debes declarar open class explícitamente para permitir subclases.",
    },
    "task": "Define la jerarquía Notificacion (open) -> AlertaSistema (con companion object) y la función inspeccionar(valor: Any) usando smart cast is y cast seguro as?.",
    "requirements": [
        "open class Notificacion(val titulo: String) con open fun formatear(): String que devuelve \"[INFO] $titulo\".",
        "class AlertaSistema(titulo: String, val prioridad: Int) : Notificacion(titulo) que sobreescribe formatear() devolviendo \"[P$prioridad] $titulo\" y define companion object { fun critica(titulo: String) = AlertaSistema(titulo, 1) }.",
        "fun inspeccionar(valor: Any): String devuelve: si es AlertaSistema -> \"ALERTA:${valor.prioridad}:${valor.titulo}\"; si es Notificacion -> \"NOTIF:${valor.titulo}\"; si es String -> \"TEXTO:${valor.length}\"; en otro caso -> \"OTRO\".",
    ],
    "starter_code": '''open class Notificacion(val titulo: String) {
    open fun formatear(): String = ""
}

class AlertaSistema(titulo: String, val prioridad: Int) : Notificacion(titulo) {
    override fun formatear(): String = ""

    companion object {
        fun critica(titulo: String): AlertaSistema = AlertaSistema(titulo, 0)
    }
}

fun inspeccionar(valor: Any): String {
    return ""
}

fun main() {
    val a = AlertaSistema.critica("Batería baja")
    println(a.formatear())
    println(inspeccionar(a))
}
''',
    "hints": [
        "En Notificacion: open fun formatear(): String = \"[INFO] $titulo\". En AlertaSistema: override fun formatear(): String = \"[P$prioridad] $titulo\".",
        "En inspeccionar usa when (valor) con ramas is AlertaSistema (antes que is Notificacion porque AlertaSistema hereda de Notificacion), is Notificacion, is String y else.",
    ],
    "solution": '''open class Notificacion(val titulo: String) {
    open fun formatear(): String = "[INFO] $titulo"
}

class AlertaSistema(titulo: String, val prioridad: Int) : Notificacion(titulo) {
    override fun formatear(): String = "[P$prioridad] $titulo"

    companion object {
        fun critica(titulo: String): AlertaSistema = AlertaSistema(titulo, 1)
    }
}

fun inspeccionar(valor: Any): String = when (valor) {
    is AlertaSistema -> "ALERTA:${valor.prioridad}:${valor.titulo}"
    is Notificacion -> "NOTIF:${valor.titulo}"
    is String -> "TEXTO:${valor.length}"
    else -> "OTRO"
}

fun main() {
    val a = AlertaSistema.critica("Batería baja")
    println(a.formatear())
    println(inspeccionar(a))
}
''',
    "sandbox_files": {},
    "api_endpoints": [],
    "tests_code": r'''
val base = Notificacion("Actualización")
check("Notificacion.formatear() devuelve [INFO] titulo", base.formatear() == "[INFO] Actualización", "Obtenido '${base.formatear()}'")
val crit = AlertaSistema.critica("Disco lleno")
check("AlertaSistema.critica crea prioridad 1 y formatea [P1]", crit.prioridad == 1 && crit.formatear() == "[P1] Disco lleno", "Obtenido p=${crit.prioridad}, '${crit.formatear()}'")
check("inspeccionar distingue AlertaSistema antes que Notificacion",
    inspeccionar(crit) == "ALERTA:1:Disco lleno" && inspeccionar(base) == "NOTIF:Actualización",
    "Alerta='${inspeccionar(crit)}', Base='${inspeccionar(base)}'")
check("inspeccionar maneja String y otros tipos Any",
    inspeccionar("Kotlin") == "TEXTO:6" && inspeccionar(42) == "OTRO",
    "String='${inspeccionar("Kotlin")}', Int='${inspeccionar(42)}'")
''',
}

ANDROID_MODULES = [
    {
        "name": "Android Studio y Jetpack Compose",
        "accent": "coral",
        "description": "Estructura de un proyecto Android, Gradle (Version Catalog), UI declarativa con @Composable, Modifiers, Layouts y Scaffold.",
    },
    {
        "name": "Estado, Listas y Controles en Compose",
        "accent": "ochre",
        "description": "remember, mutableStateOf, State Hoisting, TextField/OutlinedTextField, LazyColumn/LazyRow y controles de selección.",
    },
    {
        "name": "Navigation 3, ViewModel y Side Effects",
        "accent": "indigo",
        "description": "Navegación type-safe con NavDisplay y entryProvider, ViewModel + UiState (StateFlow) y LaunchedEffect/DisposableEffect.",
    },
]

ANDROID_LESSONS = [
    # =========================================================================
    # MÓDULO 6: ANDROID STUDIO Y JETPACK COMPOSE
    # =========================================================================
    {
        "id": "kt-15-android-gradle",
        "index": 16,
        "module": "Android Studio y Jetpack Compose",
        "level": "Básico",
        "duration": "8 min",
        "title": "Proyecto Android, Gradle (Version Catalog) y Logcat",
        "summary": "Entiende la anatomía de un proyecto Android, libs.versions.toml, build.gradle.kts y el filtrado en Logcat.",
        "theory": [
            {
                "type": "p",
                "text": "Un proyecto Android moderno en Android Studio se organiza alrededor del módulo app/ y se construye con Gradle en Kotlin DSL (build.gradle.kts). Las versiones de librerías se centralizan en gradle/libs.versions.toml (Version Catalog) para sincronizar dependencias sin duplicar números de versión."
            },
            {
                "type": "table",
                "headers": ["Ruta / Herramienta", "Función en el proyecto"],
                "rows": [
                    ["app/src/main/AndroidManifest.xml", "Declara actividades, permisos (INTERNET, CAMERA) y metadatos"],
                    ["app/src/main/java/...", "Código Kotlin: MainActivity.kt, pantallas Compose y ViewModels"],
                    ["app/src/main/res/", "Recursos: drawable (imágenes), values/strings.xml, mipmap (icono)"],
                    ["gradle/libs.versions.toml", "Version Catalog con secciones [versions], [libraries] y [plugins]"],
                    ["app/build.gradle.kts", "Configura compileSdk, minSdk, targetSdk y dependencies { implementation(libs.xxx) }"],
                    ["Logcat + @Preview", "Consola de logs filtrable por TAG/nivel (D/I/W/E) y vista previa en vivo sin emulador"],
                ],
            },
            {
                "type": "code",
                "label": "Ejemplo de gradle/libs.versions.toml",
                "code": (
                    '[versions]\n'
                    'kotlin = "2.2.0"\n'
                    'composeBom = "2026.02.00"\n\n'
                    '[libraries]\n'
                    'compose-bom = { group = "androidx.compose", name = "compose-bom", version.ref = "composeBom" }'
                ),
            },
            {
                "type": "tip",
                "text": "Cada vez que editas build.gradle.kts o libs.versions.toml debes pulsar «Sync Now» en Android Studio para que Gradle descargue y resuelva las dependencias."
            },
        ],
        "quiz": {
            "question": "¿Para qué sirve el archivo gradle/libs.versions.toml en un proyecto Android actual?",
            "options": [
                "Para guardar las contraseñas de la base de datos",
                "Para centralizar versiones, librerías y plugins (Version Catalog) y reutilizarlos en build.gradle.kts",
                "Para sustituir al archivo AndroidManifest.xml",
            ],
            "answer": 1,
            "explanation": "El Version Catalog centraliza versiones y coordenadas Maven de forma tipada (libs.xxx) y facilita actualizaciones limpias.",
        },
        "task": "Lee los archivos de práctica libs.versions.toml y logcat.txt para implementar leerVersiones(ruta) y filtrarErroresLogcat(ruta, tag).",
        "requirements": [
            "leerVersiones(ruta: String): Map<String, String> lee la sección [versions] del TOML y devuelve un mapa clave -> valor sin comillas ni espacios.",
            "filtrarErroresLogcat(ruta: String, tag: String): List<String> lee logcat.txt (formato \"NIVEL/TAG: mensaje\") y devuelve los mensajes (parte tras \": \") cuya línea empiece por \"E/$tag:\".",
        ],
        "starter_code": '''import java.io.File

fun leerVersiones(ruta: String): Map<String, String> {
    return emptyMap()
}

fun filtrarErroresLogcat(ruta: String, tag: String): List<String> {
    return emptyList()
}

fun main() {
    println(leerVersiones("libs.versions.toml"))
    println(filtrarErroresLogcat("logcat.txt", "MainActivity"))
}
''',
        "hints": [
            "En leerVersiones recorre File(ruta).readLines(Charsets.UTF_8): activa un flag al ver \"[versions]\" y desactívalo al ver otra línea que empiece por \"[\". Divide con '=' y limpia comillas con trim('\"').",
            "En filtrarErroresLogcat busca líneas que empiecen por \"E/$tag:\" y quédate con substringAfter(\": \").trim().",
        ],
        "solution": '''import java.io.File

fun leerVersiones(ruta: String): Map<String, String> {
    val resultado = linkedMapOf<String, String>()
    var enVersions = false
    for (raw in File(ruta).readLines(Charsets.UTF_8)) {
        val linea = raw.trim()
        if (linea.isEmpty() || linea.startsWith("#")) continue
        if (linea.startsWith("[")) {
            enVersions = (linea == "[versions]")
            continue
        }
        if (enVersions && '=' in linea) {
            val clave = linea.substringBefore('=').trim()
            val valor = linea.substringAfter('=').trim().trim('"')
            resultado[clave] = valor
        }
    }
    return resultado
}

fun filtrarErroresLogcat(ruta: String, tag: String): List<String> {
    val prefijo = "E/$tag:"
    return File(ruta).readLines(Charsets.UTF_8)
        .map { it.trim() }
        .filter { it.startsWith(prefijo) }
        .map { it.substringAfter(":").trim() }
}

fun main() {
    println(leerVersiones("libs.versions.toml"))
    println(filtrarErroresLogcat("logcat.txt", "MainActivity"))
}
''',
        "sandbox_files": {
            "libs.versions.toml": (
                "[versions]\n"
                'kotlin = "2.2.0"\n'
                'composeBom = "2026.02.00"\n'
                'nav3 = "1.0.0"\n\n'
                "[libraries]\n"
                'compose-ui = { group = "androidx.compose.ui", name = "ui" }\n'
            ),
            "logcat.txt": (
                "I/MainActivity: App iniciada\n"
                "E/MainActivity: Timeout conectando al servidor\n"
                "W/Network: Reintento 1/3\n"
                "E/AuthRepo: Token caducado\n"
                "E/MainActivity: Error al pintar pantalla\n"
            ),
        },
        "api_endpoints": [],
        "tests_code": r'''
val vers = leerVersiones("libs.versions.toml")
check("leerVersiones extrae solo las 3 entradas de [versions]", vers.size == 3 && vers["kotlin"] == "2.2.0" && vers["nav3"] == "1.0.0", "Obtenido $vers")
val errs = filtrarErroresLogcat("logcat.txt", "MainActivity")
check("filtrarErroresLogcat filtra solo E/MainActivity", errs == listOf("Timeout conectando al servidor", "Error al pintar pantalla"), "Obtenido $errs")
val authErrs = filtrarErroresLogcat("logcat.txt", "AuthRepo")
check("filtrarErroresLogcat funciona con otro tag", authErrs == listOf("Token caducado"), "Obtenido $authErrs")
''',
    },
    {
        "id": "kt-16-compose-basico",
        "index": 17,
        "module": "Android Studio y Jetpack Compose",
        "level": "Básico",
        "duration": "8 min",
        "title": "Jetpack Compose: @Composable, Text, Button, Icon, Image y Modifier",
        "summary": "Da el salto a la UI declarativa con funciones @Composable y aprende por qué el orden de Modifier cambia el resultado.",
        "theory": [
            {
                "type": "p",
                "text": "En Android clásico (XML imperativo) buscabas vistas con findViewById y las mutabas a mano. En Jetpack Compose (UI declarativa) describes QUÉ debe verse en función del estado usando funciones anotadas con @Composable. Cuando el estado cambia, Compose vuelve a ejecutar (recomponer) solo las funciones necesarias."
            },
            {
                "type": "table",
                "headers": ["Composable / Modifier", "Propósito"],
                "rows": [
                    ["Text(\"Hola\")", "Muestra texto en pantalla (admite color, fontSize, modifier)"],
                    ["Button(onClick = { ... }) { Text(...) }", "Botón Material con acción al pulsar y contenido hijo"],
                    ["Icon(Icons.Default.Favorite, contentDescription = \"...\")", "Icono vectorial; contentDescription es clave para accesibilidad"],
                    ["Image(painterResource(\"logo\"), contentDescription = \"...\")", "Muestra una imagen de recursos"],
                    ["Modifier.padding(16.dp).background(Color.White)", "El orden importa: aquí el padding actúa como margen exterior antes del fondo"],
                    ["Modifier.background(Color.White).padding(16.dp)", "Aquí el fondo ocupa todo y el padding deja espacio interior"],
                ],
            },
            {
                "type": "code",
                "label": "Función @Composable con Modifier encadenado",
                "code": (
                    '@Composable\n'
                    'fun TarjetaSaludo(nombre: String, onPulsar: () -> Unit) {\n'
                    '    Column(modifier = Modifier.fillMaxWidth().background(Color.White).padding(16.dp)) {\n'
                    '        Icon(Icons.Default.Person, contentDescription = "Perfil")\n'
                    '        Text("Hola, $nombre", fontSize = 18)\n'
                    '        Button(onClick = onPulsar) {\n'
                    '            Text("Continuar")\n'
                    '        }\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "En este taller tienes integrado un motor ligero de Compose en Kotlin real: puedes escribir @Composable, Modifier, Text, Button, Icon e Image y ver el árbol resultante con renderCompose { ... }."
            },
        ],
        "quiz": {
            "question": "¿Qué diferencia hay entre Modifier.padding(16.dp).background(Color.Blue) y Modifier.background(Color.Blue).padding(16.dp)?",
            "options": [
                "Ninguna, los modifiers se aplican en orden alfabético",
                "El orden importa: en el primero el padding queda fuera del fondo azul; en el segundo el fondo azul cubre también el padding interior",
                "background() no se puede combinar con padding()",
            ],
            "answer": 1,
            "explanation": "Los Modifiers se aplican secuencialmente de izquierda a derecha, por lo que el orden determina si el espacio es margen exterior o relleno interior.",
        },
        "task": "Crea el composable TarjetaCurso(titulo: String, favorito: Boolean, onToggleFavorito: () -> Unit) usando Column, Icon, Image, Text, Button y Modifier en el orden pedido.",
        "requirements": [
            "Usa una Column con Modifier.fillMaxWidth().background(Color.White).padding(16.dp) (en ese orden exacto).",
            "Incluye una Image con painterResource(\"android_logo\") y contentDescription = \"Logo Android\".",
            "Incluye un Icon con Icons.Default.Favorite y contentDescription = \"Favorito\".",
            "Muestra un Text con el titulo y un Button(onClick = onToggleFavorito) cuyo Text hijo diga \"Quitar\" si favorito es true o \"Guardar\" si es false.",
        ],
        "starter_code": '''@Composable
fun TarjetaCurso(
    titulo: String,
    favorito: Boolean,
    onToggleFavorito: () -> Unit,
) {
    // Completa aquí tu UI declarativa
}

fun main() {
    println(renderCompose {
        TarjetaCurso("Android Desde Cero", favorito = false, onToggleFavorito = {})
    })
}
''',
        "hints": [
            "Encadena Modifier.fillMaxWidth().background(Color.White).padding(16.dp) directamente en el parámetro modifier de Column.",
            "Dentro del Button usa Text(if (favorito) \"Quitar\" else \"Guardar\").",
        ],
        "solution": '''@Composable
fun TarjetaCurso(
    titulo: String,
    favorito: Boolean,
    onToggleFavorito: () -> Unit,
) {
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .background(Color.White)
            .padding(16.dp)
    ) {
        Image(painterResource("android_logo"), contentDescription = "Logo Android")
        Icon(Icons.Default.Favorite, contentDescription = "Favorito")
        Text(titulo)
        Button(onClick = onToggleFavorito) {
            Text(if (favorito) "Quitar" else "Guardar")
        }
    }
}

fun main() {
    println(renderCompose {
        TarjetaCurso("Android Desde Cero", favorito = false, onToggleFavorito = {})
    })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
var pulsado = 0
val s1 = composeTree { TarjetaCurso("Kotlin Pro", favorito = false, onToggleFavorito = { pulsado++ }) }
val col = s1.root.findAll("Column").firstOrNull()
check("Column aplica Modifier en orden fillMaxWidth -> background(White) -> padding(16dp)",
    col != null && col.modifiers == listOf("fillMaxWidth()", "background(White)", "padding(16dp)"),
    "Modifiers encontrados: ${col?.modifiers}")
check("Incluye Image con painterResource('android_logo') y Icon Favorite",
    s1.root.findAll("Image").any { it.props["painter"] == "res:android_logo" } &&
        s1.root.findAll("Icon").any { it.props["icon"] == Icons.Default.Favorite },
    "Revisa Image e Icon.")
check("Muestra título y botón 'Guardar' cuando favorito=false",
    s1.root.hasText("Kotlin Pro") && s1.root.hasText("Guardar"),
    "Textos: ${s1.root.allTexts()}")
s1.root.findAll("Button").first().click()
check("Pulsar el Button invoca onToggleFavorito", pulsado == 1, "pulsado=$pulsado")
val s2 = composeTree { TarjetaCurso("Kotlin Pro", favorito = true, onToggleFavorito = {}) }
check("Cuando favorito=true el botón muestra 'Quitar'", s2.root.hasText("Quitar"), "Textos: ${s2.root.allTexts()}")
s1.dispose(); s2.dispose()
''',
    },
    {
        "id": "kt-17-compose-layouts-scaffold",
        "index": 18,
        "module": "Android Studio y Jetpack Compose",
        "level": "Básico",
        "duration": "8 min",
        "title": "Layouts básicos (Column, Row, Box, Spacer) y Scaffold",
        "summary": "Organiza pantallas con Column, Row, Box y Spacer, y estructura apps Material 3 con Scaffold e innerPadding.",
        "theory": [
            {
                "type": "p",
                "text": "En Compose colocas elementos en pantalla combinando tres contenedores básicos (`Column`, `Row` y `Box`) más `Spacer` para dejar huecos. Para estructurar una pantalla completa con barra superior o botón flotante se usa `Scaffold`."
            },
            {
                "type": "table",
                "headers": ["Componente", "Cómo coloca los hijos", "Detalle importante"],
                "rows": [
                    ["Column", "Uno debajo de otro (vertical)", "Usa verticalArrangement = Arrangement.spacedBy(8.dp) para separarlos"],
                    ["Row", "Uno al lado de otro (horizontal)", "Usa horizontalArrangement = Arrangement.SpaceBetween para repartir"],
                    ["Box", "Uno encima de otro (superpuestos)", "Ideal para badges, contadores o texto sobre imagen"],
                    ["Spacer", "Espacio vacío de tamaño fijo", "Spacer(Modifier.height(12.dp)) o width(...)"],
                    ["Scaffold", "Esqueleto con topBar, bottomBar y floatingActionButton", "Te pasa innerPadding para que las barras no tapen tu contenido"],
                ],
            },
            {
                "type": "code",
                "label": "Scaffold con TopAppBar, FAB e innerPadding",
                "code": (
                    '@Composable\n'
                    'fun PantallaInicio(onCrear: () -> Unit) {\n'
                    '    Scaffold(\n'
                    '        topBar = { TopAppBar(title = { Text("Mis Notas") }) },\n'
                    '        floatingActionButton = {\n'
                    '            FloatingActionButton(onClick = onCrear) {\n'
                    '                Icon(Icons.Default.Add, contentDescription = "Nueva")\n'
                    '            }\n'
                    '        }\n'
                    '    ) { innerPadding ->\n'
                    '        Column(\n'
                    '            modifier = Modifier.padding(innerPadding).padding(16.dp),\n'
                    '            verticalArrangement = Arrangement.spacedBy(8.dp)\n'
                    '        ) {\n'
                    '            Text("Bienvenido")\n'
                    '            Spacer(Modifier.height(12.dp))\n'
                    '            Row(horizontalArrangement = Arrangement.SpaceBetween) {\n'
                    '                Text("Pendientes")\n'
                    '                Text("3")\n'
                    '            }\n'
                    '        }\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Olvidar aplicar `Modifier.padding(innerPadding)` dentro de `Scaffold` es uno de los errores más frecuentes: en Android real la `TopAppBar` taparía el primer elemento de tu pantalla."
            },
        ],
        "quiz": {
            "question": "¿Para qué sirve el parámetro innerPadding que recibe la lambda content de Scaffold?",
            "options": [
                "Para cambiar el color de fondo de la pantalla",
                "Para aplicar margen al contenido y evitar que topBar o bottomBar lo solapen",
                "Para definir el tamaño del FloatingActionButton",
            ],
            "answer": 1,
            "explanation": "Scaffold calcula los insets ocupados por sus barras y los entrega en innerPadding para que el contenido se dibuje en el área segura.",
        },
        "task": "Construye PantallaPanel(usuario: String, notificaciones: Int, onNuevaNota: () -> Unit) usando Scaffold, TopAppBar, FloatingActionButton, Column, Row, Box y Spacer.",
        "requirements": [
            "Usa Scaffold con topBar = { TopAppBar(title = { Text(\"Panel\") }) } y floatingActionButton = { FloatingActionButton(onClick = onNuevaNota) { Icon(Icons.Default.Add, \"Añadir\") } }.",
            "Dentro del contenido de Scaffold crea una Column con Modifier.padding(innerPadding) (respetando el padding del Scaffold).",
            "Incluye una Row con dos Text: \"Hola, $usuario\" y un Box que contenga Text(\"$notificaciones\").",
            "Añade un Spacer(Modifier.height(12.dp)) debajo de la Row y un Text(\"Listo para trabajar\").",
        ],
        "starter_code": '''@Composable
fun PantallaPanel(
    usuario: String,
    notificaciones: Int,
    onNuevaNota: () -> Unit,
) {
    // Construye el Scaffold con TopAppBar, FAB y layouts básicos
}

fun main() {
    println(renderCompose {
        PantallaPanel("Laura", 4, onNuevaNota = {})
    })
}
''',
        "hints": [
            "Recibe { innerPadding -> Column(modifier = Modifier.padding(innerPadding)) { ... } } dentro de Scaffold.",
            "Dentro de la Row coloca Text(\"Hola, $usuario\") y luego Box { Text(\"$notificaciones\") }.",
        ],
        "solution": '''@Composable
fun PantallaPanel(
    usuario: String,
    notificaciones: Int,
    onNuevaNota: () -> Unit,
) {
    Scaffold(
        topBar = { TopAppBar(title = { Text("Panel") }) },
        floatingActionButton = {
            FloatingActionButton(onClick = onNuevaNota) {
                Icon(Icons.Default.Add, contentDescription = "Añadir")
            }
        }
    ) { innerPadding ->
        Column(modifier = Modifier.padding(innerPadding)) {
            Row(horizontalArrangement = Arrangement.SpaceBetween) {
                Text("Hola, $usuario")
                Box {
                    Text("$notificaciones")
                }
            }
            Spacer(Modifier.height(12.dp))
            Text("Listo para trabajar")
        }
    }
}

fun main() {
    println(renderCompose {
        PantallaPanel("Laura", 4, onNuevaNota = {})
    })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
var clicksFab = 0
val s = composeTree { PantallaPanel("Carlos", 7, onNuevaNota = { clicksFab++ }) }
check("Usa Scaffold con TopAppBar 'Panel'",
    s.root.findAll("Scaffold").isNotEmpty() && s.root.findAll("TopAppBar").any { it.hasText("Panel") },
    "Revisa Scaffold y TopAppBar.")
val col = s.root.findAll("Column").firstOrNull()
check("Column aplica Modifier.padding(innerPadding)",
    col != null && col.modifiers.any { it.contains("PaddingValues") },
    "Modifiers de Column: ${col?.modifiers}")
check("Contiene Row, Box con contador y Spacer de 12dp",
    s.root.findAll("Row").any { it.hasText("Hola, Carlos") } &&
        s.root.findAll("Box").any { it.hasText("7") } &&
        s.root.findAll("Spacer").any { it.modifiers.any { m -> m.contains("12dp") } },
    "Revisa Row, Box y Spacer.")
s.root.findAll("FloatingActionButton").first().click()
check("El FloatingActionButton invoca onNuevaNota", clicksFab == 1, "clicksFab=$clicksFab")
s.dispose()
''',
    },
    # =========================================================================
    # MÓDULO 7: ESTADO, LISTAS Y CONTROLES EN COMPOSE
    # =========================================================================
    {
        "id": "kt-18-compose-estado-hoisting",
        "index": 19,
        "module": "Estado, Listas y Controles en Compose",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Estado en Compose: remember, mutableStateOf y State Hoisting",
        "summary": "Conserva datos entre recomposiciones con remember/mutableStateOf y eleva el estado para crear composables reutilizables.",
        "theory": [
            {
                "type": "p",
                "text": "Cuando un dato cambia en Compose, la función `@Composable` se vuelve a ejecutar para redibujar la pantalla (a esto se le llama *recomposición*). Si guardaras un número en un `var x = 0` normal, volvería a valer `0` cada vez que se redibuja. Por eso necesitas `remember` y `mutableStateOf`."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace"],
                "rows": [
                    ["mutableStateOf(0)", "Envuelve un valor para que Compose avise y redibuje la UI al cambiarlo"],
                    ["remember { ... }", "Guarda el valor en memoria para que no se reinicie al redibujar"],
                    ["var x by remember { ... }", "La palabra 'by' te deja usar x como un Int normal (en vez de x.value)"],
                    ["State Hoisting", "Sacar el estado al padre y pasar al hijo solo el valor y las lambdas onClick"],
                ],
            },
            {
                "type": "p",
                "text": "Con *State Hoisting* (elevar el estado), el componente hijo no guarda estado propio (*stateless*): recibe el dato por parámetro y avisa al padre con funciones como `onSumar: () -> Unit`. El estado baja y los eventos suben (flujo unidireccional o UDF)."
            },
            {
                "type": "code",
                "label": "Padre stateful (guarda estado) + Hijo stateless (solo pinta y avisa)",
                "code": (
                    '@Composable\n'
                    'fun ContadorStateless(valor: Int, onSumar: () -> Unit, onReiniciar: () -> Unit) {\n'
                    '    Column {\n'
                    '        Text("Total: $valor")\n'
                    '        Button(onClick = onSumar) { Text("+1") }\n'
                    '        Button(onClick = onReiniciar) { Text("Reset") }\n'
                    '    }\n'
                    '}\n\n'
                    '@Composable\n'
                    'fun PantallaContador() {\n'
                    '    var cuenta by remember { mutableStateOf(0) }\n'
                    '    ContadorStateless(\n'
                    '        valor = cuenta,\n'
                    '        onSumar = { cuenta++ },\n'
                    '        onReiniciar = { cuenta = 0 }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "En Android real, si además quieres conservar el valor al girar el móvil, usa `rememberSaveable` en lugar de `remember`."
            },
        ],
        "quiz": {
            "question": "¿Cuál es la principal ventaja del State Hoisting (elevación del estado)?",
            "options": [
                "Hace que los componentes hijos sean stateless, reutilizables y fáciles de testear siguiendo flujo unidireccional (UDF)",
                "Elimina la necesidad de usar funciones @Composable",
                "Permite mutar variables globales sin recomponer la UI",
            ],
            "answer": 0,
            "explanation": "Al recibir estado por parámetro y emitir eventos mediante lambdas, el composable hijo no depende de cómo ni dónde se guarda el estado.",
        },
        "task": "Implementa ContadorView (stateless) y PantallaAforo (stateful con remember + mutableStateOf) respetando un tope máximo de aforo.",
        "requirements": [
            "ContadorView(actual: Int, maximo: Int, onEntrar: () -> Unit, onSalir: () -> Unit) muestra Text(\"Aforo: $actual/$maximo\"), un Button(\"+1\") con enabled = actual < maximo y un Button(\"-1\") con enabled = actual > 0.",
            "PantallaAforo(maximo: Int) guarda var actual by remember { mutableStateOf(0) } y delega el pintado a ContadorView actualizando actual dentro del rango 0..maximo.",
        ],
        "starter_code": '''@Composable
fun ContadorView(
    actual: Int,
    maximo: Int,
    onEntrar: () -> Unit,
    onSalir: () -> Unit,
) {
    // Composable stateless
}

@Composable
fun PantallaAforo(maximo: Int) {
    // Composable stateful con remember { mutableStateOf(0) }
}

fun main() {
    println(renderCompose { PantallaAforo(maximo = 3) })
}
''',
        "hints": [
            "En ContadorView pon Column { Text(\"Aforo: $actual/$maximo\"); Button(onClick = onEntrar, enabled = actual < maximo) { Text(\"+1\") }; Button(onClick = onSalir, enabled = actual > 0) { Text(\"-1\") } }.",
            "En PantallaAforo usa var actual by remember { mutableStateOf(0) } y pasa onEntrar = { if (actual < maximo) actual++ } y onSalir = { if (actual > 0) actual-- }.",
        ],
        "solution": '''@Composable
fun ContadorView(
    actual: Int,
    maximo: Int,
    onEntrar: () -> Unit,
    onSalir: () -> Unit,
) {
    Column {
        Text("Aforo: $actual/$maximo")
        Button(onClick = onEntrar, enabled = actual < maximo) {
            Text("+1")
        }
        Button(onClick = onSalir, enabled = actual > 0) {
            Text("-1")
        }
    }
}

@Composable
fun PantallaAforo(maximo: Int) {
    var actual by remember { mutableStateOf(0) }
    ContadorView(
        actual = actual,
        maximo = maximo,
        onEntrar = { if (actual < maximo) actual++ },
        onSalir = { if (actual > 0) actual-- },
    )
}

fun main() {
    println(renderCompose { PantallaAforo(maximo = 3) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val s = composeTree { PantallaAforo(maximo = 2) }
check("Estado inicial muestra Aforo: 0/2", s.root.hasText("Aforo: 0/2"), "Textos: ${s.root.allTexts()}")
val btns0 = s.root.findAll("Button")
check("Con 0 el botón -1 está deshabilitado", btns0.size == 2 && btns0[1].props["enabled"] == false, "Botones: ${btns0.map { it.props }}")
btns0[0].click()
s.recompose()
check("Tras pulsar +1 y recomponer muestra Aforo: 1/2", s.root.hasText("Aforo: 1/2"), "Textos: ${s.root.allTexts()}")
s.root.findAll("Button")[0].click()
s.recompose()
val btns2 = s.root.findAll("Button")
check("Al llegar al máximo (2/2) +1 se deshabilita", s.root.hasText("Aforo: 2/2") && btns2[0].props["enabled"] == false, "Textos: ${s.root.allTexts()}")
btns2[1].click()
s.recompose()
check("Pulsar -1 baja a Aforo: 1/2", s.root.hasText("Aforo: 1/2"), "Textos: ${s.root.allTexts()}")
s.dispose()
''',
    },
    {
        "id": "kt-19-compose-textfield",
        "index": 20,
        "module": "Estado, Listas y Controles en Compose",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Campos de texto y validación: TextField y OutlinedTextField",
        "summary": "Gestiona entrada de usuario controlada con value + onValueChange, validación en vivo, isError y supportingText.",
        "theory": [
            {
                "type": "p",
                "text": "En Compose, un `TextField` o `OutlinedTextField` NO guarda el texto por su cuenta: solo muestra lo que le pasas en `value`. Cada vez que el usuario teclea, llama a `onValueChange` con el texto nuevo, y eres tú quien actualiza el estado. Así puedes validar o bloquear caracteres al instante."
            },
            {
                "type": "table",
                "headers": ["Parámetro", "Para qué sirve"],
                "rows": [
                    ["value", "El texto actual que se ve dentro del campo"],
                    ["onValueChange = { ... }", "Se ejecuta al teclear; aquí actualizas tu variable de estado con 'it'"],
                    ["label = { Text(...) }", "Etiqueta flotante que indica qué dato pedir"],
                    ["isError = Boolean", "Si es true, marca el borde del campo en color de error"],
                    ["supportingText = { ... }", "Texto pequeño debajo del campo (ideal para explicar el error)"],
                ],
            },
            {
                "type": "code",
                "label": "OutlinedTextField con validación en vivo",
                "code": (
                    '@Composable\n'
                    'fun CampoEmail(email: String, onEmailChange: (String) -> Unit) {\n'
                    '    val esValido = "@" in email && "." in email\n'
                    '    val mostrarError = email.isNotEmpty() && !esValido\n'
                    '    OutlinedTextField(\n'
                    '        value = email,\n'
                    '        onValueChange = onEmailChange,\n'
                    '        label = { Text("Correo electrónico") },\n'
                    '        isError = mostrarError,\n'
                    '        supportingText = {\n'
                    '            if (mostrarError) Text("Introduce un correo válido")\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "`TextField` tiene fondo relleno y `OutlinedTextField` tiene borde delineado; ambos usan exactamente los mismos parámetros."
            },
        ],
        "quiz": {
            "question": "¿Qué ocurre si pones un OutlinedTextField con value = \"\" y onValueChange = {}?",
            "options": [
                "El campo guarda el texto internamente y lo muestra igual",
                "El texto nunca cambia al teclear porque el campo es controlado por el parámetro value",
                "Lanza una excepción de compilación",
            ],
            "answer": 1,
            "explanation": "Los campos de texto en Compose siguen UDF: solo muestran lo que reciben en value, así que debes actualizar el estado en onValueChange.",
        },
        "task": "Crea FormularioRegistro() con un OutlinedTextField para el nombre de usuario y un Button de envío que solo se habilita si el nombre tiene al menos 3 caracteres sin espacios.",
        "requirements": [
            "Guarda var usuario by remember { mutableStateOf(\"\") } y var enviado by remember { mutableStateOf(false) }.",
            "Calcula val esError = usuario.isNotEmpty() && (usuario.length < 3 || ' ' in usuario).",
            "Muestra OutlinedTextField con value = usuario, onValueChange = { usuario = it; enviado = false }, label = { Text(\"Usuario\") }, isError = esError y supportingText con Text(\"Mínimo 3 caracteres sin espacios\") cuando esError sea true.",
            "Muestra Button(onClick = { enviado = true }, enabled = usuario.length >= 3 && ' ' !in usuario) { Text(\"Registrar\") } y, si enviado es true, muestra Text(\"Registrado: $usuario\").",
        ],
        "starter_code": '''@Composable
fun FormularioRegistro() {
    // Completa el formulario con OutlinedTextField y validación
}

fun main() {
    println(renderCompose { FormularioRegistro() })
}
''',
        "hints": [
            "Dentro de supportingText comprueba if (esError) { Text(\"Mínimo 3 caracteres sin espacios\") }.",
            "El botón solo debe estar enabled cuando usuario.length >= 3 && ' ' !in usuario.",
        ],
        "solution": '''@Composable
fun FormularioRegistro() {
    var usuario by remember { mutableStateOf("") }
    var enviado by remember { mutableStateOf(false) }
    val esError = usuario.isNotEmpty() && (usuario.length < 3 || ' ' in usuario)
    val esValido = usuario.length >= 3 && ' ' !in usuario

    Column {
        OutlinedTextField(
            value = usuario,
            onValueChange = {
                usuario = it
                enviado = false
            },
            label = { Text("Usuario") },
            isError = esError,
            supportingText = {
                if (esError) Text("Mínimo 3 caracteres sin espacios")
            },
        )
        Button(onClick = { enviado = true }, enabled = esValido) {
            Text("Registrar")
        }
        if (enviado) {
            Text("Registrado: $usuario")
        }
    }
}

fun main() {
    println(renderCompose { FormularioRegistro() })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val s = composeTree { FormularioRegistro() }
val tf0 = s.root.findAll("OutlinedTextField").firstOrNull()
check("Usa OutlinedTextField inicial sin error y botón deshabilitado",
    tf0 != null && tf0.props["isError"] == false && s.root.findAll("Button").first().props["enabled"] == false,
    "Revisa estado inicial de OutlinedTextField y Button.")
tf0!!.input("ab")
s.recompose()
val tf1 = s.root.findAll("OutlinedTextField").first()
check("Con 'ab' activa isError y muestra supportingText",
    tf1.props["isError"] == true && s.root.hasText("Mínimo 3 caracteres sin espacios") && s.root.findAll("Button").first().props["enabled"] == false,
    "isError=${tf1.props["isError"]}, textos=${s.root.allTexts()}")
tf1.input("ana_dev")
s.recompose()
val btn2 = s.root.findAll("Button").first()
check("Con 'ana_dev' quita el error y habilita Registrar",
    s.root.findAll("OutlinedTextField").first().props["isError"] == false && btn2.props["enabled"] == true,
    "Revisa validación con 'ana_dev'.")
btn2.click()
s.recompose()
check("Al pulsar Registrar muestra 'Registrado: ana_dev'", s.root.hasText("Registrado: ana_dev"), "Textos: ${s.root.allTexts()}")
s.dispose()
''',
    },
    {
        "id": "kt-20-compose-lazy-listas",
        "index": 21,
        "module": "Estado, Listas y Controles en Compose",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Listas eficientes: LazyColumn, LazyRow, item, items y keys",
        "summary": "Renderiza listas largas bajo demanda con LazyColumn y LazyRow, claves estables (key) y estados vacíos claros.",
        "theory": [
            {
                "type": "p",
                "text": "Una Column normal compone TODOS sus hijos a la vez aunque estén fuera de pantalla, lo que bloquea el rendimiento con listas grandes. LazyColumn (vertical) y LazyRow (horizontal) solo componen y reciclan los elementos visibles en el viewport, igual que RecyclerView pero en 5 líneas de Kotlin."
            },
            {
                "type": "table",
                "headers": ["Elemento DSL", "Uso"],
                "rows": [
                    ["item(key = \"header\") { ... }", "Añade un bloque único (cabecera, banner o pie) dentro de la lista"],
                    ["items(lista, key = { it.id }) { ... }", "Recorre una colección asignando clave estable a cada fila"],
                    ["Empty state", "Si lista.isEmpty(), muestra un mensaje o icono útil en lugar de una pantalla en blanco"],
                ],
            },
            {
                "type": "code",
                "label": "LazyColumn con cabecera, keys estables y estado vacío",
                "code": (
                    'data class Tarea(val id: Int, val titulo: String, val hecha: Boolean)\n\n'
                    '@Composable\n'
                    'fun ListaTareas(tareas: List<Tarea>) {\n'
                    '    if (tareas.isEmpty()) {\n'
                    '        Text("No hay tareas pendientes")\n'
                    '        return\n'
                    '    }\n'
                    '    LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {\n'
                    '        item(key = "cabecera") { Text("Total: ${tareas.size}") }\n'
                    '        items(tareas, key = { it.id }) { tarea ->\n'
                    '            Text(tarea.titulo)\n'
                    '        }\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Proporciona siempre un parámetro key único y estable (por ejemplo it.id) en items(): así Compose conserva el estado local y anima correctamente cuando insertas, borras o reordenas elementos."
            },
        ],
        "quiz": {
            "question": "¿Por qué conviene pasar key = { it.id } dentro de items() en una LazyColumn?",
            "options": [
                "Es obligatorio para que el código compile",
                "Permite a Compose identificar cada elemento de forma estable al reordenar, insertar o eliminar sin recomponer toda la lista",
                "Ordena automáticamente la lista de forma alfabética",
            ],
            "answer": 1,
            "explanation": "Sin una key estable Compose usa la posición del índice; con key = { it.id } preserva estado y optimiza las recomposiciones.",
        },
        "task": "Implementa CatalogoPantalla(categorias: List<String>, productos: List<Producto>) combinando una LazyRow de categorías y una LazyColumn con empty state y keys estables.",
        "requirements": [
            "Usa data class Producto(val id: Int, val nombre: String, val precio: Double).",
            "Pinta una LazyRow que muestre cada categoría con items(categorias, key = { it }) { Text(it) }.",
            "Si productos está vacía, muestra Text(\"Sin productos disponibles\") en lugar de la LazyColumn.",
            "Si productos NO está vacía, pinta una LazyColumn con item(key = \"header\") { Text(\"Catálogo (${productos.size})\") } seguido de items(productos, key = { it.id }) mostrando Text(\"${it.nombre} - ${it.precio} EUR\").",
        ],
        "starter_code": '''data class Producto(val id: Int, val nombre: String, val precio: Double)

@Composable
fun CatalogoPantalla(
    categorias: List<String>,
    productos: List<Producto>,
) {
    // Completa LazyRow + empty state o LazyColumn con keys
}

fun main() {
    val cats = listOf("Audio", "Teclados")
    val prods = listOf(Producto(10, "Auriculares", 59.0), Producto(20, "Teclado", 79.0))
    println(renderCompose { CatalogoPantalla(cats, prods) })
}
''',
        "hints": [
            "Envuelve la LazyRow y el bloque if (productos.isEmpty()) ... else LazyColumn { ... } dentro de una Column.",
            "En LazyColumn recuerda pasar key = \"header\" en item(...) y key = { it.id } en items(productos, ...).",
        ],
        "solution": '''data class Producto(val id: Int, val nombre: String, val precio: Double)

@Composable
fun CatalogoPantalla(
    categorias: List<String>,
    productos: List<Producto>,
) {
    Column {
        LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            items(categorias, key = { it }) { cat ->
                Text(cat)
            }
        }
        if (productos.isEmpty()) {
            Text("Sin productos disponibles")
        } else {
            LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                item(key = "header") {
                    Text("Catálogo (${productos.size})")
                }
                items(productos, key = { it.id }) { prod ->
                    Text("${prod.nombre} - ${prod.precio} EUR")
                }
            }
        }
    }
}

fun main() {
    val cats = listOf("Audio", "Teclados")
    val prods = listOf(Producto(10, "Auriculares", 59.0), Producto(20, "Teclado", 79.0))
    println(renderCompose { CatalogoPantalla(cats, prods) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val prods = listOf(Producto(101, "Ratón", 25.0), Producto(202, "Monitor", 199.0))
val s1 = composeTree { CatalogoPantalla(listOf("Periféricos", "Pantallas"), prods) }
val row = s1.root.findAll("LazyRow").firstOrNull()
val col = s1.root.findAll("LazyColumn").firstOrNull()
check("LazyRow renderiza las categorías con key estable",
    row != null && row.children.map { it.props["key"] } == listOf("Periféricos", "Pantallas"),
    "Keys LazyRow: ${row?.children?.map { it.props["key"] }}")
check("LazyColumn incluye item('header') e items con key = id",
    col != null && col.children.map { it.props["key"] } == listOf("header", 101, 202),
    "Keys LazyColumn: ${col?.children?.map { it.props["key"] }}")
check("Muestra cabecera y productos formateados",
    s1.root.hasText("Catálogo (2)") && s1.root.hasText("Ratón - 25.0 EUR") && s1.root.hasText("Monitor - 199.0 EUR"),
    "Textos: ${s1.root.allTexts()}")
val s2 = composeTree { CatalogoPantalla(listOf("Ofertas"), emptyList()) }
check("Con lista vacía muestra empty state y no pinta LazyColumn",
    s2.root.hasText("Sin productos disponibles") && s2.root.findAll("LazyColumn").isEmpty(),
    "Textos empty: ${s2.root.allTexts()}")
s1.dispose(); s2.dispose()
''',
    },
    {
        "id": "kt-21-compose-controles-seleccion",
        "index": 22,
        "module": "Estado, Listas y Controles en Compose",
        "level": "Intermedio",
        "duration": "8 min",
        "title": "Controles interactivos: Checkbox, RadioButton, Switch y Slider",
        "summary": "Elige el control Material correcto según la UX y conéctalo con State Hoisting.",
        "theory": [
            {
                "type": "p",
                "text": "Cada control de selección comunica una intención distinta al usuario. Todos ellos siguen el patrón de State Hoisting: reciben su estado actual y emiten el nuevo valor mediante un callback."
            },
            {
                "type": "table",
                "headers": ["Control", "Cuándo usarlo (UX)", "Parámetros clave"],
                "rows": [
                    ["Checkbox", "Opciones múltiples e independientes (ej. aceptar términos, filtros)", "checked, onCheckedChange"],
                    ["RadioButton", "Selección única y excluyente entre 2–5 opciones visibles", "selected, onClick"],
                    ["Switch", "Activar/desactivar un ajuste de efecto inmediato (modo oscuro, Wi-Fi)", "checked, onCheckedChange"],
                    ["Slider", "Elegir un valor numérico dentro de un rango (volumen, brillo, zoom)", "value, onValueChange, valueRange, steps"],
                ],
            },
            {
                "type": "code",
                "label": "Grupo excluyente de RadioButtons + Switch",
                "code": (
                    'val planes = listOf("Gratis", "Pro")\n'
                    'planes.forEach { plan ->\n'
                    '    Row {\n'
                    '        RadioButton(selected = (plan == seleccionado), onClick = { onPlanChange(plan) })\n'
                    '        Text(plan)\n'
                    '    }\n'
                    '}\n'
                    'Switch(checked = notificaciones, onCheckedChange = onNotifChange)'
                ),
            },
            {
                "type": "tip",
                "text": "Para RadioButton el callback es onClick = { ... } (no onCheckedChange), porque un radio button no se desmarca pulsándolo de nuevo: cambia al pulsar otra opción del grupo."
            },
        ],
        "quiz": {
            "question": "¿Qué control es el más adecuado según criterios de UX para elegir UNA única tarifa entre Básica, Estándar y Premium?",
            "options": [
                "Tres Checkbox independientes",
                "Un grupo de RadioButton donde solo uno tiene selected = true",
                "Un Slider de 0 a 100",
            ],
            "answer": 1,
            "explanation": "RadioButton expresa visualmente selección excluyente (una sola opción activa a la vez).",
        },
        "task": "Implementa PanelPreferencias(estado: Preferencias, onChange: (Preferencias) -> Unit) usando Switch, Checkbox, RadioButton y Slider con State Hoisting.",
        "requirements": [
            "Usa data class Preferencias(val modoOscuro: Boolean = false, val aceptaTerminos: Boolean = false, val tema: String = \"Claro\", val volumen: Float = 50f).",
            "Switch controla modoOscuro (onCheckedChange actualiza estado.copy(modoOscuro = it)).",
            "Checkbox controla aceptaTerminos (onCheckedChange actualiza estado.copy(aceptaTerminos = it)).",
            "Dos RadioButton para los temas \"Claro\" y \"Azul\" (selected = estado.tema == opcion, onClick actualiza estado.copy(tema = opcion)).",
            "Slider con value = estado.volumen, valueRange = 0f..100f y onValueChange actualizando estado.copy(volumen = it), más un Text(\"Volumen: ${estado.volumen.toInt()}%\").",
        ],
        "starter_code": '''data class Preferencias(
    val modoOscuro: Boolean = false,
    val aceptaTerminos: Boolean = false,
    val tema: String = "Claro",
    val volumen: Float = 50f,
)

@Composable
fun PanelPreferencias(
    estado: Preferencias,
    onChange: (Preferencias) -> Unit,
) {
    // Completa Switch, Checkbox, RadioButtons y Slider
}

fun main() {
    println(renderCompose { PanelPreferencias(Preferencias(), onChange = {}) })
}
''',
        "hints": [
            "En cada callback llama a onChange(estado.copy(...)) sin mutar nada directamente.",
            "Para los dos RadioButton recorre listOf(\"Claro\", \"Azul\") y crea un Row con RadioButton(selected = estado.tema == opcion, onClick = { onChange(estado.copy(tema = opcion)) }) y Text(opcion).",
        ],
        "solution": '''data class Preferencias(
    val modoOscuro: Boolean = false,
    val aceptaTerminos: Boolean = false,
    val tema: String = "Claro",
    val volumen: Float = 50f,
)

@Composable
fun PanelPreferencias(
    estado: Preferencias,
    onChange: (Preferencias) -> Unit,
) {
    Column {
        Switch(
            checked = estado.modoOscuro,
            onCheckedChange = { onChange(estado.copy(modoOscuro = it)) },
        )
        Checkbox(
            checked = estado.aceptaTerminos,
            onCheckedChange = { onChange(estado.copy(aceptaTerminos = it)) },
        )
        listOf("Claro", "Azul").forEach { opcion ->
            Row {
                RadioButton(
                    selected = estado.tema == opcion,
                    onClick = { onChange(estado.copy(tema = opcion)) },
                )
                Text(opcion)
            }
        }
        Slider(
            value = estado.volumen,
            valueRange = 0f..100f,
            onValueChange = { onChange(estado.copy(volumen = it)) },
        )
        Text("Volumen: ${estado.volumen.toInt()}%")
    }
}

fun main() {
    println(renderCompose { PanelPreferencias(Preferencias(), onChange = {}) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
var pref = Preferencias()
val s = composeTree { PanelPreferencias(pref, onChange = { pref = it }) }
s.root.findAll("Switch").first().toggle(true)
s.recompose()
check("Switch actualiza modoOscuro a true", pref.modoOscuro, "pref=$pref")
s.root.findAll("Checkbox").first().toggle(true)
s.recompose()
check("Checkbox actualiza aceptaTerminos a true", pref.aceptaTerminos, "pref=$pref")
val radios = s.root.findAll("RadioButton")
check("Existen 2 RadioButton con Claro seleccionado inicialmente",
    radios.size == 2 && radios[0].props["selected"] == true && radios[1].props["selected"] == false,
    "Radios: ${radios.map { it.props }}")
radios[1].click()
s.recompose()
check("Pulsar el segundo RadioButton selecciona 'Azul'", pref.tema == "Azul", "tema=${pref.tema}")
s.root.findAll("Slider").first().slide(80f)
s.recompose()
check("Slider actualiza volumen a 80 y actualiza el Text", pref.volumen == 80f && s.root.hasText("Volumen: 80%"), "pref=$pref, textos=${s.root.allTexts()}")
s.dispose()
''',
    },
    # =========================================================================
    # MÓDULO 8: NAVIGATION 3, VIEWMODEL Y SIDE EFFECTS
    # =========================================================================
    {
        "id": "kt-22-compose-nav3-fundamentos",
        "index": 23,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "9 min",
        "title": "Navigation 3: destinos type-safe, Back Stack y NavDisplay",
        "summary": "Controla tú mismo la pila de navegación con destinos tipados (sin strings mágicos) y renderízala con NavDisplay.",
        "theory": [
            {
                "type": "p",
                "text": "En Navigation 3 el historial de pantallas (*back stack*) es simplemente una lista mutable normal que tú controlas. Cada pantalla se representa con un tipo Kotlin (`data object` si no lleva datos, `data class` si lleva argumentos como un `id`), evitando errores de escribir mal una ruta de texto."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace"],
                "rows": [
                    ["backStack.add(Destino)", "Abre una nueva pantalla poniéndola encima de la pila"],
                    ["backStack.removeLastOrNull()", "Vuelve a la pantalla anterior quitando la última"],
                    ["NavDisplay(...)", "Observa el backStack y pinta la pantalla que está arriba del todo"],
                    ["entryProvider = { ruta -> ... }", "Traduce cada destino de la pila a su pantalla usando NavEntry(ruta) { ... }"],
                ],
            },
            {
                "type": "code",
                "label": "Destinos type-safe + NavDisplay",
                "code": (
                    'sealed interface Ruta\n'
                    'data object Lista : Ruta\n'
                    'data class Detalle(val productoId: Int) : Ruta\n\n'
                    '@Composable\n'
                    'fun AppNav() {\n'
                    '    val backStack = remember { mutableListOf<Ruta>(Lista) }\n'
                    '    NavDisplay(\n'
                    '        backStack = backStack,\n'
                    '        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },\n'
                    '        entryProvider = { ruta ->\n'
                    '            when (ruta) {\n'
                    '                is Lista -> NavEntry(ruta) {\n'
                    '                    Button(onClick = { backStack.add(Detalle(42)) }) { Text("Ver #42") }\n'
                    '                }\n'
                    '                is Detalle -> NavEntry(ruta) {\n'
                    '                    Text("Detalle producto ${ruta.productoId}")\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "Nunca dejes el `backStack` vacío al pulsar atrás: comprueba siempre `if (backStack.size > 1)` antes de llamar a `removeLastOrNull()`."
            },
        ],
        "quiz": {
            "question": "¿Cómo navegas a una pantalla de detalle con id = 7 en Navigation 3?",
            "options": [
                "Construyendo una URL string como \"detalle/7\" y parseándola manualmente",
                "Añadiendo la instancia tipada (ej. Detalle(7)) directamente al backStack",
                "Llamando a startActivity con un Intent implícito",
            ],
            "answer": 1,
            "explanation": "En Navigation 3 tú gestionas el backStack como una lista de claves tipadas: add(Detalle(7)) navega adelante y removeLastOrNull() vuelve atrás.",
        },
        "task": "Define destinos type-safe (Inicio y DetalleCurso(val id: Int, val titulo: String)) y construye AppCursosNav(backStack: MutableList<Destino>) con NavDisplay.",
        "requirements": [
            "Define sealed interface Destino, data object Inicio : Destino y data class DetalleCurso(val id: Int, val titulo: String) : Destino.",
            "En AppCursosNav(backStack: MutableList<Destino>), usa NavDisplay(backStack = backStack, onBack = { if (backStack.size > 1) backStack.removeLastOrNull() }, entryProvider = ...).",
            "Para Inicio: muestra Text(\"Cursos\") y un Button que añade DetalleCurso(7, \"Compose\") al backStack con Text(\"Abrir Compose\").",
            "Para DetalleCurso: muestra Text(\"Curso #${d.id}: ${d.titulo}\") y un Button(\"Volver\") que saca el último elemento del backStack si size > 1.",
        ],
        "starter_code": '''sealed interface Destino
data object Inicio : Destino
data class DetalleCurso(val id: Int, val titulo: String) : Destino

@Composable
fun AppCursosNav(backStack: MutableList<Destino>) {
    // Configura NavDisplay con Inicio y DetalleCurso
}

fun main() {
    val pila = mutableListOf<Destino>(Inicio)
    println(renderCompose { AppCursosNav(pila) })
}
''',
        "hints": [
            "En entryProvider = { destino -> when (destino) { is Inicio -> NavEntry(destino) { ... }; is DetalleCurso -> NavEntry(destino) { ... } } }.",
            "En el botón Volver de DetalleCurso comprueba if (backStack.size > 1) backStack.removeLastOrNull().",
        ],
        "solution": '''sealed interface Destino
data object Inicio : Destino
data class DetalleCurso(val id: Int, val titulo: String) : Destino

@Composable
fun AppCursosNav(backStack: MutableList<Destino>) {
    NavDisplay(
        backStack = backStack,
        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },
        entryProvider = { destino ->
            when (destino) {
                is Inicio -> NavEntry(destino) {
                    Column {
                        Text("Cursos")
                        Button(onClick = { backStack.add(DetalleCurso(7, "Compose")) }) {
                            Text("Abrir Compose")
                        }
                    }
                }
                is DetalleCurso -> NavEntry(destino) {
                    Column {
                        Text("Curso #${destino.id}: ${destino.titulo}")
                        Button(onClick = { if (backStack.size > 1) backStack.removeLastOrNull() }) {
                            Text("Volver")
                        }
                    }
                }
            }
        }
    )
}

fun main() {
    val pila = mutableListOf<Destino>(Inicio)
    println(renderCompose { AppCursosNav(pila) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val pila = mutableListOf<Destino>(Inicio)
val s = composeTree { AppCursosNav(pila) }
check("Empieza en Inicio mostrando 'Cursos'", s.root.hasText("Cursos") && pila.size == 1, "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Navegar añade DetalleCurso(7, 'Compose') al backStack y muestra sus argumentos",
    pila.last() == DetalleCurso(7, "Compose") && s.root.hasText("Curso #7: Compose"),
    "Pila=$pila, textos=${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Volver saca DetalleCurso y regresa a Inicio", pila == listOf<Destino>(Inicio) && s.root.hasText("Cursos"), "Pila=$pila")
s.dispose()
''',
    },
    {
        "id": "kt-23-compose-nav3-entryprovider",
        "index": 24,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "8 min",
        "title": "Navigation 3: entryProvider DSL y rememberNavBackStack",
        "summary": "Escala tu navegación con NavKey, back stack persistente (rememberNavBackStack) y el DSL modular entryProvider.",
        "theory": [
            {
                "type": "p",
                "text": "Cuando una app crece a decenas de pantallas, un bloque when gigante acopla todos los módulos en un solo archivo. Navigation 3 ofrece dos piezas clave para escalar:"
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué aporta"],
                "rows": [
                    ["NavKey + rememberNavBackStack(...)", "Marca destinos serializables y crea un back stack que sobrevive a cambios de configuración y muerte de proceso en Android"],
                    ["entryProvider { entry<Ruta> { ... } }", "DSL tipado donde cada destino se registra por clase concreta sin escribir when manuales"],
                ],
            },
            {
                "type": "code",
                "label": "Back stack persistente con entryProvider DSL",
                "code": (
                    'data object HomeKey : NavKey\n'
                    'data class PerfilKey(val alias: String) : NavKey\n\n'
                    '@Composable\n'
                    'fun AppModular() {\n'
                    '    val backStack = rememberNavBackStack(HomeKey)\n'
                    '    NavDisplay(\n'
                    '        backStack = backStack,\n'
                    '        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },\n'
                    '        entryProvider = entryProvider {\n'
                    '            entry<HomeKey> {\n'
                    '                Button(onClick = { backStack.add(PerfilKey("ana")) }) { Text("Ir al perfil") }\n'
                    '            }\n'
                    '            entry<PerfilKey> { key ->\n'
                    '                Text("Perfil de @${key.alias}")\n'
                    '            }\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "En proyectos Android reales con Kotlin Serialization añade @Serializable sobre cada NavKey para que rememberNavBackStack persista la pila automáticamente en Bundle."
            },
        ],
        "quiz": {
            "question": "¿Qué ventaja aporta el DSL entryProvider { entry<MiRuta> { ... } } frente a un when manual?",
            "options": [
                "Desacopla el registro de pantallas por tipo concreto, facilitando arquitecturas multimódulo y evitando un when gigante",
                "Elimina el back stack de la aplicación",
                "Solo permite tener una pantalla en la app",
            ],
            "answer": 0,
            "explanation": "Con entryProvider cada feature puede aportar sus propios entry<T> sin que el módulo principal conozca todas las pantallas de antemano.",
        },
        "task": "Crea una app con 3 claves NavKey (CatalogoKey, FichaKey(val sku: String), CarritoKey) usando rememberNavBackStack y entryProvider { entry<...> }.",
        "requirements": [
            "Define data object CatalogoKey : NavKey, data class FichaKey(val sku: String) : NavKey y data object CarritoKey : NavKey.",
            "En TiendaNavApp() crea val backStack = rememberNavBackStack(CatalogoKey) y renderiza NavDisplay con entryProvider { ... }.",
            "entry<CatalogoKey>: muestra Text(\"Tienda\") y Button(\"Ver SKU-1\") que añade FichaKey(\"SKU-1\").",
            "entry<FichaKey>: muestra Text(\"Ficha ${it.sku}\") y Button(\"Ir al carrito\") que añade CarritoKey.",
            "entry<CarritoKey>: muestra Text(\"Carrito listo\") y Button(\"Inicio\") que deja solo CatalogoKey en backStack (clear + add).",
        ],
        "starter_code": '''data object CatalogoKey : NavKey
data class FichaKey(val sku: String) : NavKey
data object CarritoKey : NavKey

@Composable
fun TiendaNavApp() {
    // Usa rememberNavBackStack(CatalogoKey) + NavDisplay + entryProvider
}

fun main() {
    println(renderCompose { TiendaNavApp() })
}
''',
        "hints": [
            "Usa entryProvider { entry<CatalogoKey> { ... }; entry<FichaKey> { key -> ... }; entry<CarritoKey> { ... } }.",
            "En CarritoKey, para volver a la raíz limpia la pila y añade CatalogoKey: backStack.clear(); backStack.add(CatalogoKey).",
        ],
        "solution": '''data object CatalogoKey : NavKey
data class FichaKey(val sku: String) : NavKey
data object CarritoKey : NavKey

@Composable
fun TiendaNavApp() {
    val backStack = rememberNavBackStack(CatalogoKey)
    NavDisplay(
        backStack = backStack,
        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },
        entryProvider = entryProvider {
            entry<CatalogoKey> {
                Column {
                    Text("Tienda")
                    Button(onClick = { backStack.add(FichaKey("SKU-1")) }) {
                        Text("Ver SKU-1")
                    }
                }
            }
            entry<FichaKey> { key ->
                Column {
                    Text("Ficha ${key.sku}")
                    Button(onClick = { backStack.add(CarritoKey) }) {
                        Text("Ir al carrito")
                    }
                }
            }
            entry<CarritoKey> {
                Column {
                    Text("Carrito listo")
                    Button(onClick = {
                        backStack.clear()
                        backStack.add(CatalogoKey)
                    }) {
                        Text("Inicio")
                    }
                }
            }
        }
    )
}

fun main() {
    println(renderCompose { TiendaNavApp() })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val s = composeTree { TiendaNavApp() }
check("Empieza en CatalogoKey mostrando 'Tienda'", s.root.hasText("Tienda"), "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Navega a FichaKey('SKU-1')", s.root.hasText("Ficha SKU-1"), "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Navega a CarritoKey", s.root.hasText("Carrito listo"), "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
val nav = s.root.findAll("NavDisplay").first()
check("Botón Inicio reinicia la pila a profundidad 1 en CatalogoKey",
    s.root.hasText("Tienda") && nav.props["depth"] == 1,
    "depth=${nav.props["depth"]}, textos=${s.root.allTexts()}")
s.dispose()
''',
    },
    {
        "id": "kt-24-compose-viewmodel-uistate",
        "index": 25,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "9 min",
        "title": "ViewModel, UiState (StateFlow) y argumentos de Navigation 3",
        "summary": "Desacopla la lógica de negocio de la UI usando ViewModel, StateFlow inmutable y scoping por destino.",
        "theory": [
            {
                "type": "p",
                "text": "Un `ViewModel` es la clase donde vive la lógica de una pantalla (cargar datos, validar, sumar/restar) separada del diseño visual. Además, sobrevive a giros de pantalla. Todo el estado visual se agrupa en una `data class` inmutable llamada `UiState`."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace"],
                "rows": [
                    ["MutableStateFlow(inicial)", "Contenedor observable cuyo valor puede cambiar (privado dentro del ViewModel)"],
                    ["StateFlow / asStateFlow()", "Versión de solo lectura que expones a la UI para que solo observe"],
                    ["_uiState.update { it.copy(...) }", "Actualiza el estado creando una nueva copia de forma segura"],
                    ["vm.uiState.collectAsState()", "Conecta el StateFlow a Compose para redibujar la pantalla en cada cambio"],
                ],
            },
            {
                "type": "code",
                "label": "ViewModel con StateFlow + Pantalla Compose",
                "code": (
                    'import kotlinx.coroutines.flow.*\n\n'
                    'data class PedidoUiState(\n'
                    '    val pedidoId: Int,\n'
                    '    val cargando: Boolean = false,\n'
                    '    val estado: String = "Pendiente",\n'
                    ')\n\n'
                    'class PedidoViewModel(pedidoId: Int) : ViewModel() {\n'
                    '    private val _uiState = MutableStateFlow(PedidoUiState(pedidoId = pedidoId))\n'
                    '    val uiState: StateFlow<PedidoUiState> = _uiState.asStateFlow()\n\n'
                    '    fun confirmar() {\n'
                    '        _uiState.update { it.copy(estado = "Confirmado") }\n'
                    '    }\n'
                    '}\n\n'
                    '@Composable\n'
                    'fun PedidoScreen(vm: PedidoViewModel) {\n'
                    '    val state by vm.uiState.collectAsState()\n'
                    '    Column {\n'
                    '        Text("Pedido #${state.pedidoId}: ${state.estado}")\n'
                    '        Button(onClick = { vm.confirmar() }) { Text("Confirmar") }\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Nunca expongas `MutableStateFlow` como público: si la UI pudiera modificarlo directamente, perderías el control de qué método cambió el estado."
            },
        ],
        "quiz": {
            "question": "¿Por qué se declara private val _uiState = MutableStateFlow(...) y val uiState: StateFlow<...> = _uiState.asStateFlow()?",
            "options": [
                "Porque StateFlow no puede almacenar data class",
                "Para que solo el ViewModel pueda modificar el estado mientras la UI únicamente lo observa",
                "Para duplicar el estado en memoria y evitar el garbage collector",
            ],
            "answer": 1,
            "explanation": "Encapsular la mutabilidad dentro del ViewModel garantiza que todas las transiciones de estado pasen por métodos controlados del ViewModel.",
        },
        "task": "Implementa ArticuloViewModel(articuloId: Int) con StateFlow<ArticuloUiState> y el composable ArticuloScreen(vm: ArticuloViewModel) que observa el estado y dispara acciones.",
        "requirements": [
            "Define data class ArticuloUiState(val id: Int, val unidades: Int = 1, val error: String? = null).",
            "ArticuloViewModel(articuloId: Int) : ViewModel() expone val uiState: StateFlow<ArticuloUiState> usando MutableStateFlow privado + asStateFlow().",
            "Añade incrementar() (suma 1 a unidades y limpia error = null) y decrementar() (si unidades > 1 resta 1; si unidades == 1 pone error = \"Mínimo 1 unidad\").",
            "ArticuloScreen(vm: ArticuloViewModel) recoge val state by vm.uiState.collectAsState(), muestra Text(\"Artículo #${state.id}: ${state.unidades} uds\"), si state.error != null muestra Text(state.error), y botones \"+\" y \"-\" conectados al ViewModel.",
        ],
        "starter_code": '''import kotlinx.coroutines.flow.*

data class ArticuloUiState(
    val id: Int,
    val unidades: Int = 1,
    val error: String? = null,
)

class ArticuloViewModel(articuloId: Int) : ViewModel() {
    private val _uiState = MutableStateFlow(ArticuloUiState(id = articuloId))
    val uiState: StateFlow<ArticuloUiState> = _uiState.asStateFlow()

    fun incrementar() {
        // Actualiza _uiState
    }

    fun decrementar() {
        // Actualiza _uiState controlando el mínimo de 1
    }
}

@Composable
fun ArticuloScreen(vm: ArticuloViewModel) {
    // Observa vm.uiState.collectAsState() y pinta la pantalla
}

fun main() {
    val vm = ArticuloViewModel(99)
    println(renderCompose { ArticuloScreen(vm) })
}
''',
        "hints": [
            "Usa _uiState.update { it.copy(unidades = it.unidades + 1, error = null) } en incrementar().",
            "En ArticuloScreen guarda val err = state.error y haz if (err != null) Text(err) para aprovechar el smart cast.",
        ],
        "solution": '''import kotlinx.coroutines.flow.*

data class ArticuloUiState(
    val id: Int,
    val unidades: Int = 1,
    val error: String? = null,
)

class ArticuloViewModel(articuloId: Int) : ViewModel() {
    private val _uiState = MutableStateFlow(ArticuloUiState(id = articuloId))
    val uiState: StateFlow<ArticuloUiState> = _uiState.asStateFlow()

    fun incrementar() {
        _uiState.update { it.copy(unidades = it.unidades + 1, error = null) }
    }

    fun decrementar() {
        _uiState.update { actual ->
            if (actual.unidades > 1) actual.copy(unidades = actual.unidades - 1, error = null)
            else actual.copy(error = "Mínimo 1 unidad")
        }
    }
}

@Composable
fun ArticuloScreen(vm: ArticuloViewModel) {
    val state by vm.uiState.collectAsState()
    Column {
        Text("Artículo #${state.id}: ${state.unidades} uds")
        val err = state.error
        if (err != null) {
            Text(err)
        }
        Button(onClick = { vm.incrementar() }) { Text("+") }
        Button(onClick = { vm.decrementar() }) { Text("-") }
    }
}

fun main() {
    val vm = ArticuloViewModel(99)
    println(renderCompose { ArticuloScreen(vm) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val vm = ArticuloViewModel(42)
val s = composeTree { ArticuloScreen(vm) }
check("Estado inicial muestra Artículo #42: 1 uds", s.root.hasText("Artículo #42: 1 uds"), "Textos: ${s.root.allTexts()}")
val btns = s.root.findAll("Button")
btns[1].click()
s.recompose()
check("Decrementar en 1 muestra error 'Mínimo 1 unidad'",
    vm.uiState.value.unidades == 1 && vm.uiState.value.error == "Mínimo 1 unidad" && s.root.hasText("Mínimo 1 unidad"),
    "State=${vm.uiState.value}")
s.root.findAll("Button")[0].click()
s.recompose()
check("Incrementar sube a 2 uds y limpia el error",
    vm.uiState.value.unidades == 2 && vm.uiState.value.error == null && s.root.hasText("Artículo #42: 2 uds"),
    "State=${vm.uiState.value}")
s.dispose()
vm.clear()
''',
    },
    {
        "id": "kt-25-compose-side-effects",
        "index": 26,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "8 min",
        "title": "Side Effects en Compose: LaunchedEffect y DisposableEffect",
        "summary": "Ejecuta trabajo asíncrono o suscríbete a recursos externos respetando el ciclo de vida de la composición.",
        "theory": [
            {
                "type": "p",
                "text": "Una función @Composable puede ejecutarse muchas veces (en cualquier orden o cancelarse a medias). Por eso NUNCA debes lanzar una petición de red, un timer o registrar un listener directamente en el cuerpo del composable. Para efectos secundarios controlados por el ciclo de vida existen los Side Effects:"
            },
            {
                "type": "table",
                "headers": ["API", "Cuándo se ejecuta", "Limpieza automática"],
                "rows": [
                    ["LaunchedEffect(key) { ... }", "Al entrar en composición y cada vez que cambia key (permite llamadas suspend)", "Cancela la corrutina al cambiar key o al salir de composición"],
                    ["DisposableEffect(key) { ... onDispose { ... } }", "Al entrar en composición y cada vez que cambia key (código síncrono)", "Ejecuta obligatoriamente onDispose { } antes de relanzar o al salir"],
                ],
            },
            {
                "type": "code",
                "label": "LaunchedEffect para carga inicial y DisposableEffect para listeners",
                "code": (
                    '@Composable\n'
                    'fun PantallaSala(salaId: String, log: MutableList<String>) {\n'
                    '    LaunchedEffect(salaId) {\n'
                    '        log.add("cargar:$salaId")\n'
                    '    }\n'
                    '    DisposableEffect(salaId) {\n'
                    '        log.add("conectar:$salaId")\n'
                    '        onDispose {\n'
                    '            log.add("desconectar:$salaId")\n'
                    '        }\n'
                    '    }\n'
                    '    Text("Sala $salaId")\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Si pasas Unit como clave (LaunchedEffect(Unit)), el efecto se ejecuta una sola vez al entrar en composición y NO se vuelve a lanzar aunque cambien los parámetros del composable."
            },
        ],
        "quiz": {
            "question": "¿Qué ocurre cuando cambia la clave key de un DisposableEffect(key)?",
            "options": [
                "No pasa nada; DisposableEffect solo se ejecuta una vez en toda la app",
                "Primero se ejecuta onDispose del efecto anterior y después el nuevo efecto con la nueva clave",
                "Se acumulan ambos listeners sin liberar el anterior",
            ],
            "answer": 1,
            "explanation": "Cada cambio de clave ejecuta onDispose para limpiar el recurso previo antes de registrar el nuevo, evitando fugas de memoria.",
        },
        "task": "Implementa MonitorSensor(sensorId: String, eventos: MutableList<String>) usando LaunchedEffect(sensorId) y DisposableEffect(sensorId) con onDispose.",
        "requirements": [
            "Usa LaunchedEffect(sensorId) para registrar \"sync:$sensorId\" en eventos.",
            "Usa DisposableEffect(sensorId) para registrar \"open:$sensorId\" al suscribirse y \"close:$sensorId\" dentro de onDispose { ... }.",
            "Muestra Text(\"Sensor activo: $sensorId\").",
            "Cuando el composable se recompone con el MISMO sensorId no debe duplicar eventos; cuando cambia a otro sensorId debe cerrar el anterior y abrir/sincronizar el nuevo; al salir (dispose) debe cerrar el actual.",
        ],
        "starter_code": '''@Composable
fun MonitorSensor(sensorId: String, eventos: MutableList<String>) {
    // Registra LaunchedEffect(sensorId) y DisposableEffect(sensorId)
}

fun main() {
    val log = mutableListOf<String>()
    val s = composeTree { MonitorSensor("GPS", log) }
    s.dispose()
    println(log)
}
''',
        "hints": [
            "Pasa exactamente sensorId (no Unit) como clave tanto en LaunchedEffect(sensorId) como en DisposableEffect(sensorId).",
            "En DisposableEffect recuerda devolver onDispose { eventos.add(\"close:$sensorId\") } al final del bloque.",
        ],
        "solution": '''@Composable
fun MonitorSensor(sensorId: String, eventos: MutableList<String>) {
    LaunchedEffect(sensorId) {
        eventos.add("sync:$sensorId")
    }
    DisposableEffect(sensorId) {
        eventos.add("open:$sensorId")
        onDispose {
            eventos.add("close:$sensorId")
        }
    }
    Text("Sensor activo: $sensorId")
}

fun main() {
    val log = mutableListOf<String>()
    val s = composeTree { MonitorSensor("GPS", log) }
    s.dispose()
    println(log)
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
var idActual = "GPS"
val eventos = mutableListOf<String>()
val s = composeTree { MonitorSensor(idActual, eventos) }
check("Al entrar registra sync:GPS y open:GPS y pinta el texto",
    "sync:GPS" in eventos && "open:GPS" in eventos && s.root.hasText("Sensor activo: GPS"),
    "Eventos=$eventos")
val countTrasInit = eventos.size
s.recompose()
check("Recomponer con la misma clave NO relanza LaunchedEffect ni DisposableEffect",
    eventos.size == countTrasInit,
    "Se duplicaron eventos al recomponer: $eventos")
idActual = "BLE"
s.recompose()
check("Cambiar la clave a BLE cierra GPS y abre/sincroniza BLE",
    "close:GPS" in eventos && "open:BLE" in eventos && "sync:BLE" in eventos,
    "Eventos tras cambiar clave: $eventos")
s.dispose()
check("Al salir de la composición se ejecuta onDispose de BLE",
    eventos.lastOrNull() == "close:BLE",
    "Eventos tras dispose: $eventos")
''',
    },
]
