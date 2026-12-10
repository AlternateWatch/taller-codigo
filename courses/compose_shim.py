"""Shim ligero de Jetpack Compose, Navigation 3 y ViewModel para Kotlin JVM 21.

Permite compilar y ejecutar código idiomático de Jetpack Compose (@Composable,
Modifier, Column/Row/Box/Scaffold, remember/mutableStateOf, TextField, LazyColumn,
Checkbox/RadioButton/Switch/Slider, NavDisplay/entryProvider, ViewModel/StateFlow,
LaunchedEffect y DisposableEffect) sin depender del SDK de Android.
"""

from __future__ import annotations

import re

_COMPOSE_TRIGGER_RE = re.compile(
    r"@Composable|@Preview|\bModifier\b|\bScaffold\b|\bLazyColumn\b|\bLazyRow\b"
    r"|\bNavDisplay\b|\bentryProvider\b|\bNavKey\b|\brememberNavBackStack\b"
    r"|\bViewModel\b|\bLaunchedEffect\b|\bDisposableEffect\b|\bmutableStateOf\b"
    r"|\bOutlinedTextField\b|\bTextField\b|\bRadioButton\b|\bCheckbox\b"
    r"|\brenderCompose\b|\bcomposeTree\b"
)

COMPOSE_SHIM_CLASSES = {
    "Composable", "Preview", "Dp", "PaddingValues", "Color", "Modifier",
    "Arrangement", "Alignment", "Icons", "State", "MutableState",
    "LazyListScope", "NavKey", "NavEntry", "EntryProviderBuilder",
    "ViewModel", "DisposableEffectResult", "DisposableEffectScope",
    "_UiNode", "_ComposeSession", "_ComposeRuntime", "_ComposeKitKt",
}


def needs_compose_shim(code: str, tests_code: str = "") -> bool:
    return bool(_COMPOSE_TRIGGER_RE.search(code) or _COMPOSE_TRIGGER_RE.search(tests_code))


COMPOSE_SHIM_KT = r'''@file:JvmName("_ComposeKitKt")

import kotlin.reflect.KProperty
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

@Target(AnnotationTarget.FUNCTION, AnnotationTarget.TYPE, AnnotationTarget.PROPERTY_GETTER)
@Retention(AnnotationRetention.RUNTIME)
annotation class Composable

@Target(AnnotationTarget.FUNCTION)
@Retention(AnnotationRetention.RUNTIME)
annotation class Preview(val showBackground: Boolean = false)

@Target(AnnotationTarget.CLASS)
@Retention(AnnotationRetention.RUNTIME)
annotation class Serializable

data class Dp(val value: Int) {
    override fun toString(): String = "${value}dp"
}

val Int.dp: Dp get() = Dp(this)

data class PaddingValues(
    val start: Dp = 0.dp,
    val top: Dp = 0.dp,
    val end: Dp = 0.dp,
    val bottom: Dp = 0.dp,
) {
    override fun toString(): String = "PaddingValues(${top}/${bottom})"
}

data class Color(val name: String) {
    companion object {
        val Unspecified = Color("Unspecified")
        val Transparent = Color("Transparent")
        val White = Color("White")
        val Black = Color("Black")
        val Blue = Color("Blue")
        val Red = Color("Red")
        val Green = Color("Green")
        val Gray = Color("Gray")
        val LightGray = Color("LightGray")
        operator fun invoke(hex: Long): Color = Color("#" + hex.toString(16).uppercase())
    }
    override fun toString(): String = name
}

class Modifier private constructor(
    val ops: List<String> = emptyList(),
    internal val onClickAction: (() -> Unit)? = null,
) {
    companion object {
        val Empty = Modifier()
        fun padding(all: Dp) = Empty.padding(all)
        fun padding(horizontal: Dp = 0.dp, vertical: Dp = 0.dp) = Empty.padding(horizontal, vertical)
        fun padding(paddingValues: PaddingValues) = Empty.padding(paddingValues)
        fun background(color: Color) = Empty.background(color)
        fun fillMaxWidth() = Empty.fillMaxWidth()
        fun fillMaxSize() = Empty.fillMaxSize()
        fun size(size: Dp) = Empty.size(size)
        fun height(height: Dp) = Empty.height(height)
        fun width(width: Dp) = Empty.width(width)
        fun clickable(onClick: () -> Unit) = Empty.clickable(onClick)
    }

    fun padding(all: Dp) = Modifier(ops + "padding($all)", onClickAction)
    fun padding(horizontal: Dp = 0.dp, vertical: Dp = 0.dp) =
        Modifier(ops + "padding(h=$horizontal,v=$vertical)", onClickAction)
    fun padding(paddingValues: PaddingValues) =
        Modifier(ops + "padding($paddingValues)", onClickAction)
    fun background(color: Color) = Modifier(ops + "background($color)", onClickAction)
    fun fillMaxWidth() = Modifier(ops + "fillMaxWidth()", onClickAction)
    fun fillMaxSize() = Modifier(ops + "fillMaxSize()", onClickAction)
    fun size(size: Dp) = Modifier(ops + "size($size)", onClickAction)
    fun height(height: Dp) = Modifier(ops + "height($height)", onClickAction)
    fun width(width: Dp) = Modifier(ops + "width($width)", onClickAction)
    fun clickable(onClick: () -> Unit) = Modifier(ops + "clickable", onClick)
}

object Arrangement {
    const val Start = "Start"
    const val End = "End"
    const val Center = "Center"
    const val SpaceBetween = "SpaceBetween"
    const val SpaceEvenly = "SpaceEvenly"
    fun spacedBy(space: Dp): String = "spacedBy($space)"
}

object Alignment {
    const val TopStart = "TopStart"
    const val Center = "Center"
    const val BottomEnd = "BottomEnd"
    const val CenterHorizontally = "CenterHorizontally"
    const val CenterVertically = "CenterVertically"
}

object Icons {
    object Default {
        const val Home = "Icons.Default.Home"
        const val Add = "Icons.Default.Add"
        const val Delete = "Icons.Default.Delete"
        const val Favorite = "Icons.Default.Favorite"
        const val Search = "Icons.Default.Search"
        const val Check = "Icons.Default.Check"
        const val ArrowBack = "Icons.Default.ArrowBack"
        const val Settings = "Icons.Default.Settings"
        const val Person = "Icons.Default.Person"
        const val Info = "Icons.Default.Info"
    }
}

fun painterResource(name: String): String = "res:$name"

open class State<out T>(internal open var _value: @UnsafeVariance T) {
    open val value: T get() = _value
}

class MutableState<T>(initial: T) : State<T>(initial) {
    override var value: T
        get() = _value
        set(v) {
            _value = v
        }
}

operator fun <T> State<T>.getValue(thisObj: Any?, property: KProperty<*>): T = value

operator fun <T> MutableState<T>.setValue(thisObj: Any?, property: KProperty<*>, value: T) {
    this.value = value
}

fun <T> mutableStateOf(value: T): MutableState<T> = MutableState(value)

class _UiNode(
    val tag: String,
    val props: Map<String, Any?> = emptyMap(),
    val modifiers: List<String> = emptyList(),
    val children: MutableList<_UiNode> = mutableListOf(),
    val actions: Map<String, Any> = emptyMap(),
) {
    fun findAll(tagName: String): List<_UiNode> {
        val out = mutableListOf<_UiNode>()
        if (tag == tagName) out.add(this)
        for (c in children) out.addAll(c.findAll(tagName))
        return out
    }

    fun allTexts(): List<String> = findAll("Text").mapNotNull { it.props["text"]?.toString() }

    fun hasText(substr: String): Boolean = allTexts().any { it.contains(substr) }

    fun click() {
        @Suppress("UNCHECKED_CAST")
        val fn = actions["onClick"] as? (() -> Unit)
            ?: error("El nodo <$tag> no tiene acción onClick")
        fn()
    }

    fun input(text: String) {
        @Suppress("UNCHECKED_CAST")
        val fn = actions["onValueChange"] as? ((String) -> Unit)
            ?: error("El nodo <$tag> no admite onValueChange(String)")
        fn(text)
    }

    fun toggle(checked: Boolean) {
        @Suppress("UNCHECKED_CAST")
        val fn = actions["onCheckedChange"] as? ((Boolean) -> Unit)
            ?: error("El nodo <$tag> no admite onCheckedChange(Boolean)")
        fn(checked)
    }

    fun slide(value: Float) {
        @Suppress("UNCHECKED_CAST")
        val fn = actions["onValueChange"] as? ((Float) -> Unit)
            ?: error("El nodo <$tag> no admite onValueChange(Float)")
        fn(value)
    }

    fun prettyTree(indent: Int = 0): String {
        val pad = "  ".repeat(indent)
        val pStr = props.entries
            .filter { it.value != null && it.value.toString().isNotEmpty() }
            .joinToString(", ") { "${it.key}=${it.value}" }
        val mStr = if (modifiers.isNotEmpty()) " [${modifiers.joinToString(" -> ")}]" else ""
        val head = if (pStr.isNotEmpty()) "$pad$tag($pStr)$mStr" else "$pad$tag$mStr"
        if (children.isEmpty()) return head
        return head + "\n" + children.joinToString("\n") { it.prettyTree(indent + 1) }
    }

    private fun jsonEsc(s: String): String {
        val sb = StringBuilder(s.length + 4)
        sb.append('"')
        for (ch in s) {
            when (ch) {
                '"' -> sb.append("\\\"")
                '\\' -> sb.append("\\\\")
                '\n' -> sb.append("\\n")
                '\r' -> sb.append("\\r")
                '\t' -> sb.append("\\t")
                else -> if (ch.code < 0x20) sb.append(String.format("\\u%04x", ch.code)) else sb.append(ch)
            }
        }
        sb.append('"')
        return sb.toString()
    }

    fun toJson(): String {
        val pJson = props.entries
            .filter { it.value != null }
            .joinToString(",", "{", "}") { (k, v) ->
                val vJson = when (v) {
                    is Boolean -> v.toString()
                    is Number -> v.toString()
                    else -> jsonEsc(v.toString())
                }
                "${jsonEsc(k)}:$vJson"
            }
        val mJson = modifiers.joinToString(",", "[", "]") { jsonEsc(it) }
        val cJson = children.joinToString(",", "[", "]") { it.toJson() }
        return "{\"tag\":${jsonEsc(tag)},\"props\":$pJson,\"modifiers\":$mJson,\"children\":$cJson}"
    }
}

object _ComposeRuntime {
    internal var currentSession: _ComposeSession? = null

    fun emit(
        tag: String,
        props: Map<String, Any?> = emptyMap(),
        modifier: Modifier = Modifier.Empty,
        actions: Map<String, Any> = emptyMap(),
        content: (@Composable () -> Unit)? = null,
    ) {
        val mergedActions = LinkedHashMap(actions)
        if (modifier.onClickAction != null && "onClick" !in mergedActions) {
            mergedActions["onClick"] = modifier.onClickAction
        }
        val node = _UiNode(tag, props, modifier.ops, mutableListOf(), mergedActions)
        val s = currentSession
        if (s != null) {
            s.stack.last().children.add(node)
            if (content != null) {
                s.stack.add(node)
                try {
                    content()
                } finally {
                    s.stack.removeAt(s.stack.lastIndex)
                }
            }
        } else if (content != null) {
            content()
        }
    }
}

class DisposableEffectResult(internal val onDisposeEffect: () -> Unit)

class DisposableEffectScope {
    fun onDispose(onDisposeEffect: () -> Unit): DisposableEffectResult =
        DisposableEffectResult(onDisposeEffect)
}

class _ComposeSession(private val content: @Composable () -> Unit) {
    internal val slots = mutableListOf<Any?>()
    internal var slotIndex = 0
    internal val stack = mutableListOf<_UiNode>()
    private val launchedKeys = mutableMapOf<Int, Pair<Any?, Job>>()
    private val disposableEffects = mutableMapOf<Int, Pair<Any?, () -> Unit>>()
    private val activeLaunchedThisPass = mutableSetOf<Int>()
    private val activeDisposableThisPass = mutableSetOf<Int>()
    private val effectScope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)

    var root: _UiNode = _UiNode("Root")
        private set

    init {
        recompose()
    }

    fun recompose(): _UiNode {
        slotIndex = 0
        activeLaunchedThisPass.clear()
        activeDisposableThisPass.clear()
        root = _UiNode("Root")
        stack.clear()
        stack.add(root)
        val prev = _ComposeRuntime.currentSession
        _ComposeRuntime.currentSession = this
        try {
            content()
        } finally {
            _ComposeRuntime.currentSession = prev
        }
        // Cancelar efectos que salieron de la composición
        val goneLaunched = launchedKeys.keys - activeLaunchedThisPass
        for (id in goneLaunched) {
            launchedKeys.remove(id)?.second?.cancel()
        }
        val goneDisp = disposableEffects.keys - activeDisposableThisPass
        for (id in goneDisp) {
            disposableEffects.remove(id)?.second?.invoke()
        }
        return root
    }

    fun <T> rememberSlot(key: Any?, calc: () -> T): T {
        val idx = slotIndex++
        if (idx < slots.size) {
            @Suppress("UNCHECKED_CAST")
            val entry = slots[idx] as Pair<Any?, Any?>
            if (entry.first == key) {
                @Suppress("UNCHECKED_CAST")
                return entry.second as T
            }
            val fresh = calc()
            slots[idx] = key to fresh
            return fresh
        }
        val fresh = calc()
        slots.add(key to fresh)
        return fresh
    }

    fun registerLaunchedEffect(key: Any?, block: suspend CoroutineScope.() -> Unit) {
        val idx = slotIndex++
        activeLaunchedThisPass.add(idx)
        val prev = launchedKeys[idx]
        if (prev == null || prev.first != key) {
            prev?.second?.cancel()
            val job = effectScope.launch { block() }
            launchedKeys[idx] = key to job
        }
    }

    fun registerDisposableEffect(key: Any?, effect: DisposableEffectScope.() -> DisposableEffectResult) {
        val idx = slotIndex++
        activeDisposableThisPass.add(idx)
        val prev = disposableEffects[idx]
        if (prev == null || prev.first != key) {
            prev?.second?.invoke()
            val res = DisposableEffectScope().effect()
            disposableEffects[idx] = key to res.onDisposeEffect
        }
    }

    fun dispose() {
        for ((_, pair) in launchedKeys) pair.second.cancel()
        launchedKeys.clear()
        for ((_, pair) in disposableEffects) pair.second.invoke()
        disposableEffects.clear()
        effectScope.cancel()
    }
}

fun composeTree(content: @Composable () -> Unit): _ComposeSession {
    val session = _ComposeSession(content)
    try {
        java.io.File("_compose_tree.json").writeText(session.root.toJson(), Charsets.UTF_8)
    } catch (_: Throwable) {}
    return session
}

fun renderCompose(content: @Composable () -> Unit): String {
    val session = _ComposeSession(content)
    try {
        java.io.File("_compose_tree.json").writeText(session.root.toJson(), Charsets.UTF_8)
    } catch (_: Throwable) {}
    val out = session.root.children.joinToString("\n") { it.prettyTree(0) }
    session.dispose()
    return out
}

@Composable
fun <T> remember(calculation: () -> T): T {
    val s = _ComposeRuntime.currentSession ?: return calculation()
    return s.rememberSlot("__STATIC__", calculation)
}

@Composable
fun <T> remember(key1: Any?, calculation: () -> T): T {
    val s = _ComposeRuntime.currentSession ?: return calculation()
    return s.rememberSlot(key1, calculation)
}

@Composable
fun <T> StateFlow<T>.collectAsState(): State<T> = State(this.value)

@Composable
fun <T> StateFlow<T>.collectAsStateWithLifecycle(): State<T> = State(this.value)

@Composable
fun rememberCoroutineScope(): CoroutineScope =
    remember { CoroutineScope(SupervisorJob() + Dispatchers.Unconfined) }

@Composable
fun CircularProgressIndicator(modifier: Modifier = Modifier.Empty) {
    _ComposeRuntime.emit("CircularProgressIndicator", emptyMap(), modifier)
}

@Composable
fun LaunchedEffect(key1: Any?, block: suspend CoroutineScope.() -> Unit) {
    val s = _ComposeRuntime.currentSession
    if (s != null) {
        s.registerLaunchedEffect(key1, block)
    } else {
        runBlocking { block() }
    }
}

@Composable
fun DisposableEffect(key1: Any?, effect: DisposableEffectScope.() -> DisposableEffectResult) {
    val s = _ComposeRuntime.currentSession
    if (s != null) {
        s.registerDisposableEffect(key1, effect)
    } else {
        DisposableEffectScope().effect().onDisposeEffect()
    }
}

// --- Componentes básicos de UI ---

@Composable
fun Text(
    text: String,
    modifier: Modifier = Modifier.Empty,
    color: Color = Color.Unspecified,
    fontSize: Int = 14,
) {
    val props = linkedMapOf<String, Any?>("text" to text)
    if (color != Color.Unspecified) props["color"] = color.name
    if (fontSize != 14) props["fontSize"] = fontSize
    _ComposeRuntime.emit("Text", props, modifier)
}

@Composable
fun Button(
    onClick: () -> Unit,
    modifier: Modifier = Modifier.Empty,
    enabled: Boolean = true,
    content: @Composable () -> Unit,
) {
    _ComposeRuntime.emit(
        "Button",
        mapOf("enabled" to enabled),
        modifier,
        mapOf("onClick" to { if (enabled) onClick() }),
        content,
    )
}

@Composable
fun Icon(
    imageVector: String,
    contentDescription: String?,
    modifier: Modifier = Modifier.Empty,
) {
    _ComposeRuntime.emit(
        "Icon",
        mapOf("icon" to imageVector, "contentDescription" to contentDescription),
        modifier,
    )
}

@Composable
fun Image(
    painter: String,
    contentDescription: String?,
    modifier: Modifier = Modifier.Empty,
) {
    _ComposeRuntime.emit(
        "Image",
        mapOf("painter" to painter, "contentDescription" to contentDescription),
        modifier,
    )
}

// --- Layouts y Scaffold ---

@Composable
fun Column(
    modifier: Modifier = Modifier.Empty,
    verticalArrangement: String = "",
    horizontalAlignment: String = "",
    content: @Composable () -> Unit,
) {
    _ComposeRuntime.emit(
        "Column",
        mapOf("verticalArrangement" to verticalArrangement, "horizontalAlignment" to horizontalAlignment),
        modifier,
        content = content,
    )
}

@Composable
fun Row(
    modifier: Modifier = Modifier.Empty,
    horizontalArrangement: String = "",
    verticalAlignment: String = "",
    content: @Composable () -> Unit,
) {
    _ComposeRuntime.emit(
        "Row",
        mapOf("horizontalArrangement" to horizontalArrangement, "verticalAlignment" to verticalAlignment),
        modifier,
        content = content,
    )
}

@Composable
fun Box(
    modifier: Modifier = Modifier.Empty,
    contentAlignment: String = "",
    content: @Composable () -> Unit,
) {
    _ComposeRuntime.emit(
        "Box",
        mapOf("contentAlignment" to contentAlignment),
        modifier,
        content = content,
    )
}

@Composable
fun Spacer(modifier: Modifier) {
    _ComposeRuntime.emit("Spacer", emptyMap(), modifier)
}

@Composable
fun TopAppBar(title: @Composable () -> Unit) {
    _ComposeRuntime.emit("TopAppBar", content = title)
}

@Composable
fun FloatingActionButton(onClick: () -> Unit, content: @Composable () -> Unit) {
    _ComposeRuntime.emit("FloatingActionButton", actions = mapOf("onClick" to onClick), content = content)
}

@Composable
fun Scaffold(
    modifier: Modifier = Modifier.Empty,
    topBar: @Composable () -> Unit = {},
    bottomBar: @Composable () -> Unit = {},
    floatingActionButton: @Composable () -> Unit = {},
    content: @Composable (PaddingValues) -> Unit,
) {
    val innerPadding = PaddingValues(top = 56.dp, bottom = 16.dp)
    _ComposeRuntime.emit("Scaffold", emptyMap(), modifier) {
        topBar()
        content(innerPadding)
        floatingActionButton()
        bottomBar()
    }
}

// --- Campos de texto y controles de selección ---

@Composable
fun TextField(
    value: String,
    onValueChange: (String) -> Unit,
    modifier: Modifier = Modifier.Empty,
    label: (@Composable () -> Unit)? = null,
    placeholder: (@Composable () -> Unit)? = null,
    isError: Boolean = false,
    supportingText: (@Composable () -> Unit)? = null,
) {
    _ComposeRuntime.emit(
        "TextField",
        mapOf("value" to value, "isError" to isError),
        modifier,
        mapOf("onValueChange" to onValueChange),
    ) {
        label?.invoke()
        placeholder?.invoke()
        supportingText?.invoke()
    }
}

@Composable
fun OutlinedTextField(
    value: String,
    onValueChange: (String) -> Unit,
    modifier: Modifier = Modifier.Empty,
    label: (@Composable () -> Unit)? = null,
    placeholder: (@Composable () -> Unit)? = null,
    isError: Boolean = false,
    supportingText: (@Composable () -> Unit)? = null,
) {
    _ComposeRuntime.emit(
        "OutlinedTextField",
        mapOf("value" to value, "isError" to isError),
        modifier,
        mapOf("onValueChange" to onValueChange),
    ) {
        label?.invoke()
        placeholder?.invoke()
        supportingText?.invoke()
    }
}

@Composable
fun Checkbox(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier.Empty,
    enabled: Boolean = true,
) {
    _ComposeRuntime.emit(
        "Checkbox",
        mapOf("checked" to checked, "enabled" to enabled),
        modifier,
        mapOf("onCheckedChange" to { v: Boolean -> if (enabled) onCheckedChange(v) }),
    )
}

@Composable
fun RadioButton(
    selected: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier.Empty,
    enabled: Boolean = true,
) {
    _ComposeRuntime.emit(
        "RadioButton",
        mapOf("selected" to selected, "enabled" to enabled),
        modifier,
        mapOf("onClick" to { if (enabled) onClick() }),
    )
}

@Composable
fun Switch(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier.Empty,
    enabled: Boolean = true,
) {
    _ComposeRuntime.emit(
        "Switch",
        mapOf("checked" to checked, "enabled" to enabled),
        modifier,
        mapOf("onCheckedChange" to { v: Boolean -> if (enabled) onCheckedChange(v) }),
    )
}

@Composable
fun Slider(
    value: Float,
    onValueChange: (Float) -> Unit,
    modifier: Modifier = Modifier.Empty,
    valueRange: ClosedFloatingPointRange<Float> = 0f..1f,
    steps: Int = 0,
) {
    _ComposeRuntime.emit(
        "Slider",
        mapOf("value" to value, "range" to "${valueRange.start}..${valueRange.endInclusive}", "steps" to steps),
        modifier,
        mapOf("onValueChange" to { v: Float -> onValueChange(v.coerceIn(valueRange.start, valueRange.endInclusive)) }),
    )
}

// --- Lazy Lists ---

class LazyListScope {
    internal val entries = mutableListOf<Pair<Any?, @Composable () -> Unit>>()

    fun item(key: Any? = null, content: @Composable () -> Unit) {
        entries.add(key to content)
    }

    fun <T> items(
        items: List<T>,
        key: ((T) -> Any)? = null,
        itemContent: @Composable (T) -> Unit,
    ) {
        for (it in items) {
            entries.add(key?.invoke(it) to { itemContent(it) })
        }
    }

    fun items(
        count: Int,
        key: ((Int) -> Any)? = null,
        itemContent: @Composable (Int) -> Unit,
    ) {
        for (i in 0 until count) {
            entries.add(key?.invoke(i) to { itemContent(i) })
        }
    }
}

@Composable
fun LazyColumn(
    modifier: Modifier = Modifier.Empty,
    verticalArrangement: String = "",
    content: LazyListScope.() -> Unit,
) {
    val scope = LazyListScope().apply(content)
    _ComposeRuntime.emit(
        "LazyColumn",
        mapOf("count" to scope.entries.size, "verticalArrangement" to verticalArrangement),
        modifier,
    ) {
        for ((k, fn) in scope.entries) {
            _ComposeRuntime.emit("LazyItem", mapOf("key" to k)) { fn() }
        }
    }
}

@Composable
fun LazyRow(
    modifier: Modifier = Modifier.Empty,
    horizontalArrangement: String = "",
    content: LazyListScope.() -> Unit,
) {
    val scope = LazyListScope().apply(content)
    _ComposeRuntime.emit(
        "LazyRow",
        mapOf("count" to scope.entries.size, "horizontalArrangement" to horizontalArrangement),
        modifier,
    ) {
        for ((k, fn) in scope.entries) {
            _ComposeRuntime.emit("LazyItem", mapOf("key" to k)) { fn() }
        }
    }
}

// --- Navigation 3 ---

interface NavKey

class NavEntry<T : Any>(
    val key: T,
    val content: @Composable (T) -> Unit,
)

class EntryProviderBuilder {
    @PublishedApi
    internal val matchers = mutableListOf<Pair<(Any) -> Boolean, (Any) -> NavEntry<Any>>>()

    inline fun <reified T : Any> entry(noinline content: @Composable (T) -> Unit) {
        val pred: (Any) -> Boolean = { k -> k is T }
        val factory: (Any) -> NavEntry<Any> = { k ->
            @Suppress("UNCHECKED_CAST")
            NavEntry(k) { item -> content(item as T) }
        }
        matchers.add(pred to factory)
    }

    fun build(): (Any) -> NavEntry<Any> = { key ->
        val found = matchers.firstOrNull { it.first(key) }
            ?: error("No hay entry registrado para el destino: $key")
        found.second(key)
    }
}

fun entryProvider(builder: EntryProviderBuilder.() -> Unit): (Any) -> NavEntry<Any> =
    EntryProviderBuilder().apply(builder).build()

@Composable
fun rememberNavBackStack(vararg elements: NavKey): MutableList<NavKey> =
    remember { elements.toMutableList() }

@JvmName("rememberNavBackStackTyped")
@Composable
fun <T : NavKey> rememberNavBackStack(vararg elements: T): MutableList<T> =
    remember { elements.toMutableList() }

@Composable
fun <T : Any> NavDisplay(
    backStack: List<T>,
    onBack: () -> Unit = {},
    entryProvider: (T) -> NavEntry<T>,
) {
    val current = backStack.lastOrNull()
    _ComposeRuntime.emit(
        "NavDisplay",
        mapOf("depth" to backStack.size, "current" to current?.toString()),
        actions = mapOf("onBack" to onBack),
    ) {
        if (current != null) {
            val navEntry = entryProvider(current)
            navEntry.content(current)
        }
    }
}

// --- ViewModel ---

open class ViewModel {
    val viewModelScope: CoroutineScope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
    open fun onCleared() {}
    fun clear() {
        onCleared()
        viewModelScope.cancel()
    }
}
'''
