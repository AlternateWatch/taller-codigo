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
        "title": "Navigation 3: destinos (@Serializable + NavKey), Back Stack y NavDisplay",
        "summary": "Crea destinos tipados con @Serializable y NavKey, controla la back stack con rememberNavBackStack y pinta pantallas desacopladas con NavDisplay y entryProvider.",
        "theory": [
            {
                "type": "p",
                "text": "En Navigation 3 la app es dueña de una lista de claves llamada *back stack* (pila de navegación). Cada destino es un tipo Kotlin marcado con `@Serializable` que implementa `NavKey` (`data object` si no lleva datos extra, `data class` si lleva argumentos). Avanzar es `backStack.add(Destino)` y volver es `backStack.removeLastOrNull()`."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace"],
                "rows": [
                    ["@Serializable + NavKey", "Identifica un destino tipado y permite guardar/restaurar la pila"],
                    ["rememberNavBackStack(Inicio)", "Crea la back stack observable empezando en el destino inicial"],
                    ["backStack.add(Destino)", "Añade un destino al final de la pila (navegar hacia delante)"],
                    ["backStack.removeLastOrNull()", "Quita el último destino (volver atrás; comprueba size > 1 antes)"],
                    ["NavDisplay(...)", "Observa la back stack y muestra el destino que está arriba del todo"],
                    ["entryProvider { entry<T> { ... } }", "Conecta cada tipo de destino con su pantalla @Composable"],
                ],
            },
            {
                "type": "code",
                "label": "Destinos NavKey + rememberNavBackStack + pantallas desacopladas",
                "code": (
                    '@Serializable\n'
                    'data object PlacesList : NavKey\n\n'
                    '@Serializable\n'
                    'data object CreatePlan : NavKey\n\n'
                    '@Composable\n'
                    'fun AppNav() {\n'
                    '    val backStack = rememberNavBackStack(PlacesList)\n'
                    '    NavDisplay(\n'
                    '        backStack = backStack,\n'
                    '        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },\n'
                    '        entryProvider = entryProvider {\n'
                    '            entry<PlacesList> {\n'
                    '                // La pantalla recibe un callback, no toca la backStack directamente\n'
                    '                PlacesListScreen(onCreatePlanClick = { backStack.add(CreatePlan) })\n'
                    '            }\n'
                    '            entry<CreatePlan> {\n'
                    '                CreatePlanScreen(onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() })\n'
                    '            }\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "tip",
                "text": "Mantén tus pantallas desacopladas: pasa callbacks claros como `onCreatePlanClick: () -> Unit` o `onBackClick: () -> Unit` en vez de pasar la `backStack` entera a cada pantalla. Y comprueba siempre `if (backStack.size > 1)` antes de llamar a `removeLastOrNull()`."
            },
        ],
        "quiz": {
            "question": "¿Cómo navegas a un destino CreatePlan en Navigation 3?",
            "options": [
                "Construyendo una ruta en texto como \"create_plan\" con NavController",
                "Añadiendo el destino tipado directamente a la pila: backStack.add(CreatePlan)",
                "Llamando a startActivity con un Intent implícito",
            ],
            "answer": 1,
            "explanation": "En Navigation 3 tu app controla la back stack: add(Destino) navega hacia delante y removeLastOrNull() vuelve atrás.",
        },
        "task": "Define dos destinos `@Serializable` que implementen `NavKey` (`PlacesList` y `CreatePlan`), sus pantallas desacopladas con callbacks (`PlacesListScreen` y `CreatePlanScreen`) y conéctalos en `AppPlacesNav()` con `rememberNavBackStack`, `NavDisplay` y `entryProvider`.",
        "requirements": [
            "Define `@Serializable data object PlacesList : NavKey` y `@Serializable data object CreatePlan : NavKey`.",
            "`PlacesListScreen(onCreatePlanClick: () -> Unit)` muestra `Text(\"Lugares\")` y un `Button(onClick = onCreatePlanClick) { Text(\"Crear plan\") }`.",
            "`CreatePlanScreen(onBackClick: () -> Unit)` muestra `Text(\"Nuevo plan\")` y un `Button(onClick = onBackClick) { Text(\"Volver\") }`.",
            "`AppPlacesNav()` crea `val backStack = rememberNavBackStack(PlacesList)` y configura `NavDisplay` con `onBack` seguro (`if (backStack.size > 1) backStack.removeLastOrNull()`) y `entryProvider { entry<PlacesList> { ... }; entry<CreatePlan> { ... } }`.",
        ],
        "starter_code": '''@Serializable
data object PlacesList : NavKey

@Serializable
data object CreatePlan : NavKey

@Composable
fun PlacesListScreen(onCreatePlanClick: () -> Unit) {
    // Muestra Text("Lugares") y Button("Crear plan")
}

@Composable
fun CreatePlanScreen(onBackClick: () -> Unit) {
    // Muestra Text("Nuevo plan") y Button("Volver")
}

@Composable
fun AppPlacesNav() {
    // Crea rememberNavBackStack(PlacesList) y conecta NavDisplay + entryProvider
}

fun main() {
    println(renderCompose { AppPlacesNav() })
}
''',
        "hints": [
            "En AppPlacesNav crea `val backStack = rememberNavBackStack(PlacesList)` y pasa `entryProvider = entryProvider { entry<PlacesList> { PlacesListScreen(onCreatePlanClick = { backStack.add(CreatePlan) }) }; entry<CreatePlan> { CreatePlanScreen(onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() }) } }`.",
            "Recuerda no dejar la pila vacía al volver: comprueba `if (backStack.size > 1) backStack.removeLastOrNull()`.",
        ],
        "solution": '''@Serializable
data object PlacesList : NavKey

@Serializable
data object CreatePlan : NavKey

@Composable
fun PlacesListScreen(onCreatePlanClick: () -> Unit) {
    Column {
        Text("Lugares")
        Button(onClick = onCreatePlanClick) {
            Text("Crear plan")
        }
    }
}

@Composable
fun CreatePlanScreen(onBackClick: () -> Unit) {
    Column {
        Text("Nuevo plan")
        Button(onClick = onBackClick) {
            Text("Volver")
        }
    }
}

@Composable
fun AppPlacesNav() {
    val backStack = rememberNavBackStack(PlacesList)
    NavDisplay(
        backStack = backStack,
        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },
        entryProvider = entryProvider {
            entry<PlacesList> {
                PlacesListScreen(
                    onCreatePlanClick = { backStack.add(CreatePlan) }
                )
            }
            entry<CreatePlan> {
                CreatePlanScreen(
                    onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() }
                )
            }
        }
    )
}

fun main() {
    println(renderCompose { AppPlacesNav() })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val s = composeTree { AppPlacesNav() }
check("Empieza en PlacesList mostrando 'Lugares'", s.root.hasText("Lugares"), "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Al pulsar 'Crear plan' navega a CreatePlan mostrando 'Nuevo plan'",
    s.root.hasText("Nuevo plan") && s.root.findAll("NavDisplay").first().props["depth"] == 2,
    "Textos=${s.root.allTexts()}, depth=${s.root.findAll("NavDisplay").first().props["depth"]}")
s.root.findAll("Button").first().click()
s.recompose()
check("Al pulsar 'Volver' quita CreatePlan y regresa a 'Lugares' (depth=1)",
    s.root.hasText("Lugares") && s.root.findAll("NavDisplay").first().props["depth"] == 1,
    "Textos=${s.root.allTexts()}, depth=${s.root.findAll("NavDisplay").first().props["depth"]}")
s.dispose()
''',
    },
    {
        "id": "kt-23-compose-nav3-entryprovider",
        "index": 24,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "9 min",
        "title": "Navigation 3: destinos type-safe con argumentos (data class)",
        "summary": "Pasa IDs tipados a pantallas de detalle con @Serializable data class : NavKey y desacopla la lista con callbacks.",
        "theory": [
            {
                "type": "p",
                "text": "Usa `data object` cuando un destino no necesita datos (`PlacesList`, `CreatePlan`), y `data class` cuando la pantalla necesita saber qué elemento mostrar (por ejemplo `PlaceDetail(val placeId: String)`). Así la navegación es *type-safe*: el compilador comprueba que pasas el argumento con su tipo exacto y no construyes rutas en texto."
            },
            {
                "type": "table",
                "headers": ["Concepto", "Qué hacer"],
                "rows": [
                    ["data object : NavKey", "Destinos fijos sin argumentos (Inicio, Perfil, Crear)"],
                    ["data class : NavKey", "Destinos con argumentos tipados (ej. PlaceDetail(val placeId: String))"],
                    ["Solo IDs pequeños", "Pasa el id (placeId), NO el objeto Place completo ni lambdas/ViewModels"],
                    ["entry<PlaceDetail> { dest -> }", "Recibe la instancia del destino para leer dest.placeId"],
                    ["Pantallas desacopladas", "La lista emite onPlaceClick(place) y el detalle emite onBackClick()"],
                ],
            },
            {
                "type": "code",
                "label": "Flujo lista -> detalle con argumentos type-safe",
                "code": (
                    'data class Place(val id: String, val name: String)\n\n'
                    '@Serializable data object PlacesList : NavKey\n'
                    '@Serializable data class PlaceDetail(val placeId: String) : NavKey\n\n'
                    '@Composable\n'
                    'fun AppPlacesDetail(places: List<Place>) {\n'
                    '    val backStack = rememberNavBackStack(PlacesList)\n'
                    '    NavDisplay(\n'
                    '        backStack = backStack,\n'
                    '        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },\n'
                    '        entryProvider = entryProvider {\n'
                    '            entry<PlacesList> {\n'
                    '                PlacesListScreen(\n'
                    '                    places = places,\n'
                    '                    onPlaceClick = { place -> backStack.add(PlaceDetail(placeId = place.id)) }\n'
                    '                )\n'
                    '            }\n'
                    '            entry<PlaceDetail> { destination ->\n'
                    '                PlaceDetailScreen(\n'
                    '                    placeId = destination.placeId,\n'
                    '                    onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() }\n'
                    '                )\n'
                    '            }\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Evita meter el objeto completo (`val place: Place`) dentro del destino: pasa solo el identificador (`placeId: String`) y carga el elemento a partir de ese id. Mantiene la back stack pequeña y los datos siempre actualizados."
            },
        ],
        "quiz": {
            "question": "¿Qué debes pasar como argumento a un destino PlaceDetail en Navigation 3?",
            "options": [
                "El identificador mínimo (ej. placeId: String) para cargar el elemento a partir de ese id",
                "El objeto Place completo junto con el ViewModel y un callback onBack",
                "Una ruta en texto como \"place_detail/42\" para parsearla con split()",
            ],
            "answer": 0,
            "explanation": "Los destinos deben guardar solo claves/IDs pequeños y serializables; los callbacks se pasan a los composables, nunca a la back stack.",
        },
        "task": "Implementa un flujo lista -> detalle type-safe con `PlacesList` (`data object`), `PlaceDetail(val placeId: String)` (`data class`), pantallas desacopladas (`PlacesScreen` y `PlaceDetailScreen`) y `AppLugaresNav(places)`.",
        "requirements": [
            "Define `@Serializable data object PlacesList : NavKey` y `@Serializable data class PlaceDetail(val placeId: String) : NavKey`.",
            "`PlacesScreen(places: List<Place>, onPlaceClick: (Place) -> Unit)` muestra `Text(\"Lugares\")` y un `Button` por cada lugar con `Text(place.name)` que invoca `onPlaceClick(place)`.",
            "`PlaceDetailScreen(placeId: String, onBackClick: () -> Unit)` muestra `Text(\"Detalle: $placeId\")` y un `Button(onClick = onBackClick) { Text(\"Volver\") }`.",
            "`AppLugaresNav(places: List<Place>)` usa `rememberNavBackStack(PlacesList)`, `NavDisplay` y `entryProvider { entry<PlacesList> { ... }; entry<PlaceDetail> { destination -> ... } }`.",
        ],
        "starter_code": '''data class Place(val id: String, val name: String)

@Serializable
data object PlacesList : NavKey

@Serializable
data class PlaceDetail(val placeId: String) : NavKey

@Composable
fun PlacesScreen(places: List<Place>, onPlaceClick: (Place) -> Unit) {
    // Pinta Text("Lugares") y un Button por cada place llamando a onPlaceClick(place)
}

@Composable
fun PlaceDetailScreen(placeId: String, onBackClick: () -> Unit) {
    // Pinta Text("Detalle: $placeId") y Button("Volver")
}

@Composable
fun AppLugaresNav(places: List<Place>) {
    // Conecta rememberNavBackStack(PlacesList) + NavDisplay + entryProvider
}

fun main() {
    val muestra = listOf(Place("place-42", "Casa Lucio"), Place("place-7", "Museo del Prado"))
    println(renderCompose { AppLugaresNav(muestra) })
}
''',
        "hints": [
            "En entry<PlacesList> pasa `onPlaceClick = { place -> backStack.add(PlaceDetail(placeId = place.id)) }`.",
            "En entry<PlaceDetail> recibe `{ destination -> PlaceDetailScreen(placeId = destination.placeId, onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() }) }`.",
        ],
        "solution": '''data class Place(val id: String, val name: String)

@Serializable
data object PlacesList : NavKey

@Serializable
data class PlaceDetail(val placeId: String) : NavKey

@Composable
fun PlacesScreen(places: List<Place>, onPlaceClick: (Place) -> Unit) {
    Column {
        Text("Lugares")
        places.forEach { place ->
            Button(onClick = { onPlaceClick(place) }) {
                Text(place.name)
            }
        }
    }
}

@Composable
fun PlaceDetailScreen(placeId: String, onBackClick: () -> Unit) {
    Column {
        Text("Detalle: $placeId")
        Button(onClick = onBackClick) {
            Text("Volver")
        }
    }
}

@Composable
fun AppLugaresNav(places: List<Place>) {
    val backStack = rememberNavBackStack(PlacesList)
    NavDisplay(
        backStack = backStack,
        onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },
        entryProvider = entryProvider {
            entry<PlacesList> {
                PlacesScreen(
                    places = places,
                    onPlaceClick = { place -> backStack.add(PlaceDetail(placeId = place.id)) },
                )
            }
            entry<PlaceDetail> { destination ->
                PlaceDetailScreen(
                    placeId = destination.placeId,
                    onBackClick = { if (backStack.size > 1) backStack.removeLastOrNull() },
                )
            }
        }
    )
}

fun main() {
    val muestra = listOf(Place("place-42", "Casa Lucio"), Place("place-7", "Museo del Prado"))
    println(renderCompose { AppLugaresNav(muestra) })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val muestra = listOf(Place("place-42", "Casa Lucio"), Place("place-7", "Museo del Prado"))
val s = composeTree { AppLugaresNav(muestra) }
check("Empieza en PlacesList mostrando 'Lugares' y los nombres",
    s.root.hasText("Lugares") && s.root.hasText("Casa Lucio") && s.root.hasText("Museo del Prado"),
    "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Pulsar el primer lugar abre PlaceDetail con placeId='place-42'",
    s.root.hasText("Detalle: place-42") && s.root.findAll("NavDisplay").first().props["depth"] == 2,
    "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Pulsar 'Volver' regresa a PlacesList (depth=1)",
    s.root.hasText("Lugares") && s.root.findAll("NavDisplay").first().props["depth"] == 1,
    "Textos: ${s.root.allTexts()}")
s.dispose()
''',
    },
    {
        "id": "kt-23b-compose-nav3-arquitectura",
        "index": 25,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "9 min",
        "title": "Navigation 3: arquitectura limpia con AppDestination y navigateBack()",
        "summary": "Agrupa todos los destinos bajo sealed interface AppDestination : NavKey, usa rememberNavBackStack<AppDestination> y centraliza navigateBack().",
        "theory": [
            {
                "type": "p",
                "text": "Cuando la app crece a varias pantallas, conviene agrupar todos los destinos bajo una interfaz sellada común: `@Serializable sealed interface AppDestination : NavKey`. Así `rememberNavBackStack<AppDestination>(PlacesList)` expresa qué tipos pueden vivir en la pila, y una sola función local `navigateBack()` protege tanto el gesto del sistema (`onBack`) como los botones de volver."
            },
            {
                "type": "table",
                "headers": ["Regla de arquitectura", "Cómo aplicarla"],
                "rows": [
                    ["Interfaz común", "@Serializable sealed interface AppDestination : NavKey"],
                    ["Back stack persistente", "val backStack = rememberNavBackStack<AppDestination>(PlacesList)"],
                    ["Función navigateBack()", "if (backStack.size > 1) backStack.removeLastOrNull() reutilizada en onBack y en cada pantalla"],
                    ["Pantallas independientes", "Reciben callbacks (onCreatePlanClick, onPlaceClick, onBackClick), nunca la backStack"],
                    ["No mezclar estado de UI", "La back stack solo guarda claves/IDs; el estado del formulario vive en rememberSaveable o ViewModel"],
                ],
            },
            {
                "type": "code",
                "label": "Raíz de navegación limpia con AppDestination y navigateBack()",
                "code": (
                    '@Serializable\n'
                    'sealed interface AppDestination : NavKey\n\n'
                    '@Serializable data object PlacesList : AppDestination\n'
                    '@Serializable data object CreatePlan : AppDestination\n'
                    '@Serializable data class PlaceDetail(val placeId: String) : AppDestination\n\n'
                    '@Composable\n'
                    'fun JuntosApp() {\n'
                    '    val backStack = rememberNavBackStack<AppDestination>(PlacesList)\n\n'
                    '    fun navigateBack() {\n'
                    '        if (backStack.size > 1) backStack.removeLastOrNull()\n'
                    '    }\n\n'
                    '    NavDisplay(\n'
                    '        backStack = backStack,\n'
                    '        onBack = { navigateBack() },\n'
                    '        entryProvider = entryProvider {\n'
                    '            entry<PlacesList> {\n'
                    '                PlacesListScreen(\n'
                    '                    onCreatePlanClick = { backStack.add(CreatePlan) },\n'
                    '                    onPlaceClick = { id -> backStack.add(PlaceDetail(placeId = id)) },\n'
                    '                )\n'
                    '            }\n'
                    '            entry<CreatePlan> {\n'
                    '                CreatePlanScreen(onBackClick = { navigateBack() })\n'
                    '            }\n'
                    '            entry<PlaceDetail> { destination ->\n'
                    '                PlaceDetailScreen(placeId = destination.placeId, onBackClick = { navigateBack() })\n'
                    '            }\n'
                    '        }\n'
                    '    )\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "No guardes datos de un formulario (`name`, `city`, `isLoading`) dentro del destino `CreatePlan`: la back stack solo identifica en qué pantalla estamos, no sustituye el estado de la pantalla."
            },
        ],
        "quiz": {
            "question": "¿Por qué conviene crear `@Serializable sealed interface AppDestination : NavKey` y una función `navigateBack()` en la composable raíz?",
            "options": [
                "Para guardar los textos de todos los formularios dentro de la back stack",
                "Para agrupar los destinos del flujo bajo un tipo común y reutilizar la misma protección `size > 1` al volver desde sistema y UI",
                "Porque `NavDisplay` no acepta más de dos pantallas sin `sealed interface`",
            ],
            "answer": 1,
            "explanation": "Una interfaz común organiza el flujo y centralizar `navigateBack()` garantiza que nunca se elimine el destino inicial de la pila.",
        },
        "task": "Construye `JuntosNavApp()` con `@Serializable sealed interface AppDestination : NavKey` (`PlacesList`, `CreatePlan`, `PlaceDetail(val placeId: String)`), `rememberNavBackStack<AppDestination>(PlacesList)`, `navigateBack()` y `entryProvider`.",
        "requirements": [
            "Define `@Serializable sealed interface AppDestination : NavKey` con `PlacesList`, `CreatePlan` y `PlaceDetail(val placeId: String)`.",
            "En `JuntosNavApp()` crea `val backStack = rememberNavBackStack<AppDestination>(PlacesList)` y la función local `navigateBack()` que solo hace `removeLastOrNull()` si `backStack.size > 1`.",
            "`entry<PlacesList>`: muestra `Text(\"Inicio\")`, un `Button(\"Crear plan\")` que añade `CreatePlan` y un `Button(\"Ver p-1\")` que añade `PlaceDetail(\"p-1\")`.",
            "`entry<CreatePlan>`: muestra `Text(\"Crear plan\")` y `Button(\"Volver\")` llamando a `navigateBack()`.",
            "`entry<PlaceDetail>`: muestra `Text(\"Lugar ${destination.placeId}\")` y `Button(\"Volver\")` llamando a `navigateBack()`.",
        ],
        "starter_code": '''@Serializable
sealed interface AppDestination : NavKey

@Serializable
data object PlacesList : AppDestination

@Serializable
data object CreatePlan : AppDestination

@Serializable
data class PlaceDetail(val placeId: String) : AppDestination

@Composable
fun JuntosNavApp() {
    // Crea rememberNavBackStack<AppDestination>(PlacesList), navigateBack() y NavDisplay
}

fun main() {
    println(renderCompose { JuntosNavApp() })
}
''',
        "hints": [
            "Define `fun navigateBack() { if (backStack.size > 1) backStack.removeLastOrNull() }` dentro de `JuntosNavApp()` y pásala a `onBack` y a los botones `Volver`.",
            "Usa `entryProvider { entry<PlacesList> { ... }; entry<CreatePlan> { ... }; entry<PlaceDetail> { destination -> ... } }`.",
        ],
        "solution": '''@Serializable
sealed interface AppDestination : NavKey

@Serializable
data object PlacesList : AppDestination

@Serializable
data object CreatePlan : AppDestination

@Serializable
data class PlaceDetail(val placeId: String) : AppDestination

@Composable
fun JuntosNavApp() {
    val backStack = rememberNavBackStack<AppDestination>(PlacesList)

    fun navigateBack() {
        if (backStack.size > 1) {
            backStack.removeLastOrNull()
        }
    }

    NavDisplay(
        backStack = backStack,
        onBack = { navigateBack() },
        entryProvider = entryProvider {
            entry<PlacesList> {
                Column {
                    Text("Inicio")
                    Button(onClick = { backStack.add(CreatePlan) }) {
                        Text("Crear plan")
                    }
                    Button(onClick = { backStack.add(PlaceDetail("p-1")) }) {
                        Text("Ver p-1")
                    }
                }
            }
            entry<CreatePlan> {
                Column {
                    Text("Crear plan")
                    Button(onClick = { navigateBack() }) {
                        Text("Volver")
                    }
                }
            }
            entry<PlaceDetail> { destination ->
                Column {
                    Text("Lugar ${destination.placeId}")
                    Button(onClick = { navigateBack() }) {
                        Text("Volver")
                    }
                }
            }
        }
    )
}

fun main() {
    println(renderCompose { JuntosNavApp() })
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": r'''
val s = composeTree { JuntosNavApp() }
check("Empieza en PlacesList mostrando 'Inicio'", s.root.hasText("Inicio"), "Textos: ${s.root.allTexts()}")
val btnsHome = s.root.findAll("Button")
btnsHome[0].click()
s.recompose()
check("Abre CreatePlan (depth=2)", s.root.hasText("Crear plan") && s.root.findAll("NavDisplay").first().props["depth"] == 2, "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Volver desde CreatePlan regresa a Inicio (depth=1)", s.root.hasText("Inicio") && s.root.findAll("NavDisplay").first().props["depth"] == 1, "Textos: ${s.root.allTexts()}")
s.root.findAll("Button")[1].click()
s.recompose()
check("Abre PlaceDetail('p-1') mostrando 'Lugar p-1'", s.root.hasText("Lugar p-1") && s.root.findAll("NavDisplay").first().props["depth"] == 2, "Textos: ${s.root.allTexts()}")
s.root.findAll("Button").first().click()
s.recompose()
check("Volver desde PlaceDetail regresa a Inicio (depth=1)", s.root.hasText("Inicio") && s.root.findAll("NavDisplay").first().props["depth"] == 1, "Textos: ${s.root.allTexts()}")
s.dispose()
''',
    },
    {
        "id": "kt-24-compose-viewmodel-uistate",
        "index": 25,
        "module": "Navigation 3, ViewModel y Side Effects",
        "level": "Avanzado",
        "duration": "9 min",
        "title": "ViewModel y UiState: estado de pantalla reactivo (Route + Screen)",
        "summary": "Separa lógica y UI con ViewModel, MutableStateFlow/asStateFlow(), collectAsStateWithLifecycle() y el patrón Route + Screen.",
        "theory": [
            {
                "type": "p",
                "text": "`rememberSaveable` sirve para estado local pequeño (un desplegable o un campo de texto), pero cuando una pantalla carga datos, tiene carga/vacío/error y aplica reglas de negocio usamos un `ViewModel`. Sobrevive a giros de pantalla (aunque no sustituye a una base de datos) y expone todo el estado visual en una `data class` inmutable llamada `UiState`."
            },
            {
                "type": "table",
                "headers": ["Pieza", "Qué hace"],
                "rows": [
                    ["MutableStateFlow(inicial)", "Estado mutable privado (_uiState) que solo modifica el ViewModel"],
                    ["val uiState = _uiState.asStateFlow()", "Versión de solo lectura que observa la UI"],
                    ["_uiState.update { it.copy(...) }", "Crea una copia actualizada del UiState sin mutar el anterior"],
                    ["collectAsStateWithLifecycle()", "Convierte StateFlow en estado de Compose respetando el ciclo de vida"],
                    ["Route vs Screen", "Route conecta el ViewModel (viewModel::onAccion); Screen solo recibe uiState y callbacks"],
                ],
            },
            {
                "type": "code",
                "label": "ViewModel + Route (conecta estado) + Screen (solo dibuja UI)",
                "code": (
                    'import kotlinx.coroutines.flow.*\n\n'
                    'data class SavedPlacesUiState(\n'
                    '    val places: List<String> = emptyList(),\n'
                    '    val isLoading: Boolean = false,\n'
                    '    val errorMessage: String? = null,\n'
                    ')\n\n'
                    'class SavedPlacesViewModel : ViewModel() {\n'
                    '    private val _uiState = MutableStateFlow(SavedPlacesUiState())\n'
                    '    val uiState: StateFlow<SavedPlacesUiState> = _uiState.asStateFlow()\n\n'
                    '    fun onRetryClick() {\n'
                    '        _uiState.update { it.copy(isLoading = false, errorMessage = null) }\n'
                    '    }\n'
                    '}\n\n'
                    '@Composable\n'
                    'fun SavedPlacesRoute(viewModel: SavedPlacesViewModel) {\n'
                    '    val uiState by viewModel.uiState.collectAsStateWithLifecycle()\n'
                    '    SavedPlacesScreen(uiState = uiState, onRetryClick = viewModel::onRetryClick)\n'
                    '}\n\n'
                    '@Composable\n'
                    'fun SavedPlacesScreen(uiState: SavedPlacesUiState, onRetryClick: () -> Unit) {\n'
                    '    when {\n'
                    '        uiState.isLoading -> CircularProgressIndicator()\n'
                    '        uiState.errorMessage != null -> Text(uiState.errorMessage)\n'
                    '        uiState.places.isEmpty() -> Text("Sin lugares guardados")\n'
                    '        else -> Text("${uiState.places.size} lugares")\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "Nunca expongas `MutableStateFlow` como público: el estado baja desde el `ViewModel` (`UiState`) y los eventos suben mediante callbacks (`onFavoriteClick`, `onRetryClick`)."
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
        "title": "Side Effects en Compose: LaunchedEffect, DisposableEffect y rememberCoroutineScope",
        "summary": "Ejecuta trabajo asíncrono, suscríbete a recursos externos y lanza corrutinas desde clics respetando el ciclo de vida.",
        "theory": [
            {
                "type": "p",
                "text": "Una composable describe qué se ve para un estado y puede recomponerse muchas veces. Por eso NUNCA ejecutes una carga de datos, una snackbar o un listener directamente en el cuerpo de la composable: usa las APIs de *side effects* según cuándo deba ocurrir el trabajo."
            },
            {
                "type": "table",
                "headers": ["Necesidad", "API", "Comportamiento clave"],
                "rows": [
                    ["Trabajo al entrar o cambiar una clave", "LaunchedEffect(key) { ... }", "Lanza corrutina; se cancela al salir o al cambiar key (usa Unit si solo es al entrar)"],
                    ["Registrar y liberar un recurso externo", "DisposableEffect(key) { ... onDispose { ... } }", "Ejecuta onDispose obligatoriamente al cambiar key o salir de composición"],
                    ["Lanzar corrutina desde un clic", "val scope = rememberCoroutineScope()", "Dentro de onClick = { scope.launch { ... } } para acciones del usuario"],
                ],
            },
            {
                "type": "code",
                "label": "LaunchedEffect (carga), DisposableEffect (recurso) y rememberCoroutineScope (clic)",
                "code": (
                    '@Composable\n'
                    'fun PantallaSala(salaId: String, log: MutableList<String>) {\n'
                    '    val scope = rememberCoroutineScope()\n\n'
                    '    LaunchedEffect(salaId) {          // se reinicia si cambia salaId\n'
                    '        log.add("cargar:$salaId")\n'
                    '    }\n'
                    '    DisposableEffect(salaId) {        // limpia el recurso previo antes de reconectar\n'
                    '        log.add("conectar:$salaId")\n'
                    '        onDispose { log.add("desconectar:$salaId") }\n'
                    '    }\n'
                    '    Column {\n'
                    '        Text("Sala $salaId")\n'
                    '        Button(onClick = { scope.launch { log.add("ping:$salaId") } }) { Text("Ping") }\n'
                    '    }\n'
                    '}'
                ),
            },
            {
                "type": "warn",
                "text": "No uses `LaunchedEffect` para cálculos simples derivados del estado (como `places.filter { it.isFavorite }`) ni pases claves inestables como `Any()`. Usa `Unit` solo cuando el efecto deba ejecutarse una vez al entrar en pantalla."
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
