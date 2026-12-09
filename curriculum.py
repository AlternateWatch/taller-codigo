"""Temario ampliado de Cuaderno Python: 20 lecciones en 6 módulos, quizzes y plantillas."""

MODULES = [
    {
        "name": "Fundamentos",
        "accent": "cobalt",
        "description": "Variables, tipos básicos, aritmética, cadenas de texto y lógica booleana.",
    },
    {
        "name": "Control y funciones",
        "accent": "teal",
        "description": "Condicionales, bucles for y while, control de flujo y funciones reutilizables.",
    },
    {
        "name": "Estructuras de datos",
        "accent": "indigo",
        "description": "Listas, tuplas, conjuntos, diccionarios y estructuras anidadas tipo JSON.",
    },
    {
        "name": "Errores y clases",
        "accent": "coral",
        "description": "Manejo robusto de excepciones y programación orientada a objetos práctica.",
    },
    {
        "name": "Archivos y persistencia",
        "accent": "ochre",
        "description": "Lectura, escritura, registros incrementales, tablas CSV e informes JSON en disco.",
    },
    {
        "name": "APIs y web",
        "accent": "maritime",
        "description": "Peticiones HTTP reales GET y POST, parámetros, códigos de error y proyecto final.",
    },
]

LESSONS = [
    # =========================================================================
    # MÓDULO 1: FUNDAMENTOS
    # =========================================================================
    {
        "id": "01-variables",
        "index": 1,
        "module": "Fundamentos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Variables, tipos y f-strings",
        "summary": "Guarda valores en memoria, distingue los tipos fundamentales y formatea texto legible con f-strings.",
        "theory": [
            {
                "type": "p",
                "text": "Una variable es un nombre que guarda un dato en memoria usando `=`. En Python no hace falta declarar el tipo de antemano: el intérprete lo deduce automáticamente según el valor que asignes (`str`, `int`, `float` o `bool`)."
            },
            {
                "type": "p",
                "text": "Para insertar variables o cálculos dentro de un texto usa una **f-string**: escribe una `f` antes de las comillas y pon lo que quieras evaluar entre llaves `{...}`. Y para dejar un número decimal con 2 cifras usa `round(valor, 2)`."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué es / Qué hace", "Ejemplo"],
                "rows": [
                    ["str", "Cadena de texto (entre comillas simples o dobles)", '"Elena"'],
                    ["int", "Número entero (sin decimales)", "42"],
                    ["float", "Número decimal (siempre con punto, nunca coma)", "19.95"],
                    ["bool", "Valor lógico: verdadero o falso", "True / False"],
                    ['f"{...}"', "Inserta variables o cálculos dentro de un texto", 'f"Total: {precio} EUR"'],
                    ["round(x, 2)", "Redondea un número a 2 decimales", "round(19.99 * 1.21, 2)  -> 24.19"],
                ]
            },
            {
                "type": "code",
                "label": "Variables, round() y f-strings",
                "code": 'nombre = "Elena"          # str (texto)\nedad = 28                 # int (entero)\nprecio = 19.95            # float (decimal)\nactivo = True             # bool (booleano)\n\n# round(..., 2) redondea el resultado a 2 decimales\ncon_iva = round(precio * 1.21, 2)\n\n# En una f-string puedes insertar variables, cálculos o formato (: .2f)\nprint(f"{nombre} paga {con_iva} EUR (en 5 años tendrá {edad + 5})")'
            },
            {
                "type": "tip",
                "text": "Usa nombres descriptivos en minúsculas con guiones bajos (`snake_case`), como `precio_total` o `total_con_iva`. Evita nombres sueltos como `x` o `d` salvo en fórmulas breves."
            },
            {
                "type": "warn",
                "text": "En Python los decimales se escriben con punto (`12.50`), nunca con coma. Una coma crea una tupla de dos enteros (`12, 50`)."
            }
        ],
        "quiz": {
            "question": "¿Qué tipo de dato devuelve type('25') en Python?",
            "options": [
                "int, porque contiene dígitos",
                "str, porque está entre comillas",
                "float, porque puede convertirse a decimal"
            ],
            "answer": 1,
            "explanation": "Todo lo que va entre comillas simples o dobles es una cadena de texto (str), aunque solo contenga números."
        },
        "task": "Define los datos de un producto, calcula su importe sin IVA, su importe con un 21% de IVA y construye un resumen legible.",
        "requirements": [
            "Define producto (str no vacío), precio_base (int o float > 0) y unidades (int > 0).",
            "Calcula total_sin_iva = precio_base * unidades.",
            "Calcula total_con_iva aplicando un 21% adicional y redondeado a 2 decimales con round(..., 2).",
            "Crea resumen con una f-string que incluya el nombre del producto y el valor de total_con_iva."
        ],
        "starter_code": '''# Define tus variables aquí
producto = "Teclado mecánico"
precio_base = 50.0
unidades = 2

# Calcula los totales y el texto resumen
total_sin_iva = 0
total_con_iva = 0
resumen = ""

print(resumen)
''',
        "hints": [
            "Para sumar un 21% multiplica por 1.21 y redondea: total_con_iva = round(total_sin_iva * 1.21, 2).",
            'Ejemplo de resumen: resumen = f"{unidades}x {producto}: {total_con_iva} EUR"'
        ],
        "solution": '''producto = "Teclado mecánico"
precio_base = 50.0
unidades = 2

total_sin_iva = precio_base * unidades
total_con_iva = round(total_sin_iva * 1.21, 2)
resumen = f"{unidades}x {producto}: {total_con_iva} EUR"

print(resumen)
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
has_vars = all(k in ns for k in ("producto", "precio_base", "unidades"))
check(
    "Variables base definidas con tipos válidos",
    has_vars and isinstance(ns.get("producto"), str) and len(ns.get("producto", "").strip()) > 0
    and isinstance(ns.get("precio_base"), (int, float)) and not isinstance(ns.get("precio_base"), bool) and ns.get("precio_base", 0) > 0
    and isinstance(ns.get("unidades"), int) and not isinstance(ns.get("unidades"), bool) and ns.get("unidades", 0) > 0,
    "Define producto (str no vacío), precio_base (> 0) y unidades (int > 0)."
)
if has_vars:
    esperado_sin = ns["precio_base"] * ns["unidades"]
    esperado_con = round(esperado_sin * 1.21, 2)
    check(
        "Cálculo exacto de total_sin_iva",
        "total_sin_iva" in ns and abs(ns["total_sin_iva"] - esperado_sin) < 1e-6,
        f"Esperado {esperado_sin}, obtenido {ns.get('total_sin_iva')!r}."
    )
    check(
        "Cálculo exacto de total_con_iva (+21% redondeado a 2 decimales)",
        "total_con_iva" in ns and abs(ns["total_con_iva"] - esperado_con) < 1e-6,
        f"Esperado {esperado_con}, obtenido {ns.get('total_con_iva')!r}."
    )
    res = ns.get("resumen", "")
    check(
        "resumen incluye el producto y el importe final",
        isinstance(res, str) and ns["producto"] in res and str(esperado_con) in res,
        f"resumen debe contener '{ns['producto']}' y '{esperado_con}'. Actual: {res!r}"
    )
'''
    },
    {
        "id": "02-operadores",
        "index": 2,
        "module": "Fundamentos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Números, división entera y conversiones",
        "summary": "Domina los operadores aritméticos (/, //, %, **) y convierte entre texto y números sin sorpresas.",
        "theory": [
            {
                "type": "p",
                "text": "Además de `+`, `-` y `*`, Python distingue la división normal (`/`, que siempre devuelve `float`) de la división entera (`//`, solo el cociente sin decimales) y el resto o módulo (`%`, lo que sobra). Esa pareja es perfecta para convertir segundos en horas, minutos y segundos."
            },
            {
                "type": "p",
                "text": "Si un número llega como texto (por ejemplo `\"135\"`), conviértelo antes de operar con `int()` o `float()`. En el ejercicio ya tienes preparada la función (`def`) que devuelve un diccionario `{clave: valor}`: solo sustituye los ceros por tus cálculos con `//` y `%`."
            },
            {
                "type": "table",
                "headers": ["Operador / función", "Qué hace", "Ejemplo", "Resultado"],
                "rows": [
                    ["/", "División exacta (siempre float)", "17 / 5", "3.4"],
                    ["//", "División entera (cociente sin decimales)", "17 // 5", "3"],
                    ["%", "Resto o módulo (lo que sobra al dividir)", "17 % 5", "2"],
                    ["**", "Potencia (elevar a un exponente)", "2 ** 8", "256"],
                    ["int(x)", "Convierte texto o decimal a entero", 'int("135")', "135"],
                    ["float(x) / str(x)", "Convierte a decimal o a texto", 'float("3.5") / str(10)', '3.5 / "10"'],
                ]
            },
            {
                "type": "code",
                "label": "Conversión de tipos y reparto con // y %",
                "code": 'minutos_totales = int("135")   # convierte texto "135" en entero 135\nhoras = minutos_totales // 60  # cuántas horas enteras caben -> 2\nresto = minutos_totales % 60   # cuántos minutos sobran -> 15\n\nprint(f"{horas}h {resto}m")    # 2h 15m'
            },
            {
                "type": "tip",
                "text": "Después de ejecutar tu código, abre la pestaña «Variables» a la derecha para ver el tipo (`int`, `float`, `str`) y el valor exacto de cada variable que has creado."
            }
        ],
        "quiz": {
            "question": "¿Cuánto vale 23 // 5 y 23 % 5?",
            "options": [
                "4.6 y 0",
                "4 y 3",
                "5 y 2"
            ],
            "answer": 1,
            "explanation": "5 cabe 4 veces enteras en 23 (4 × 5 = 20) y sobran 3."
        },
        "task": "Escribe la función desglosar_segundos(total_segundos) que convierta una cantidad entera de segundos en un diccionario con horas, minutos y segundos.",
        "requirements": [
            "Devuelve un diccionario con las claves 'horas', 'minutos' y 'segundos'.",
            "Por ejemplo, 3665 segundos equivalen a {'horas': 1, 'minutos': 1, 'segundos': 5}.",
            "Usa // y % para que todos los valores sean enteros (int)."
        ],
        "starter_code": '''def desglosar_segundos(total_segundos):
    # Calcula horas, minutos y segundos restantes
    return {"horas": 0, "minutos": 0, "segundos": 0}

print(desglosar_segundos(3665))
print(desglosar_segundos(125))
''',
        "hints": [
            "Una hora tiene 3600 segundos: horas = total_segundos // 3600 y restante = total_segundos % 3600.",
            "Con restante calcula minutos = restante // 60 y segundos = restante % 60."
        ],
        "solution": '''def desglosar_segundos(total_segundos):
    horas = total_segundos // 3600
    restante = total_segundos % 3600
    minutos = restante // 60
    segundos = restante % 60
    return {"horas": horas, "minutos": minutos, "segundos": segundos}

print(desglosar_segundos(3665))
print(desglosar_segundos(125))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("desglosar_segundos")
check("Función desglosar_segundos definida", callable(fn), "Define def desglosar_segundos(total_segundos):")
if callable(fn):
    check("3665 s -> 1h 1m 5s", fn(3665) == {"horas": 1, "minutos": 1, "segundos": 5}, f"Obtenido {fn(3665)!r}")
    check("125 s -> 0h 2m 5s", fn(125) == {"horas": 0, "minutos": 2, "segundos": 5}, f"Obtenido {fn(125)!r}")
    check("0 s -> 0h 0m 0s", fn(0) == {"horas": 0, "minutos": 0, "segundos": 0}, f"Obtenido {fn(0)!r}")
    r = fn(7322)
    check("Todos los valores son enteros (int)", isinstance(r, dict) and all(type(r.get(k)) is int for k in ("horas", "minutos", "segundos")), f"Obtenido {r!r}")
'''
    },
    {
        "id": "03-strings",
        "index": 3,
        "module": "Fundamentos",
        "level": "Básico",
        "duration": "7 min",
        "title": "Métodos de texto y slicing",
        "summary": "Limpia, recorta, divide y recompone cadenas de texto como paso previo a leer archivos reales.",
        "theory": [
            {
                "type": "p",
                "text": "Las cadenas (`str`) en Python son **inmutables**: métodos como `.strip()`, `.lower()` o `.replace()` nunca modifican el texto original, sino que devuelven una cadena nueva. Por eso debes guardar el resultado en una variable o encadenar varios métodos con puntos."
            },
            {
                "type": "p",
                "text": "También puedes recortar trozos con **slicing** (`texto[inicio:fin]`). Los índices empiezan en `0` y el límite `fin` queda excluido; los índices negativos cuentan desde el final (`-1` es el último carácter)."
            },
            {
                "type": "table",
                "headers": ["Método / sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    [".strip()", "Quita espacios y saltos de línea al inicio y final", '"  hola  ".strip() -> "hola"'],
                    [".lower() / .upper()", "Pasa todo el texto a minúsculas o mayúsculas", '"PyThOn".lower() -> "python"'],
                    [".replace(a, b)", "Sustituye todas las apariciones de a por b", '"hola!".replace("!", "") -> "hola"'],
                    [".split()", "Divide el texto en una lista de palabras", '"a   b c".split() -> ["a", "b", "c"]'],
                    ['"sep".join(lista)', "Une una lista de textos usando un separador", '"-".join(["a", "b"]) -> "a-b"'],
                    ["texto[inicio:fin]", "Recorta desde inicio hasta fin (sin incluir fin)", '"python"[1:4] -> "yth"'],
                ]
            },
            {
                "type": "code",
                "label": "Limpiar, reemplazar, unir y recortar texto",
                "code": 'crudo = "  Hola,   MUNDO!  "\n# Encadenamos métodos: quitar comas y exclamaciones, y pasar a minúsculas\nlimpio = crudo.replace(",", "").replace("!", "").lower()\n\npalabras = limpio.split()      # ["hola", "mundo"] (colapsa espacios extra)\nprint("-".join(palabras))      # "hola-mundo"\n\n# Slicing: los índices empiezan en 0 y el final no se incluye\ncodigo = "PY-2026-ES"\nprint(codigo[:2])              # "PY" (del inicio hasta índice 2)\nprint(codigo[-2:])             # "ES" (los 2 últimos caracteres)'
            },
            {
                "type": "tip",
                "text": "`.split()` sin argumentos es más seguro que `.split(' ')` porque elimina espacios en los bordes y colapsa automáticamente múltiples espacios seguidos."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve 'python'[1:4]?",
            "options": [
                "'pyt'",
                "'yth'",
                "'ytho'"
            ],
            "answer": 1,
            "explanation": "Los índices empiezan en 0 ('p'=0, 'y'=1, 't'=2, 'h'=3) y el límite final (4) queda excluido."
        },
        "task": "Implementa crear_slug(titulo) para convertir el título de un artículo en una URL amigable (slug).",
        "requirements": [
            "Elimina espacios al inicio y final, y pasa todo a minúsculas.",
            "Reemplaza cualquier secuencia de espacios internos por un solo guion '-'.",
            "Elimina los signos de puntuación básicos: ',', '.', '!' y '?'."
        ],
        "starter_code": '''def crear_slug(titulo):
    # Limpia signos de puntuación, pasa a minúsculas y une con guiones
    return ""

print(crear_slug("  Aprende Python, hoy mismo!  "))
# Esperado: "aprende-python-hoy-mismo"
''',
        "hints": [
            "Puedes quitar signos en un bucle: for signo in ',.!?': texto = texto.replace(signo, '').",
            "Después haz '-'.join(texto.lower().split()) para colapsar espacios y unir con guion."
        ],
        "solution": '''def crear_slug(titulo):
    limpio = titulo.lower()
    for signo in ",.!?":
        limpio = limpio.replace(signo, "")
    return "-".join(limpio.split())

print(crear_slug("  Aprende Python, hoy mismo!  "))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("crear_slug")
check("Función crear_slug definida", callable(fn), "Define def crear_slug(titulo):")
if callable(fn):
    check("Limpia bordes, mayúsculas y signos", fn("  Aprende Python, hoy mismo!  ") == "aprende-python-hoy-mismo", f"Obtenido {fn('  Aprende Python, hoy mismo!  ')!r}")
    check("Colapsa múltiples espacios internos", fn("Guia    de   APIs") == "guia-de-apis", f"Esperado 'guia-de-apis', obtenido {fn('Guia    de   APIs')!r}")
    check("Elimina puntos e interrogaciones ('.' y '?')", fn("Version 3.14?") == "version-314", f"Esperado 'version-314', obtenido {fn('Version 3.14?')!r}")
    check("Cadena vacía devuelve ''", fn("   ") == "", f"Obtenido {fn('   ')!r}")
'''
    },
    {
        "id": "04-booleanos",
        "index": 4,
        "module": "Fundamentos",
        "level": "Básico",
        "duration": "6 min",
        "title": "Comparaciones y lógica booleana",
        "summary": "Combina condiciones con and, or, not e in para expresar reglas de negocio claras y directas.",
        "theory": [
            {
                "type": "p",
                "text": "Una comparación (`==`, `!=`, `<`, `<=`, `>`, `>=`) o una expresión lógica (`and`, `or`, `not`) siempre da como resultado un booleano: `True` o `False`. En lugar de escribir `if condicion: return True` y `else: return False`, en Python puedes escribir directamente `return condicion`."
            },
            {
                "type": "p",
                "text": "Para comprobar reglas sobre texto combinarás `len(texto)` (número de caracteres), `in` / `not in` (si contiene o no un texto) y `any(...)` para verificar si **al menos un carácter** cumple una prueba como `.isdigit()` o `.isupper()`."
            },
            {
                "type": "table",
                "headers": ["Operador / función", "Qué comprueba", "Ejemplo"],
                "rows": [
                    ["== / !=", "Igual que / Distinto de", "edad == 18, estado != 'cerrado'"],
                    ["<, <=, >, >=", "Menor, menor o igual, mayor, mayor o igual", "len(clave) >= 8"],
                    ["and / or / not", "Todas ciertas / Alguna cierta / Invierte el valor", "edad >= 18 and not bloqueado"],
                    ["in / not in", "Si un elemento o subcadena está (o no) dentro", '" " not in clave'],
                    ["len(texto)", "Devuelve cuántos caracteres tiene el texto", 'len("hola") -> 4'],
                    ["any(cond for c in s)", "True si al menos un carácter c cumple cond", "any(c.isdigit() for c in clave)"],
                    [".isdigit() / .isupper()", "True si el carácter es un dígito o una mayúscula", '"7".isdigit(), "A".isupper()'],
                ]
            },
            {
                "type": "code",
                "label": "Operadores lógicos, pertenencia y any()",
                "code": 'edad = 21\ntiene_entrada = True\nes_vip = False\n\n# Los paréntesis dejan clara la prioridad entre and y or\npuede_entrar = edad >= 18 and (tiene_entrada or es_vip)\nprint(puede_entrar)                      # True\n\n# Comprobar reglas sobre una cadena\ncorreo = "ana@correo.es"\nprint("@" in correo and " " not in correo)  # True\n\n# any(...) recorre cada carácter c y devuelve True en cuanto uno cumple\nprint(any(c.isdigit() for c in "Clave9"))   # True (por el "9")'
            },
            {
                "type": "warn",
                "text": "Prioridad: `not` se evalúa antes que `and`, y `and` antes que `or`. Usa paréntesis siempre que mezcles `and` y `or` para evitar errores sutiles."
            }
        ],
        "quiz": {
            "question": "¿Cuál es el resultado de True or False and False?",
            "options": [
                "False",
                "True",
                "Error de sintaxis"
            ],
            "answer": 1,
            "explanation": "and tiene mayor prioridad que or, así que se evalúa como True or (False and False) -> True."
        },
        "task": "Implementa es_clave_valida(clave) que devuelva True si una contraseña cumple las reglas mínimas de seguridad, o False en caso contrario.",
        "requirements": [
            "Debe tener al menos 8 caracteres de longitud.",
            "No puede contener espacios (' ').",
            "Debe incluir al menos un dígito numérico (pista: any(c.isdigit() for c in clave)).",
            "Debe incluir al menos una letra mayúscula (c.isupper())."
        ],
        "starter_code": '''def es_clave_valida(clave):
    # Comprueba longitud, ausencia de espacios, dígito y mayúscula
    return False

print(es_clave_valida("Segura2026"))  # True
print(es_clave_valida("corta1A"))     # False
''',
        "hints": [
            "Puedes guardar cada regla en una variable booleana: larga = len(clave) >= 8, sin_espacios = ' ' not in clave.",
            "Combina con return larga and sin_espacios and tiene_digito and tiene_mayus."
        ],
        "solution": '''def es_clave_valida(clave):
    larga = len(clave) >= 8
    sin_espacios = " " not in clave
    tiene_digito = any(c.isdigit() for c in clave)
    tiene_mayus = any(c.isupper() for c in clave)
    return larga and sin_espacios and tiene_digito and tiene_mayus

print(es_clave_valida("Segura2026"))
print(es_clave_valida("corta1A"))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("es_clave_valida")
check("Función es_clave_valida definida", callable(fn), "Define def es_clave_valida(clave):")
if callable(fn):
    check("Acepta clave válida ('Segura2026')", fn("Segura2026") is True, f"Obtenido {fn('Segura2026')!r}")
    check("Rechaza clave corta (< 8)", fn("Abc1234") is False, f"Obtenido {fn('Abc1234')!r}")
    check("Rechaza clave con espacios", fn("Segura 2026") is False, f"Obtenido {fn('Segura 2026')!r}")
    check("Rechaza si falta dígito o mayúscula", fn("SinNumeros") is False and fn("sinmayus123") is False, "Debe exigir al menos 1 dígito y 1 mayúscula.")
'''
    },

    # =========================================================================
    # MÓDULO 2: CONTROL Y FUNCIONES
    # =========================================================================
    {
        "id": "05-condicionales",
        "index": 5,
        "module": "Control y funciones",
        "level": "Básico",
        "duration": "6 min",
        "title": "Decisiones con if, elif y else",
        "summary": "Controla qué ramas se ejecutan según rangos numéricos y casos límite bien definidos.",
        "theory": [
            {
                "type": "p",
                "text": "Los condicionales (`if`, `elif`, `else`) permiten que el programa elija qué camino seguir. Python evalúa las condiciones de arriba abajo y ejecuta **únicamente la primera** que sea `True`, saltándose el resto."
            },
            {
                "type": "p",
                "text": "Cada cabecera termina en dos puntos `:` y el código que pertenece a esa rama va indentado con **4 espacios** (Python usa la sangría para agrupar bloques, no llaves `{}`). Además, puedes encadenar comparaciones como en matemáticas: `10 <= grados <= 25`."
            },
            {
                "type": "table",
                "headers": ["Palabra clave / forma", "Cuándo se ejecuta", "Ejemplo"],
                "rows": [
                    ["if condicion:", "Si la condición es True", "if grados < 10:"],
                    ["elif condicion:", "Si lo anterior fue False y esta condición es True", "elif grados <= 25:"],
                    ["else:", "Si ninguna condición anterior se cumplió", "else:"],
                    ["a <= x <= b", "Comprueba si x está entre a y b (ambos incluidos)", "if 10 <= grados <= 25:"],
                ]
            },
            {
                "type": "code",
                "label": "Condicionales con if, elif, else y rangos",
                "code": 'velocidad = 95\n\nif velocidad > 120:           # 1.ª comprobación\n    estado = "exceso"\nelif 80 <= velocidad <= 120:  # solo se evalúa si la 1.ª fue False\n    estado = "rapido"\nelse:                         # caso por defecto si todo lo anterior falló\n    estado = "normal"\n\nprint(estado)                 # rapido'
            },
            {
                "type": "tip",
                "text": "Presta siempre atención a los valores frontera (por ejemplo, si `10` pertenece a `'frio'` o a `'templado'`). Casi todos los errores de lógica ocurren en un `<` frente a `<=`."
            }
        ],
        "quiz": {
            "question": "Si x = 10, en un bloque con if x >= 5: ... elif x >= 10: ..., ¿qué rama se ejecuta?",
            "options": [
                "La segunda, porque es más exacta",
                "Ambas ramas en orden",
                "Solo la primera, porque ya es verdadera"
            ],
            "answer": 2,
            "explanation": "Python entra en la primera condición True y se salta el resto de elif/else."
        },
        "task": "Implementa clasificar_temperatura(grados) que devuelva una etiqueta según la temperatura en grados Celsius.",
        "requirements": [
            "Si grados es menor que 10, devuelve \"frio\".",
            "Si grados está entre 10 y 25 (ambos incluidos), devuelve \"templado\".",
            "Si grados es mayor que 25, devuelve \"calor\"."
        ],
        "starter_code": '''def clasificar_temperatura(grados):
    # Escribe aquí tu lógica con if / elif / else
    pass

print(clasificar_temperatura(5))
print(clasificar_temperatura(18))
print(clasificar_temperatura(31))
''',
        "hints": [
            "Comprueba primero if grados < 10: return 'frio'.",
            "Luego usa elif grados <= 25: return 'templado' y termina con else: return 'calor'."
        ],
        "solution": '''def clasificar_temperatura(grados):
    if grados < 10:
        return "frio"
    elif grados <= 25:
        return "templado"
    else:
        return "calor"

print(clasificar_temperatura(5))
print(clasificar_temperatura(18))
print(clasificar_temperatura(31))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("clasificar_temperatura")
check("Función clasificar_temperatura definida", callable(fn), "Define def clasificar_temperatura(grados):")
if callable(fn):
    check("Temperaturas frías (< 10)", fn(5) == "frio" and fn(-3) == "frio", f"fn(5)={fn(5)!r}, fn(-3)={fn(-3)!r}")
    check("Límite inferior exacto (10 es templado)", fn(10) == "templado", f"Esperado 'templado', obtenido {fn(10)!r}")
    check("Rango templado y límite superior (25)", fn(18) == "templado" and fn(25) == "templado", f"fn(18)={fn(18)!r}, fn(25)={fn(25)!r}")
    check("Temperaturas altas (> 25)", fn(26) == "calor" and fn(40) == "calor", f"fn(26)={fn(26)!r}, fn(40)={fn(40)!r}")
'''
    },
    {
        "id": "06-bucles-for",
        "index": 6,
        "module": "Control y funciones",
        "level": "Básico",
        "duration": "6 min",
        "title": "Bucles for, range y acumuladores",
        "summary": "Recorre rangos y colecciones acumulando totales, conteos o resultados parciales.",
        "theory": [
            {
                "type": "p",
                "text": "El bucle `for` repite un bloque de código una vez por cada elemento de una secuencia (un rango de números, un texto, una lista o las líneas de un archivo). Combinado con una variable **acumuladora** (que empieza en `0`), sirve para sumar o contar resultados."
            },
            {
                "type": "p",
                "text": "La función `range()` genera números sobre la marcha sin llenar la memoria. Ojo: el límite superior **siempre queda excluido**, así que para recorrer del `1` hasta `hasta` incluido debes escribir `range(1, hasta + 1)`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["for x in secuencia:", "Recorre cada elemento x de la secuencia", "for n in range(1, 6):"],
                    ["range(fin)", "Genera enteros desde 0 hasta fin - 1", "range(4) -> 0, 1, 2, 3"],
                    ["range(inicio, fin)", "Genera desde inicio hasta fin - 1", "range(1, 5) -> 1, 2, 3, 4"],
                    ["range(inicio, fin, paso)", "Avanza de paso en paso sin llegar a fin", "range(2, 9, 2) -> 2, 4, 6, 8"],
                    ["total += n", "Atajo para total = total + n", "total += n"],
                    ["enumerate(lista, start=1)", "Devuelve índice y valor en cada vuelta", "for i, x in enumerate(lista, start=1):"],
                ]
            },
            {
                "type": "code",
                "label": "Acumulador con range y enumerate()",
                "code": 'suma = 0                        # acumulador inicializado a 0\nfor numero in range(1, 6):      # genera 1, 2, 3, 4, 5 (el 6 no entra)\n    suma += numero              # equivale a suma = suma + numero\nprint(suma)                     # 15\n\n# enumerate() te da la posición y el elemento a la vez\nfor i, fruta in enumerate(["pera", "kiwi"], start=1):\n    print(f"{i}. {fruta}")      # 1. pera / 2. kiwi'
            },
            {
                "type": "tip",
                "text": "Para comprobar si un número `n` es par, usa el operador resto que viste antes: `n % 2 == 0`."
            }
        ],
        "quiz": {
            "question": "¿Qué números genera range(2, 9, 2)?",
            "options": [
                "2, 4, 6, 8",
                "2, 4, 6, 8, 9",
                "0, 2, 4, 6, 8"
            ],
            "answer": 0,
            "explanation": "Empieza en 2, avanza de 2 en 2 y se detiene antes de llegar a 9."
        },
        "task": "Escribe sumar_pares(hasta) que sume todos los números pares desde 1 hasta 'hasta' (incluido).",
        "requirements": [
            "Si hasta es 10, devuelve 2 + 4 + 6 + 8 + 10 = 30.",
            "Si hasta es 0 o negativo, devuelve 0.",
            "Incluye el propio valor 'hasta' cuando sea par."
        ],
        "starter_code": '''def sumar_pares(hasta):
    total = 0
    # Recorre los números y acumula solo los pares
    return total

print(sumar_pares(10))  # 30
''',
        "hints": [
            "Recuerda que range(1, hasta + 1) incluye el límite superior.",
            "Comprueba if n % 2 == 0: total += n (o usa range(2, hasta + 1, 2))."
        ],
        "solution": '''def sumar_pares(hasta):
    total = 0
    for n in range(1, hasta + 1):
        if n % 2 == 0:
            total += n
    return total

print(sumar_pares(10))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("sumar_pares")
check("Función sumar_pares definida", callable(fn), "Define def sumar_pares(hasta):")
if callable(fn):
    check("sumar_pares(10) == 30", fn(10) == 30, f"Obtenido {fn(10)!r}")
    check("sumar_pares(7) == 12 (2+4+6)", fn(7) == 12, f"Obtenido {fn(7)!r}")
    check("sumar_pares(1) == 0", fn(1) == 0, f"Obtenido {fn(1)!r}")
    check("Devuelve 0 para 0 y negativos", fn(0) == 0 and fn(-4) == 0, f"fn(0)={fn(0)!r}, fn(-4)={fn(-4)!r}")
'''
    },
    {
        "id": "07-bucles-while",
        "index": 7,
        "module": "Control y funciones",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Bucles while, break y continue",
        "summary": "Repite acciones mientras se cumpla una condición cuando no conoces de antemano cuántas vueltas harán falta.",
        "theory": [
            {
                "type": "p",
                "text": "Usa `for` cuando sabes qué secuencia vas a recorrer, y `while` cuando necesitas repetir algo **mientras** se cumpla una condición sin saber de antemano cuántas vueltas harán falta (como ahorrar hasta una meta). Asegúrate siempre de actualizar la variable de control dentro del bucle para que termine."
            },
            {
                "type": "p",
                "text": "Dentro de cualquier bucle puedes usar `break` para salir de golpe o `continue` para saltar a la siguiente vuelta. Y si los datos hacen imposible alcanzar la meta (por ejemplo, un aporte `<= 0`), detén la función lanzando un error con `raise ValueError(\"mensaje\")` en lugar de entrar en un bucle infinito."
            },
            {
                "type": "table",
                "headers": ["Sentencia", "Qué hace", "Ejemplo"],
                "rows": [
                    ["while condicion:", "Repite el bloque mientras la condición sea True", "while saldo < objetivo:"],
                    ["break", "Sale del bucle inmediatamente", "if encontrado: break"],
                    ["continue", "Salta el resto de la vuelta actual y pasa a la siguiente", "if n < 0: continue"],
                    ['raise ValueError("msg")', "Lanza un error de valor inválido y detiene la función", 'raise ValueError("Debe ser > 0")'],
                ]
            },
            {
                "type": "code",
                "label": "Simulación con while y validación con raise",
                "code": 'bateria = 20\nminutos = 0\n\n# Se repite mientras la batería sea menor que 100\nwhile bateria < 100:\n    bateria += 15       # avanza hacia la condición de salida\n    minutos += 1        # cuenta cuántas vueltas llevamos\n\nprint(f"Carga completa en {minutos} min")  # 6 min\n\n# Si una entrada haría el bucle infinito, lánzale ValueError antes de empezar:\n# if paso <= 0:\n#     raise ValueError("El paso debe ser positivo")'
            },
            {
                "type": "warn",
                "text": "Si tu código cae por accidente en un bucle infinito, este entorno lo detiene automáticamente a los 6 segundos y te avisa."
            }
        ],
        "quiz": {
            "question": "¿Qué diferencia hay entre break y continue dentro de un bucle?",
            "options": [
                "break sale del bucle; continue salta a la siguiente iteración",
                "continue sale del bucle; break reinicia desde cero",
                "Son sinónimos en Python 3"
            ],
            "answer": 0,
            "explanation": "break interrumpe definitivamente el bucle, mientras que continue omite el resto de la vuelta actual y pasa a la siguiente."
        },
        "task": "Implementa meses_para_ahorrar(objetivo, aporte_mensual, inicial=0) que calcule cuántos meses hacen falta para alcanzar o superar 'objetivo'.",
        "requirements": [
            "Si inicial ya es mayor o igual que objetivo, devuelve 0.",
            "Si aporte_mensual <= 0 y aún falta dinero, lanza ValueError (evitando un bucle infinito).",
            "Suma aporte_mensual en cada vuelta de while hasta que el saldo sea >= objetivo y devuelve los meses."
        ],
        "starter_code": '''def meses_para_ahorrar(objetivo, aporte_mensual, inicial=0):
    # Valida el caso imposible y simula mes a mes con while
    return 0

print(meses_para_ahorrar(500, 120, inicial=100))  # 4 meses
''',
        "hints": [
            "Primero: if inicial >= objetivo: return 0. Luego: if aporte_mensual <= 0: raise ValueError('Aporte inválido').",
            "Después inicializa saldo = inicial y meses = 0, y ejecuta while saldo < objetivo: saldo += aporte_mensual; meses += 1."
        ],
        "solution": '''def meses_para_ahorrar(objetivo, aporte_mensual, inicial=0):
    if inicial >= objetivo:
        return 0
    if aporte_mensual <= 0:
        raise ValueError("El aporte mensual debe ser positivo")

    saldo = inicial
    meses = 0
    while saldo < objetivo:
        saldo += aporte_mensual
        meses += 1
    return meses

print(meses_para_ahorrar(500, 120, inicial=100))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("meses_para_ahorrar")
check("Función meses_para_ahorrar definida", callable(fn), "Define def meses_para_ahorrar(objetivo, aporte_mensual, inicial=0):")
if callable(fn):
    check("Caso con ahorro inicial: (500, 120, 100) == 4", fn(500, 120, 100) == 4, f"Obtenido {fn(500, 120, 100)!r}")
    check("Parámetro inicial por defecto 0: (300, 100) == 3", fn(300, 100) == 3, f"Obtenido {fn(300, 100)!r}")
    check("Meta ya cumplida devuelve 0", fn(200, 50, 250) == 0, f"Obtenido {fn(200, 50, 250)!r}")
    raised = False
    try:
        fn(500, 0, 100)
    except ValueError:
        raised = True
    check("Lanza ValueError si aporte_mensual <= 0", raised, "Debe lanzar ValueError para evitar bucles infinitos.")
'''
    },
    {
        "id": "08-funciones",
        "index": 8,
        "module": "Control y funciones",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Funciones y parámetros por defecto",
        "summary": "Encapsula lógica reutilizable con argumentos opcionales, validaciones y valores de retorno limpios.",
        "theory": [
            {
                "type": "p",
                "text": "Una función se define con `def`, recibe datos por parámetros, hace una tarea concreta y entrega el resultado con `return`. Si una función termina sin ejecutar ningún `return`, devuelve automáticamente `None` (la ausencia de valor en Python)."
            },
            {
                "type": "p",
                "text": "Puedes dar un **valor por defecto** a un parámetro escribiendo `param=valor` (siempre al final de la firma). Así quien llame a la función puede omitir ese argumento o pasar otro distinto, incluso por nombre."
            },
            {
                "type": "table",
                "headers": ["Sintaxis", "Qué hace", "Ejemplo"],
                "rows": [
                    ["def nombre(a, b):", "Define una función reutilizable con parámetros", "def sumar(a, b):"],
                    ["param=valor", "Parámetro opcional con valor por defecto (va al final)", "def descuento(precio, pct=10):"],
                    ["return expr", "Devuelve el resultado y termina la función", "return round(total, 2)"],
                    ["None", "Valor que devuelve toda función sin return explícito", "res = print('hola')  # None"],
                    ['raise ValueError("msg")', "Rechaza argumentos fuera de rango con un error claro", 'raise ValueError("Pct inválido")'],
                ]
            },
            {
                "type": "code",
                "label": "Parámetros por defecto, docstring y return",
                "code": 'def saludar(nombre, saludo="Hola"):  # saludo es opcional; por defecto "Hola"\n    """Construye un saludo personalizado."""\n    if not nombre:\n        raise ValueError("El nombre no puede estar vacío")\n    return f"{saludo}, {nombre}"     # devuelve el texto calculado\n\nprint(saludar("Lucía"))                  # usa el valor por defecto -> Hola, Lucía\nprint(saludar("Lucía", saludo="Buenas")) # sobrescribe por nombre -> Buenas, Lucía'
            },
            {
                "type": "tip",
                "text": "`print()` solo muestra texto en pantalla y devuelve `None`. Si otra parte del programa (o los tests) necesita el cálculo, usa siempre `return`."
            }
        ],
        "quiz": {
            "question": "¿Qué devuelve una función en Python si no tiene sentencia return?",
            "options": [
                "0",
                "Una cadena vacía ''",
                "None"
            ],
            "answer": 2,
            "explanation": "Toda función sin return explícito devuelve automáticamente None."
        },
        "task": "Crea calcular_descuento(precio, porcentaje=10) que aplique un descuento y devuelva el precio final redondeado a 2 decimales.",
        "requirements": [
            "El parámetro porcentaje tiene valor por defecto 10.",
            "Devuelve el precio tras restar el porcentaje, redondeado con round(..., 2).",
            "Si porcentaje < 0 o porcentaje > 100, lanza un ValueError."
        ],
        "starter_code": '''def calcular_descuento(precio, porcentaje=10):
    # Valida el porcentaje y devuelve el precio final redondeado
    pass

print(calcular_descuento(100))      # 90.0
print(calcular_descuento(80, 25))   # 60.0
''',
        "hints": [
            "Valida con if porcentaje < 0 or porcentaje > 100: raise ValueError('Porcentaje inválido').",
            "Devuelve round(precio * (1 - porcentaje / 100), 2)."
        ],
        "solution": '''def calcular_descuento(precio, porcentaje=10):
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return round(precio * (1 - porcentaje / 100), 2)

print(calcular_descuento(100))
print(calcular_descuento(80, 25))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("calcular_descuento")
check("Función calcular_descuento definida", callable(fn), "Define def calcular_descuento(precio, porcentaje=10):")
if callable(fn):
    try:
        r_def = fn(100)
        check("Usa 10% por defecto: calcular_descuento(100) == 90.0", r_def == 90.0, f"Obtenido {r_def!r}")
    except TypeError as e:
        check("Usa 10% por defecto", False, f"Falta valor por defecto en porcentaje: {e}")

    check("Descuento personalizado: (80, 25) == 60.0", fn(80, 25) == 60.0, f"Obtenido {fn(80, 25)!r}")
    check("Redondeo correcto: (19.99, 15) == 16.99", fn(19.99, 15) == 16.99, f"Obtenido {fn(19.99, 15)!r}")

    raised = False
    try:
        fn(50, 120)
    except ValueError:
        raised = True
    check("Lanza ValueError si porcentaje fuera de 0..100", raised, "No se lanzó ValueError con porcentaje=120.")
'''
    },

    # =========================================================================
    # MÓDULO 3: ESTRUCTURAS DE DATOS
    # =========================================================================
    {
        "id": "09-listas",
        "index": 9,
        "module": "Estructuras de datos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Listas, filtrado y comprensiones",
        "summary": "Transforma, filtra y ordena listas sin mutar los datos originales usando comprensiones y sorted().",
        "theory": [
            {
                "type": "p",
                "text": "Una **lista** (`list`) guarda una secuencia ordenada y modificable de elementos entre corchetes `[...]`. Puedes añadir elementos al final con `.append(x)` o construir una lista nueva filtrando y transformando otra en una sola línea con una **comprensión de lista**."
            },
            {
                "type": "p",
                "text": "Una comprensión `[expresion for x in lista if condicion]` sustituye a crear una lista vacía, recorrer con `for`, filtrar con `if` y añadir con `.append()`. Además, nunca modifica la lista original."
            },
            {
                "type": "table",
                "headers": ["Sintaxis / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ["[a, b, c]", "Crea una lista ordenada y mutable", "notas = [4.5, 8.0, 9.5]"],
                    ["lista.append(x)", "Añade el elemento x al final de la lista", "notas.append(6.5)"],
                    ["[expr for x in lista if cond]", "Crea una lista nueva filtrando y transformando", "[n for n in notas if n >= 5]"],
                    ["sorted(lista)", "Devuelve una nueva lista ordenada de menor a mayor", "sorted([3, 1, 2]) -> [1, 2, 3]"],
                    ["sorted(lista, reverse=True)", "Devuelve una nueva lista ordenada de mayor a menor", "sorted([3, 1, 2], reverse=True) -> [3, 2, 1]"],
                    ["lista.sort()", "Ordena la lista original in-place y devuelve None", "notas.sort()  # modifica notas"],
                ]
            },
            {
                "type": "code",
                "label": "Comprensión de lista y sorted()",
                "code": 'precios = [12, 45, 8, 30]\n\n# 1) Filtrar (>= 20) y aplicar +21% en una sola expresión\ncaros_con_iva = [round(p * 1.21, 2) for p in precios if p >= 20]\n# 2) Ordenar de mayor a menor sin tocar la lista original\nordenados = sorted(caros_con_iva, reverse=True)\n\nprint(ordenados)  # [54.45, 36.3]\nprint(precios)    # intacta: [12, 45, 8, 30]'
            },
            {
                "type": "tip",
                "text": "Diferencia clave: `lista.sort()` modifica la lista original y devuelve `None`; `sorted(lista)` crea y devuelve una lista nueva dejando intacta la original."
            }
        ],
        "quiz": {
            "question": "¿Qué valor guarda resultado tras ejecutar resultado = [3, 1, 2].sort()?",
            "options": [
                "[1, 2, 3]",
                "None",
                "[3, 1, 2]"
            ],
            "answer": 1,
            "explanation": ".sort() ordena in-place y devuelve None. Para obtener una nueva lista ordenada usa sorted()."
        },
        "task": "Implementa filtrar_aprobados(notas) que devuelva solo las calificaciones >= 5, ordenadas de mayor a menor, sin alterar la lista recibida.",
        "requirements": [
            "Devuelve una nueva lista solo con notas >= 5.",
            "Ordena el resultado de mayor a menor (reverse=True).",
            "No modifiques la lista original."
        ],
        "starter_code": '''def filtrar_aprobados(notas):
    # Filtra las notas >= 5 y ordénalas de mayor a menor
    return []

ejemplo = [4.5, 8.0, 5.0, 3.2, 9.5, 6.8]
print(filtrar_aprobados(ejemplo))
''',
        "hints": [
            "Filtra con aprobados = [n for n in notas if n >= 5].",
            "Devuelve sorted(aprobados, reverse=True)."
        ],
        "solution": '''def filtrar_aprobados(notas):
    aprobados = [n for n in notas if n >= 5]
    return sorted(aprobados, reverse=True)

ejemplo = [4.5, 8.0, 5.0, 3.2, 9.5, 6.8]
print(filtrar_aprobados(ejemplo))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("filtrar_aprobados")
check("Función filtrar_aprobados definida", callable(fn), "Define def filtrar_aprobados(notas):")
if callable(fn):
    entrada = [4.5, 8.0, 5.0, 3.2, 9.5, 6.8]
    copia = list(entrada)
    res = fn(entrada)
    check("Filtra >= 5 y ordena descendente", res == [9.5, 8.0, 6.8, 5.0], f"Obtenido {res!r}")
    check("No modifica la lista original", entrada == copia, "La lista original fue modificada.")
    check("Maneja suspensos y lista vacía", fn([2, 4.9]) == [] and fn([]) == [], f"Obtenido {fn([2, 4.9])!r}")
'''
    },
    {
        "id": "10-tuplas-sets",
        "index": 10,
        "module": "Estructuras de datos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Tuplas y conjuntos (set)",
        "summary": "Elimina duplicados al instante y compara grupos de elementos con operaciones de conjuntos.",
        "theory": [
            {
                "type": "p",
                "text": "Una **tupla** `(a, b)` funciona como una lista inmutable (no se puede modificar tras crearla) y es ideal para devolver varios valores juntos desde una función. Un **conjunto** (`set`) guarda elementos únicos sin orden fijo, eliminando duplicados automáticamente."
            },
            {
                "type": "p",
                "text": "Los conjuntos permiten comparar grupos al instante con `&` (elementos en común), `|` (todos juntos) y `-` (los que están solo en el primero). Puedes construir uno con `set(lista)` o con comprensión de conjunto `{x.lower() for x in lista}`, y convertirlo en una lista ordenada con `sorted(...)`."
            },
            {
                "type": "table",
                "headers": ["Sintaxis / operador", "Qué hace", "Ejemplo"],
                "rows": [
                    ["(a, b)", "Tupla: agrupa varios valores sin permitir cambios", "return (comunes, solo_en_a)"],
                    ["set() / set(lista)", "Crea un conjunto vacío o sin duplicados desde lista", 'set(["a", "a", "b"]) -> {"a", "b"}'],
                    ["{expr for x in lista}", "Comprensión de conjunto (transforma y quita duplicados)", "{t.lower() for t in lista}"],
                    ["a & b", "Intersección: elementos presentes en ambos conjuntos", '{"py", "sql"} & {"py", "go"} -> {"py"}'],
                    ["a | b", "Unión: todos los elementos de a y b sin repetir", '{"py"} | {"go"} -> {"py", "go"}'],
                    ["a - b", "Diferencia: elementos que están en a pero no en b", '{"py", "sql"} - {"py"} -> {"sql"}'],
                    ["sorted(conjunto)", "Devuelve una lista (list) ordenada con sus elementos", 'sorted({"b", "a"}) -> ["a", "b"]'],
                ]
            },
            {
                "type": "code",
                "label": "Comprensión de conjunto, operaciones y sorted()",
                "code": 'equipo_a = {t.lower() for t in ["Python", "SQL", "Docker", "python"]}\nequipo_b = {"python", "go", "docker"}\n\ncomunes = sorted(equipo_a & equipo_b)   # ["docker", "python"] (ya es list)\nsolo_a = sorted(equipo_a - equipo_b)    # ["sql"]\ntodas = equipo_a | equipo_b             # {"python", "sql", "docker", "go"}\n\nprint((comunes, solo_a))                # tupla de dos listas ordenadas'
            },
            {
                "type": "warn",
                "text": "Para crear un conjunto vacío escribe `set()`, nunca `{}`. Las llaves vacías `{}` crean un diccionario vacío."
            }
        ],
        "quiz": {
            "question": "¿Cómo se crea un conjunto (set) vacío en Python?",
            "options": [
                "{}",
                "set()",
                "[]"
            ],
            "answer": 1,
            "explanation": "{} crea un dict vacío; set() crea un conjunto vacío."
        },
        "task": "Implementa comparar_etiquetas(lista_a, lista_b) que devuelva una tupla con dos listas ordenadas alfabéticamente: (comunes, solo_en_a).",
        "requirements": [
            "Normaliza todas las etiquetas a minúsculas antes de comparar.",
            "comunes: lista ordenada de etiquetas presentes en ambas listas (sin duplicados).",
            "solo_en_a: lista ordenada de etiquetas que están en lista_a pero no en lista_b.",
            "Devuelve la tupla (comunes, solo_en_a)."
        ],
        "starter_code": '''def comparar_etiquetas(lista_a, lista_b):
    # Convierte a sets en minúsculas y devuelve (comunes, solo_en_a)
    return ([], [])

a = ["Python", "API", "JSON", "python"]
b = ["api", "Docker", "SQL"]
print(comparar_etiquetas(a, b))
''',
        "hints": [
            "Construye set_a = {t.lower() for t in lista_a} y set_b = {t.lower() for t in lista_b}.",
            "Devuelve (sorted(set_a & set_b), sorted(set_a - set_b))."
        ],
        "solution": '''def comparar_etiquetas(lista_a, lista_b):
    set_a = {t.lower() for t in lista_a}
    set_b = {t.lower() for t in lista_b}
    comunes = sorted(set_a & set_b)
    solo_en_a = sorted(set_a - set_b)
    return (comunes, solo_en_a)

a = ["Python", "API", "JSON", "python"]
b = ["api", "Docker", "SQL"]
print(comparar_etiquetas(a, b))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("comparar_etiquetas")
check("Función comparar_etiquetas definida", callable(fn), "Define def comparar_etiquetas(lista_a, lista_b):")
if callable(fn):
    res = fn(["Python", "API", "JSON", "python"], ["api", "Docker", "SQL"])
    check("Devuelve una tupla de dos listas", isinstance(res, tuple) and len(res) == 2, f"Obtenido {type(res).__name__}: {res!r}")
    check("Calcula comunes y solo_en_a en minúsculas y ordenadas", res == (["api"], ["json", "python"]), f"Obtenido {res!r}")
    check("Funciona sin coincidencias", fn(["uno"], ["dos"]) == ([], ["uno"]), f"Obtenido {fn(['uno'], ['dos'])!r}")
'''
    },
    {
        "id": "11-diccionarios",
        "index": 11,
        "module": "Estructuras de datos",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Diccionarios y conteo de frecuencias",
        "summary": "Asocia claves y valores para consultar datos al instante y construir contadores sin KeyError.",
        "theory": [
            {
                "type": "p",
                "text": "Un **diccionario** (`dict`) almacena pares `clave: valor` entre llaves `{}` para consultar datos por nombre al instante. Si pides una clave que no existe con `d[clave]`, Python lanza un error `KeyError`."
            },
            {
                "type": "p",
                "text": "Para contar frecuencias sin ese error usa `d.get(clave, 0)`: si la clave aún no existe devuelve `0`, y así puedes sumarle `1` en la misma línea."
            },
            {
                "type": "table",
                "headers": ["Sintaxis / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ['{"a": 1}', "Crea un diccionario con pares clave: valor ({} es vacío)", 'precios = {"pan": 1.2}'],
                    ["d[clave]", "Lee el valor asociado (lanza KeyError si no existe)", 'precios["pan"] -> 1.2'],
                    ["d[clave] = valor", "Crea la clave o actualiza su valor si ya existía", 'conteo["sol"] = 1'],
                    ["d.get(clave, defecto)", "Devuelve el valor o defecto si la clave no existe", 'conteo.get("sol", 0) -> 0'],
                    ["d.items()", "Devuelve pares (clave, valor) para recorrer con for", "for k, v in conteo.items():"],
                    ["d.keys() / d.values()", "Devuelve solo las claves o solo los valores", "list(conteo.keys())"],
                ]
            },
            {
                "type": "code",
                "label": "Patrón contador con .get() y recorrido con .items()",
                "code": 'votos = ["python", "js", "python", "go", "python"]\nconteo = {}                           # diccionario vacío\n\nfor lenguaje in votos:\n    # Si lenguaje no existe todavía, .get(..., 0) devuelve 0 y sumamos 1\n    conteo[lenguaje] = conteo.get(lenguaje, 0) + 1\n\n# .items() entrega cada par (clave, valor) a la vez\nfor clave, total in conteo.items():\n    print(f"{clave}: {total}")'
            },
            {
                "type": "tip",
                "text": "Usa `.items()` para recorrer clave y valor al mismo tiempo, `.keys()` solo para claves y `.values()` solo para valores."
            }
        ],
        "quiz": {
            "question": "Si d = {'a': 1}, ¿qué devuelve d.get('b', 0)?",
            "options": [
                "Lanza KeyError",
                "None",
                "0"
            ],
            "answer": 2,
            "explanation": "Cuando la clave no existe, .get(clave, defecto) devuelve el valor por defecto indicado (0)."
        },
        "task": "Escribe contar_palabras(texto) que devuelva un diccionario con cuántas veces aparece cada palabra en minúsculas.",
        "requirements": [
            "Ignora mayúsculas y minúsculas ('Sol' y 'sol' cuentan juntas como 'sol').",
            "Separa las palabras con .split().",
            "Devuelve {} si el texto está vacío o solo contiene espacios."
        ],
        "starter_code": '''def contar_palabras(texto):
    frecuencias = {}
    # Cuenta cada palabra en minúsculas
    return frecuencias

print(contar_palabras("Sol luna sol MAR luna sol"))
''',
        "hints": [
            "Recorre for palabra in texto.lower().split():",
            "Haz frecuencias[palabra] = frecuencias.get(palabra, 0) + 1."
        ],
        "solution": '''def contar_palabras(texto):
    frecuencias = {}
    for palabra in texto.lower().split():
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias

print(contar_palabras("Sol luna sol MAR luna sol"))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("contar_palabras")
check("Función contar_palabras definida", callable(fn), "Define def contar_palabras(texto):")
if callable(fn):
    r1 = fn("Sol luna sol MAR luna sol")
    check("Cuenta ignorando mayúsculas", r1 == {"sol": 3, "luna": 2, "mar": 1}, f"Obtenido {r1!r}")
    check("Devuelve {} para texto en blanco", fn("   ") == {}, f"Obtenido {fn('   ')!r}")
    check("Funciona con una sola palabra", fn("python") == {"python": 1}, f"Obtenido {fn('python')!r}")
'''
    },
    {
        "id": "12-datos-anidados",
        "index": 12,
        "module": "Estructuras de datos",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Listas de diccionarios y agrupación",
        "summary": "Procesa colecciones de registros estructurados exactamente igual que los que devuelven CSV y APIs JSON.",
        "theory": [
            {
                "type": "p",
                "text": "En proyectos reales casi todos los datos llegan como una **lista de diccionarios**: cada elemento de la lista es un registro (una fila de CSV, un pedido o un usuario de una API) y sus claves son los campos."
            },
            {
                "type": "p",
                "text": "Para leer un campo concreto primero indexas la lista y luego la clave del diccionario (`usuarios[1][\"nombre\"]`). Para agrupar totales por categoría o cliente, recorre la lista, filtra los registros que te interesan y acumula en un diccionario nuevo con `.get()`."
            },
            {
                "type": "table",
                "headers": ["Patrón", "Qué hace", "Ejemplo"],
                "rows": [
                    ["lista[i]", "Obtiene el diccionario en la posición i", "pedidos[0]"],
                    ['lista[i]["clave"]', "Accede al campo clave del registro i", 'usuarios[1]["nombre"]'],
                    ["for reg in lista:", "Recorre cada diccionario uno a uno", "for pedido in pedidos:"],
                    ['if reg.get("pagado"):', "Filtra solo los registros cuyo campo booleano es True", 'if not p["pagado"]: continue'],
                    ["totales[k] = round(totales.get(k, 0) + x, 2)", "Suma importes por clave sin KeyError ni ruido decimal", 'totales[cat] = round(totales.get(cat, 0) + g["importe"], 2)'],
                ]
            },
            {
                "type": "code",
                "label": "Filtrar y sumar importes por categoría",
                "code": 'gastos = [\n    {"categoria": "comida", "importe": 14.5, "pagado": True},\n    {"categoria": "transporte", "importe": 8.0, "pagado": False},\n    {"categoria": "comida", "importe": 10.5, "pagado": True},\n]\n\ntotales = {}\nfor g in gastos:\n    if not g["pagado"]:               # saltamos los gastos no pagados\n        continue\n    cat = g["categoria"]\n    totales[cat] = round(totales.get(cat, 0) + g["importe"], 2)\n\nprint(totales)                        # {"comida": 25.0}'
            },
            {
                "type": "tip",
                "text": "Redondear con `round(..., 2)` al acumular decimales evita imprecisiones típicas de coma flotante como `0.1 + 0.2 = 0.30000000000000004`."
            }
        ],
        "quiz": {
            "question": "Dada usuarios = [{'nombre': 'Ana'}, {'nombre': 'Luis'}], ¿cómo accedes a 'Luis'?",
            "options": [
                "usuarios['nombre'][1]",
                "usuarios[1]['nombre']",
                "usuarios.1.nombre"
            ],
            "answer": 1,
            "explanation": "Primero indexas la lista ([1]) para obtener el segundo diccionario, y luego accedes a su clave (['nombre'])."
        },
        "task": "Implementa resumen_por_cliente(pedidos) que reciba una lista de pedidos (diccionarios con 'cliente', 'importe' y 'pagado') y devuelva un diccionario con el total pagado por cada cliente.",
        "requirements": [
            "Incluye únicamente los pedidos donde pedido['pagado'] sea True.",
            "Suma los importes por cliente redondeando cada total a 2 decimales.",
            "Si un cliente solo tiene pedidos sin pagar, no debe aparecer en el resultado."
        ],
        "starter_code": '''def resumen_por_cliente(pedidos):
    # Agrupa el total de los pedidos pagados por cliente
    return {}

muestra = [
    {"cliente": "Ana", "importe": 25.5, "pagado": True},
    {"cliente": "Luis", "importe": 40.0, "pagado": False},
    {"cliente": "Ana", "importe": 14.25, "pagado": True},
    {"cliente": "Marta", "importe": 19.9, "pagado": True},
]
print(resumen_por_cliente(muestra))
''',
        "hints": [
            "Dentro de for p in pedidos: comprueba if not p['pagado']: continue.",
            "Acumula con c = p['cliente'] y totales[c] = round(totales.get(c, 0) + p['importe'], 2)."
        ],
        "solution": '''def resumen_por_cliente(pedidos):
    totales = {}
    for pedido in pedidos:
        if pedido.get("pagado"):
            cliente = pedido["cliente"]
            totales[cliente] = round(totales.get(cliente, 0.0) + pedido["importe"], 2)
    return totales

muestra = [
    {"cliente": "Ana", "importe": 25.5, "pagado": True},
    {"cliente": "Luis", "importe": 40.0, "pagado": False},
    {"cliente": "Ana", "importe": 14.25, "pagado": True},
    {"cliente": "Marta", "importe": 19.9, "pagado": True},
]
print(resumen_por_cliente(muestra))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("resumen_por_cliente")
check("Función resumen_por_cliente definida", callable(fn), "Define def resumen_por_cliente(pedidos):")
if callable(fn):
    datos = [
        {"cliente": "Ana", "importe": 25.5, "pagado": True},
        {"cliente": "Luis", "importe": 40.0, "pagado": False},
        {"cliente": "Ana", "importe": 14.25, "pagado": True},
        {"cliente": "Marta", "importe": 19.9, "pagado": True},
    ]
    res = fn(datos)
    check("Agrupa solo pedidos pagados y omite no pagados", res == {"Ana": 39.75, "Marta": 19.9}, f"Obtenido {res!r}")
    check("Evita ruido de coma flotante (0.1 + 0.2 == 0.3)", fn([{"cliente": "A", "importe": 0.1, "pagado": True}, {"cliente": "A", "importe": 0.2, "pagado": True}]) == {"A": 0.3}, "Recuerda redondear a 2 decimales.")
    check("Lista vacía devuelve {}", fn([]) == {}, f"Obtenido {fn([])!r}")
'''
    },

    # =========================================================================
    # MÓDULO 4: ERRORES Y CLASES
    # =========================================================================
    {
        "id": "13-excepciones",
        "index": 13,
        "module": "Errores y clases",
        "level": "Intermedio",
        "duration": "7 min",
        "title": "Control de errores con try y except",
        "summary": "Intercepta datos corruptos o inesperados sin que tu programa se cierre de golpe.",
        "theory": [
            {
                "type": "p",
                "text": "Cuando procesas datos externos (archivos, formularios o APIs) siempre aparecerá un número mal escrito (`\"N/A\"`) o un `None` inesperado. El bloque `try / except` ejecuta código que puede fallar y captura excepciones concretas para recuperarse sin cerrar el programa."
            },
            {
                "type": "p",
                "text": "Puedes capturar varios tipos de error a la vez usando una tupla, como `except (ValueError, TypeError):`. Y antes de llamar a métodos de texto como `.strip()` o `.replace()`, conviene comprobar `isinstance(item, str)` para no fallar si llega `None` u otro tipo."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace / Cuándo ocurre", "Ejemplo"],
                "rows": [
                    ["try:", "Bloque donde colocas el código que podría lanzar un error", "try: valor = float(limpio)"],
                    ["except ValueError:", "Se ejecuta si ocurre un ValueError dentro del try", "except ValueError: return 0"],
                    ["except (ValueError, TypeError):", "Captura cualquiera de los errores listados en la tupla", "except (ValueError, TypeError): continue"],
                    ["ValueError", "Tipo correcto pero contenido inválido para convertir", 'float("gratis") o int("")'],
                    ["TypeError", "Operación aplicada a un tipo incompatible", "float(None)"],
                    ["isinstance(x, str)", "Devuelve True solo si x es una cadena de texto", 'item.strip() if isinstance(item, str) else item'],
                ]
            },
            {
                "type": "code",
                "label": "Conversión segura con try / except (ValueError, TypeError)",
                "code": 'def a_decimal_seguro(dato, defecto=None):\n    try:\n        # Solo aplicamos métodos de texto si dato es realmente un str\n        limpio = dato.strip().replace(",", ".") if isinstance(dato, str) else dato\n        return float(limpio)\n    except (ValueError, TypeError):   # captura texto inválido y None\n        return defecto\n\nprint(a_decimal_seguro("12,50"))      # 12.5\nprint(a_decimal_seguro("N/A"))        # None\nprint(a_decimal_seguro(None))         # None'
            },
            {
                "type": "warn",
                "text": "Evita escribir un `except:` vacío (o `except Exception:` genérico). Ocultaría erratas y fallos reales haciendo muy difícil depurar."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene capturar except ValueError: en vez de except Exception:?",
            "options": [
                "Porque Python prohíbe except Exception",
                "Para tratar solo el error previsto sin ocultar otros fallos",
                "Porque hace el bucle diez veces más rápido"
            ],
            "answer": 1,
            "explanation": "Capturar la excepción exacta deja visibles otros errores de programación (como NameError o TypeError)."
        },
        "task": "Implementa parsear_precios(textos) que convierta una lista de cadenas a floats positivos válidos, ignorando entradas no numéricas o negativas.",
        "requirements": [
            "Convierte cada elemento con float() dentro de try / except (ValueError, TypeError).",
            "Admite comas decimales reemplazando ',' por '.' antes de convertir (ej. '12,50' -> 12.5).",
            "Descarta precios negativos (< 0) y entradas inválidas como 'gratis' o ''.",
            "Devuelve la lista de floats válidos."
        ],
        "starter_code": '''def parsear_precios(textos):
    validos = []
    # Intenta convertir cada texto a float (soporta coma decimal) y filtra >= 0
    return validos

print(parsear_precios(["10.5", "12,90", "N/A", "-5", "0", ""]))
''',
        "hints": [
            "Limpia primero con limpio = item.strip().replace(',', '.') si es str.",
            "Dentro de try: valor = float(limpio); if valor >= 0: validos.append(valor)."
        ],
        "solution": '''def parsear_precios(textos):
    validos = []
    for item in textos:
        try:
            limpio = item.strip().replace(",", ".") if isinstance(item, str) else item
            valor = float(limpio)
        except (ValueError, TypeError):
            continue
        if valor >= 0:
            validos.append(valor)
    return validos

print(parsear_precios(["10.5", "12,90", "N/A", "-5", "0", ""]))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("parsear_precios")
check("Función parsear_precios definida", callable(fn), "Define def parsear_precios(textos):")
if callable(fn):
    r = fn(["10.5", "12,90", "N/A", "-5", "0", ""])
    check("Convierte punto/coma y descarta inválidos y negativos", r == [10.5, 12.9, 0.0], f"Obtenido {r!r}")
    r2 = fn(["gratis", "error", None])
    check("No falla con texto ni None", r2 == [], f"Obtenido {r2!r}")
    r3 = fn(["  7,25  ", "3"])
    check("Ignora espacios alrededor", r3 == [7.25, 3.0], f"Obtenido {r3!r}")
'''
    },
    {
        "id": "14-clases",
        "index": 14,
        "module": "Errores y clases",
        "level": "Intermedio",
        "duration": "9 min",
        "title": "Introducción a clases y objetos",
        "summary": "Agrupa estado y comportamiento en clases con __init__ y métodos que protegen sus invariantes.",
        "theory": [
            {
                "type": "p",
                "text": "Una **clase** (`class`) es un molde para crear **objetos** que agrupan datos (**atributos**) y funciones ligadas a esos datos (**métodos**). Cada objeto que creas a partir de la clase es una **instancia** con sus propios valores independientes."
            },
            {
                "type": "p",
                "text": "El método especial `__init__` se ejecuta automáticamente al crear el objeto (por ejemplo `Contador(10)`). El primer parámetro de todo método es `self`, que representa a la instancia concreta sobre la que estás trabajando: por eso guardas y lees sus datos con `self.atributo`."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué es / Qué hace", "Ejemplo"],
                "rows": [
                    ["class Nombre:", "Define una clase nueva (por convención en PascalCase)", "class CuentaBancaria:"],
                    ["def __init__(self, ...):", "Constructor: inicializa los atributos al crear el objeto", "def __init__(self, titular, saldo=0):"],
                    ["self", "Referencia al objeto concreto que llama al método", "self.saldo += cantidad"],
                    ["self.atributo = valor", "Guarda un dato dentro de esa instancia", "self.titular = titular"],
                    ["obj = Nombre(...)", "Crea una nueva instancia (llama a __init__)", 'c = CuentaBancaria("Elena", 100)'],
                    ["obj.metodo(arg)", "Llama a un método pasando obj como self automáticamente", "c.depositar(50)"],
                ]
            },
            {
                "type": "code",
                "label": "Definir, validar e instanciar una clase",
                "code": 'class Contador:\n    def __init__(self, inicio=0):     # se ejecuta al hacer Contador(...)\n        self.valor = inicio           # atributo propio de cada instancia\n\n    def incrementar(self, paso=1):\n        if paso <= 0:\n            raise ValueError("El paso debe ser positivo")\n        self.valor += paso            # actualiza el estado del objeto\n        return self.valor\n\nc = Contador(10)                      # crea una instancia con valor=10\nprint(c.incrementar(5))               # 15 (Python pasa c como self)'
            },
            {
                "type": "tip",
                "text": "Al validar reglas dentro de los métodos (como impedir retirar más saldo del disponible lanzando `ValueError`), garantizas que el objeto nunca quede en un estado inválido."
            }
        ],
        "quiz": {
            "question": "¿Qué representa self en los métodos de una clase?",
            "options": [
                "El módulo actual",
                "La instancia concreta sobre la que se llama al método",
                "Una palabra reservada obligatoria para variables globales"
            ],
            "answer": 1,
            "explanation": "Cuando haces cuenta.depositar(50), Python pasa cuenta automáticamente como primer argumento (self)."
        },
        "task": "Crea la clase CuentaBancaria con titular, saldo inicial y los métodos depositar y retirar.",
        "requirements": [
            "__init__(self, titular, saldo=0) guarda self.titular y self.saldo.",
            "depositar(self, cantidad): si cantidad <= 0 lanza ValueError; si no, suma a self.saldo y devuelve el nuevo saldo.",
            "retirar(self, cantidad): si cantidad <= 0 o cantidad > self.saldo lanza ValueError; si no, resta de self.saldo y devuelve el nuevo saldo."
        ],
        "starter_code": '''class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        # Inicializa titular y saldo
        pass

    def depositar(self, cantidad):
        pass

    def retirar(self, cantidad):
        pass

cuenta = CuentaBancaria("Elena", 100)
print(cuenta.depositar(50))
print(cuenta.retirar(30))
''',
        "hints": [
            "En __init__ asigna self.titular = titular y self.saldo = saldo.",
            "En retirar comprueba if cantidad <= 0 or cantidad > self.saldo: raise ValueError(...)."
        ],
        "solution": '''class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self.saldo += cantidad
        return self.saldo

    def retirar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
        return self.saldo

cuenta = CuentaBancaria("Elena", 100)
print(cuenta.depositar(50))
print(cuenta.retirar(30))
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "tests_code": '''
cls = ns.get("CuentaBancaria")
check("Clase CuentaBancaria definida", isinstance(cls, type), "Define class CuentaBancaria:")
if isinstance(cls, type):
    c = cls("Carlos")
    check("Saldo por defecto 0 y titular guardado", c.titular == "Carlos" and c.saldo == 0, f"titular={getattr(c, 'titular', None)!r}, saldo={getattr(c, 'saldo', None)!r}")
    r_dep = c.depositar(100)
    check("depositar(100) suma y devuelve 100", r_dep == 100 and c.saldo == 100, f"Devuelto {r_dep!r}, saldo {c.saldo!r}")
    r_ret = c.retirar(40)
    check("retirar(40) resta y devuelve 60", r_ret == 60 and c.saldo == 60, f"Devuelto {r_ret!r}, saldo {c.saldo!r}")
    err_saldo = False
    try:
        c.retirar(999)
    except ValueError:
        err_saldo = True
    check("Impide retirar más que el saldo (ValueError)", err_saldo, "No lanzó ValueError al intentar retirar 999 con saldo 60.")
    err_neg = False
    try:
        c.depositar(-10)
    except ValueError:
        err_neg = True
    check("Impide depositar cantidades <= 0 (ValueError)", err_neg, "No lanzó ValueError al depositar -10.")
'''
    },

    # =========================================================================
    # MÓDULO 5: ARCHIVOS Y PERSISTENCIA
    # =========================================================================
    {
        "id": "15-leer-archivos",
        "index": 15,
        "module": "Archivos y persistencia",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Abrir y leer archivos de texto",
        "summary": "Lee archivos reales del disco de forma segura usando with open y codificación UTF-8.",
        "theory": [
            {
                "type": "p",
                "text": "Para leer un archivo en Python usa siempre `with open(...) as archivo:`. Este gestor de contexto cierra el archivo automáticamente al salir del bloque, incluso si ocurre un error en medio. Indicar `encoding=\"utf-8\"` evita que las tildes y eñes se corrompan en Windows."
            },
            {
                "type": "p",
                "text": "Recorrer `for linea in archivo:` lee el fichero línea a línea sin cargarlo entero en memoria. Cada línea trae su salto de línea `\\n` al final, así que aplica `.strip()` para limpiarla y usa `.startswith(\"#\")` para detectar y saltar líneas de comentario."
            },
            {
                "type": "table",
                "headers": ["Modo / método", "Qué hace", "Ejemplo"],
                "rows": [
                    ['"r"', "Solo lectura (por defecto); falla con FileNotFoundError si no existe", 'open("tareas.txt", "r", encoding="utf-8")'],
                    ['"w"', "Escritura: crea el archivo o borra todo su contenido anterior", 'open("salida.txt", "w", encoding="utf-8")'],
                    ['"a"', "Añadir al final (append): conserva lo existente y escribe debajo", 'open("diario.txt", "a", encoding="utf-8")'],
                    ["linea.strip()", "Quita espacios y saltos de línea (\\n) de ambos extremos", '"  hola\\n".strip() -> "hola"'],
                    ['texto.startswith("#")', "True si el texto empieza por el prefijo indicado", '"# Nota".startswith("#") -> True'],
                ]
            },
            {
                "type": "code",
                "label": "Leer línea a línea ignorando vacías y comentarios",
                "code": 'with open("tareas.txt", "r", encoding="utf-8") as archivo:\n    for linea in archivo:\n        limpia = linea.strip()                      # quita espacios y \\n\n        if limpia and not limpia.startswith("#"):   # descarta vacías y # comentarios\n            print(limpia)'
            },
            {
                "type": "tip",
                "text": "Tienes un archivo real `tareas.txt` en tu carpeta de trabajo. Abre la pestaña «Archivos y API» para inspeccionar su contenido exacto."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la principal ventaja de usar with open(...) en vez de solo open(...)?",
            "options": [
                "Lee el archivo al doble de velocidad",
                "Cierra el archivo automáticamente aunque ocurra una excepción",
                "Convierte el archivo a JSON automáticamente"
            ],
            "answer": 1,
            "explanation": "El bloque with garantiza la llamada a .close() al salir, evitando fugas de descriptores o bloqueos en Windows."
        },
        "task": "Implementa cargar_tareas(ruta) para leer tareas.txt y devolver una lista con las líneas limpias, omitiendo líneas vacías y comentarios.",
        "requirements": [
            "Abre el archivo con encoding='utf-8'.",
            "Aplica .strip() a cada línea para quitar espacios sobrantes y saltos de línea.",
            "Descarta líneas vacías y líneas que empiecen por '#' (comentarios)."
        ],
        "starter_code": '''def cargar_tareas(ruta):
    tareas = []
    # Abre el archivo, limpia cada línea y descarta vacías o comentarios (#)
    return tareas

print(cargar_tareas("tareas.txt"))
''',
        "hints": [
            "Usa with open(ruta, 'r', encoding='utf-8') as f: y recorre for linea in f:.",
            "Comprueba if limpia and not limpia.startswith('#'): tareas.append(limpia)."
        ],
        "solution": '''def cargar_tareas(ruta):
    tareas = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            limpia = linea.strip()
            if limpia and not limpia.startswith("#"):
                tareas.append(limpia)
    return tareas

print(cargar_tareas("tareas.txt"))
''',
        "sandbox_files": {
            "tareas.txt": "# Lista semanal\nComprar café\n\n  Repasar funciones de Python  \n# Pendiente opcional\nEnviar informe del viernes\n\n"
        },
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("cargar_tareas")
check("Función cargar_tareas definida", callable(fn), "Define def cargar_tareas(ruta):")
if callable(fn):
    esperado = ["Comprar café", "Repasar funciones de Python", "Enviar informe del viernes"]
    res = fn("tareas.txt")
    check("Lee tareas.txt limpiando espacios, vacías y comentarios", res == esperado, f"Esperado {esperado!r}, obtenido {res!r}")
    with open("prueba_extra.txt", "w", encoding="utf-8") as f:
        f.write("# Cabecera\\n  Uno  \\n\\nDos\\n")
    check("Funciona con cualquier ruta recibida", fn("prueba_extra.txt") == ["Uno", "Dos"], f"Obtenido {fn('prueba_extra.txt')!r}")
'''
    },
    {
        "id": "16-escribir-archivos",
        "index": 16,
        "module": "Archivos y persistencia",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Escribir y añadir contenido a archivos",
        "summary": "Crea bitácoras persistentes en disco eligiendo bien entre modo 'w' y modo 'a'.",
        "theory": [
            {
                "type": "p",
                "text": "Para escribir en un archivo elige bien el modo: `\"w\"` crea el archivo desde cero (borrando cualquier contenido previo si ya existía), mientras que `\"a\"` (*append*) conserva lo que había y añade el nuevo texto al final."
            },
            {
                "type": "p",
                "text": "A diferencia de `print()`, el método `archivo.write(texto)` **no** añade un salto de línea al final. Cuando escribas registros en un diario o log, termina cada cadena con `\\n` para que la siguiente entrada quede en una línea nueva."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ['open(ruta, "a", encoding="utf-8")', "Abre para añadir al final sin borrar el historial", 'with open("diario.txt", "a", encoding="utf-8") as f:'],
                    ['open(ruta, "w", encoding="utf-8")', "Crea o sobrescribe el archivo desde 0 bytes", 'with open("nuevo.txt", "w", encoding="utf-8") as f:'],
                    ["f.write(texto)", "Escribe texto tal cual (sin salto de línea automático)", 'f.write("[INFO] Listo\\n")'],
                    ["\\n", "Carácter de salto de línea al final de cada entrada", 'f"[{nivel.upper()}] {mensaje}\\n"'],
                    [".upper()", "Convierte un texto a mayúsculas", '"info".upper() -> "INFO"'],
                ]
            },
            {
                "type": "code",
                "label": "Añadir entradas a un log sin borrar el historial",
                "code": 'nivel = "info"\nmensaje = "Copia completada"\n\n# Modo "a" conserva las líneas anteriores y escribe al final\nwith open("diario.txt", "a", encoding="utf-8") as f:\n    f.write(f"[{nivel.upper()}] {mensaje}\\n")  # \\n fuerza el salto de línea'
            },
            {
                "type": "tip",
                "text": "Al pulsar «Ejecutar», la pestaña «Archivos y API» marcará `diario.txt` como «Modificado» para que compruebes en directo la nueva línea escrita."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si abres un archivo existente con contenido en modo 'w'?",
            "options": [
                "Añade el texto al final",
                "Lanza FileExistsError",
                "Vacía el contenido anterior y escribe desde cero"
            ],
            "answer": 2,
            "explanation": "El modo 'w' trunca el archivo a 0 bytes nada más abrirlo. Para conservar el historial usa 'a'."
        },
        "task": "Implementa guardar_registro(ruta, nivel, mensaje) para añadir una línea formateada al final de diario.txt sin borrar las entradas previas.",
        "requirements": [
            "Abre ruta en modo 'a' con encoding='utf-8'.",
            "Escribe exactamente: [NIVEL] mensaje seguido de '\\n', con nivel en mayúsculas.",
            "Ejemplo: guardar_registro('diario.txt', 'info', 'Sistema listo') añade '[INFO] Sistema listo\\n'."
        ],
        "starter_code": '''def guardar_registro(ruta, nivel, mensaje):
    # Añade la línea formateada sin borrar lo anterior
    pass

guardar_registro("diario.txt", "info", "Copia de seguridad completada")
''',
        "hints": [
            "Convierte el nivel con nivel.upper().",
            "Dentro de with open(ruta, 'a', encoding='utf-8') as f: escribe f.write(f'[{nivel.upper()}] {mensaje}\\n')."
        ],
        "solution": '''def guardar_registro(ruta, nivel, mensaje):
    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(f"[{nivel.upper()}] {mensaje}\\n")

guardar_registro("diario.txt", "info", "Copia de seguridad completada")
''',
        "sandbox_files": {
            "diario.txt": "[INFO] Inicio de sesión\n"
        },
        "api_endpoints": [],
        "tests_code": '''
fn = ns.get("guardar_registro")
check("Función guardar_registro definida", callable(fn), "Define def guardar_registro(ruta, nivel, mensaje):")
if callable(fn):
    with open("test_log.txt", "w", encoding="utf-8") as f:
        f.write("[INFO] Linea previa\\n")
    fn("test_log.txt", "warn", "Disco al 85%")
    fn("test_log.txt", "error", "Sin conexión")
    with open("test_log.txt", "r", encoding="utf-8") as f:
        lineas = f.read().splitlines()
    check("Conserva el contenido previo (modo 'a')", len(lineas) >= 1 and lineas[0] == "[INFO] Linea previa", f"Contenido: {lineas!r}")
    check("Formatea [NIVEL] en mayúsculas y separa con salto de línea", lineas == ["[INFO] Linea previa", "[WARN] Disco al 85%", "[ERROR] Sin conexión"], f"Obtenido: {lineas!r}")
'''
    },
    {
        "id": "17-csv-json",
        "index": 17,
        "module": "Archivos y persistencia",
        "level": "Práctico",
        "duration": "10 min",
        "title": "Procesar CSV y exportar informes JSON",
        "summary": "Lee hojas CSV con csv.DictReader, agrega métricas numéricas y guarda un archivo JSON limpio.",
        "theory": [
            {
                "type": "p",
                "text": "La biblioteca estándar de Python incluye los módulos `csv` y `json`. Con `csv.DictReader(f)` cada fila de una tabla CSV llega como un diccionario cuyas claves son los nombres de la primera fila (la cabecera)."
            },
            {
                "type": "p",
                "text": "Como un CSV es texto plano, **todos** los valores llegan como `str`: convierte siempre cantidades y precios con `int()` y `float()` antes de calcular. Para exportar el diccionario resumen a un archivo JSON legible usa `json.dump()`."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ['newline=""', "Recomendado al abrir CSV para que Python gestione los saltos de línea", 'open(ruta, "r", encoding="utf-8", newline="")'],
                    ["csv.DictReader(f)", "Devuelve cada fila del CSV como diccionario {columna: valor_str}", 'for fila in csv.DictReader(f):'],
                    ["int(...) / float(...)", "Convierte los campos de texto del CSV a números operables", 'int(fila["stock"]), float(fila["precio"])'],
                    ["json.dump(obj, f, ...)", "Escribe un diccionario o lista en un archivo JSON", 'json.dump(resumen, f, ensure_ascii=False, indent=2)'],
                    ["ensure_ascii=False", "Conserva tildes y eñes legibles en vez de secuencias \\u00f3", "ensure_ascii=False"],
                    ["indent=2", "Formatea el JSON con sangría de 2 espacios (fácil de leer)", "indent=2"],
                ]
            },
            {
                "type": "code",
                "label": "Leer CSV con DictReader y guardar JSON legible",
                "code": 'import csv\nimport json\n\ntotal_unidades = 0\nwith open("inventario.csv", "r", encoding="utf-8", newline="") as f:\n    for fila in csv.DictReader(f):          # cada fila es un dict de strings\n        total_unidades += int(fila["stock"]) # convertimos str -> int\n\ninforme = {"unidades_totales": total_unidades}\nwith open("resumen.json", "w", encoding="utf-8") as f:\n    json.dump(informe, f, ensure_ascii=False, indent=2)  # guarda JSON bonito'
            },
            {
                "type": "tip",
                "text": "`ensure_ascii=False` conserva tildes y eñes legibles dentro del archivo JSON en lugar de escaparlas como `\\u00f3`."
            }
        ],
        "quiz": {
            "question": "¿De qué tipo son los valores de fila['stock'] al leer un CSV con csv.DictReader?",
            "options": [
                "int automáticamente si parecen números",
                "Siempre str (texto)",
                "float"
            ],
            "answer": 1,
            "explanation": "Un CSV es texto plano sin metadatos de tipo; debes convertir los números explícitamente con int() o float()."
        },
        "task": "Implementa generar_resumen(ruta_csv, ruta_json) que analice inventario.csv, guarde el informe en JSON y devuelva el diccionario.",
        "requirements": [
            "'productos': número total de filas en el CSV.",
            "'unidades_totales': suma entera de la columna stock.",
            "'valor_total': suma de precio * stock de cada fila, redondeada a 2 decimales.",
            "Guarda el diccionario en ruta_json con json.dump(..., ensure_ascii=False, indent=2) y devuélvelo con return."
        ],
        "starter_code": '''import csv
import json

def generar_resumen(ruta_csv, ruta_json):
    # Lee el CSV, calcula métricas, guarda en ruta_json y devuelve el diccionario
    pass

resultado = generar_resumen("inventario.csv", "resumen.json")
print(resultado)
''',
        "hints": [
            "Dentro de for fila in csv.DictReader(f): stock = int(fila['stock']) y precio = float(fila['precio']).",
            "Claves exactas requeridas: 'productos', 'unidades_totales' y 'valor_total'."
        ],
        "solution": '''import csv
import json

def generar_resumen(ruta_csv, ruta_json):
    productos = 0
    unidades_totales = 0
    valor_total = 0.0

    with open(ruta_csv, "r", encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            productos += 1
            stock = int(fila["stock"])
            precio = float(fila["precio"])
            unidades_totales += stock
            valor_total += precio * stock

    resumen = {
        "productos": productos,
        "unidades_totales": unidades_totales,
        "valor_total": round(valor_total, 2),
    }

    with open(ruta_json, "w", encoding="utf-8") as f:
        json.dump(resumen, f, ensure_ascii=False, indent=2)

    return resumen

resultado = generar_resumen("inventario.csv", "resumen.json")
print(resultado)
''',
        "sandbox_files": {
            "inventario.csv": "nombre,precio,stock\nCuaderno A5,4.50,20\nPluma estilográfica,18.90,5\nLámpara de mesa,32.00,3\nRegla metálica,3.25,12\n"
        },
        "api_endpoints": [],
        "tests_code": '''
import json, os
fn = ns.get("generar_resumen")
check("Función generar_resumen definida", callable(fn), "Define def generar_resumen(ruta_csv, ruta_json):")
if callable(fn):
    res = fn("inventario.csv", "resumen_test.json")
    esperado = {"productos": 4, "unidades_totales": 40, "valor_total": 319.5}
    check("Calcula métricas exactas del inventario", res == esperado, f"Esperado {esperado!r}, obtenido {res!r}")
    existe = os.path.exists("resumen_test.json")
    check("Crea el archivo JSON en disco", existe, "No se encontró el archivo JSON generado.")
    if existe:
        with open("resumen_test.json", "r", encoding="utf-8") as f:
            cargado = json.load(f)
        check("El archivo JSON coincide con el diccionario devuelto", cargado == esperado, f"En disco: {cargado!r}")
'''
    },

    # =========================================================================
    # MÓDULO 6: APIS Y WEB
    # =========================================================================
    {
        "id": "18-api-get",
        "index": 18,
        "module": "APIs y web",
        "level": "Práctico",
        "duration": "8 min",
        "title": "Tu primera petición GET a una API",
        "summary": "Consulta un servicio HTTP real, decodifica la respuesta JSON y filtra los campos que necesitas.",
        "theory": [
            {
                "type": "p",
                "text": "Una **API REST** intercambia datos usando URLs y métodos HTTP (`GET` para consultar, `POST` para crear, `DELETE` para borrar). Python trae `urllib.request` de serie, así que puedes hacer peticiones reales sin instalar nada externo."
            },
            {
                "type": "p",
                "text": "Lo que llega por la red son `bytes` crudos. Por eso el patrón estándar tiene tres pasos: abrir con `urllib.request.urlopen(url)`, convertir a texto con `resp.read().decode(\"utf-8\")` y transformar el texto JSON en listas o diccionarios de Python con `json.loads(...)` (la `s` final viene de *string*)."
            },
            {
                "type": "table",
                "headers": ["Código HTTP", "Significado", "Cuándo aparece"],
                "rows": [
                    ["200 OK", "Éxito", "Consulta GET respondida correctamente"],
                    ["201 Created", "Recurso creado", "Tras un POST que guarda un elemento nuevo"],
                    ["400 Bad Request", "Petición inválida", "Falta un campo o el JSON está mal formado"],
                    ["404 Not Found", "No encontrado", "La URL o el recurso pedido no existe"],
                ]
            },
            {
                "type": "code",
                "label": "GET con urllib.request y decodificación JSON",
                "code": 'import json\nimport urllib.request\n\nurl = "http://127.0.0.1:8765/api/mock/libros"\nwith urllib.request.urlopen(url) as resp:\n    texto = resp.read().decode("utf-8")   # bytes de red -> cadena str\n    libros = json.loads(texto)            # texto JSON -> lista de dicts\n\nprint(resp.status, libros[0]["titulo"])   # 200 Python Fluido'
            },
            {
                "type": "tip",
                "text": "En la pestaña «Archivos y API» puedes probar esta API local en vivo con un clic antes de escribir tu código."
            }
        ],
        "quiz": {
            "question": "¿Por qué llamamos a .decode('utf-8') después de resp.read()?",
            "options": [
                "Para descomprimir un ZIP",
                "Porque resp.read() devuelve bytes y necesitamos convertirlos a texto str",
                "Para ordenar las claves del JSON"
            ],
            "answer": 1,
            "explanation": "Los datos recibidos por la red llegan como bytes; .decode('utf-8') los convierte en cadena de texto Python."
        },
        "task": "Implementa libros_disponibles() para consultar http://127.0.0.1:8765/api/mock/libros y devolver una lista con los títulos donde disponible sea True.",
        "requirements": [
            "Realiza un GET a http://127.0.0.1:8765/api/mock/libros.",
            "Decodifica la respuesta JSON con json.loads(...).",
            "Devuelve una lista de strings con el 'titulo' de los libros disponibles."
        ],
        "starter_code": '''import json
import urllib.request

URL_LIBROS = "http://127.0.0.1:8765/api/mock/libros"

def libros_disponibles():
    # Consulta la API y devuelve los títulos con disponible == True
    return []

print(libros_disponibles())
''',
        "hints": [
            "Lee con with urllib.request.urlopen(URL_LIBROS) as resp: libros = json.loads(resp.read().decode('utf-8')).",
            "Filtra con [b['titulo'] for b in libros if b.get('disponible')]."
        ],
        "solution": '''import json
import urllib.request

URL_LIBROS = "http://127.0.0.1:8765/api/mock/libros"

def libros_disponibles():
    with urllib.request.urlopen(URL_LIBROS) as resp:
        libros = json.loads(resp.read().decode("utf-8"))
    return [libro["titulo"] for libro in libros if libro.get("disponible")]

print(libros_disponibles())
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/libros",
                "description": "Catálogo de libros en JSON (campos: id, titulo, autor, categoria, disponible). Acepta filtro opcional ?categoria=arquitectura."
            }
        ],
        "tests_code": '''
fn = ns.get("libros_disponibles")
check("Función libros_disponibles definida", callable(fn), "Define def libros_disponibles():")
if callable(fn):
    res = fn()
    esperado = ["Python Fluido", "Código Limpio", "Diseñar Datos"]
    check("Devuelve los títulos disponibles desde la API real", res == esperado, f"Esperado {esperado!r}, obtenido {res!r}")
'''
    },
    {
        "id": "19-api-parametros",
        "index": 19,
        "module": "APIs y web",
        "level": "Práctico",
        "duration": "9 min",
        "title": "Parámetros de consulta y errores HTTP",
        "summary": "Codifica query strings de forma segura con urlencode y maneja respuestas 404 sin romper tu app.",
        "theory": [
            {
                "type": "p",
                "text": "Para filtrar resultados en una API se añaden **parámetros de consulta** (*query string*) tras el signo `?`, por ejemplo `?ciudad=Madrid`. Usa siempre `urllib.parse.urlencode({...})` para codificar espacios, tildes (`Málaga`) o símbolos especiales de forma segura."
            },
            {
                "type": "p",
                "text": "Si el servidor responde con un error HTTP (como `404 Not Found`), `urlopen` lanza `urllib.error.HTTPError`. Captúrala con `except urllib.error.HTTPError as err:` y comprueba `err.code` para devolver `None` ante un `404` y relanzar (`raise`) cualquier otro fallo inesperado."
            },
            {
                "type": "table",
                "headers": ["Elemento", "Qué hace", "Ejemplo"],
                "rows": [
                    ["urllib.parse.urlencode(d)", "Convierte un dict en query string segura para URLs", 'urlencode({"ciudad": "Málaga"})'],
                    ['f"{base}?{query}"', "Une la URL base con los parámetros tras ?", 'f"{BASE_URL}?{query}"'],
                    ["urllib.error.HTTPError", "Excepción lanzada por urlopen ante códigos 4xx o 5xx", "except urllib.error.HTTPError as err:"],
                    ["err.code", "Código numérico HTTP del error recibido (404, 500...)", "if err.code == 404: return None"],
                    ["raise", "Dentro de except, relanza el error original sin ocultarlo", "else: raise"],
                ]
            },
            {
                "type": "code",
                "label": "Query string segura + control de HTTP 404",
                "code": 'import json\nimport urllib.error\nimport urllib.parse\nimport urllib.request\n\n# urlencode escapa tildes y espacios (ej. "Málaga" -> "M%C3%A1laga")\nparams = urllib.parse.urlencode({"ciudad": "Sevilla"})\nurl = f"http://127.0.0.1:8765/api/mock/clima?{params}"\n\ntry:\n    with urllib.request.urlopen(url) as resp:\n        datos = json.loads(resp.read().decode("utf-8"))\nexcept urllib.error.HTTPError as err:\n    if err.code == 404:       # ciudad no encontrada -> devolvemos None\n        datos = None\n    else:\n        raise                 # otro error (ej. 500) -> no lo ocultamos'
            },
            {
                "type": "tip",
                "text": "Si ocurre un `HTTPError` distinto de `404` (por ejemplo `500`), relánzalo con `raise` para no esconder un problema real del servidor."
            }
        ],
        "quiz": {
            "question": "¿Para qué sirve urllib.parse.urlencode({'ciudad': 'San Sebastián'})?",
            "options": [
                "Cifra los datos con contraseña",
                "Convierte el diccionario en una query string segura para URLs",
                "Envía automáticamente la petición POST"
            ],
            "answer": 1,
            "explanation": "urlencode escapa espacios y caracteres no ASCII para que la URL sea válida según el estándar HTTP."
        },
        "task": "Implementa consultar_clima(ciudad) contra http://127.0.0.1:8765/api/mock/clima devolviendo el diccionario JSON o None si responde 404.",
        "requirements": [
            "Construye la query string con urllib.parse.urlencode({'ciudad': ciudad}).",
            "Devuelve el diccionario decodificado cuando la respuesta sea 200.",
            "Si recibe HTTP 404 (urllib.error.HTTPError con code == 404), devuelve None sin lanzar excepción."
        ],
        "starter_code": '''import json
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "http://127.0.0.1:8765/api/mock/clima"

def consultar_clima(ciudad):
    # Codifica el parámetro, consulta la API y controla 404
    pass

print(consultar_clima("Madrid"))
print(consultar_clima("Atlantis"))
''',
        "hints": [
            "query = urllib.parse.urlencode({'ciudad': ciudad}) y url = f'{BASE_URL}?{query}'.",
            "En except urllib.error.HTTPError as err: if err.code == 404: return None."
        ],
        "solution": '''import json
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "http://127.0.0.1:8765/api/mock/clima"

def consultar_clima(ciudad):
    query = urllib.parse.urlencode({"ciudad": ciudad})
    url = f"{BASE_URL}?{query}"
    try:
        with urllib.request.urlopen(url) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise

print(consultar_clima("Madrid"))
print(consultar_clima("Atlantis"))
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/clima?ciudad=Madrid",
                "description": "Ciudades disponibles: Madrid, Bilbao, Valencia, Sevilla y Málaga. Cualquier otra devuelve HTTP 404."
            }
        ],
        "tests_code": '''
fn = ns.get("consultar_clima")
check("Función consultar_clima definida", callable(fn), "Define def consultar_clima(ciudad):")
if callable(fn):
    r_mad = fn("Madrid")
    check("Consulta correcta para Madrid", isinstance(r_mad, dict) and r_mad.get("ciudad") == "Madrid" and "temp_c" in r_mad, f"Obtenido {r_mad!r}")
    r_mal = fn("Málaga")
    check("Codifica correctamente tildes (Málaga)", isinstance(r_mal, dict) and r_mal.get("ciudad") == "Málaga", f"Obtenido {r_mal!r}")
    r_404 = fn("Atlantis")
    check("Devuelve None ante HTTP 404 (Atlantis)", r_404 is None, f"Esperado None, obtenido {r_404!r}")
'''
    },
    {
        "id": "20-api-post-proyecto",
        "index": 20,
        "module": "APIs y web",
        "level": "Proyecto",
        "duration": "12 min",
        "title": "Proyecto final: enviar POST y guardar JSON",
        "summary": "Integra todo el curso: envía un recurso nuevo por POST, recibe su id generado y guárdalo en disco.",
        "theory": [
            {
                "type": "p",
                "text": "Para crear un recurso nuevo en una API enviamos una petición `POST` con los datos en formato JSON. Como `urllib.request` envía `bytes` por la red, primero convertimos el diccionario a texto con `json.dumps(...)`, luego a bytes con `.encode(\"utf-8\")` y avisamos al servidor con la cabecera `Content-Type: application/json`."
            },
            {
                "type": "p",
                "text": "Este proyecto final reúne todo el curso: validas los campos con `.strip()` y `raise ValueError`, construyes un `urllib.request.Request(..., method=\"POST\")`, decodificas la respuesta `201 Created` con `json.loads(...)` y la guardas en disco con `json.dump(...)`."
            },
            {
                "type": "table",
                "headers": ["Paso / herramienta", "Qué hace", "Ejemplo"],
                "rows": [
                    ["json.dumps(dict)", "Convierte un diccionario Python en texto JSON (str)", 'json.dumps({"titulo": "Idea"})'],
                    ['.encode("utf-8")', "Convierte ese texto JSON en bytes para enviarlo por HTTP", 'json.dumps(datos).encode("utf-8")'],
                    ["urllib.request.Request(...)", "Prepara la petición con URL, cuerpo data, cabeceras y método", 'Request(url, data=carga, headers=..., method="POST")'],
                    ["Content-Type: application/json", "Cabecera que indica al servidor que el cuerpo es JSON", 'headers={"Content-Type": "application/json"}'],
                    ["json.loads(texto)", "Convierte la respuesta JSON (str) en diccionario Python", 'json.loads(resp.read().decode("utf-8"))'],
                    ["json.dump(dict, f, ...)", "Guarda el diccionario en un archivo local del disco", 'json.dump(creada, f, ensure_ascii=False, indent=2)'],
                ]
            },
            {
                "type": "code",
                "label": "Enviar POST en JSON y guardar la respuesta en disco",
                "code": 'import json\nimport urllib.request\n\n# 1) Serializar diccionario -> texto JSON -> bytes UTF-8\ncarga = json.dumps({"titulo": "Idea", "texto": "Probar POST"}).encode("utf-8")\n\n# 2) Construir la petición POST con cabecera Content-Type\nreq = urllib.request.Request(\n    "http://127.0.0.1:8765/api/mock/notas",\n    data=carga,\n    headers={"Content-Type": "application/json"},\n    method="POST",\n)\n\n# 3) Enviar, leer la respuesta 201 y guardarla en disco\nwith urllib.request.urlopen(req) as resp:\n    creada = json.loads(resp.read().decode("utf-8"))\n\nwith open("ultima_nota.json", "w", encoding="utf-8") as f:\n    json.dump(creada, f, ensure_ascii=False, indent=2)'
            },
            {
                "type": "tip",
                "text": "En la pestaña «Archivos y API» puedes probar tanto `GET` como enviar un `POST` interactivo a `/api/mock/notas` y ver el archivo `ultima_nota.json` creado en tu carpeta."
            }
        ],
        "quiz": {
            "question": "¿Qué cabecera HTTP indica al servidor que el cuerpo de un POST está en formato JSON?",
            "options": [
                "Accept-Language: es",
                "Content-Type: application/json",
                "User-Agent: json"
            ],
            "answer": 1,
            "explanation": "Content-Type: application/json informa al servidor de cómo debe interpretar los bytes enviados."
        },
        "task": "Implementa publicar_y_guardar(titulo, texto, ruta_archivo) para enviar una nota por POST a la API local, guardar la respuesta JSON en ruta_archivo y devolver el diccionario creado.",
        "requirements": [
            "Valida que titulo y texto no estén vacíos (tras .strip()); si alguno lo está, lanza ValueError.",
            "Envía un POST a http://127.0.0.1:8765/api/mock/notas con JSON {'titulo': titulo, 'texto': texto} y cabecera Content-Type: application/json.",
            "Guarda la respuesta del servidor (que incluye el 'id' asignado) en ruta_archivo usando json.dump(..., ensure_ascii=False, indent=2).",
            "Devuelve el diccionario recibido."
        ],
        "starter_code": '''import json
import urllib.request

URL_NOTAS = "http://127.0.0.1:8765/api/mock/notas"

def publicar_y_guardar(titulo, texto, ruta_archivo):
    # 1. Valida que titulo y texto no estén vacíos
    # 2. Envía la nota por POST en JSON
    # 3. Guarda la respuesta en ruta_archivo
    # 4. Devuelve el diccionario recibido
    pass

nota = publicar_y_guardar(
    "Curso completado",
    "Ya manejo variables, estructuras, archivos y APIs en Python",
    "ultima_nota.json",
)
print(nota)
''',
        "hints": [
            "Valida al inicio: if not titulo.strip() or not texto.strip(): raise ValueError('Campos vacíos').",
            "Tras creada = json.loads(resp.read().decode('utf-8')), abre ruta_archivo en modo 'w' y guarda con json.dump(creada, f, ensure_ascii=False, indent=2)."
        ],
        "solution": '''import json
import urllib.request

URL_NOTAS = "http://127.0.0.1:8765/api/mock/notas"

def publicar_y_guardar(titulo, texto, ruta_archivo):
    if not titulo.strip() or not texto.strip():
        raise ValueError("El título y el texto no pueden estar vacíos")

    payload = json.dumps({"titulo": titulo, "texto": texto}).encode("utf-8")
    req = urllib.request.Request(
        URL_NOTAS,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        creada = json.loads(resp.read().decode("utf-8"))

    with open(ruta_archivo, "w", encoding="utf-8") as f:
        json.dump(creada, f, ensure_ascii=False, indent=2)

    return creada

nota = publicar_y_guardar(
    "Curso completado",
    "Ya manejo variables, estructuras, archivos y APIs en Python",
    "ultima_nota.json",
)
print(nota)
''',
        "sandbox_files": {},
        "api_endpoints": [
            {
                "method": "POST",
                "url": "http://127.0.0.1:8765/api/mock/notas",
                "description": "Crea una nota nueva con {\"titulo\": \"...\", \"texto\": \"...\"} y responde HTTP 201 con su id.",
                "sample_body": {"titulo": "Mi primera nota", "texto": "Enviada desde el probador HTTP"}
            },
            {
                "method": "GET",
                "url": "http://127.0.0.1:8765/api/mock/notas",
                "description": "Lista todas las notas guardadas en memoria durante la sesión."
            }
        ],
        "tests_code": '''
import json, os
fn = ns.get("publicar_y_guardar")
check("Función publicar_y_guardar definida", callable(fn), "Define def publicar_y_guardar(titulo, texto, ruta_archivo):")
if callable(fn):
    raised = False
    try:
        fn("   ", "Texto", "no_crear.json")
    except ValueError:
        raised = True
    check("Valida campos vacíos lanzando ValueError", raised, "Debe lanzar ValueError si titulo o texto están vacíos.")

    creada = fn("Prueba API", "Enviado con POST", "nota_verificacion.json")
    check(
        "El servidor devolvió la nota con id numérico",
        isinstance(creada, dict) and isinstance(creada.get("id"), int) and creada.get("titulo") == "Prueba API" and creada.get("texto") == "Enviado con POST",
        f"Obtenido {creada!r}"
    )
    existe = os.path.exists("nota_verificacion.json")
    check("Guarda el archivo JSON en disco", existe, "No se encontró nota_verificacion.json.")
    if existe:
        with open("nota_verificacion.json", "r", encoding="utf-8") as f:
            en_disco = json.load(f)
        check("El JSON guardado coincide con la respuesta de la API", en_disco == creada, f"En disco: {en_disco!r}")
'''
    },
]

PLAYGROUND_SANDBOX_FILES = {
    "notas.txt": "Aprender Python\nPracticar con archivos\nConsumir una API REST\n",
    "ventas.csv": "producto,precio,unidades\nCafé en grano,12.50,8\nTaza cerámica,9.00,15\nFiltro papel,4.20,25\n",
}

PLAYGROUND_TEMPLATES = [
    {
        "id": "hola",
        "name": "Inicio rápido",
        "code": '''# Laboratorio libre de Python 3
# Experimenta aquí sin pruebas. Abre la pestaña "Variables" para inspeccionar tus datos.

lenguaje = "Python"
temas = ["variables", "bucles", "archivos", "APIs"]

for i, tema in enumerate(temas, start=1):
    print(f"{i}. Practicando {tema} en {lenguaje}")
'''
    },
    {
        "id": "archivos",
        "name": "Leer y analizar CSV",
        "code": '''import csv
import json

with open("ventas.csv", "r", encoding="utf-8", newline="") as f:
    ventas = list(csv.DictReader(f))

ingresos = sum(float(v["precio"]) * int(v["unidades"]) for v in ventas)
resumen = {"filas": len(ventas), "ingresos_eur": round(ingresos, 2)}

with open("reporte.json", "w", encoding="utf-8") as f:
    json.dump(resumen, f, ensure_ascii=False, indent=2)

print("Resumen generado:", resumen)
print("Abre la pestaña «Archivos y API» para ver reporte.json")
'''
    },
    {
        "id": "api",
        "name": "Consultar API local",
        "code": '''import json
import urllib.request

with urllib.request.urlopen("http://127.0.0.1:8765/api/mock/libros") as resp:
    libros = json.loads(resp.read().decode("utf-8"))

print(f"Catálogo ({len(libros)} libros):")
for b in libros:
    estado = "Disponible" if b["disponible"] else "Prestado"
    print(f"- {b['titulo']} ({b['autor']}) [{estado}]")
'''
    },
    {
        "id": "clase",
        "name": "Mini clase de tareas",
        "code": '''class ListaTareas:
    def __init__(self):
        self.items = []

    def agregar(self, texto):
        self.items.append({"texto": texto, "hecha": False})

    def completar(self, indice):
        self.items[indice]["hecha"] = True

lista = ListaTareas()
lista.agregar("Repasar diccionarios")
lista.agregar("Crear un script con CSV")
lista.completar(0)

for t in lista.items:
    marca = "[x]" if t["hecha"] else "[ ]"
    print(f"{marca} {t['texto']}")
'''
    },
]

CHEATSHEET = [
    {
        "category": "Tipos y texto",
        "items": [
            {"label": "f-string con decimales", "code": 'f"Total: {precio:.2f} EUR"'},
            {"label": "Limpiar y dividir texto", "code": 'texto.strip().lower().split()'},
            {"label": "Unir lista en texto", "code": '"-".join(["a", "b", "c"])'},
            {"label": "Reemplazar subcadena", "code": 'frase.replace(",", ".")'},
            {"label": "Recortar (slicing)", "code": 'palabra[0:4]   # primeros 4\npalabra[-2:]   # últimos 2'},
            {"label": "Conversiones seguras", "code": 'int("42"), float("3.14"), str(100)'},
        ],
    },
    {
        "category": "Control y funciones",
        "items": [
            {"label": "Condicional encadenado", "code": 'if 10 <= x <= 25:\n    return "ok"\nelif x > 25:\n    return "alto"\nelse:\n    return "bajo"'},
            {"label": "Recorrer con índice", "code": 'for i, elem in enumerate(lista, start=1):\n    print(i, elem)'},
            {"label": "Rango con paso", "code": 'range(2, 11, 2)  # 2, 4, 6, 8, 10'},
            {"label": "Función con valor por defecto", "code": 'def calcular(x, tasa=0.21):\n    return round(x * (1 + tasa), 2)'},
            {"label": "Lanzar error de validación", "code": 'if valor < 0:\n    raise ValueError("Debe ser >= 0")'},
        ],
    },
    {
        "category": "Colecciones",
        "items": [
            {"label": "Comprensión con filtro", "code": '[n * 2 for n in nums if n > 0]'},
            {"label": "Ordenar sin mutar", "code": 'sorted(lista, reverse=True)'},
            {"label": "Contador con .get()", "code": 'conteo[k] = conteo.get(k, 0) + 1'},
            {"label": "Recorrer diccionario", "code": 'for k, v in datos.items():\n    print(k, v)'},
            {"label": "Operaciones de conjuntos", "code": 'a & b  # intersección\na | b  # unión\na - b  # diferencia'},
        ],
    },
    {
        "category": "Archivos y JSON",
        "items": [
            {"label": "Leer texto UTF-8", "code": 'with open("datos.txt", "r", encoding="utf-8") as f:\n    lineas = [l.strip() for l in f]'},
            {"label": "Añadir línea al final", "code": 'with open("log.txt", "a", encoding="utf-8") as f:\n    f.write("Nueva línea\\n")'},
            {"label": "Leer CSV como diccionarios", "code": 'with open("tabla.csv", encoding="utf-8", newline="") as f:\n    filas = list(csv.DictReader(f))'},
            {"label": "Guardar JSON legible", "code": 'with open("out.json", "w", encoding="utf-8") as f:\n    json.dump(obj, f, ensure_ascii=False, indent=2)'},
        ],
    },
    {
        "category": "APIs con urllib",
        "items": [
            {"label": "Petición GET JSON", "code": 'with urllib.request.urlopen(url) as r:\n    data = json.loads(r.read().decode("utf-8"))'},
            {"label": "Parámetros seguros", "code": 'q = urllib.parse.urlencode({"ciudad": "Málaga"})\nurl = f"{base}?{q}"'},
            {"label": "Controlar HTTP 404", "code": 'try:\n    ...\nexcept urllib.error.HTTPError as e:\n    if e.code == 404:\n        return None'},
            {"label": "Petición POST JSON", "code": 'body = json.dumps(obj).encode("utf-8")\nreq = urllib.request.Request(\n    url, data=body,\n    headers={"Content-Type": "application/json"},\n    method="POST"\n)'},
        ],
    },
]


def get_public_curriculum():
    """Devuelve módulos, lecciones públicas, plantillas del laboratorio y chuleta."""
    lessons = [{k: v for k, v in lesson.items() if k != "tests_code"} for lesson in LESSONS]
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
    for lesson in LESSONS:
        if lesson["id"] == lesson_id:
            return lesson
    return None
