/* Datos curados para Comparador de sintaxis, Flashcards extra y Consola SQL/API */
window.TALLER_EXTRAS = {
  compareLangs: [
    { id: "python", name: "Python", short: "py", syntax: "python", color: "#2058EC" },
    { id: "csharp", name: "C#", short: "c#", syntax: "csharp", color: "#7C3AED" },
    { id: "wpf", name: "WPF", short: "wpf", syntax: "xaml", color: "#0284C7" },
    { id: "kotlin", name: "Kotlin", short: "kt", syntax: "kotlin", color: "#E11D48" },
    { id: "vb", name: "Visual Basic", short: "vb", syntax: "vb", color: "#059669" },
    { id: "al", name: "AL (BC)", short: "al", syntax: "al", color: "#B45309" },
    { id: "sql", name: "SQL", short: "sql", syntax: "sql", color: "#0D9488" },
  ],

  compareTopics: [
    {
      id: "vars",
      title: "Variables, constantes y texto",
      note: "Fíjate en los literales Decimal (`m` en C#, `D` en VB), la asignación `:=` en AL y las comillas simples `'...'` en AL frente a dobles `\"...\"`.",
      code: {
        python: `IVA = 0.21
producto = "Teclado"
precio = 49.90
print(f"{producto}: {precio * (1 + IVA):.2f} EUR")`,
        csharp: `const decimal Iva = 0.21m;
string producto = "Teclado";
decimal precio = 49.90m;
Console.WriteLine($"{producto}: {precio * (1 + Iva):0.00} EUR");`,
        wpf: `<StackPanel>
  <TextBlock Text="Teclado" FontWeight="Bold"/>
  <TextBlock Text="{Binding Precio, StringFormat={}{0:0.00} EUR}"/>
</StackPanel>`,
        kotlin: `val iva = 0.21
val producto = "Teclado"
var precio = 49.90
println("$producto: \${precio * (1 + iva)} EUR")`,
        vb: `Const Iva As Decimal = 0.21D
Dim producto As String = "Teclado"
Dim precio As Decimal = 49.90D
Console.WriteLine($"{producto}: {precio * (1D + Iva):0.00} EUR")`,
        al: `var
    Producto: Text[50];
    Precio: Decimal;
begin
    Producto := 'Teclado';
    Precio := 49.90;
    Message('%1: %2 EUR', Producto, Round(Precio * 1.21, 0.01));
end;`,
        sql: `-- En SQL se proyectan expresiones y alias con AS
SELECT
    'Teclado' AS producto,
    ROUND(49.90 * 1.21, 2) AS precio_con_iva;`,
      },
    },
    {
      id: "control",
      title: "Condicionales y switch / case",
      note: "Kotlin usa `when` como expresión; VB (`Select Case`) y AL (`case ... of`) admiten rangos inclusivos nativos sin `break`.",
      code: {
        python: `if nota >= 9:
    nivel = "Sobresaliente"
elif nota >= 5:
    nivel = "Aprobado"
else:
    nivel = "Suspenso"`,
        csharp: `string nivel = nota switch
{
    >= 9 => "Sobresaliente",
    >= 5 => "Aprobado",
    _ => "Suspenso"
};`,
        wpf: `<!-- En WPF los estados visuales usan DataTrigger o IValueConverter -->
<Style TargetType="TextBlock">
  <Setter Property="Foreground" Value="#166534"/>
  <Style.Triggers>
    <DataTrigger Binding="{Binding Aprobado}" Value="False">
      <Setter Property="Foreground" Value="#B91C1C"/>
    </DataTrigger>
  </Style.Triggers>
</Style>`,
        kotlin: `val nivel = when {
    nota >= 9 -> "Sobresaliente"
    nota in 5..8 -> "Aprobado"
    else -> "Suspenso"
}`,
        vb: `Select Case nota
    Case Is >= 9 : nivel = "Sobresaliente"
    Case 5 To 8.99 : nivel = "Aprobado"
    Case Else : nivel = "Suspenso"
End Select`,
        al: `case Nota of
    9 .. 10:
        Nivel := 'Sobresaliente';
    5 .. 8:
        Nivel := 'Aprobado';
    else
        Nivel := 'Suspenso';
end;`,
        sql: `-- CASE WHEN evalúa ramas por orden para cada fila
SELECT nombre,
       CASE
           WHEN nota >= 9 THEN 'Sobresaliente'
           WHEN nota >= 5 THEN 'Aprobado'
           ELSE 'Suspenso'
       END AS nivel
FROM alumnos;`,
      },
    },
    {
      id: "loops",
      title: "Bucles y recorridos",
      note: "`range(1, 6)` en Python excluye el 6; `1..5` en Kotlin, `1 To 5` en VB y `1 to 5` en AL son inclusivos.",
      code: {
        python: `for i in range(1, 6):
    print(i)

for item in lista:
    print(item)`,
        csharp: `for (int i = 1; i <= 5; i++)
    Console.WriteLine(i);

foreach (var item in lista)
    Console.WriteLine(item);`,
        wpf: `<!-- En WPF no hay for: se enlaza ItemsSource + DataTemplate -->
<ListBox ItemsSource="{Binding Elementos}">
  <ListBox.ItemTemplate>
    <DataTemplate>
      <TextBlock Text="{Binding Nombre}"/>
    </DataTemplate>
  </ListBox.ItemTemplate>
</ListBox>`,
        kotlin: `for (i in 1..5) {
    println(i)
}
lista.forEach { println(it) }`,
        vb: `For i As Integer = 1 To 5
    Console.WriteLine(i)
Next

For Each item In lista
    Console.WriteLine(item)
Next`,
        al: `for i := 1 to 5 do
    Message('%1', i);

foreach Item in Lista do
    Message(Item);`,
        sql: `-- SQL es declarativo: en vez de bucles, transforma conjuntos
WITH RECURSIVE nums(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM nums WHERE n < 5
)
SELECT n FROM nums;`,
      },
    },
    {
      id: "funcs",
      title: "Funciones y paso por referencia",
      note: "AL devuelve con `exit(valor)` y pasa por referencia con `var`; VB distingue `Sub` (sin retorno) de `Function` y usa `ByRef`.",
      code: {
        python: `def saludar(nombre: str, prefijo: str = "Hola") -> str:
    return f"{prefijo}, {nombre}"

# Python devuelve tuplas en vez de parámetros ref
def duplicar(x: int) -> int:
    return x * 2`,
        csharp: `static string Saludar(string nombre, string prefijo = "Hola")
    => $"{prefijo}, {nombre}";

static void Sumar(ref int total, int delta)
    => total += delta;`,
        wpf: `// En WPF/MVVM las acciones de botones se modelan con ICommand
public ICommand GuardarCommand => new RelayCommand(
    execute: () => Guardar(),
    canExecute: () => !string.IsNullOrWhiteSpace(Nombre)
);`,
        kotlin: `fun saludar(nombre: String, prefijo: String = "Hola"): String =
    "$prefijo, $nombre"

// Kotlin evita ref; devuelve nuevos valores inmutables
fun sumar(total: Int, delta: Int): Int = total + delta`,
        vb: `Public Function Saludar(nombre As String, Optional prefijo As String = "Hola") As String
    Return $"{prefijo}, {nombre}"
End Function

Public Sub Sumar(ByRef total As Integer, delta As Integer)
    total += delta
End Sub`,
        al: `procedure Saludar(Nombre: Text; Prefijo: Text): Text
begin
    exit(StrSubstNo('%1, %2', Prefijo, Nombre));
end;

procedure Sumar(var Total: Integer; Delta: Integer)
begin
    Total += Delta;
end;`,
        sql: `-- SQLite no tiene procedimientos almacenados; se reutiliza lógica con CTE o vistas
CREATE VIEW v_saludos AS
SELECT 'Hola, ' || nombre AS saludo,
       puntos * 2 AS doble
FROM usuarios;`,
      },
    },
    {
      id: "collections",
      title: "Listas, diccionarios y filtros",
      note: "Cuidado con los índices: `List.Get(1)` en AL empieza en **1**, mientras que Python, C#, Kotlin y VB empiezan en **0**.",
      code: {
        python: `tags = ["py", "sql", "py"]
primero = tags[0]
conteo = {}
for t in tags:
    conteo[t] = conteo.get(t, 0) + 1`,
        csharp: `var tags = new List<string> { "c#", "sql", "c#" };
var primero = tags[0];
var conteo = tags
    .GroupBy(t => t)
    .ToDictionary(g => g.Key, g => g.Count());`,
        wpf: `// En WPF usa ObservableCollection<T> para refrescar la UI sola
public ObservableCollection<string> Tags { get; } = new()
{
    "wpf", "mvvm", "xaml"
};`,
        kotlin: `val tags = listOf("kt", "sql", "kt")
val primero = tags[0]
val conteo = tags.groupingBy { it }.eachCount()`,
        vb: `Dim tags As New List(Of String) From {"vb", "sql", "vb"}
Dim primero = tags(0)
Dim conteo = (From t In tags
              Group t By k = t Into n = Count()
              Select k, n).ToDictionary(Function(x) x.k, Function(x) x.n)`,
        al: `Tags.AddRange('al', 'sql', 'al');
Primero := Tags.Get(1); // Base 1 en AL
foreach T in Tags do begin
    if not Conteo.Get(T, Actual) then Actual := 0;
    Conteo.Set(T, Actual + 1);
end;`,
        sql: `-- GROUP BY + COUNT(*) sustituye a los diccionarios de conteo
SELECT categoria, COUNT(*) AS total
FROM libros
GROUP BY categoria
ORDER BY total DESC;`,
      },
    },
    {
      id: "models",
      title: "Modelos, clases y tablas",
      note: "En AL el modelo de datos persistente se declara directamente como objeto `table` con `keys` y `DataClassification`.",
      code: {
        python: `from dataclasses import dataclass

@dataclass(frozen=True)
class Cliente:
    id: str
    nombre: str
    activo: bool = True`,
        csharp: `public record Cliente(
    string Id,
    string Nombre,
    bool Activo = true
);`,
        wpf: `public class ClienteVm : INotifyPropertyChanged
{
    private string _nombre = "";
    public string Nombre
    {
        get => _nombre;
        set { _nombre = value; OnPropertyChanged(); }
    }
}`,
        kotlin: `data class Cliente(
    val id: String,
    val nombre: String,
    val activo: Boolean = true,
)`,
        vb: `Public Class Cliente
    Public ReadOnly Property Id As String
    Public Property Nombre As String
    Public Sub New(id As String, nombre As String)
        Me.Id = id
        Me.Nombre = nombre
    End Sub
End Class`,
        al: `table 50100 "Cliente App"
{
    DataClassification = CustomerContent;
    fields
    {
        field(1; "No."; Code[20]) { Caption = 'Nº'; }
        field(2; "Name"; Text[100]) { Caption = 'Nombre'; }
    }
    keys { key(PK; "No.") { Clustered = true; } }
}`,
        sql: `CREATE TABLE clientes (
    id TEXT PRIMARY KEY,
    nombre TEXT NOT NULL,
    activo INTEGER NOT NULL DEFAULT 1 CHECK (activo IN (0, 1))
);`,
      },
    },
    {
      id: "data",
      title: "SQLite / Record (acceso a datos)",
      note: "Usa siempre parámetros `@param` / `?` en SQL; en AL los filtros `SetRange` / `SetFilter` evitan escribir SQL a mano.",
      code: {
        python: `import sqlite3
with sqlite3.connect("biblioteca.db") as conn:
    rows = conn.execute(
        "SELECT titulo FROM libros WHERE paginas >= ?", (300,)
    ).fetchall()`,
        csharp: `using var conn = new SqliteConnection("Data Source=biblioteca.db");
conn.Open();
using var cmd = conn.CreateCommand();
cmd.CommandText = "SELECT titulo FROM libros WHERE paginas >= @min";
cmd.Parameters.AddWithValue("@min", 300);`,
        wpf: `<!-- En WPF muestras los datos de SQLite con DataGrid -->
<DataGrid ItemsSource="{Binding Libros}"
          AutoGenerateColumns="False" IsReadOnly="True">
  <DataGrid.Columns>
    <DataGridTextColumn Header="Título" Binding="{Binding Titulo}"/>
  </DataGrid.Columns>
</DataGrid>`,
        kotlin: `// En este curso Kotlin trabaja ficheros UTF-8 y APIs con corrutinas
File("ventas.csv").useLines { seq ->
    seq.drop(1).forEach { println(it) }
}`,
        vb: `Using conn As New SqliteConnection("Data Source=biblioteca.db")
    conn.Open()
    Using cmd = conn.CreateCommand()
        cmd.CommandText = "SELECT titulo FROM libros WHERE paginas >= @min"
        cmd.Parameters.AddWithValue("@min", 300)
    End Using
End Using`,
        al: `Cust.SetRange("City", 'Madrid');
Cust.SetFilter("Credit Limit", '>=%1', 10000);
if Cust.FindSet() then
    repeat
        Message(Cust."Name");
    until Cust.Next() = 0;`,
        sql: `SELECT titulo, autor, paginas
FROM libros
WHERE paginas >= 300
ORDER BY paginas DESC;`,
      },
    },
    {
      id: "http",
      title: "Petición HTTP GET y JSON",
      note: "Todos los cursos (excepto XAML puro) pueden atacar `http://127.0.0.1:8765/api/mock/libros` en tiempo real.",
      code: {
        python: `import json, urllib.request
with urllib.request.urlopen("http://127.0.0.1:8765/api/mock/libros") as r:
    datos = json.loads(r.read().decode("utf-8"))`,
        csharp: `using var http = new HttpClient();
var json = await http.GetStringAsync("http://127.0.0.1:8765/api/mock/libros");
var libros = JsonSerializer.Deserialize<List<Libro>>(json, opts);`,
        wpf: `// Carga asíncrona desde ViewModel sin congelar la UI
var json = await _http.GetStringAsync(url);
foreach (var item in datos)
    Libros.Add(item); // ObservableCollection notifica al DataGrid`,
        kotlin: `val req = HttpRequest.newBuilder(
    URI.create("http://127.0.0.1:8765/api/mock/libros")
).GET().build()
val resp = HttpClient.newHttpClient()
    .send(req, HttpResponse.BodyHandlers.ofString())`,
        vb: `Using http As New HttpClient()
    Dim json = Await http.GetStringAsync("http://127.0.0.1:8765/api/mock/libros")
    Dim libros = JsonSerializer.Deserialize(Of List(Of Libro))(json, opts)
End Using`,
        al: `Client.Get('http://127.0.0.1:8765/api/mock/libros', Resp);
if Resp.IsSuccessStatusCode() then begin
    Resp.Content().ReadAs(Body);
    JArr.ReadFrom(Body); // Base 0 en JsonArray
end;`,
        sql: `-- SQLite 3.38+ incluye funciones JSON nativas (json_extract / json_each)
SELECT
    json_extract(value, '$.titulo') AS titulo,
    json_extract(value, '$.paginas') AS paginas
FROM json_each('[{"titulo":"Clean Code","paginas":464}]');`,
      },
    },
  ],

  sqlPresets: [
    {
      label: "Ver libros",
      sql: "SELECT id, titulo, autor, categoria, paginas, disponible\nFROM libros\nORDER BY paginas DESC;",
    },
    {
      label: "JOIN clientes + pedidos",
      sql: "SELECT c.nombre, c.ciudad, COUNT(p.id) AS num_pedidos, ROUND(SUM(p.total), 2) AS gasto_total\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id AND p.pagado = 1\nGROUP BY c.id\nORDER BY gasto_total DESC;",
    },
    {
      label: "Libros por categoría",
      sql: "SELECT categoria, COUNT(*) AS total, ROUND(AVG(paginas), 0) AS media_pags\nFROM libros\nGROUP BY categoria\nORDER BY total DESC;",
    },
    {
      label: "Customer BC activos",
      sql: 'SELECT "No.", "Name", "City", "Credit Limit"\nFROM "Customer"\nWHERE "Blocked" = 0 AND "Credit Limit" >= 10000\nORDER BY "Credit Limit" DESC;',
    },
    {
      label: "Insertar libro",
      sql: "INSERT INTO libros (id, titulo, autor, categoria, paginas, disponible)\nVALUES (6, 'Kotlin en Acción', 'Roman Elizarov', 'kotlin', 540, 1);",
    },
  ],

  restPresets: [
    { label: "GET libros", method: "GET", url: "/api/mock/libros", body: "" },
    { label: "GET disponibles", method: "GET", url: "/api/mock/libros?disponible=true", body: "" },
    { label: "GET clima Málaga", method: "GET", url: "/api/mock/clima?ciudad=Málaga", body: "" },
    { label: "GET 404 prueba", method: "GET", url: "/api/mock/clima?ciudad=Atlantis", body: "" },
    { label: "GET notas", method: "GET", url: "/api/mock/notas", body: "" },
    {
      label: "POST nueva nota",
      method: "POST",
      url: "/api/mock/notas",
      body: '{\n  "titulo": "Apunte rápido",\n  "texto": "Enviado desde el cliente REST integrado"\n}',
    },
  ],

  buildRestSnippet(langId, method, pathOrUrl, bodyText) {
    const fullUrl = pathOrUrl.startsWith("http")
      ? pathOrUrl
      : `http://127.0.0.1:8765${pathOrUrl.startsWith("/") ? "" : "/"}${pathOrUrl}`;
    const m = method.toUpperCase();
    const safeBody = (bodyText || '{"titulo":"Prueba","texto":"Hola"}').trim();
    if (langId === "python") {
      if (m === "POST") {
        return `import json, urllib.request\ndata = json.dumps(${safeBody}).encode("utf-8")\nreq = urllib.request.Request("${fullUrl}", data=data, headers={"Content-Type": "application/json"}, method="POST")\nwith urllib.request.urlopen(req) as r:\n    print(r.status, r.read().decode("utf-8"))`;
      }
      return `import urllib.request\nwith urllib.request.urlopen("${fullUrl}") as r:\n    print(r.status, r.read().decode("utf-8"))`;
    }
    if (langId === "csharp" || langId === "wpf") {
      if (m === "POST") {
        const esc = safeBody.replace(/"/g, '""');
        return `using var http = new HttpClient();\nvar content = new StringContent(@"${esc}", Encoding.UTF8, "application/json");\nvar resp = await http.PostAsync("${fullUrl}", content);\nConsole.WriteLine($"{(int)resp.StatusCode}: {await resp.Content.ReadAsStringAsync()}");`;
      }
      return `using var http = new HttpClient();\nvar resp = await http.GetAsync("${fullUrl}");\nConsole.WriteLine($"{(int)resp.StatusCode}: {await resp.Content.ReadAsStringAsync()}");`;
    }
    if (langId === "kotlin") {
      if (m === "POST") {
        return `val req = HttpRequest.newBuilder(URI.create("${fullUrl}"))\n    .header("Content-Type", "application/json")\n    .POST(HttpRequest.BodyPublishers.ofString("""${safeBody}"""))\n    .build()\nval resp = HttpClient.newHttpClient().send(req, HttpResponse.BodyHandlers.ofString())\nprintln("\${resp.statusCode()}: \${resp.body()}")`;
      }
      return `val req = HttpRequest.newBuilder(URI.create("${fullUrl}")).GET().build()\nval resp = HttpClient.newHttpClient().send(req, HttpResponse.BodyHandlers.ofString())\nprintln("\${resp.statusCode()}: \${resp.body()}")`;
    }
    if (langId === "vb") {
      if (m === "POST") {
        const esc = safeBody.replace(/"/g, '""').replace(/\r?\n/g, " ");
        return `Using http As New HttpClient()\n    Dim content As New StringContent("${esc}", Encoding.UTF8, "application/json")\n    Dim resp = http.PostAsync("${fullUrl}", content).Result\n    Console.WriteLine($"{CInt(resp.StatusCode)}: {resp.Content.ReadAsStringAsync().Result}")\nEnd Using`;
      }
      return `Using http As New HttpClient()\n    Dim resp = http.GetAsync("${fullUrl}").Result\n    Console.WriteLine($"{CInt(resp.StatusCode)}: {resp.Content.ReadAsStringAsync().Result}")\nEnd Using`;
    }
    if (langId === "al") {
      if (m === "POST") {
        const esc = safeBody.replace(/'/g, "''").replace(/\r?\n/g, " ");
        return `var\n    Client: HttpClient;\n    Content: HttpContent;\n    Resp: HttpResponseMessage;\n    Body: Text;\nbegin\n    Content.WriteFrom('${esc}');\n    Client.Post('${fullUrl}', Content, Resp);\n    Resp.Content().ReadAs(Body);\n    Message('HTTP %1: %2', Resp.HttpStatusCode(), Body);\nend;`;
      }
      return `var\n    Client: HttpClient;\n    Resp: HttpResponseMessage;\n    Body: Text;\nbegin\n    Client.Get('${fullUrl}', Resp);\n    Resp.Content().ReadAs(Body);\n    Message('HTTP %1: %2', Resp.HttpStatusCode(), Body);\nend;`;
    }
    return fullUrl;
  },

  completions: {
    python: [
      { label: "print", kind: "fn", insert: "print($0)", detail: "Imprime valores por consola" },
      { label: "open", kind: "fn", insert: 'open($0, "r", encoding="utf-8")', detail: "Abre un fichero en texto/binario" },
      { label: "ord", kind: "fn", insert: "ord($0)", detail: "Código Unicode de un carácter" },
      { label: "oct", kind: "fn", insert: "oct($0)", detail: "Convierte entero a octal" },
      { label: "object", kind: "type", insert: "object", detail: "Clase base de todos los objetos" },
      { label: "or", kind: "kw", insert: "or ", detail: "Operador lógico O" },
      { label: "len", kind: "fn", insert: "len($0)", detail: "Longitud de cadena, lista o dict" },
      { label: "range", kind: "fn", insert: "range($0)", detail: "Secuencia entera range(inicio, fin, paso)" },
      { label: "enumerate", kind: "fn", insert: "enumerate($0, start=1)", detail: "Itera devolviendo (índice, valor)" },
      { label: "zip", kind: "fn", insert: "zip($0)", detail: "Empareja varios iterables" },
      { label: "sorted", kind: "fn", insert: "sorted($0)", detail: "Devuelve lista ordenada sin mutar" },
      { label: "reversed", kind: "fn", insert: "reversed($0)", detail: "Iterador en orden inverso" },
      { label: "sum", kind: "fn", insert: "sum($0)", detail: "Suma los elementos de un iterable" },
      { label: "min", kind: "fn", insert: "min($0)", detail: "Valor mínimo" },
      { label: "max", kind: "fn", insert: "max($0)", detail: "Valor máximo" },
      { label: "round", kind: "fn", insert: "round($0, 2)", detail: "Redondea un número decimal" },
      { label: "abs", kind: "fn", insert: "abs($0)", detail: "Valor absoluto" },
      { label: "any", kind: "fn", insert: "any($0)", detail: "True si algún elemento es verdadero" },
      { label: "all", kind: "fn", insert: "all($0)", detail: "True si todos son verdaderos" },
      { label: "isinstance", kind: "fn", insert: "isinstance($0, )", detail: "Comprueba el tipo de un objeto" },
      { label: "type", kind: "fn", insert: "type($0)", detail: "Devuelve el tipo del objeto" },
      { label: "input", kind: "fn", insert: "input($0)", detail: "Lee una línea desde entrada estándar" },
      { label: "int", kind: "type", insert: "int($0)", detail: "Convierte a entero" },
      { label: "float", kind: "type", insert: "float($0)", detail: "Convierte a decimal flotante" },
      { label: "str", kind: "type", insert: "str($0)", detail: "Convierte a cadena de texto" },
      { label: "bool", kind: "type", insert: "bool($0)", detail: "Convierte a booleano" },
      { label: "list", kind: "type", insert: "list($0)", detail: "Crea o convierte a lista" },
      { label: "dict", kind: "type", insert: "dict($0)", detail: "Crea un diccionario" },
      { label: "set", kind: "type", insert: "set($0)", detail: "Crea un conjunto sin duplicados" },
      { label: "tuple", kind: "type", insert: "tuple($0)", detail: "Crea una tupla inmutable" },
      { label: "map", kind: "fn", insert: "map($0)", detail: "Aplica función a cada elemento" },
      { label: "filter", kind: "fn", insert: "filter($0)", detail: "Filtra elementos por predicado" },
      { label: "chr", kind: "fn", insert: "chr($0)", detail: "Carácter desde código Unicode" },
      { label: "pow", kind: "fn", insert: "pow($0)", detail: "Potencia base**exp" },
      { label: "divmod", kind: "fn", insert: "divmod($0)", detail: "Devuelve (cociente, resto)" },
      { label: "hasattr", kind: "fn", insert: "hasattr($0)", detail: "Comprueba si existe un atributo" },
      { label: "getattr", kind: "fn", insert: "getattr($0)", detail: "Obtiene atributo por nombre" },
      { label: "strip", kind: "fn", insert: "strip($0)", detail: "Elimina espacios en los bordes" },
      { label: "split", kind: "fn", insert: "split($0)", detail: "Divide texto en lista" },
      { label: "join", kind: "fn", insert: "join($0)", detail: "Une elementos con separador" },
      { label: "replace", kind: "fn", insert: "replace($0)", detail: "Reemplaza subcadenas" },
      { label: "lower", kind: "fn", insert: "lower()", detail: "Convierte a minúsculas" },
      { label: "upper", kind: "fn", insert: "upper()", detail: "Convierte a mayúsculas" },
      { label: "startswith", kind: "fn", insert: "startswith($0)", detail: "Comprueba prefijo de texto" },
      { label: "endswith", kind: "fn", insert: "endswith($0)", detail: "Comprueba sufijo de texto" },
      { label: "append", kind: "fn", insert: "append($0)", detail: "Añade un elemento al final de la lista" },
      { label: "extend", kind: "fn", insert: "extend($0)", detail: "Añade varios elementos a la lista" },
      { label: "pop", kind: "fn", insert: "pop($0)", detail: "Extrae y devuelve elemento" },
      { label: "items", kind: "fn", insert: "items()", detail: "Pares (clave, valor) del dict" },
      { label: "keys", kind: "fn", insert: "keys()", detail: "Claves del dict" },
      { label: "values", kind: "fn", insert: "values()", detail: "Valores del dict" },
      { label: "get", kind: "fn", insert: "get($0)", detail: "Obtiene valor con defecto opcional" },
      { label: "update", kind: "fn", insert: "update($0)", detail: "Actualiza claves de un dict" },
      { label: "json.loads", kind: "fn", insert: "json.loads($0)", detail: "Parsea texto JSON a dict/list" },
      { label: "json.dumps", kind: "fn", insert: "json.dumps($0, ensure_ascii=False, indent=2)", detail: "Serializa objeto a texto JSON" },
      { label: "csv.DictReader", kind: "fn", insert: "csv.DictReader($0)", detail: "Lee CSV como diccionarios por fila" },
      { label: "csv.writer", kind: "fn", insert: "csv.writer($0)", detail: "Escribe filas en formato CSV" },
      { label: "sqlite3.connect", kind: "fn", insert: "sqlite3.connect($0)", detail: "Abre conexión SQLite" },
      { label: "urllib.request.urlopen", kind: "fn", insert: "urllib.request.urlopen($0)", detail: "Realiza petición HTTP" },
      { label: "def", kind: "kw", insert: "def $0():\n    ", detail: "Define una función" },
      { label: "class", kind: "kw", insert: "class $0:\n    ", detail: "Define una clase" },
      { label: "return", kind: "kw", insert: "return ", detail: "Devuelve resultado de función" },
      { label: "import", kind: "kw", insert: "import ", detail: "Importa un módulo" },
      { label: "from", kind: "kw", insert: "from ", detail: "Importa símbolos concretos" },
      { label: "with", kind: "kw", insert: "with $0 as f:\n    ", detail: "Gestor de contexto seguro" },
      { label: "try", kind: "kw", insert: "try:\n    $0\nexcept Exception as e:\n    ", detail: "Manejo de excepciones" },
      { label: "except", kind: "kw", insert: "except ", detail: "Captura una excepción" },
      { label: "finally", kind: "kw", insert: "finally:\n    ", detail: "Se ejecuta siempre al salir del try" },
      { label: "raise", kind: "kw", insert: "raise ValueError($0)", detail: "Lanza una excepción" },
      { label: "for", kind: "kw", insert: "for $0 in :\n    ", detail: "Bucle sobre iterable" },
      { label: "while", kind: "kw", insert: "while $0:\n    ", detail: "Bucle condicional" },
      { label: "elif", kind: "kw", insert: "elif $0:\n    ", detail: "Rama condicional alternativa" },
      { label: "else", kind: "kw", insert: "else:\n    ", detail: "Rama por defecto" },
      { label: "lambda", kind: "kw", insert: "lambda $0: ", detail: "Función anónima en línea" },
      { label: "True", kind: "kw", insert: "True", detail: "Constante booleana verdadera" },
      { label: "False", kind: "kw", insert: "False", detail: "Constante booleana falsa" },
      { label: "None", kind: "kw", insert: "None", detail: "Ausencia de valor" },
      { label: "title", kind: "fn", insert: "title()", detail: "Primera letra de cada palabra en mayúscula" },
      { label: "capitalize", kind: "fn", insert: "capitalize()", detail: "Primera letra en mayúscula" },
      { label: "find", kind: "fn", insert: "find($0)", detail: "Índice de subcadena o -1 si no existe" },
      { label: "index", kind: "fn", insert: "index($0)", detail: "Índice de elemento/subcadena (lanza ValueError)" },
      { label: "count", kind: "fn", insert: "count($0)", detail: "Cuenta cuántas veces aparece un valor" },
      { label: "lstrip", kind: "fn", insert: "lstrip($0)", detail: "Quita espacios/caracteres a la izquierda" },
      { label: "rstrip", kind: "fn", insert: "rstrip($0)", detail: "Quita espacios/caracteres a la derecha" },
      { label: "splitlines", kind: "fn", insert: "splitlines()", detail: "Divide texto por saltos de línea" },
      { label: "isdigit", kind: "fn", insert: "isdigit()", detail: "True si todos los caracteres son dígitos" },
      { label: "isalpha", kind: "fn", insert: "isalpha()", detail: "True si todos son letras" },
      { label: "isalnum", kind: "fn", insert: "isalnum()", detail: "True si son letras o números" },
      { label: "islower", kind: "fn", insert: "islower()", detail: "True si está todo en minúsculas" },
      { label: "isupper", kind: "fn", insert: "isupper()", detail: "True si está todo en mayúsculas" },
      { label: "zfill", kind: "fn", insert: "zfill($0)", detail: "Rellena con ceros a la izquierda" },
      { label: "removeprefix", kind: "fn", insert: "removeprefix($0)", detail: "Quita prefijo si existe (Python 3.9+)" },
      { label: "removesuffix", kind: "fn", insert: "removesuffix($0)", detail: "Quita sufijo si existe (Python 3.9+)" },
      { label: "insert", kind: "fn", insert: "insert($0, )", detail: "Inserta elemento en índice de lista" },
      { label: "remove", kind: "fn", insert: "remove($0)", detail: "Elimina primera aparición en lista/set" },
      { label: "clear", kind: "fn", insert: "clear()", detail: "Vacía lista, set o diccionario" },
      { label: "copy", kind: "fn", insert: "copy()", detail: "Copia superficial de colección" },
      { label: "sort", kind: "fn", insert: "sort($0)", detail: "Ordena la lista in-place" },
      { label: "reverse", kind: "fn", insert: "reverse()", detail: "Invierte la lista in-place" },
      { label: "add", kind: "fn", insert: "add($0)", detail: "Añade elemento a un set" },
      { label: "discard", kind: "fn", insert: "discard($0)", detail: "Elimina de un set sin error si no existe" },
      { label: "union", kind: "fn", insert: "union($0)", detail: "Unión de conjuntos" },
      { label: "intersection", kind: "fn", insert: "intersection($0)", detail: "Intersección de conjuntos" },
      { label: "difference", kind: "fn", insert: "difference($0)", detail: "Diferencia de conjuntos" },
      { label: "setdefault", kind: "fn", insert: "setdefault($0, )", detail: "Obtiene clave o la inicializa si falta" },
      { label: "id", kind: "fn", insert: "id($0)", detail: "Identificador único de objeto en memoria" },
      { label: "hash", kind: "fn", insert: "hash($0)", detail: "Valor hash de objeto inmutable" },
      { label: "hex", kind: "fn", insert: "hex($0)", detail: "Convierte entero a hexadecimal" },
      { label: "bin", kind: "fn", insert: "bin($0)", detail: "Convierte entero a binario" },
      { label: "next", kind: "fn", insert: "next($0, None)", detail: "Siguiente elemento de un iterador" },
      { label: "iter", kind: "fn", insert: "iter($0)", detail: "Crea iterador sobre colección" },
      { label: "callable", kind: "fn", insert: "callable($0)", detail: "True si el objeto puede invocarse" },
      { label: "dir", kind: "fn", insert: "dir($0)", detail: "Lista atributos y métodos de un objeto" },
      { label: "repr", kind: "fn", insert: "repr($0)", detail: "Representación técnica de un objeto" },
      { label: "super", kind: "fn", insert: "super().$0", detail: "Accede a métodos de la clase padre" },
      { label: "property", kind: "prop", insert: "@property\ndef $0(self):\n    return ", detail: "Decorador de propiedad calculada" },
      { label: "dataclass", kind: "prop", insert: "@dataclass\nclass $0:\n    ", detail: "Decorador para clases de datos" },
      { label: "re.search", kind: "fn", insert: 're.search(r"$0", )', detail: "Busca patrón regex en texto" },
      { label: "re.findall", kind: "fn", insert: 're.findall(r"$0", )', detail: "Devuelve todas las coincidencias regex" },
      { label: "re.sub", kind: "fn", insert: 're.sub(r"$0", "", )', detail: "Sustituye coincidencias regex" },
      { label: "math.sqrt", kind: "fn", insert: "math.sqrt($0)", detail: "Raíz cuadrada" },
      { label: "math.floor", kind: "fn", insert: "math.floor($0)", detail: "Redondeo hacia abajo" },
      { label: "math.ceil", kind: "fn", insert: "math.ceil($0)", detail: "Redondeo hacia arriba" },
      { label: "datetime.now", kind: "fn", insert: "datetime.now()", detail: "Fecha y hora actual" },
      { label: "Path", kind: "type", insert: "Path($0)", detail: "Ruta multiplataforma (pathlib)" },
      { label: "Counter", kind: "type", insert: "Counter($0)", detail: "Contador de frecuencias (collections)" },
      { label: "defaultdict", kind: "type", insert: "defaultdict($0)", detail: "Diccionario con fábrica por defecto" },
      { label: "json.load", kind: "fn", insert: "json.load($0)", detail: "Lee JSON desde archivo abierto" },
      { label: "json.dump", kind: "fn", insert: "json.dump($0, f, ensure_ascii=False, indent=2)", detail: "Escribe JSON en archivo abierto" },
      { label: "csv.reader", kind: "fn", insert: "csv.reader($0)", detail: "Lee CSV fila por fila como listas" },
      { label: "csv.DictWriter", kind: "fn", insert: "csv.DictWriter($0, fieldnames=[])", detail: "Escribe diccionarios como filas CSV" },
      { label: "ValueError", kind: "type", insert: "ValueError($0)", detail: "Excepción por valor inválido" },
      { label: "TypeError", kind: "type", insert: "TypeError($0)", detail: "Excepción por tipo incompatible" },
      { label: "KeyError", kind: "type", insert: "KeyError($0)", detail: "Clave inexistente en diccionario" },
      { label: "FileNotFoundError", kind: "type", insert: "FileNotFoundError", detail: "Archivo no encontrado" },
      { label: "ifmain", kind: "snip", insert: 'if __name__ == "__main__":\n    $0', detail: "Punto de entrada principal de script" },
      { label: "isdigit", kind: "fn", insert: "isdigit()", detail: "True si todos los caracteres son dígitos" },
      { label: "isalpha", kind: "fn", insert: "isalpha()", detail: "True si todos los caracteres son letras" },
      { label: "isupper", kind: "fn", insert: "isupper()", detail: "True si todo el texto está en mayúsculas" },
      { label: "islower", kind: "fn", insert: "islower()", detail: "True si todo el texto está en minúsculas" },
      { label: "title", kind: "fn", insert: "title()", detail: "Pone en mayúscula la inicial de cada palabra" },
      { label: "capitalize", kind: "fn", insert: "capitalize()", detail: "Primera letra en mayúscula y resto en minúsculas" },
      { label: "find", kind: "fn", insert: "find($0)", detail: "Índice de subcadena o -1 si no existe" },
      { label: "count", kind: "fn", insert: "count($0)", detail: "Cuenta cuántas veces aparece un elemento/texto" },
      { label: "lstrip", kind: "fn", insert: "lstrip($0)", detail: "Quita espacios o caracteres a la izquierda" },
      { label: "rstrip", kind: "fn", insert: "rstrip($0)", detail: "Quita espacios o caracteres a la derecha" },
      { label: "splitlines", kind: "fn", insert: "splitlines()", detail: "Divide texto por saltos de línea" },
      { label: "encode", kind: "fn", insert: 'encode("utf-8")', detail: "Convierte str a bytes UTF-8" },
      { label: "decode", kind: "fn", insert: 'decode("utf-8")', detail: "Convierte bytes a str UTF-8" },
      { label: "insert", kind: "fn", insert: "insert($0, )", detail: "Inserta elemento en un índice de la lista" },
      { label: "remove", kind: "fn", insert: "remove($0)", detail: "Elimina primera aparición de un elemento" },
      { label: "clear", kind: "fn", insert: "clear()", detail: "Vacía lista, dict o set" },
      { label: "index", kind: "fn", insert: "index($0)", detail: "Devuelve posición del elemento en la lista" },
      { label: "sort", kind: "fn", insert: "sort($0)", detail: "Ordena la lista en sitio (mutándola)" },
      { label: "copy", kind: "fn", insert: "copy()", detail: "Devuelve una copia superficial" },
      { label: "add", kind: "fn", insert: "add($0)", detail: "Añade un elemento a un set" },
      { label: "discard", kind: "fn", insert: "discard($0)", detail: "Elimina de un set sin lanzar error si falta" },
      { label: "setdefault", kind: "fn", insert: "setdefault($0, )", detail: "Obtiene clave o la crea con valor por defecto" },
      { label: "read", kind: "fn", insert: "read()", detail: "Lee todo el contenido del archivo abierto" },
      { label: "readline", kind: "fn", insert: "readline()", detail: "Lee una línea del archivo abierto" },
      { label: "readlines", kind: "fn", insert: "readlines()", detail: "Devuelve lista con todas las líneas del archivo" },
      { label: "write", kind: "fn", insert: "write($0)", detail: "Escribe texto en un archivo abierto" },
      { label: "writelines", kind: "fn", insert: "writelines($0)", detail: "Escribe una secuencia de cadenas en archivo" },
      { label: "urllib.parse.urlencode", kind: "fn", insert: "urllib.parse.urlencode($0)", detail: "Codifica dict como parámetros ?a=1&b=2" },
      { label: "urllib.request.Request", kind: "fn", insert: 'urllib.request.Request($0, data=, headers={"Content-Type": "application/json"}, method="POST")', detail: "Construye petición HTTP con cabeceras y método" },
      { label: "urllib.error.HTTPError", kind: "type", insert: "urllib.error.HTTPError", detail: "Excepción de respuesta HTTP 4xx/5xx" },
      { label: "def __init__", kind: "snip", insert: "def __init__(self, $0):\n    ", detail: "Constructor de clase en Python" },
      { label: "listcomp", kind: "snip", insert: "[$0 for x in ]", detail: "Comprensión de lista" },
      { label: "dictcomp", kind: "snip", insert: "{$0: v for k, v in }", detail: "Comprensión de diccionario" },
      { label: "with open", kind: "snip", insert: 'with open("$0", "r", encoding="utf-8") as f:\n    ', detail: "Abre y cierra archivo de forma segura" },
      { label: "dataclass", kind: "kw", insert: "@dataclass\nclass $0:\n    ", detail: "Decorador de clase de datos (dataclasses)" },
      { label: "isalnum", kind: "fn", member: true, insert: "isalnum()", detail: "True si todos los caracteres son letras o dígitos" },
      { label: "isspace", kind: "fn", member: true, insert: "isspace()", detail: "True si solo contiene espacios en blanco" },
      { label: "isnumeric", kind: "fn", member: true, insert: "isnumeric()", detail: "True si todos los caracteres son numéricos" },
      { label: "swapcase", kind: "fn", member: true, insert: "swapcase()", detail: "Invierte mayúsculas y minúsculas" },
      { label: "zfill", kind: "fn", member: true, insert: "zfill($0)", detail: "Rellena con ceros a la izquierda hasta N dígitos" },
      { label: "center", kind: "fn", member: true, insert: "center($0)", detail: "Centra el texto en un ancho fijo" },
      { label: "ljust", kind: "fn", member: true, insert: "ljust($0)", detail: "Alinea a la izquierda rellenando hasta ancho N" },
      { label: "rjust", kind: "fn", member: true, insert: "rjust($0)", detail: "Alinea a la derecha rellenando hasta ancho N" },
      { label: "rfind", kind: "fn", member: true, insert: "rfind($0)", detail: "Última posición de subcadena o -1" },
      { label: "rsplit", kind: "fn", member: true, insert: "rsplit($0)", detail: "Divide texto empezando desde la derecha" },
      { label: "removeprefix", kind: "fn", member: true, insert: 'removeprefix("$0")', detail: "Quita un prefijo si el texto empieza por él" },
      { label: "removesuffix", kind: "fn", member: true, insert: 'removesuffix("$0")', detail: "Quita un sufijo si el texto termina en él" },
      { label: "partition", kind: "fn", member: true, insert: 'partition("$0")', detail: "Divide en tupla (antes, separador, después)" },
      { label: "reverse", kind: "fn", member: true, insert: "reverse()", detail: "Invierte la lista en sitio (mutándola)" },
      { label: "union", kind: "fn", member: true, insert: "union($0)", detail: "Unión de conjuntos (set)" },
      { label: "intersection", kind: "fn", member: true, insert: "intersection($0)", detail: "Intersección de conjuntos (set)" },
      { label: "difference", kind: "fn", member: true, insert: "difference($0)", detail: "Diferencia entre conjuntos (set)" },
      { label: "issubset", kind: "fn", member: true, insert: "issubset($0)", detail: "True si todos los elementos están en otro set" },
      { label: "issuperset", kind: "fn", member: true, insert: "issuperset($0)", detail: "True si contiene todos los elementos de otro set" },
      { label: "popitem", kind: "fn", member: true, insert: "popitem()", detail: "Extrae el último par (clave, valor) del dict" },
      { label: "format", kind: "fn", member: true, insert: "format($0)", detail: "Formatea marcadores {} en un texto" },
      { label: "re.findall", kind: "fn", insert: 're.findall(r"$0", )', detail: "Devuelve todas las coincidencias de regex" },
      { label: "re.search", kind: "fn", insert: 're.search(r"$0", )', detail: "Busca la primera coincidencia de regex" },
      { label: "re.sub", kind: "fn", insert: 're.sub(r"$0", "", )', detail: "Sustituye coincidencias de regex" },
      { label: "math.pow", kind: "fn", insert: "math.pow($0, )", detail: "Potencia en punto flotante" },
      { label: "math.isnan", kind: "fn", insert: "math.isnan($0)", detail: "Comprueba si un float es NaN" },
      { label: "itertools.chain", kind: "fn", insert: "itertools.chain($0)", detail: "Encadena varios iterables sin copiar" },
    ],

    csharp: [
      { label: "Console.WriteLine", kind: "fn", insert: "Console.WriteLine($0);", detail: "Imprime línea en consola" },
      { label: "Console.Write", kind: "fn", insert: "Console.Write($0);", detail: "Imprime sin salto de línea" },
      { label: "OrderBy", kind: "fn", insert: "OrderBy(x => $0)", detail: "LINQ: orden ascendente" },
      { label: "OrderByDescending", kind: "fn", insert: "OrderByDescending(x => $0)", detail: "LINQ: orden descendente" },
      { label: "override", kind: "kw", insert: "override ", detail: "Sobrescribe método virtual/abstracto" },
      { label: "out", kind: "kw", insert: "out ", detail: "Parámetro de salida (ej. TryParse)" },
      { label: "object", kind: "type", insert: "object", detail: "Tipo base en .NET" },
      { label: "Where", kind: "fn", insert: "Where(x => $0)", detail: "LINQ: filtra secuencia" },
      { label: "Select", kind: "fn", insert: "Select(x => $0)", detail: "LINQ: proyecta cada elemento" },
      { label: "GroupBy", kind: "fn", insert: "GroupBy(x => $0)", detail: "LINQ: agrupa por clave" },
      { label: "FirstOrDefault", kind: "fn", insert: "FirstOrDefault($0)", detail: "LINQ: primer elemento o null" },
      { label: "Any", kind: "fn", insert: "Any($0)", detail: "LINQ: comprueba si existe algún elemento" },
      { label: "All", kind: "fn", insert: "All(x => $0)", detail: "LINQ: comprueba condición en todos" },
      { label: "Count", kind: "fn", insert: "Count($0)", detail: "LINQ: cuenta elementos" },
      { label: "Sum", kind: "fn", insert: "Sum(x => $0)", detail: "LINQ: suma numérica" },
      { label: "Average", kind: "fn", insert: "Average(x => $0)", detail: "LINQ: media aritmética" },
      { label: "ToList", kind: "fn", insert: "ToList()", detail: "Materializa secuencia en List<T>" },
      { label: "ToDictionary", kind: "fn", insert: "ToDictionary(x => $0)", detail: "Convierte secuencia en Dictionary" },
      { label: "File.ReadAllText", kind: "fn", insert: "File.ReadAllText($0)", detail: "Lee todo el texto de un fichero" },
      { label: "File.ReadAllLines", kind: "fn", insert: "File.ReadAllLines($0)", detail: "Lee todas las líneas de un fichero" },
      { label: "File.WriteAllText", kind: "fn", insert: "File.WriteAllText($0, )", detail: "Escribe texto UTF-8 en fichero" },
      { label: "StreamReader", kind: "type", insert: "StreamReader($0)", detail: "Lector de flujos de texto" },
      { label: "StreamWriter", kind: "type", insert: "StreamWriter($0)", detail: "Escritor de flujos de texto" },
      { label: "JsonSerializer.Deserialize", kind: "fn", insert: "JsonSerializer.Deserialize<$0>()", detail: "Deserializa JSON a objeto .NET" },
      { label: "JsonSerializer.Serialize", kind: "fn", insert: "JsonSerializer.Serialize($0)", detail: "Serializa objeto .NET a JSON" },
      { label: "XDocument.Load", kind: "fn", insert: "XDocument.Load($0)", detail: "Carga documento XML con LINQ to XML" },
      { label: "SqliteConnection", kind: "type", insert: 'SqliteConnection("Data Source=$0")', detail: "Conexión ADO.NET a SQLite" },
      { label: "SqliteCommand", kind: "type", insert: "SqliteCommand", detail: "Comando SQL parametrizado" },
      { label: "HttpClient", kind: "type", insert: "HttpClient()", detail: "Cliente HTTP asíncrono" },
      { label: "StringBuilder", kind: "type", insert: "StringBuilder()", detail: "Constructor eficiente de cadenas" },
      { label: "List", kind: "type", insert: "List<$0>", detail: "Lista genérica dinámica" },
      { label: "Dictionary", kind: "type", insert: "Dictionary<$0, >", detail: "Mapa clave-valor genérico" },
      { label: "Math.Round", kind: "fn", insert: "Math.Round($0, 2, MidpointRounding.AwayFromZero)", detail: "Redondeo numérico preciso" },
      { label: "string.IsNullOrWhiteSpace", kind: "fn", insert: "string.IsNullOrWhiteSpace($0)", detail: "Comprueba cadena nula o vacía" },
      { label: "decimal.TryParse", kind: "fn", insert: "decimal.TryParse($0, NumberStyles.Number, CultureInfo.InvariantCulture, out var val)", detail: "Parseo seguro de decimal" },
      { label: "int.TryParse", kind: "fn", insert: "int.TryParse($0, out var n)", detail: "Parseo seguro de entero" },
      { label: "CultureInfo.InvariantCulture", kind: "prop", insert: "CultureInfo.InvariantCulture", detail: "Cultura invariante (punto decimal)" },
      { label: "StringComparison.OrdinalIgnoreCase", kind: "prop", insert: "StringComparison.OrdinalIgnoreCase", detail: "Comparación sin distinguir mayúsculas" },
      { label: "using", kind: "kw", insert: "using ", detail: "Importa namespace o libera IDisposable" },
      { label: "public", kind: "kw", insert: "public ", detail: "Modificador de acceso público" },
      { label: "private", kind: "kw", insert: "private ", detail: "Modificador de acceso privado" },
      { label: "static", kind: "kw", insert: "static ", detail: "Miembro estático de clase" },
      { label: "async", kind: "kw", insert: "async ", detail: "Marca método asíncrono" },
      { label: "await", kind: "kw", insert: "await ", detail: "Espera una Task sin bloquear" },
      { label: "record", kind: "kw", insert: "record $0();", detail: "Tipo de datos inmutable con igualdad por valor" },
      { label: "class", kind: "kw", insert: "class $0\n{\n    \n}", detail: "Declara una clase" },
      { label: "interface", kind: "kw", insert: "interface I$0\n{\n    \n}", detail: "Declara una interfaz" },
      { label: "foreach", kind: "kw", insert: "foreach (var item in $0)\n{\n    \n}", detail: "Recorre una colección" },
      { label: "return", kind: "kw", insert: "return ", detail: "Devuelve resultado" },
      { label: "decimal", kind: "type", insert: "decimal ", detail: "Decimal de alta precisión financiera" },
      { label: "string", kind: "type", insert: "string ", detail: "Cadena de texto UTF-16" },
      { label: "var", kind: "kw", insert: "var ", detail: "Inferencia de tipo local" },
      { label: "Distinct", kind: "fn", insert: "Distinct()", detail: "LINQ: elimina duplicados" },
      { label: "Take", kind: "fn", insert: "Take($0)", detail: "LINQ: toma los primeros N elementos" },
      { label: "Skip", kind: "fn", insert: "Skip($0)", detail: "LINQ: salta los primeros N elementos" },
      { label: "SelectMany", kind: "fn", insert: "SelectMany(x => $0)", detail: "LINQ: aplana subcolecciones" },
      { label: "ThenBy", kind: "fn", insert: "ThenBy(x => $0)", detail: "LINQ: criterio secundario de orden" },
      { label: "ThenByDescending", kind: "fn", insert: "ThenByDescending(x => $0)", detail: "LINQ: criterio secundario descendente" },
      { label: "LastOrDefault", kind: "fn", insert: "LastOrDefault($0)", detail: "LINQ: último elemento o null" },
      { label: "SingleOrDefault", kind: "fn", insert: "SingleOrDefault($0)", detail: "LINQ: único elemento o null" },
      { label: "Max", kind: "fn", insert: "Max($0)", detail: "LINQ: valor máximo" },
      { label: "Min", kind: "fn", insert: "Min($0)", detail: "LINQ: valor mínimo" },
      { label: "MaxBy", kind: "fn", insert: "MaxBy(x => $0)", detail: "LINQ: elemento con valor máximo" },
      { label: "MinBy", kind: "fn", insert: "MinBy(x => $0)", detail: "LINQ: elemento con valor mínimo" },
      { label: "Contains", kind: "fn", insert: "Contains($0)", detail: "Comprueba si contiene elemento/texto" },
      { label: "StartsWith", kind: "fn", insert: "StartsWith($0)", detail: "Comprueba prefijo de cadena" },
      { label: "EndsWith", kind: "fn", insert: "EndsWith($0)", detail: "Comprueba sufijo de cadena" },
      { label: "Trim", kind: "fn", insert: "Trim()", detail: "Elimina espacios en los extremos" },
      { label: "Split", kind: "fn", insert: "Split($0)", detail: "Divide texto en array" },
      { label: "string.Join", kind: "fn", insert: 'string.Join(", ", $0)', detail: "Une colección en un string" },
      { label: "Replace", kind: "fn", insert: "Replace($0, )", detail: "Reemplaza subcadena" },
      { label: "ToLower", kind: "fn", insert: "ToLowerInvariant()", detail: "Convierte a minúsculas invariantes" },
      { label: "ToUpper", kind: "fn", insert: "ToUpperInvariant()", detail: "Convierte a mayúsculas invariantes" },
      { label: "Substring", kind: "fn", insert: "Substring($0)", detail: "Extrae porción de cadena" },
      { label: "TryGetValue", kind: "fn", insert: "TryGetValue($0, out var val)", detail: "Consulta segura en Dictionary" },
      { label: "ContainsKey", kind: "fn", insert: "ContainsKey($0)", detail: "Comprueba clave en Dictionary" },
      { label: "Add", kind: "fn", insert: "Add($0)", detail: "Añade elemento a colección" },
      { label: "Remove", kind: "fn", insert: "Remove($0)", detail: "Elimina elemento de colección" },
      { label: "AddWithValue", kind: "fn", insert: 'AddWithValue("@$0", )', detail: "Añade parámetro SQL a SqliteCommand" },
      { label: "ExecuteNonQuery", kind: "fn", insert: "ExecuteNonQuery()", detail: "Ejecuta INSERT/UPDATE/DELETE en SQLite" },
      { label: "ExecuteNonQueryAsync", kind: "fn", insert: "await $0.ExecuteNonQueryAsync()", detail: "Ejecuta INSERT/UPDATE/DELETE asíncrono" },
      { label: "ExecuteScalar", kind: "fn", insert: "ExecuteScalar()", detail: "Devuelve primera columna de primera fila" },
      { label: "ExecuteScalarAsync", kind: "fn", insert: "await $0.ExecuteScalarAsync()", detail: "Devuelve un único valor de forma asíncrona" },
      { label: "ExecuteReader", kind: "fn", insert: "ExecuteReader()", detail: "Devuelve SqliteDataReader para SELECT" },
      { label: "ExecuteReaderAsync", kind: "fn", insert: "await $0.ExecuteReaderAsync()", detail: "Devuelve DbDataReader asíncrono" },
      { label: "OpenAsync", kind: "fn", insert: "await $0.OpenAsync();", detail: "Abre la conexión ADO.NET sin bloquear el hilo" },
      { label: "ReadAsync", kind: "fn", insert: "await reader.ReadAsync()", detail: "Avanza a la siguiente fila del DbDataReader" },
      { label: "DbDataReader", kind: "type", insert: "DbDataReader", detail: "Lector base devuelto por ExecuteReaderAsync (System.Data.Common)" },
      { label: "DBNull.Value", kind: "prop", insert: "DBNull.Value", detail: "Representa NULL de SQL en ADO.NET" },
      { label: "Task.FromResult", kind: "fn", insert: "Task.FromResult($0)", detail: "Devuelve una Task ya completada (repos en memoria)" },
      { label: "Task.WhenAll", kind: "fn", insert: "await Task.WhenAll($0);", detail: "Espera varias tareas independientes en paralelo" },
      { label: "BeginTransaction", kind: "fn", insert: "BeginTransaction()", detail: "Inicia transacción ACID en SQLite" },
      { label: "Commit", kind: "fn", insert: "Commit();", detail: "Confirma transacción SQLite" },
      { label: "Rollback", kind: "fn", insert: "Rollback();", detail: "Revierte transacción SQLite" },
      { label: "GetStringAsync", kind: "fn", insert: "GetStringAsync($0)", detail: "Descarga texto/JSON por HTTP GET" },
      { label: "EnsureSuccessStatusCode", kind: "fn", insert: "EnsureSuccessStatusCode();", detail: "Lanza excepción si HTTP no es 2xx" },
      { label: "File.Exists", kind: "fn", insert: "File.Exists($0)", detail: "Comprueba si existe el fichero" },
      { label: "File.AppendAllText", kind: "fn", insert: "File.AppendAllText($0, )", detail: "Añade texto al final de fichero" },
      { label: "Path.Combine", kind: "fn", insert: "Path.Combine($0, )", detail: "Construye ruta segura multiplataforma" },
      { label: "Math.Abs", kind: "fn", insert: "Math.Abs($0)", detail: "Valor absoluto" },
      { label: "Math.Max", kind: "fn", insert: "Math.Max($0, )", detail: "Máximo entre dos números" },
      { label: "Math.Min", kind: "fn", insert: "Math.Min($0, )", detail: "Mínimo entre dos números" },
      { label: "DateTime.Now", kind: "prop", insert: "DateTime.Now", detail: "Fecha y hora local actual" },
      { label: "Guid.NewGuid", kind: "fn", insert: "Guid.NewGuid()", detail: "Genera identificador único UUID" },
      { label: "nameof", kind: "kw", insert: "nameof($0)", detail: "Nombre en texto del símbolo en compilación" },
      { label: "ArgumentException", kind: "type", insert: 'ArgumentException("$0")', detail: "Excepción por argumento inválido" },
      { label: "InvalidOperationException", kind: "type", insert: 'InvalidOperationException("$0")', detail: "Excepción por estado no válido" },
      { label: "try", kind: "kw", insert: "try\n{\n    $0\n}\ncatch (Exception ex)\n{\n    \n}", detail: "Bloque de captura de excepciones" },
      { label: "switch", kind: "kw", insert: "switch ($0)\n{\n    default:\n        break;\n}", detail: "Selección múltiple" },
      { label: "IEnumerable", kind: "type", insert: "IEnumerable<$0>", detail: "Secuencia iterable genérica" },
      { label: "Task", kind: "type", insert: "Task<$0>", detail: "Operación asíncrona" },
    ],

    xaml: [
      { label: "Grid", kind: "type", insert: "<Grid>\n  $0\n</Grid>", detail: "Contenedor en filas y columnas" },
      { label: "StackPanel", kind: "type", insert: '<StackPanel Orientation="Vertical">\n  $0\n</StackPanel>', detail: "Apila hijos en vertical u horizontal" },
      { label: "DockPanel", kind: "type", insert: '<DockPanel LastChildFill="True">\n  $0\n</DockPanel>', detail: "Ancla controles a los bordes" },
      { label: "WrapPanel", kind: "type", insert: "<WrapPanel>\n  $0\n</WrapPanel>", detail: "Envuelve elementos en líneas" },
      { label: "Border", kind: "type", insert: '<Border Padding="12" CornerRadius="8">\n  $0\n</Border>', detail: "Marco con borde, fondo y radio" },
      { label: "TextBlock", kind: "type", insert: '<TextBlock Text="$0" />', detail: "Etiqueta de texto de solo lectura" },
      { label: "TextBox", kind: "type", insert: '<TextBox Text="{Binding $0, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}" />', detail: "Campo de texto editable" },
      { label: "Button", kind: "type", insert: '<Button Content="$0" Command="{Binding }" />', detail: "Botón interactivo con Command" },
      { label: "CheckBox", kind: "type", insert: '<CheckBox Content="$0" IsChecked="{Binding }" />', detail: "Casilla booleana" },
      { label: "ComboBox", kind: "type", insert: '<ComboBox ItemsSource="{Binding $0}" SelectedItem="{Binding }" />', detail: "Desplegable de opciones" },
      { label: "ListBox", kind: "type", insert: '<ListBox ItemsSource="{Binding $0}" />', detail: "Lista seleccionable de elementos" },
      { label: "DataGrid", kind: "type", insert: '<DataGrid ItemsSource="{Binding $0}" AutoGenerateColumns="False" IsReadOnly="True">\n  <DataGrid.Columns>\n    \n  </DataGrid.Columns>\n</DataGrid>', detail: "Tabla de datos enlazable" },
      { label: "DataGridTextColumn", kind: "type", insert: '<DataGridTextColumn Header="$0" Binding="{Binding }" />', detail: "Columna de texto en DataGrid" },
      { label: "DataTemplate", kind: "type", insert: "<DataTemplate>\n  $0\n</DataTemplate>", detail: "Plantilla visual para cada elemento" },
      { label: "Style", kind: "type", insert: '<Style TargetType="$0">\n  <Setter Property="" Value="" />\n</Style>', detail: "Estilo reutilizable de control" },
      { label: "Setter", kind: "type", insert: '<Setter Property="$0" Value="" />', detail: "Asigna propiedad dentro de Style" },
      { label: "DataTrigger", kind: "type", insert: '<DataTrigger Binding="{Binding $0}" Value="True">\n  <Setter Property="" Value="" />\n</DataTrigger>', detail: "Cambia propiedades según dato enlazado" },
      { label: "SolidColorBrush", kind: "type", insert: '<SolidColorBrush x:Key="$0" Color="#" />', detail: "Recurso de color sólido" },
      { label: "Orientation", kind: "prop", insert: 'Orientation="$0"', detail: "Vertical u Horizontal en StackPanel/WrapPanel" },
      { label: "Opacity", kind: "prop", insert: 'Opacity="$0"', detail: "Transparencia de 0.0 a 1.0" },
      { label: "Margin", kind: "prop", insert: 'Margin="$0"', detail: "Margen exterior (izq,arr,der,aba)" },
      { label: "Padding", kind: "prop", insert: 'Padding="$0"', detail: "Relleno interior" },
      { label: "Background", kind: "prop", insert: 'Background="$0"', detail: "Color o pincel de fondo" },
      { label: "Foreground", kind: "prop", insert: 'Foreground="$0"', detail: "Color de texto" },
      { label: "FontWeight", kind: "prop", insert: 'FontWeight="Bold"', detail: "Grosor tipográfico" },
      { label: "FontSize", kind: "prop", insert: 'FontSize="$0"', detail: "Tamaño de fuente en píxeles DIP" },
      { label: "CornerRadius", kind: "prop", insert: 'CornerRadius="$0"', detail: "Radio de esquinas en Border" },
      { label: "HorizontalAlignment", kind: "prop", insert: 'HorizontalAlignment="$0"', detail: "Left, Center, Right o Stretch" },
      { label: "VerticalAlignment", kind: "prop", insert: 'VerticalAlignment="$0"', detail: "Top, Center, Bottom o Stretch" },
      { label: "Grid.Row", kind: "prop", insert: 'Grid.Row="$0"', detail: "Fila dentro del Grid" },
      { label: "Grid.Column", kind: "prop", insert: 'Grid.Column="$0"', detail: "Columna dentro del Grid" },
      { label: "Grid.ColumnSpan", kind: "prop", insert: 'Grid.ColumnSpan="$0"', detail: "Número de columnas ocupadas" },
      { label: "Binding", kind: "prop", insert: "{Binding $0}", detail: "Enlace al DataContext/ViewModel" },
      { label: "StaticResource", kind: "prop", insert: "{StaticResource $0}", detail: "Referencia a recurso XAML" },
      { label: "ObservableCollection", kind: "type", insert: "ObservableCollection<$0>", detail: "Colección que notifica cambios a la UI" },
      { label: "OnPropertyChanged", kind: "fn", insert: "OnPropertyChanged($0);", detail: "Notifica cambio de propiedad en MVVM" },
      { label: "ScrollViewer", kind: "type", insert: "<ScrollViewer>\n  $0\n</ScrollViewer>", detail: "Contenedor con barras de desplazamiento" },
      { label: "TabControl", kind: "type", insert: '<TabControl>\n  <TabItem Header="$0">\n    \n  </TabItem>\n</TabControl>', detail: "Contenedor con pestañas" },
      { label: "ProgressBar", kind: "type", insert: '<ProgressBar Value="{Binding $0}" Minimum="0" Maximum="100" Height="16" />', detail: "Barra de progreso visual" },
      { label: "Slider", kind: "type", insert: '<Slider Value="{Binding $0, Mode=TwoWay}" Minimum="0" Maximum="100" />', detail: "Control deslizante numérico" },
      { label: "RadioButton", kind: "type", insert: '<RadioButton Content="$0" GroupName="" />', detail: "Opción excluyente dentro de un grupo" },
      { label: "GroupBox", kind: "type", insert: '<GroupBox Header="$0">\n  \n</GroupBox>', detail: "Caja agrupadora con título" },
      { label: "Expander", kind: "type", insert: '<Expander Header="$0">\n  \n</Expander>', detail: "Sección desplegable colapsable" },
      { label: "UniformGrid", kind: "type", insert: '<UniformGrid Columns="$0">\n  \n</UniformGrid>', detail: "Rejilla de celdas del mismo tamaño" },
      { label: "ItemsControl", kind: "type", insert: '<ItemsControl ItemsSource="{Binding $0}" />', detail: "Renderiza colección sin selección" },
      { label: "Separator", kind: "type", insert: "<Separator />", detail: "Línea divisoria visual" },
      { label: "DataGridCheckBoxColumn", kind: "type", insert: '<DataGridCheckBoxColumn Header="$0" Binding="{Binding }" />', detail: "Columna booleana en DataGrid" },
      { label: "ControlTemplate", kind: "type", insert: '<ControlTemplate TargetType="$0">\n  \n</ControlTemplate>', detail: "Reemplaza el árbol visual de un control" },
      { label: "Trigger", kind: "type", insert: '<Trigger Property="$0" Value="True">\n  <Setter Property="" Value="" />\n</Trigger>', detail: "Reacciona a propiedades del control (ej. IsMouseOver)" },
      { label: "RowDefinition", kind: "type", insert: '<RowDefinition Height="$0" />', detail: "Define una fila de Grid (Auto, *, px)" },
      { label: "ColumnDefinition", kind: "type", insert: '<ColumnDefinition Width="$0" />', detail: "Define una columna de Grid (Auto, *, px)" },
      { label: "DockPanel.Dock", kind: "prop", insert: 'DockPanel.Dock="$0"', detail: "Top, Bottom, Left o Right" },
      { label: "Visibility", kind: "prop", insert: 'Visibility="$0"', detail: "Visible, Hidden o Collapsed" },
      { label: "IsEnabled", kind: "prop", insert: 'IsEnabled="{Binding $0}"', detail: "Activa o desactiva interacción" },
      { label: "TextWrapping", kind: "prop", insert: 'TextWrapping="Wrap"', detail: "Ajusta texto en varias líneas" },
      { label: "TextAlignment", kind: "prop", insert: 'TextAlignment="$0"', detail: "Left, Center, Right o Justify" },
      { label: "BorderBrush", kind: "prop", insert: 'BorderBrush="$0"', detail: "Color del borde" },
      { label: "BorderThickness", kind: "prop", insert: 'BorderThickness="$0"', detail: "Grosor del borde en píxeles" },
      { label: "ToolTip", kind: "prop", insert: 'ToolTip="$0"', detail: "Texto emergente al pasar el ratón" },
      { label: "x:Name", kind: "prop", insert: 'x:Name="$0"', detail: "Identificador del elemento en XAML" },
      { label: "x:Key", kind: "prop", insert: 'x:Key="$0"', detail: "Clave única en ResourceDictionary" },
      { label: "Mode=TwoWay", kind: "prop", insert: "Mode=TwoWay, UpdateSourceTrigger=PropertyChanged", detail: "Sincronización bidireccional inmediata" },
      { label: "StringFormat", kind: "prop", insert: "StringFormat='{}{0:$0}'", detail: "Formato de texto en Binding (con {} si empieza por {)" },
      { label: "ConverterCulture=es-ES", kind: "prop", insert: "ConverterCulture=es-ES", detail: "Cultura española para comas decimales y euros" },
      { label: "UpdateSourceTrigger=LostFocus", kind: "prop", insert: "UpdateSourceTrigger=LostFocus", detail: "Actualiza al salir de la caja (ideal para decimales)" },
      { label: "Path=Text.Length", kind: "prop", insert: "Path=Text.Length", detail: "Path multinivel: longitud del texto de otro control" },
      { label: "Brushes.SeaGreen", kind: "prop", insert: "Brushes.SeaGreen", detail: "Pincel verde para IValueConverter" },
      { label: "Brushes.SteelBlue", kind: "prop", insert: "Brushes.SteelBlue", detail: "Pincel azul acero para IValueConverter" },
      { label: "Brushes.Firebrick", kind: "prop", insert: "Brushes.Firebrick", detail: "Pincel rojo teja para IValueConverter" },
      { label: "DisplayMemberPath", kind: "prop", insert: 'DisplayMemberPath="$0"', detail: "Propiedad a mostrar en ListBox/ComboBox sin plantilla" },
      { label: "ItemsPanelTemplate", kind: "type", insert: "<ItemsControl.ItemsPanel>\n  <ItemsPanelTemplate>\n    <WrapPanel/>\n  </ItemsPanelTemplate>\n</ItemsControl.ItemsPanel>", detail: "Cambia el panel interno de ItemsControl por WrapPanel" },
      { label: "VerticalScrollBarVisibility", kind: "prop", insert: 'VerticalScrollBarVisibility="Auto"', detail: "Barra de desplazamiento vertical en ScrollViewer" },
      { label: "HorizontalContentAlignment", kind: "prop", insert: 'HorizontalContentAlignment="Stretch"', detail: "Estira el contenido de cada fila en ListBox" },
      { label: "SelectedItem", kind: "prop", insert: 'SelectedItem="{Binding $0}"', detail: "Objeto elegido en ListBox/ComboBox (TwoWay por defecto)" },
      { label: "INotifyPropertyChanged", kind: "type", insert: "INotifyPropertyChanged", detail: "Interfaz base de ViewModels en WPF" },
      { label: "RelayCommand", kind: "type", insert: "new RelayCommand(() => $0)", detail: "Implementación ligera de ICommand" },
      { label: "IValueConverter", kind: "type", insert: "IValueConverter", detail: "Convierte valores entre ViewModel y Vista" },
      { label: "CultureInfo.InvariantCulture", kind: "prop", insert: "CultureInfo.InvariantCulture", detail: "Usa punto decimal sin depender del idioma del SO" },
      { label: "StringComparison.OrdinalIgnoreCase", kind: "prop", insert: "StringComparison.OrdinalIgnoreCase", detail: "Compara textos ignorando mayúsculas/minúsculas" },
      { label: "MidpointRounding.AwayFromZero", kind: "prop", insert: "MidpointRounding.AwayFromZero", detail: "Redondeo comercial (0.5 hacia arriba)" },
      { label: "Directory.CreateDirectory", kind: "fn", insert: "Directory.CreateDirectory($0);", detail: "Crea directorio si no existe" },
      { label: "Path.Combine", kind: "fn", insert: "Path.Combine($0, )", detail: "Une rutas de forma portable" },
      { label: "File.Exists", kind: "fn", insert: "File.Exists($0)", detail: "True si el fichero existe en disco" },
      { label: "StreamReader", kind: "type", insert: 'new StreamReader($0, Encoding.UTF8)', detail: "Lector de texto línea a línea UTF-8" },
      { label: "StreamWriter", kind: "type", insert: 'new StreamWriter($0, append: false, Encoding.UTF8)', detail: "Escritor de texto UTF-8" },
      { label: "JsonSerializerOptions", kind: "type", insert: "new JsonSerializerOptions { PropertyNameCaseInsensitive = true, WriteIndented = true }", detail: "Opciones de serialización System.Text.Json" },
      { label: "XDocument.Load", kind: "fn", insert: "XDocument.Load($0)", detail: "Carga documento XML con LINQ to XML" },
      { label: "Descendants", kind: "fn", insert: 'Descendants("$0")', detail: "Busca nodos XML descendientes por nombre" },
      { label: "SqliteCommand", kind: "type", insert: "conn.CreateCommand()", detail: "Crea comando SQL parametrizado" },
      { label: "Parameters.AddWithValue", kind: "fn", insert: 'Parameters.AddWithValue("@$0", );', detail: "Añade parámetro seguro contra SQL Injection" },
      { label: "ExecuteNonQuery", kind: "fn", insert: "ExecuteNonQuery()", detail: "Ejecuta INSERT/UPDATE/DELETE y devuelve filas afectadas" },
      { label: "ExecuteScalar", kind: "fn", insert: "ExecuteScalar()", detail: "Ejecuta consulta que devuelve un único valor" },
      { label: "ExecuteReader", kind: "fn", insert: "ExecuteReader()", detail: "Abre lector fila a fila para SELECT" },
      { label: "BeginTransaction", kind: "fn", insert: "BeginTransaction()", detail: "Inicia transacción ACID en SQLite" },
      { label: "DBNull.Value", kind: "prop", insert: "DBNull.Value", detail: "Representa NULL en parámetros SQL ADO.NET" },
      { label: "GetFromJsonAsync", kind: "fn", insert: "GetFromJsonAsync<$0>()", detail: "Hace GET y deserializa JSON directamente" },
      { label: "Task.FromResult", kind: "fn", insert: "Task.FromResult($0)", detail: "Envuelve valor síncrono en Task<T>" },
      { label: "ObservableCollection", kind: "type", insert: "ObservableCollection<$0>", detail: "Colección que notifica cambios a la UI WPF" },
      { label: "CallerMemberName", kind: "prop", insert: "[CallerMemberName] string? prop = null", detail: "Rellena automáticamente el nombre de la propiedad" },
      { label: "ArgumentException", kind: "type", insert: 'new ArgumentException("$0")', detail: "Excepción de argumento inválido" },
      { label: "Length", kind: "prop", member: true, insert: "Length", detail: "Longitud de cadena o array" },
      { label: "Count", kind: "prop", member: true, insert: "Count", detail: "Número de elementos de List/Dictionary" },
      { label: "Trim", kind: "fn", member: true, insert: "Trim()", detail: "Quita espacios al inicio y final" },
      { label: "TrimStart", kind: "fn", member: true, insert: "TrimStart()", detail: "Quita espacios al inicio" },
      { label: "TrimEnd", kind: "fn", member: true, insert: "TrimEnd()", detail: "Quita espacios al final" },
      { label: "ToLower", kind: "fn", member: true, insert: "ToLowerInvariant()", detail: "Convierte texto a minúsculas" },
      { label: "ToUpper", kind: "fn", member: true, insert: "ToUpperInvariant()", detail: "Convierte texto a mayúsculas" },
      { label: "Substring", kind: "fn", member: true, insert: "Substring($0)", detail: "Extrae subcadena desde índice" },
      { label: "IndexOf", kind: "fn", member: true, insert: 'IndexOf("$0")', detail: "Índice de subcadena o -1" },
      { label: "LastIndexOf", kind: "fn", member: true, insert: 'LastIndexOf("$0")', detail: "Última posición de subcadena o -1" },
      { label: "Split", kind: "fn", member: true, insert: "Split('$0')", detail: "Divide texto en array de cadenas" },
      { label: "Replace", kind: "fn", member: true, insert: 'Replace("$0", "")', detail: "Reemplaza subcadenas" },
      { label: "Contains", kind: "fn", member: true, insert: "Contains($0)", detail: "True si contiene el texto o elemento" },
      { label: "StartsWith", kind: "fn", member: true, insert: 'StartsWith("$0")', detail: "Comprueba prefijo" },
      { label: "EndsWith", kind: "fn", member: true, insert: 'EndsWith("$0")', detail: "Comprueba sufijo" },
      { label: "PadLeft", kind: "fn", member: true, insert: "PadLeft($0, '0')", detail: "Rellena por la izquierda hasta longitud N" },
      { label: "PadRight", kind: "fn", member: true, insert: "PadRight($0, ' ')", detail: "Rellena por la derecha hasta longitud N" },
      { label: "Add", kind: "fn", member: true, insert: "Add($0);", detail: "Añade elemento a List/Dictionary" },
      { label: "AddRange", kind: "fn", member: true, insert: "AddRange($0);", detail: "Añade varios elementos a List" },
      { label: "Remove", kind: "fn", member: true, insert: "Remove($0)", detail: "Elimina elemento de colección" },
      { label: "RemoveAt", kind: "fn", member: true, insert: "RemoveAt($0);", detail: "Elimina elemento por índice" },
      { label: "Clear", kind: "fn", member: true, insert: "Clear();", detail: "Vacía la colección" },
      { label: "ContainsKey", kind: "fn", member: true, insert: "ContainsKey($0)", detail: "True si la clave existe en Dictionary" },
      { label: "TryGetValue", kind: "fn", member: true, insert: "TryGetValue($0, out var val)", detail: "Obtiene valor de Dictionary sin excepción" },
      { label: "ToList", kind: "fn", member: true, insert: "ToList()", detail: "Materializa consulta LINQ en List<T>" },
      { label: "ToArray", kind: "fn", member: true, insert: "ToArray()", detail: "Materializa consulta LINQ en array" },
      { label: "ToDictionary", kind: "fn", member: true, insert: "ToDictionary(x => $0)", detail: "Materializa consulta en Dictionary" },
      { label: "ToHashSet", kind: "fn", member: true, insert: "ToHashSet()", detail: "Convierte a conjunto sin duplicados" },
      { label: "Sum", kind: "fn", member: true, insert: "Sum(x => $0)", detail: "LINQ: suma valores proyectados" },
      { label: "Average", kind: "fn", member: true, insert: "Average(x => $0)", detail: "LINQ: media aritmética" },
      { label: "Min", kind: "fn", member: true, insert: "Min(x => $0)", detail: "LINQ: valor mínimo" },
      { label: "Max", kind: "fn", member: true, insert: "Max(x => $0)", detail: "LINQ: valor máximo" },
      { label: "Take", kind: "fn", member: true, insert: "Take($0)", detail: "LINQ: toma los primeros N elementos" },
      { label: "Skip", kind: "fn", member: true, insert: "Skip($0)", detail: "LINQ: salta los primeros N elementos" },
      { label: "Distinct", kind: "fn", member: true, insert: "Distinct()", detail: "LINQ: elimina duplicados" },
      { label: "SelectMany", kind: "fn", member: true, insert: "SelectMany(x => $0)", detail: "LINQ: proyecta y aplana colecciones" },
      { label: "All", kind: "fn", member: true, insert: "All(x => $0)", detail: "LINQ: true si todos cumplen condición" },
      { label: "SingleOrDefault", kind: "fn", member: true, insert: "SingleOrDefault(x => $0)", detail: "LINQ: único elemento o null" },
      { label: "ToString", kind: "fn", member: true, insert: "ToString($0)", detail: "Convierte a representación en texto" },
      { label: "StringBuilder", kind: "type", insert: "new StringBuilder()", detail: "Constructor eficiente de texto mutable" },
      { label: "HashSet", kind: "type", insert: "new HashSet<$0>()", detail: "Conjunto sin duplicados con búsqueda O(1)" },
    ],

    xaml: [
      { label: "<StackPanel>", kind: "snip", insert: '<StackPanel Orientation="$0">\n  \n</StackPanel>', detail: "Apila elementos en vertical u horizontal" },
      { label: "<Grid>", kind: "snip", insert: '<Grid>\n  <Grid.RowDefinitions>\n    <RowDefinition Height="Auto"/>\n    <RowDefinition Height="*"/>\n  </Grid.RowDefinitions>\n  $0\n</Grid>', detail: "Rejilla flexible de filas y columnas" },
      { label: "<Grid.RowDefinitions>", kind: "snip", insert: '<Grid.RowDefinitions>\n  <RowDefinition Height="$0"/>\n</Grid.RowDefinitions>', detail: "Define las filas de un Grid" },
      { label: "<Grid.ColumnDefinitions>", kind: "snip", insert: '<Grid.ColumnDefinitions>\n  <ColumnDefinition Width="$0"/>\n</Grid.ColumnDefinitions>', detail: "Define las columnas de un Grid" },
      { label: "<RowDefinition/>", kind: "snip", insert: '<RowDefinition Height="$0"/>', detail: "Fila de Grid (Auto, * o píxeles)" },
      { label: "<ColumnDefinition/>", kind: "snip", insert: '<ColumnDefinition Width="$0"/>', detail: "Columna de Grid (Auto, * o píxeles)" },
      { label: "<DockPanel>", kind: "snip", insert: '<DockPanel LastChildFill="True">\n  $0\n</DockPanel>', detail: "Ancla paneles a Top, Bottom, Left o Right" },
      { label: "<WrapPanel>", kind: "snip", insert: '<WrapPanel>\n  $0\n</WrapPanel>', detail: "Fluye elementos saltando de línea al llenarse" },
      { label: "<Border>", kind: "snip", insert: '<Border Background="#FFFFFF" BorderBrush="#CBD5E1" BorderThickness="1" CornerRadius="10" Padding="14">\n  $0\n</Border>', detail: "Contenedor con borde, fondo, esquinas redondeadas y padding" },
      { label: "<ScrollViewer>", kind: "snip", insert: '<ScrollViewer VerticalScrollBarVisibility="Auto">\n  $0\n</ScrollViewer>', detail: "Añade scroll a contenido que excede el alto/ancho" },
      { label: "<TextBlock/>", kind: "snip", insert: '<TextBlock Text="$0" FontSize="14"/>', detail: "Muestra texto de solo lectura" },
      { label: "<TextBox/>", kind: "snip", insert: '<TextBox Text="{Binding $0, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}"/>', detail: "Caja de texto editable enlazada" },
      { label: "<Button/>", kind: "snip", insert: '<Button Content="$0" Command="{Binding }" Padding="12,6"/>', detail: "Botón pulsable conectado a un ICommand" },
      { label: "<CheckBox/>", kind: "snip", insert: '<CheckBox Content="$0" IsChecked="{Binding }"/>', detail: "Casilla booleana de verificación" },
      { label: "<RadioButton/>", kind: "snip", insert: '<RadioButton Content="$0" GroupName="" IsChecked="{Binding }"/>', detail: "Opción excluyente dentro de un grupo" },
      { label: "<ComboBox/>", kind: "snip", insert: '<ComboBox ItemsSource="{Binding $0}" SelectedItem="{Binding }" DisplayMemberPath=""/>', detail: "Lista desplegable de selección única" },
      { label: "<ListBox/>", kind: "snip", insert: '<ListBox ItemsSource="{Binding $0}" SelectedItem="{Binding }">\n  \n</ListBox>', detail: "Lista seleccionable de elementos" },
      { label: "<ItemsControl/>", kind: "snip", insert: '<ItemsControl ItemsSource="{Binding $0}">\n  <ItemsControl.ItemTemplate>\n    <DataTemplate>\n      \n    </DataTemplate>\n  </ItemsControl.ItemTemplate>\n</ItemsControl>', detail: "Lista de solo presentación con plantilla personalizada" },
      { label: "<DataGrid/>", kind: "snip", insert: '<DataGrid ItemsSource="{Binding $0}" AutoGenerateColumns="False" IsReadOnly="True">\n  <DataGrid.Columns>\n    <DataGridTextColumn Header="" Binding="{Binding }"/>\n  </DataGrid.Columns>\n</DataGrid>', detail: "Tabla de datos con columnas explícitas" },
      { label: "<DataGridTextColumn/>", kind: "snip", insert: '<DataGridTextColumn Header="$0" Binding="{Binding }" Width="*"/>', detail: "Columna de texto en DataGrid" },
      { label: "<DataGridCheckBoxColumn/>", kind: "snip", insert: '<DataGridCheckBoxColumn Header="$0" Binding="{Binding }"/>', detail: "Columna booleana en DataGrid" },
      { label: "<Style>", kind: "snip", insert: '<Style x:Key="$0" TargetType="Button">\n  <Setter Property="Padding" Value="12,6"/>\n</Style>', detail: "Estilo reutilizable para un tipo de control" },
      { label: "<Setter/>", kind: "snip", insert: '<Setter Property="$0" Value=""/>', detail: "Asigna una propiedad dentro de un Style" },
      { label: "<DataTemplate>", kind: "snip", insert: '<DataTemplate>\n  $0\n</DataTemplate>', detail: "Plantilla visual para cada elemento de una colección" },
      { label: "<SolidColorBrush/>", kind: "snip", insert: '<SolidColorBrush x:Key="$0" Color="#0284C7"/>', detail: "Recurso de color reutilizable" },
      { label: "{Binding}", kind: "snip", insert: "{Binding $0}", detail: "Enlace de datos hacia una propiedad del DataContext" },
      { label: "{Binding TwoWay}", kind: "snip", insert: "{Binding $0, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}", detail: "Binding bidireccional que actualiza al teclear" },
      { label: "{Binding ElementName}", kind: "snip", insert: "{Binding Path=$0, ElementName=}", detail: "Enlaza con una propiedad de otro control por x:Name" },
      { label: "{Binding Converter}", kind: "snip", insert: "{Binding $0, Converter={StaticResource }}", detail: "Aplica un IValueConverter al valor enlazado" },
      { label: "{Binding StringFormat}", kind: "snip", insert: "{Binding $0, StringFormat='{}{0:N2} €', ConverterCulture=es-ES}", detail: "Formatea número o fecha en Binding" },
      { label: "{StaticResource}", kind: "snip", insert: "{StaticResource $0}", detail: "Referencia un recurso definido en Resources" },
      { label: "x:Name", kind: "prop", insert: 'x:Name="$0"', detail: "Identificador único del control en XAML" },
      { label: "x:Key", kind: "prop", insert: 'x:Key="$0"', detail: "Clave del recurso dentro de Resources" },
      { label: "Grid.Row", kind: "prop", insert: 'Grid.Row="$0"', detail: "Índice de fila (base 0) dentro de un Grid" },
      { label: "Grid.Column", kind: "prop", insert: 'Grid.Column="$0"', detail: "Índice de columna (base 0) dentro de un Grid" },
      { label: "Grid.ColumnSpan", kind: "prop", insert: 'Grid.ColumnSpan="$0"', detail: "Cuántas columnas abarca el control" },
      { label: "Grid.RowSpan", kind: "prop", insert: 'Grid.RowSpan="$0"', detail: "Cuántas filas abarca el control" },
      { label: "DockPanel.Dock", kind: "prop", insert: 'DockPanel.Dock="$0"', detail: "Lado de anclaje: Top, Bottom, Left o Right" },
      { label: "Orientation", kind: "prop", insert: 'Orientation="$0"', detail: "Vertical u Horizontal en StackPanel/WrapPanel" },
      { label: "Margin", kind: "prop", insert: 'Margin="$0"', detail: "Espacio exterior (izq,arriba,der,abajo)" },
      { label: "Padding", kind: "prop", insert: 'Padding="$0"', detail: "Espacio interior del control" },
      { label: "Background", kind: "prop", insert: 'Background="$0"', detail: "Color o pincel de fondo" },
      { label: "Foreground", kind: "prop", insert: 'Foreground="$0"', detail: "Color de texto o icono" },
      { label: "BorderBrush", kind: "prop", insert: 'BorderBrush="$0"', detail: "Color del borde" },
      { label: "BorderThickness", kind: "prop", insert: 'BorderThickness="$0"', detail: "Grosor del borde en píxeles" },
      { label: "CornerRadius", kind: "prop", insert: 'CornerRadius="$0"', detail: "Radio de redondeo de esquinas en Border" },
      { label: "FontSize", kind: "prop", insert: 'FontSize="$0"', detail: "Tamaño de fuente en píxeles" },
      { label: "FontWeight", kind: "prop", insert: 'FontWeight="Bold"', detail: "Grosor de fuente (Normal, SemiBold, Bold)" },
      { label: "HorizontalAlignment", kind: "prop", insert: 'HorizontalAlignment="$0"', detail: "Left, Center, Right o Stretch" },
      { label: "VerticalAlignment", kind: "prop", insert: 'VerticalAlignment="$0"', detail: "Top, Center, Bottom o Stretch" },
      { label: "ItemsSource", kind: "prop", insert: 'ItemsSource="{Binding $0}"', detail: "Colección enlazada a ListBox/ItemsControl/DataGrid" },
      { label: "SelectedItem", kind: "prop", insert: 'SelectedItem="{Binding $0}"', detail: "Elemento seleccionado actualmente" },
      { label: "DisplayMemberPath", kind: "prop", insert: 'DisplayMemberPath="$0"', detail: "Propiedad a mostrar sin necesidad de DataTemplate" },
      { label: "Command", kind: "prop", insert: 'Command="{Binding $0}"', detail: "Comando ICommand ejecutado al pulsar" },
      { label: "CommandParameter", kind: "prop", insert: 'CommandParameter="{Binding $0}"', detail: "Parámetro enviado al Command" },
      { label: "Visibility", kind: "prop", insert: 'Visibility="{Binding $0, Converter={StaticResource BoolToVis}}"', detail: "Visible, Hidden o Collapsed" },
      { label: "BasedOn", kind: "prop", insert: 'BasedOn="{StaticResource $0}"', detail: "Hereda propiedades de otro Style" },
      { label: "TargetType", kind: "prop", insert: 'TargetType="$0"', detail: "Tipo de control al que aplica un Style" },
      { label: "AutoGenerateColumns", kind: "prop", insert: 'AutoGenerateColumns="False"', detail: "Desactiva columnas automáticas en DataGrid" },
      { label: "Mode=TwoWay", kind: "prop", insert: "Mode=TwoWay, UpdateSourceTrigger=PropertyChanged", detail: "Sincronización bidireccional inmediata" },
      { label: "UpdateSourceTrigger=LostFocus", kind: "prop", insert: "UpdateSourceTrigger=LostFocus", detail: "Actualiza al perder foco (ideal para decimales)" },
      { label: "ConverterCulture=es-ES", kind: "prop", insert: "ConverterCulture=es-ES", detail: "Formato español para fechas, comas y euros" },
      { label: "StringFormat", kind: "prop", insert: "StringFormat='{}{0:$0}'", detail: "Formato de texto en Binding" },
      { label: "ToolTip", kind: "prop", insert: 'ToolTip="$0"', detail: "Texto emergente al pasar el ratón" },
      { label: "VerticalScrollBarVisibility", kind: "prop", insert: 'VerticalScrollBarVisibility="Auto"', detail: "Muestra barra de scroll solo cuando hace falta" },
    ],

    kotlin: [
      { label: "println", kind: "fn", insert: "println($0)", detail: "Imprime línea en consola" },
      { label: "print", kind: "fn", insert: "print($0)", detail: "Imprime sin salto de línea" },
      { label: "object", kind: "kw", insert: "object $0", detail: "Singleton u objeto anónimo" },
      { label: "override", kind: "kw", insert: "override ", detail: "Sobrescribe miembro de superclase/interfaz" },
      { label: "open", kind: "kw", insert: "open ", detail: "Permite herencia o sobrescritura" },
      { label: "operator", kind: "kw", insert: "operator fun ", detail: "Sobrecarga de operadores" },
      { label: "out", kind: "kw", insert: "out ", detail: "Covarianza genérica (productor)" },
      { label: "listOf", kind: "fn", insert: "listOf($0)", detail: "Crea lista inmutable" },
      { label: "mutableListOf", kind: "fn", insert: "mutableListOf($0)", detail: "Crea lista mutable" },
      { label: "mapOf", kind: "fn", insert: "mapOf($0)", detail: "Crea mapa inmutable (k to v)" },
      { label: "mutableMapOf", kind: "fn", insert: "mutableMapOf($0)", detail: "Crea mapa mutable" },
      { label: "setOf", kind: "fn", insert: "setOf($0)", detail: "Crea conjunto sin duplicados" },
      { label: "runBlocking", kind: "fn", insert: "runBlocking {\n    $0\n}", detail: "Puente a corrutinas en main/tests" },
      { label: "coroutineScope", kind: "fn", insert: "coroutineScope {\n    $0\n}", detail: "Ámbito estructurado de corrutinas" },
      { label: "launch", kind: "fn", insert: "launch {\n    $0\n}", detail: "Lanza corrutina sin valor de retorno" },
      { label: "async", kind: "fn", insert: "async { $0 }", detail: "Lanza corrutina devolviendo Deferred<T>" },
      { label: "await", kind: "fn", insert: "await()", detail: "Espera el resultado de Deferred" },
      { label: "awaitAll", kind: "fn", insert: "awaitAll($0)", detail: "Espera varios Deferred en paralelo" },
      { label: "delay", kind: "fn", insert: "delay($0)", detail: "Suspende sin bloquear el hilo (ms)" },
      { label: "withContext", kind: "fn", insert: "withContext(Dispatchers.IO) {\n    $0\n}", detail: "Cambia de dispatcher dentro de corrutina" },
      { label: "forEach", kind: "fn", insert: "forEach { $0 }", detail: "Recorre elementos con lambda" },
      { label: "map", kind: "fn", insert: "map { $0 }", detail: "Transforma cada elemento" },
      { label: "filter", kind: "fn", insert: "filter { $0 }", detail: "Filtra elementos por predicado" },
      { label: "filterNotNull", kind: "fn", insert: "filterNotNull()", detail: "Elimina nulos y estrecha el tipo" },
      { label: "flatMap", kind: "fn", insert: "flatMap { $0 }", detail: "Transforma y aplana listas" },
      { label: "groupBy", kind: "fn", insert: "groupBy { $0 }", detail: "Agrupa en Map<K, List<T>>" },
      { label: "groupingBy", kind: "fn", insert: "groupingBy { $0 }.eachCount()", detail: "Cuenta frecuencias por clave" },
      { label: "sortedBy", kind: "fn", insert: "sortedBy { $0 }", detail: "Orden ascendente por selector" },
      { label: "sortedByDescending", kind: "fn", insert: "sortedByDescending { $0 }", detail: "Orden descendente por selector" },
      { label: "firstOrNull", kind: "fn", insert: "firstOrNull { $0 }", detail: "Primer elemento o null" },
      { label: "sumOf", kind: "fn", insert: "sumOf { $0 }", detail: "Suma aplicando selector" },
      { label: "joinToString", kind: "fn", insert: 'joinToString(", ")', detail: "Une elementos en un String" },
      { label: "useLines", kind: "fn", insert: "useLines { seq -> $0 }", detail: "Lee fichero línea a línea cerrando recurso" },
      { label: "readText", kind: "fn", insert: "readText()", detail: "Lee todo el contenido de un File" },
      { label: "writeText", kind: "fn", insert: "writeText($0)", detail: "Escribe texto UTF-8 en un File" },
      { label: "let", kind: "fn", insert: "let { $0 }", detail: "Scope function (útil con ?.let)" },
      { label: "apply", kind: "fn", insert: "apply { $0 }", detail: "Configura objeto y devuelve this" },
      { label: "also", kind: "fn", insert: "also { $0 }", detail: "Efecto secundario devolviendo el objeto" },
      { label: "require", kind: "fn", insert: 'require($0) { "" }', detail: "Valida precondición (IllegalArgumentException)" },
      { label: "fun", kind: "kw", insert: "fun $0() {\n    \n}", detail: "Declara una función" },
      { label: "val", kind: "kw", insert: "val ", detail: "Referencia inmutable (solo lectura)" },
      { label: "var", kind: "kw", insert: "var ", detail: "Variable mutable" },
      { label: "data class", kind: "kw", insert: "data class $0()", detail: "Clase de datos con equals/copy/toString" },
      { label: "sealed interface", kind: "kw", insert: "sealed interface $0", detail: "Jerarquía cerrada para when exhaustivo" },
      { label: "suspend", kind: "kw", insert: "suspend fun $0()", detail: "Función suspendible de corrutinas" },
      { label: "when", kind: "kw", insert: "when ($0) {\n    else -> \n}", detail: "Expresión condicional exhaustiva" },
      { label: "return", kind: "kw", insert: "return ", detail: "Devuelve resultado" },
      { label: "emptyList", kind: "fn", insert: "emptyList<$0>()", detail: "Lista inmutable vacía" },
      { label: "emptyMap", kind: "fn", insert: "emptyMap<$0, >()", detail: "Mapa inmutable vacío" },
      { label: "arrayOf", kind: "fn", insert: "arrayOf($0)", detail: "Crea un Array tipado" },
      { label: "sequenceOf", kind: "fn", insert: "sequenceOf($0)", detail: "Secuencia perezosa (lazy)" },
      { label: "buildList", kind: "fn", insert: "buildList {\n    $0\n}", detail: "Construye lista inmutable con DSL" },
      { label: "buildString", kind: "fn", insert: "buildString {\n    $0\n}", detail: "Construye String eficiente con StringBuilder" },
      { label: "any", kind: "fn", insert: "any { $0 }", detail: "True si algún elemento cumple condición" },
      { label: "all", kind: "fn", insert: "all { $0 }", detail: "True si todos cumplen condición" },
      { label: "none", kind: "fn", insert: "none { $0 }", detail: "True si ninguno cumple condición" },
      { label: "count", kind: "fn", insert: "count { $0 }", detail: "Cuenta elementos que cumplen predicado" },
      { label: "find", kind: "fn", insert: "find { $0 }", detail: "Primer elemento que cumple o null" },
      { label: "first", kind: "fn", insert: "first()", detail: "Primer elemento (lanza si vacía)" },
      { label: "lastOrNull", kind: "fn", insert: "lastOrNull()", detail: "Último elemento o null" },
      { label: "take", kind: "fn", insert: "take($0)", detail: "Toma los primeros N elementos" },
      { label: "drop", kind: "fn", insert: "drop($0)", detail: "Descarta los primeros N elementos" },
      { label: "distinct", kind: "fn", insert: "distinct()", detail: "Elimina elementos duplicados" },
      { label: "distinctBy", kind: "fn", insert: "distinctBy { $0 }", detail: "Elimina duplicados por clave" },
      { label: "chunked", kind: "fn", insert: "chunked($0)", detail: "Divide lista en bloques de tamaño N" },
      { label: "partition", kind: "fn", insert: "partition { $0 }", detail: "Divide en Pair(cumplen, noCumplen)" },
      { label: "associateBy", kind: "fn", insert: "associateBy { $0 }", detail: "Indexa colección en Map por clave" },
      { label: "fold", kind: "fn", insert: "fold($0) { acc, item -> }", detail: "Acumulador con valor inicial" },
      { label: "reduce", kind: "fn", insert: "reduce { acc, item -> $0 }", detail: "Reduce colección desde primer elemento" },
      { label: "maxByOrNull", kind: "fn", insert: "maxByOrNull { $0 }", detail: "Elemento máximo por selector o null" },
      { label: "minByOrNull", kind: "fn", insert: "minByOrNull { $0 }", detail: "Elemento mínimo por selector o null" },
      { label: "mapNotNull", kind: "fn", insert: "mapNotNull { $0 }", detail: "Transforma y descarta nulos en un paso" },
      { label: "forEachIndexed", kind: "fn", insert: "forEachIndexed { idx, item -> $0 }", detail: "Itera con índice y elemento" },
      { label: "reversed", kind: "fn", insert: "reversed()", detail: "Devuelve lista en orden inverso" },
      { label: "trim", kind: "fn", insert: "trim()", detail: "Quita espacios en bordes" },
      { label: "split", kind: "fn", insert: 'split("$0")', detail: "Divide String en List<String>" },
      { label: "replace", kind: "fn", insert: 'replace("$0", "")', detail: "Reemplaza subcadenas" },
      { label: "lowercase", kind: "fn", insert: "lowercase()", detail: "Convierte a minúsculas" },
      { label: "uppercase", kind: "fn", insert: "uppercase()", detail: "Convierte a mayúsculas" },
      { label: "startsWith", kind: "fn", insert: 'startsWith("$0")', detail: "Comprueba prefijo" },
      { label: "endsWith", kind: "fn", insert: 'endsWith("$0")', detail: "Comprueba sufijo" },
      { label: "toIntOrNull", kind: "fn", insert: "toIntOrNull()", detail: "Convierte texto a Int o null sin lanzar" },
      { label: "toDoubleOrNull", kind: "fn", insert: "toDoubleOrNull()", detail: "Convierte texto a Double o null" },
      { label: "isNullOrBlank", kind: "fn", insert: "isNullOrBlank()", detail: "True si es null, vacío o solo espacios" },
      { label: "ifBlank", kind: "fn", insert: 'ifBlank { "$0" }', detail: "Valor alternativo si texto está vacío" },
      { label: "run", kind: "fn", insert: "run { $0 }", detail: "Scope function con this y resultado" },
      { label: "with", kind: "fn", insert: "with($0) {\n    \n}", detail: "Opera sobre receptor sin repetir nombre" },
      { label: "takeIf", kind: "fn", insert: "takeIf { $0 }", detail: "Devuelve el objeto si cumple o null" },
      { label: "check", kind: "fn", insert: 'check($0) { "" }', detail: "Valida estado (IllegalStateException)" },
      { label: "repeat", kind: "fn", insert: "repeat($0) { i ->\n    \n}", detail: "Repite bloque N veces" },
      { label: "File", kind: "type", insert: 'File("$0")', detail: "Referencia a archivo local (java.io.File)" },
      { label: "readLines", kind: "fn", insert: "readLines()", detail: "Lee todas las líneas de un File" },
      { label: "appendText", kind: "fn", insert: "appendText($0)", detail: "Añade texto al final de un File" },
      { label: "companion object", kind: "kw", insert: "companion object {\n    $0\n}", detail: "Miembros estáticos de clase" },
      { label: "enum class", kind: "kw", insert: "enum class $0 {\n    \n}", detail: "Enumeración tipada" },
      { label: "by lazy", kind: "kw", insert: "by lazy { $0 }", detail: "Inicialización perezosa de propiedad" },
      { label: "@Composable", kind: "kw", insert: "@Composable\nfun $0() {\n    \n}", detail: "Función componible de Jetpack Compose" },
      { label: "Modifier", kind: "type", insert: "Modifier.$0", detail: "Cadena de modificadores de layout y estilo" },
      { label: "Column", kind: "fn", insert: "Column(modifier = Modifier.$0) {\n    \n}", detail: "Layout vertical en Compose" },
      { label: "Row", kind: "fn", insert: "Row(horizontalArrangement = Arrangement.$0) {\n    \n}", detail: "Layout horizontal en Compose" },
      { label: "Box", kind: "fn", insert: "Box {\n    $0\n}", detail: "Layout superpuesto en Compose" },
      { label: "Spacer", kind: "fn", insert: "Spacer(Modifier.height($0.dp))", detail: "Espaciador fijo entre composables" },
      { label: "Scaffold", kind: "fn", insert: "Scaffold(\n    topBar = { TopAppBar(title = { Text(\"$0\") }) }\n) { innerPadding ->\n    Column(modifier = Modifier.padding(innerPadding)) {\n        \n    }\n}", detail: "Estructura Material 3 con topBar, FAB e innerPadding" },
      { label: "remember", kind: "fn", insert: "remember { mutableStateOf($0) }", detail: "Conserva estado observable entre recomposiciones" },
      { label: "OutlinedTextField", kind: "fn", insert: "OutlinedTextField(\n    value = $0,\n    onValueChange = { },\n    label = { Text(\"\") }\n)", detail: "Campo de texto controlado con borde" },
      { label: "LazyColumn", kind: "fn", insert: "LazyColumn {\n    items($0, key = { it.id }) { item ->\n        \n    }\n}", detail: "Lista vertical perezosa con reciclado y keys" },
      { label: "LazyRow", kind: "fn", insert: "LazyRow {\n    items($0, key = { it }) { item ->\n        \n    }\n}", detail: "Lista horizontal perezosa" },
      { label: "Checkbox", kind: "fn", insert: "Checkbox(checked = $0, onCheckedChange = { })", detail: "Casilla de verificación independiente" },
      { label: "RadioButton", kind: "fn", insert: "RadioButton(selected = $0, onClick = { })", detail: "Opción excluyente dentro de un grupo" },
      { label: "Switch", kind: "fn", insert: "Switch(checked = $0, onCheckedChange = { })", detail: "Interruptor de ajuste inmediato" },
      { label: "Slider", kind: "fn", insert: "Slider(value = $0, valueRange = 0f..100f, onValueChange = { })", detail: "Selector numérico de rango" },
      { label: "NavDisplay", kind: "fn", insert: "NavDisplay(\n    backStack = $0,\n    onBack = { if (backStack.size > 1) backStack.removeLastOrNull() },\n    entryProvider = entryProvider {\n        \n    }\n)", detail: "Contenedor de navegación de Navigation 3" },
      { label: "rememberNavBackStack", kind: "fn", insert: "rememberNavBackStack($0)", detail: "Back stack persistente de Navigation 3" },
      { label: "entryProvider", kind: "fn", insert: "entryProvider {\n    entry<$0> { key ->\n        \n    }\n}", detail: "DSL modular de destinos Navigation 3" },
      { label: "MutableStateFlow", kind: "type", insert: "MutableStateFlow($0)", detail: "Flujo de estado mutable privado en ViewModel" },
      { label: "asStateFlow", kind: "fn", insert: "asStateFlow()", detail: "Expone StateFlow de solo lectura hacia la UI" },
      { label: "LaunchedEffect", kind: "fn", insert: "LaunchedEffect($0) {\n    \n}", detail: "Side effect suspend atado a una clave" },
      { label: "DisposableEffect", kind: "fn", insert: "DisposableEffect($0) {\n    onDispose {\n        \n    }\n}", detail: "Side effect con limpieza obligatoria onDispose" },
      { label: "roundToInt", kind: "fn", insert: "roundToInt()", detail: "Redondea Double/Float al Int más cercano (kotlin.math)" },
      { label: "substringAfter", kind: "fn", insert: "substringAfter('$0')", detail: "Devuelve el texto posterior al delimitador" },
      { label: "substringBefore", kind: "fn", insert: "substringBefore('$0')", detail: "Devuelve el texto anterior al delimitador" },
      { label: "takeLast", kind: "fn", insert: "takeLast($0)", detail: "Devuelve los últimos N caracteres o elementos" },
      { label: "takeUnless", kind: "fn", insert: "takeUnless { $0 }", detail: "Devuelve el objeto si NO cumple condición, o null" },
      { label: "ifEmpty", kind: "fn", insert: 'ifEmpty { $0 }', detail: "Valor alternativo si texto/colección está vacía" },
      { label: "isEmpty", kind: "fn", insert: "isEmpty()", detail: "True si tiene 0 elementos o caracteres" },
      { label: "isNotEmpty", kind: "fn", insert: "isNotEmpty()", detail: "True si tiene al menos 1 elemento o carácter" },
      { label: "isBlank", kind: "fn", insert: "isBlank()", detail: "True si está vacío o solo tiene espacios" },
      { label: "isNotBlank", kind: "fn", insert: "isNotBlank()", detail: "True si tiene algún carácter distinto de espacio" },
      { label: "mapValues", kind: "fn", insert: "mapValues { (_, v) -> $0 }", detail: "Transforma los valores de un Map conservando claves" },
      { label: "mapKeys", kind: "fn", insert: "mapKeys { (k, _) -> $0 }", detail: "Transforma las claves de un Map" },
      { label: "getOrNull", kind: "fn", insert: "getOrNull($0)", detail: "Obtiene elemento en índice o null sin lanzar error" },
      { label: "getOrDefault", kind: "fn", insert: "getOrDefault($0, )", detail: "Obtiene valor del Map o valor por defecto" },
      { label: "linkedMapOf", kind: "fn", insert: "linkedMapOf<$0, >()", detail: "Mapa mutable que conserva orden de inserción" },
      { label: "mutableSetOf", kind: "fn", insert: "mutableSetOf($0)", detail: "Conjunto mutable sin duplicados" },
      { label: "emptySet", kind: "fn", insert: "emptySet<$0>()", detail: "Conjunto inmutable vacío" },
      { label: "toList", kind: "fn", insert: "toList()", detail: "Materializa Sequence o colección en List" },
      { label: "toSet", kind: "fn", insert: "toSet()", detail: "Convierte colección a Set sin duplicados" },
      { label: "toMap", kind: "fn", insert: "toMap()", detail: "Convierte pares a Map inmutable" },
      { label: "Regex", kind: "type", insert: 'Regex("$0")', detail: "Expresión regular en Kotlin" },
      { label: "findAll", kind: "fn", insert: "findAll($0)", detail: "Secuencia de todas las coincidencias de un Regex" },
      { label: "URLEncoder.encode", kind: "fn", insert: "URLEncoder.encode($0, Charsets.UTF_8)", detail: "Codifica tildes y espacios para URLs" },
      { label: "Charsets.UTF_8", kind: "prop", insert: "Charsets.UTF_8", detail: "Codificación estándar UTF-8" },
      { label: "HttpClient.newHttpClient", kind: "fn", insert: "HttpClient.newHttpClient()", detail: "Crea cliente HTTP estándar de JDK 21" },
      { label: "HttpRequest.newBuilder", kind: "fn", insert: "HttpRequest.newBuilder(URI.create($0)).GET().build()", detail: "Construye petición HTTP GET" },
      { label: "Dispatchers.IO", kind: "prop", insert: "Dispatchers.IO", detail: "Pool de hilos optimizado para red y disco" },
      { label: "measureTimeMillis", kind: "fn", insert: "measureTimeMillis {\n    $0\n}", detail: "Mide cuánto tarda un bloque en milisegundos" },
      { label: "data object", kind: "kw", insert: "data object $0 : ", detail: "Singleton con toString() legible (ideal en sealed)" },
      { label: "Text", kind: "fn", insert: 'Text("$0")', detail: "Composable de texto en Jetpack Compose" },
      { label: "Button", kind: "fn", insert: "Button(onClick = { $0 }) {\n    Text(\"\")\n}", detail: "Botón Material 3 en Jetpack Compose" },
      { label: "Icon", kind: "fn", insert: 'Icon(Icons.Default.$0, contentDescription = "")', detail: "Icono vectorial en Jetpack Compose" },
      { label: "Image", kind: "fn", insert: 'Image(painterResource("$0"), contentDescription = "")', detail: "Imagen de recursos en Jetpack Compose" },
      { label: "TopAppBar", kind: "fn", insert: 'TopAppBar(title = { Text("$0") })', detail: "Barra superior de Scaffold" },
      { label: "FloatingActionButton", kind: "fn", insert: 'FloatingActionButton(onClick = { $0 }) {\n    Icon(Icons.Default.Add, contentDescription = "")\n}', detail: "Botón flotante principal en Scaffold" },
      { label: "TextField", kind: "fn", insert: "TextField(\n    value = $0,\n    onValueChange = { }\n)", detail: "Campo de texto relleno en Compose" },
      { label: "Arrangement.spacedBy", kind: "fn", insert: "Arrangement.spacedBy($0.dp)", detail: "Espaciado uniforme entre hijos de Column/Row" },
      { label: "Arrangement.SpaceBetween", kind: "prop", insert: "Arrangement.SpaceBetween", detail: "Reparte hijos pegándolos a los extremos" },
      { label: "Modifier.fillMaxWidth", kind: "fn", insert: "Modifier.fillMaxWidth()", detail: "Ocupa todo el ancho disponible" },
      { label: "Modifier.padding", kind: "fn", insert: "Modifier.padding($0.dp)", detail: "Aplica margen/relleno en dp o innerPadding" },
      { label: "Modifier.background", kind: "fn", insert: "Modifier.background(Color.$0)", detail: "Pinta color de fondo en un composable" },
      { label: "rememberSaveable", kind: "fn", insert: "rememberSaveable { mutableStateOf($0) }", detail: "Estado que sobrevive también a giros de pantalla" },
      { label: "mutableStateOf", kind: "fn", insert: "mutableStateOf($0)", detail: "Crea estado observable en Compose" },
      { label: "StateFlow", kind: "type", insert: "StateFlow<$0>", detail: "Flujo de estado de solo lectura en ViewModel" },
      { label: "collectAsState", kind: "fn", insert: "collectAsState()", detail: "Observa un StateFlow desde un composable" },
      { label: "update", kind: "fn", insert: "update { it.copy($0) }", detail: "Actualiza MutableStateFlow de forma atómica" },
      { label: "NavEntry", kind: "fn", insert: "NavEntry($0) {\n    \n}", detail: "Envuelve el contenido de una pantalla en Navigation 3" },
      { label: "NavKey", kind: "type", insert: "NavKey", detail: "Interfaz de destino persistente para rememberNavBackStack" },
      { label: "onDispose", kind: "fn", insert: "onDispose {\n    $0\n}", detail: "Bloque de limpieza obligatorio en DisposableEffect" },
      { label: "IllegalArgumentException", kind: "type", insert: 'IllegalArgumentException("$0")', detail: "Excepción lanzada por require()" },
      { label: "length", kind: "prop", member: true, insert: "length", detail: "Número de caracteres de un String" },
      { label: "size", kind: "prop", member: true, insert: "size", detail: "Número de elementos de List, Set o Map" },
      { label: "indices", kind: "prop", member: true, insert: "indices", detail: "Rango de índices válidos (0..lastIndex)" },
      { label: "lastIndex", kind: "prop", member: true, insert: "lastIndex", detail: "Último índice válido (size - 1)" },
      { label: "isEmpty", kind: "fn", member: true, insert: "isEmpty()", detail: "True si el String o colección está vacío" },
      { label: "isNotEmpty", kind: "fn", member: true, insert: "isNotEmpty()", detail: "True si tiene al menos 1 carácter o elemento" },
      { label: "isBlank", kind: "fn", member: true, insert: "isBlank()", detail: "True si está vacío o solo tiene espacios" },
      { label: "isNotBlank", kind: "fn", member: true, insert: "isNotBlank()", detail: "True si tiene algún carácter visible" },
      { label: "isNullOrEmpty", kind: "fn", member: true, insert: "isNullOrEmpty()", detail: "True si es null o está vacío" },
      { label: "contains", kind: "fn", member: true, insert: "contains($0)", detail: "True si contiene el elemento o subcadena" },
      { label: "containsKey", kind: "fn", member: true, insert: "containsKey($0)", detail: "True si la clave existe en el Map" },
      { label: "containsValue", kind: "fn", member: true, insert: "containsValue($0)", detail: "True si el valor existe en el Map" },
      { label: "indexOf", kind: "fn", member: true, insert: "indexOf($0)", detail: "Índice de primera aparición o -1" },
      { label: "lastIndexOf", kind: "fn", member: true, insert: "lastIndexOf($0)", detail: "Índice de última aparición o -1" },
      { label: "substring", kind: "fn", member: true, insert: "substring($0)", detail: "Extrae subcadena por índices o rango" },
      { label: "substringBeforeLast", kind: "fn", member: true, insert: "substringBeforeLast('$0')", detail: "Texto anterior a la última aparición del separador" },
      { label: "substringAfterLast", kind: "fn", member: true, insert: "substringAfterLast('$0')", detail: "Texto posterior a la última aparición del separador" },
      { label: "removePrefix", kind: "fn", member: true, insert: 'removePrefix("$0")', detail: "Quita un prefijo si existe" },
      { label: "removeSuffix", kind: "fn", member: true, insert: 'removeSuffix("$0")', detail: "Quita un sufijo si existe" },
      { label: "padStart", kind: "fn", member: true, insert: "padStart($0, '0')", detail: "Rellena por la izquierda hasta longitud N" },
      { label: "padEnd", kind: "fn", member: true, insert: "padEnd($0, ' ')", detail: "Rellena por la derecha hasta longitud N" },
      { label: "trimStart", kind: "fn", member: true, insert: "trimStart()", detail: "Quita espacios al principio" },
      { label: "trimEnd", kind: "fn", member: true, insert: "trimEnd()", detail: "Quita espacios al final" },
      { label: "lines", kind: "fn", member: true, insert: "lines()", detail: "Divide texto en lista de líneas" },
      { label: "toInt", kind: "fn", member: true, insert: "toInt()", detail: "Convierte a Int" },
      { label: "toLong", kind: "fn", member: true, insert: "toLong()", detail: "Convierte a Long" },
      { label: "toDouble", kind: "fn", member: true, insert: "toDouble()", detail: "Convierte a Double" },
      { label: "toFloat", kind: "fn", member: true, insert: "toFloat()", detail: "Convierte a Float" },
      { label: "toString", kind: "fn", member: true, insert: "toString()", detail: "Convierte a String" },
      { label: "toBoolean", kind: "fn", member: true, insert: "toBoolean()", detail: "Convierte String a Boolean" },
      { label: "toMutableList", kind: "fn", member: true, insert: "toMutableList()", detail: "Crea una copia mutable de la lista" },
      { label: "toMutableMap", kind: "fn", member: true, insert: "toMutableMap()", detail: "Crea una copia mutable del mapa" },
      { label: "toMutableSet", kind: "fn", member: true, insert: "toMutableSet()", detail: "Crea una copia mutable del conjunto" },
      { label: "add", kind: "fn", member: true, insert: "add($0)", detail: "Añade elemento a colección mutable" },
      { label: "addAll", kind: "fn", member: true, insert: "addAll($0)", detail: "Añade todos los elementos de otra colección" },
      { label: "remove", kind: "fn", member: true, insert: "remove($0)", detail: "Elimina elemento o clave de colección mutable" },
      { label: "removeAt", kind: "fn", member: true, insert: "removeAt($0)", detail: "Elimina elemento en índice" },
      { label: "removeLastOrNull", kind: "fn", member: true, insert: "removeLastOrNull()", detail: "Quita y devuelve el último elemento o null" },
      { label: "clear", kind: "fn", member: true, insert: "clear()", detail: "Vacía la colección mutable" },
      { label: "put", kind: "fn", member: true, insert: "put($0, )", detail: "Inserta o actualiza par clave-valor en MutableMap" },
      { label: "keys", kind: "prop", member: true, insert: "keys", detail: "Conjunto de claves de un Map" },
      { label: "values", kind: "prop", member: true, insert: "values", detail: "Colección de valores de un Map" },
      { label: "entries", kind: "prop", member: true, insert: "entries", detail: "Pares (key, value) de un Map" },
      { label: "sorted", kind: "fn", member: true, insert: "sorted()", detail: "Devuelve lista ordenada ascendentemente" },
      { label: "sortedDescending", kind: "fn", member: true, insert: "sortedDescending()", detail: "Devuelve lista ordenada descendentemente" },
      { label: "last", kind: "fn", member: true, insert: "last()", detail: "Último elemento (lanza si vacía)" },
      { label: "singleOrNull", kind: "fn", member: true, insert: "singleOrNull()", detail: "Único elemento si size == 1, si no null" },
      { label: "indexOfFirst", kind: "fn", member: true, insert: "indexOfFirst { $0 }", detail: "Índice del primer elemento que cumple o -1" },
      { label: "mapIndexed", kind: "fn", member: true, insert: "mapIndexed { idx, item -> $0 }", detail: "Transforma usando índice y valor" },
      { label: "filterNot", kind: "fn", member: true, insert: "filterNot { $0 }", detail: "Conserva los que NO cumplen la condición" },
      { label: "zip", kind: "fn", member: true, insert: "zip($0)", detail: "Empareja dos listas en List<Pair>" },
      { label: "flatten", kind: "fn", member: true, insert: "flatten()", detail: "Aplana lista de listas en una sola lista" },
      { label: "sum", kind: "fn", member: true, insert: "sum()", detail: "Suma todos los números de la colección" },
      { label: "average", kind: "fn", member: true, insert: "average()", detail: "Media aritmética de los números" },
      { label: "maxOrNull", kind: "fn", member: true, insert: "maxOrNull()", detail: "Valor máximo o null si vacía" },
      { label: "minOrNull", kind: "fn", member: true, insert: "minOrNull()", detail: "Valor mínimo o null si vacía" },
      { label: "shuffled", kind: "fn", member: true, insert: "shuffled()", detail: "Devuelve copia barajada aleatoriamente" },
      { label: "coerceIn", kind: "fn", member: true, insert: "coerceIn($0)", detail: "Limita un valor dentro de un rango (ej. 0..100)" },
      { label: "coerceAtLeast", kind: "fn", member: true, insert: "coerceAtLeast($0)", detail: "Garantiza un valor mínimo" },
      { label: "coerceAtMost", kind: "fn", member: true, insert: "coerceAtMost($0)", detail: "Garantiza un valor máximo" },
      { label: "copy", kind: "fn", member: true, insert: "copy($0)", detail: "Crea copia inmutable de data class cambiando campos" },
      { label: "exists", kind: "fn", member: true, insert: "exists()", detail: "True si el File existe en disco" },
      { label: "isFile", kind: "prop", member: true, insert: "isFile", detail: "True si File apunta a un archivo regular" },
      { label: "isDirectory", kind: "prop", member: true, insert: "isDirectory", detail: "True si File apunta a una carpeta" },
      { label: "mkdirs", kind: "fn", member: true, insert: "mkdirs()", detail: "Crea directorios padres si no existen" },
      { label: "delete", kind: "fn", member: true, insert: "delete()", detail: "Elimina el archivo o carpeta" },
      { label: "forEachLine", kind: "fn", member: true, insert: "forEachLine { linea -> $0 }", detail: "Recorre líneas de un File cerrándolo al final" },
      { label: "@Serializable", kind: "kw", insert: "@Serializable\n", detail: "Marca un destino NavKey como serializable para Navigation 3" },
      { label: "collectAsStateWithLifecycle", kind: "fn", member: true, insert: "collectAsStateWithLifecycle()", detail: "Observa StateFlow en Compose respetando el ciclo de vida" },
      { label: "rememberCoroutineScope", kind: "fn", insert: "rememberCoroutineScope()", detail: "Ámbito de corrutinas para acciones de clic en Compose" },
      { label: "CircularProgressIndicator", kind: "fn", insert: "CircularProgressIndicator()", detail: "Indicador circular de carga Material 3" },
    ],

    vb: [
      { label: "Option Strict On", kind: "kw", insert: "Option Strict On", detail: "Exige tipado fuerte en compilación" },
      { label: "Option Infer On", kind: "kw", insert: "Option Infer On", detail: "Habilita inferencia de tipos locales" },
      { label: "OrElse", kind: "kw", insert: "OrElse ", detail: "Operador lógico O en cortocircuito" },
      { label: "Optional", kind: "kw", insert: "Optional ", detail: "Parámetro opcional con valor por defecto" },
      { label: "Overrides", kind: "kw", insert: "Overrides ", detail: "Sobrescribe método heredado" },
      { label: "Order By", kind: "kw", insert: "Order By $0 Descending", detail: "Cláusula de ordenación LINQ" },
      { label: "Console.WriteLine", kind: "fn", insert: "Console.WriteLine($0)", detail: "Imprime línea en consola" },
      { label: "Console.Write", kind: "fn", insert: "Console.Write($0)", detail: "Imprime sin salto de línea" },
      { label: "Dim", kind: "kw", insert: "Dim $0 As ", detail: "Declara variable local" },
      { label: "Const", kind: "kw", insert: "Const $0 As ", detail: "Declara constante" },
      { label: "Function", kind: "kw", insert: "Public Function $0() As \n    \nEnd Function", detail: "Procedimiento que devuelve valor" },
      { label: "Sub", kind: "kw", insert: "Public Sub $0()\n    \nEnd Sub", detail: "Procedimiento sin valor de retorno" },
      { label: "Select Case", kind: "kw", insert: "Select Case $0\n    Case Else\n        \nEnd Select", detail: "Condicional múltiple con rangos" },
      { label: "For Each", kind: "kw", insert: "For Each item In $0\n    \nNext", detail: "Recorre una colección" },
      { label: "Using", kind: "kw", insert: "Using $0\n    \nEnd Using", detail: "Libera recursos IDisposable al salir" },
      { label: "Try", kind: "kw", insert: "Try\n    $0\nCatch ex As Exception\n    \nEnd Try", detail: "Captura de excepciones" },
      { label: "AndAlso", kind: "kw", insert: "AndAlso ", detail: "Operador lógico Y en cortocircuito" },
      { label: "IsNot Nothing", kind: "kw", insert: "IsNot Nothing", detail: "Comprueba referencia no nula" },
      { label: "ByRef", kind: "kw", insert: "ByRef ", detail: "Paso de parámetro por referencia" },
      { label: "ReadOnly Property", kind: "kw", insert: "Public ReadOnly Property $0 As ", detail: "Propiedad de solo lectura" },
      { label: "List(Of T)", kind: "type", insert: "List(Of $0)", detail: "Lista genérica .NET" },
      { label: "Dictionary(Of K, V)", kind: "type", insert: "Dictionary(Of $0, )", detail: "Diccionario genérico .NET" },
      { label: "File.ReadAllLines", kind: "fn", insert: "File.ReadAllLines($0)", detail: "Lee todas las líneas de un fichero" },
      { label: "File.WriteAllText", kind: "fn", insert: "File.WriteAllText($0, )", detail: "Escribe texto en fichero" },
      { label: "JsonSerializer.Deserialize", kind: "fn", insert: "JsonSerializer.Deserialize(Of $0)()", detail: "Deserializa JSON a tipo VB" },
      { label: "JsonSerializer.Serialize", kind: "fn", insert: "JsonSerializer.Serialize($0)", detail: "Serializa objeto a JSON" },
      { label: "SqliteConnection", kind: "type", insert: 'SqliteConnection("Data Source=$0")', detail: "Conexión a base SQLite" },
      { label: "HttpClient", kind: "type", insert: "HttpClient()", detail: "Cliente HTTP .NET" },
      { label: "Math.Round", kind: "fn", insert: "Math.Round($0, 2, MidpointRounding.AwayFromZero)", detail: "Redondeo numérico" },
      { label: "String.IsNullOrWhiteSpace", kind: "fn", insert: "String.IsNullOrWhiteSpace($0)", detail: "Comprueba texto vacío o nulo" },
      { label: "Decimal", kind: "type", insert: "Decimal", detail: "Tipo decimal exacto (sufijo D)" },
      { label: "Integer", kind: "type", insert: "Integer", detail: "Entero de 32 bits" },
      { label: "String", kind: "type", insert: "String", detail: "Cadena de texto" },
      { label: "Boolean", kind: "type", insert: "Boolean", detail: "True o False" },
      { label: "Return", kind: "kw", insert: "Return ", detail: "Devuelve resultado de Function" },
      { label: "Imports", kind: "kw", insert: "Imports ", detail: "Importa un espacio de nombres" },
      { label: "Module", kind: "kw", insert: "Module $0\n    \nEnd Module", detail: "Declara módulo estático VB.NET" },
      { label: "Class", kind: "kw", insert: "Public Class $0\n    \nEnd Class", detail: "Declara una clase" },
      { label: "Interface", kind: "kw", insert: "Public Interface I$0\n    \nEnd Interface", detail: "Declara una interfaz" },
      { label: "Sub New", kind: "kw", insert: "Public Sub New($0)\n    \nEnd Sub", detail: "Constructor de clase" },
      { label: "Property", kind: "kw", insert: "Public Property $0 As ", detail: "Propiedad de lectura y escritura" },
      { label: "If", kind: "kw", insert: "If $0 Then\n    \nEnd If", detail: "Condicional If / Then / End If" },
      { label: "ElseIf", kind: "kw", insert: "ElseIf $0 Then", detail: "Rama condicional alternativa" },
      { label: "For", kind: "kw", insert: "For i As Integer = 1 To $0\n    \nNext", detail: "Bucle contador inclusivo" },
      { label: "While", kind: "kw", insert: "While $0\n    \nEnd While", detail: "Bucle condicional" },
      { label: "Throw New", kind: "kw", insert: 'Throw New ArgumentException("$0")', detail: "Lanza una excepción" },
      { label: "Nothing", kind: "kw", insert: "Nothing", detail: "Valor nulo / por defecto en VB" },
      { label: "Is Nothing", kind: "kw", insert: "Is Nothing", detail: "Comprueba si referencia es nula" },
      { label: "ByVal", kind: "kw", insert: "ByVal ", detail: "Paso de parámetro por valor" },
      { label: "Shared", kind: "kw", insert: "Shared ", detail: "Miembro estático de clase (como static)" },
      { label: "CInt", kind: "fn", insert: "CInt($0)", detail: "Convierte expresión a Integer" },
      { label: "CDec", kind: "fn", insert: "CDec($0)", detail: "Convierte expresión a Decimal" },
      { label: "CDbl", kind: "fn", insert: "CDbl($0)", detail: "Convierte expresión a Double" },
      { label: "CStr", kind: "fn", insert: "CStr($0)", detail: "Convierte expresión a String" },
      { label: "NameOf", kind: "fn", insert: "NameOf($0)", detail: "Devuelve el nombre del símbolo en texto" },
      { label: "String.Join", kind: "fn", insert: 'String.Join(", ", $0)', detail: "Une colección en un String" },
      { label: "Trim", kind: "fn", insert: "Trim()", detail: "Quita espacios de los bordes" },
      { label: "Split", kind: "fn", insert: "Split($0)", detail: "Divide cadena en array" },
      { label: "Replace", kind: "fn", insert: "Replace($0, )", detail: "Reemplaza subcadenas" },
      { label: "ToLower", kind: "fn", insert: "ToLowerInvariant()", detail: "Convierte a minúsculas" },
      { label: "ToUpper", kind: "fn", insert: "ToUpperInvariant()", detail: "Convierte a mayúsculas" },
      { label: "Contains", kind: "fn", insert: "Contains($0)", detail: "Comprueba si contiene subcadena/elemento" },
      { label: "StartsWith", kind: "fn", insert: "StartsWith($0)", detail: "Comprueba prefijo" },
      { label: "EndsWith", kind: "fn", insert: "EndsWith($0)", detail: "Comprueba sufijo" },
      { label: "TryParse", kind: "fn", insert: "TryParse($0, val)", detail: "Conversión segura sin excepciones" },
      { label: "Math.Abs", kind: "fn", insert: "Math.Abs($0)", detail: "Valor absoluto" },
      { label: "Math.Max", kind: "fn", insert: "Math.Max($0, )", detail: "Máximo entre dos valores" },
      { label: "Math.Min", kind: "fn", insert: "Math.Min($0, )", detail: "Mínimo entre dos valores" },
      { label: "File.Exists", kind: "fn", insert: "File.Exists($0)", detail: "Comprueba si existe el fichero" },
      { label: "File.ReadAllText", kind: "fn", insert: "File.ReadAllText($0)", detail: "Lee fichero entero como texto" },
      { label: "From", kind: "kw", insert: "From x In $0\nWhere \nSelect x", detail: "Consulta LINQ en sintaxis VB" },
      { label: "Group By", kind: "kw", insert: "Group x By k = $0 Into Count()", detail: "Agrupación LINQ en VB" },
      { label: "ToList", kind: "fn", insert: "ToList()", detail: "Materializa consulta en List(Of T)" },
      { label: "ToDictionary", kind: "fn", insert: "ToDictionary(Function(x) $0)", detail: "Convierte consulta en Dictionary" },
      { label: "DateTime.Now", kind: "prop", insert: "DateTime.Now", detail: "Fecha y hora local actual" },
      { label: "vbLf", kind: "prop", insert: "vbLf", detail: "Salto de línea Unix (\\n)" },
      { label: "CultureInfo.InvariantCulture", kind: "prop", insert: "CultureInfo.InvariantCulture", detail: "Usa punto decimal sin depender del idioma" },
      { label: "MidpointRounding.AwayFromZero", kind: "prop", insert: "MidpointRounding.AwayFromZero", detail: "Redondeo comercial (0.5 hacia arriba)" },
      { label: "Double", kind: "type", insert: "Double", detail: "Decimal de doble precisión en coma flotante" },
      { label: "Decimal.TryParse", kind: "fn", insert: "Decimal.TryParse($0, NumberStyles.Number, CultureInfo.InvariantCulture, valor)", detail: "Parsea texto a Decimal sin lanzar excepción" },
      { label: "Integer.TryParse", kind: "fn", insert: "Integer.TryParse($0, valor)", detail: "Parsea texto a Integer sin lanzar excepción" },
      { label: "Continue For", kind: "kw", insert: "Continue For", detail: "Salta a la siguiente iteración del bucle For" },
      { label: "Exit For", kind: "kw", insert: "Exit For", detail: "Sale inmediatamente del bucle For" },
      { label: "StreamWriter", kind: "type", insert: "StreamWriter($0, append:=False, encoding:=New UTF8Encoding(False))", detail: "Escribe texto UTF-8 sin BOM" },
      { label: "StreamReader", kind: "type", insert: "StreamReader($0, Encoding.UTF8)", detail: "Lee texto UTF-8 línea a línea" },
      { label: "File.ReadLines", kind: "fn", insert: "File.ReadLines($0, Encoding.UTF8)", detail: "Lee líneas en streaming sin cargar todo el archivo" },
      { label: "File.WriteAllLines", kind: "fn", insert: "File.WriteAllLines($0, lineas, New UTF8Encoding(False))", detail: "Escribe una lista de líneas en UTF-8" },
      { label: "JsonSerializerOptions", kind: "type", insert: "JsonSerializerOptions With { .PropertyNameCaseInsensitive = True, .WriteIndented = True }", detail: "Opciones de System.Text.Json en VB" },
      { label: "Parameters.AddWithValue", kind: "fn", insert: 'Parameters.AddWithValue("@$0", )', detail: "Añade parámetro SQL seguro en SQLite" },
      { label: "ExecuteNonQuery", kind: "fn", insert: "ExecuteNonQuery()", detail: "Ejecuta INSERT/UPDATE/DELETE en SQLite" },
      { label: "ExecuteScalar", kind: "fn", insert: "ExecuteScalar()", detail: "Obtiene un único valor desde SQLite" },
      { label: "ExecuteReader", kind: "fn", insert: "ExecuteReader()", detail: "Lee filas de un SELECT en SQLite" },
      { label: "BeginTransaction", kind: "fn", insert: "BeginTransaction()", detail: "Inicia transacción ACID en SQLite" },
      { label: "Async Function", kind: "kw", insert: "Public Async Function $0() As Task(Of )\n    \nEnd Function", detail: "Función asíncrona que usa Await" },
      { label: "Await", kind: "kw", insert: "Await ", detail: "Espera una Task sin bloquear el hilo" },
      { label: "OrderByDescending", kind: "fn", insert: "OrderByDescending(Function(x) $0)", detail: "LINQ: orden descendente" },
      { label: "ThenBy", kind: "fn", insert: "ThenBy(Function(x) $0)", detail: "LINQ: criterio secundario de ordenación" },
      { label: "TryGetValue", kind: "fn", insert: "TryGetValue($0, valor)", detail: "Busca clave en Dictionary sin lanzar excepción" },
      { label: "If(cond, a, b)", kind: "fn", insert: "If($0, , )", detail: "Operador ternario en línea de VB.NET" },
      { label: "Me", kind: "kw", insert: "Me.", detail: "Referencia a la instancia actual de la clase" },
      { label: "Length", kind: "prop", member: true, insert: "Length", detail: "Longitud de String o Array" },
      { label: "Count", kind: "prop", member: true, insert: "Count", detail: "Cantidad de elementos de List/Dictionary" },
      { label: "Substring", kind: "fn", member: true, insert: "Substring($0)", detail: "Extrae subcadena desde índice base 0" },
      { label: "IndexOf", kind: "fn", member: true, insert: 'IndexOf("$0")', detail: "Posición de subcadena o -1" },
      { label: "Add", kind: "fn", member: true, insert: "Add($0)", detail: "Añade elemento a List/Dictionary" },
      { label: "Remove", kind: "fn", member: true, insert: "Remove($0)", detail: "Elimina elemento de colección" },
      { label: "Clear", kind: "fn", member: true, insert: "Clear()", detail: "Vacía colección" },
      { label: "ContainsKey", kind: "fn", member: true, insert: "ContainsKey($0)", detail: "True si la clave existe en Dictionary" },
      { label: "ToString", kind: "fn", member: true, insert: "ToString($0)", detail: "Convierte a texto" },
      { label: "Where", kind: "fn", member: true, insert: "Where(Function(x) $0)", detail: "LINQ: filtra elementos" },
      { label: "Select", kind: "fn", member: true, insert: "Select(Function(x) $0)", detail: "LINQ: proyecta cada elemento" },
      { label: "Sum", kind: "fn", member: true, insert: "Sum(Function(x) $0)", detail: "LINQ: suma valores" },
      { label: "Average", kind: "fn", member: true, insert: "Average(Function(x) $0)", detail: "LINQ: media aritmética" },
      { label: "Distinct", kind: "fn", member: true, insert: "Distinct()", detail: "LINQ: elimina duplicados" },
      { label: "Skip", kind: "fn", member: true, insert: "Skip($0)", detail: "LINQ: salta los primeros N elementos" },
      { label: "Take", kind: "fn", member: true, insert: "Take($0)", detail: "LINQ: toma los primeros N elementos" },
      { label: "FirstOrDefault", kind: "fn", member: true, insert: "FirstOrDefault($0)", detail: "LINQ: primer elemento o Nothing" },
      { label: "Any", kind: "fn", member: true, insert: "Any($0)", detail: "LINQ: True si existe algún elemento" },
      { label: "All", kind: "fn", member: true, insert: "All(Function(x) $0)", detail: "LINQ: True si todos cumplen condición" },
    ],

    al: [
      { label: "OnValidate", kind: "fn", insert: "trigger OnValidate()\nbegin\n    $0\nend;", detail: "Trigger al validar un campo" },
      { label: "OnInsert", kind: "fn", insert: "trigger OnInsert()\nbegin\n    $0\nend;", detail: "Trigger al insertar registro" },
      { label: "OnModify", kind: "fn", insert: "trigger OnModify()\nbegin\n    $0\nend;", detail: "Trigger al modificar registro" },
      { label: "OnDelete", kind: "fn", insert: "trigger OnDelete()\nbegin\n    $0\nend;", detail: "Trigger al eliminar registro" },
      { label: "OnRun", kind: "fn", insert: "trigger OnRun()\nbegin\n    $0\nend;", detail: "Punto de entrada de un codeunit" },
      { label: "OnAction", kind: "fn", insert: "trigger OnAction()\nbegin\n    $0\nend;", detail: "Trigger de botón de acción en page" },
      { label: "Option", kind: "type", insert: "Option", detail: "Tipo de opciones enumeradas" },
      { label: "of", kind: "kw", insert: "of ", detail: "Usado en case ... of / List of [Text]" },
      { label: "or", kind: "kw", insert: "or ", detail: "Operador lógico O" },
      { label: "Message", kind: "fn", insert: "Message('$0');", detail: "Muestra mensaje al usuario" },
      { label: "Error", kind: "fn", insert: "Error('$0');", detail: "Detiene ejecución y revierte transacción" },
      { label: "StrSubstNo", kind: "fn", insert: "StrSubstNo('%1', $0)", detail: "Formatea texto con marcadores %1, %2..." },
      { label: "Format", kind: "fn", insert: "Format($0)", detail: "Convierte cualquier valor a Text" },
      { label: "Evaluate", kind: "fn", insert: "Evaluate($0, )", detail: "Parsea Text a otro tipo (devuelve Boolean)" },
      { label: "Round", kind: "fn", insert: "Round($0, 0.01)", detail: "Redondea Decimal con precisión" },
      { label: "CopyStr", kind: "fn", insert: "CopyStr($0, 1, )", detail: "Extrae subcadena (índice base 1)" },
      { label: "DelChr", kind: "fn", insert: "DelChr($0, '<>', ' ')", detail: "Elimina caracteres indicados" },
      { label: "IncStr", kind: "fn", insert: "IncStr($0)", detail: "Incrementa número final de un Code" },
      { label: "SetRange", kind: "fn", insert: "SetRange($0, );", detail: "Aplica filtro de igualdad o rango en Record" },
      { label: "SetFilter", kind: "fn", insert: "SetFilter($0, '>=%1', );", detail: "Aplica filtro con expresión AL" },
      { label: "FindSet", kind: "fn", insert: "FindSet()", detail: "Obtiene conjunto filtrado de registros" },
      { label: "FindFirst", kind: "fn", insert: "FindFirst()", detail: "Obtiene el primer registro que cumple el filtro" },
      { label: "Next", kind: "fn", insert: "Next()", detail: "Avanza al siguiente registro del Record" },
      { label: "Get", kind: "fn", insert: "Get($0)", detail: "Busca registro por clave primaria" },
      { label: "Insert", kind: "fn", insert: "Insert(true);", detail: "Inserta registro ejecutando OnInsert" },
      { label: "Modify", kind: "fn", insert: "Modify(true);", detail: "Guarda cambios ejecutando OnModify" },
      { label: "Delete", kind: "fn", insert: "Delete(true);", detail: "Elimina registro actual" },
      { label: "CalcSums", kind: "fn", insert: "CalcSums($0);", detail: "Suma campo decimal sobre registros filtrados" },
      { label: "TestField", kind: "fn", insert: "TestField($0);", detail: "Lanza error si el campo está vacío o distinto" },
      { label: "Validate", kind: "fn", insert: "Validate($0, );", detail: "Asigna campo ejecutando OnValidate" },
      { label: "Init", kind: "fn", insert: "Init();", detail: "Inicializa campos por defecto del Record" },
      { label: "Reset", kind: "fn", insert: "Reset();", detail: "Limpia filtros y clave del Record" },
      { label: "procedure", kind: "kw", insert: "procedure $0()\nbegin\n    \nend;", detail: "Declara un procedimiento AL" },
      { label: "local procedure", kind: "kw", insert: "local procedure $0()\nbegin\n    \nend;", detail: "Procedimiento privado del objeto" },
      { label: "table", kind: "kw", insert: 'table 50100 "$0"\n{\n    DataClassification = CustomerContent;\n    fields\n    {\n        \n    }\n}', detail: "Declara objeto tabla de BC" },
      { label: "tableextension", kind: "kw", insert: 'tableextension 50100 "$0" extends ""\n{\n    fields\n    {\n        \n    }\n}', detail: "Extiende una tabla estándar" },
      { label: "page", kind: "kw", insert: 'page 50100 "$0"\n{\n    PageType = List;\n    SourceTable = ;\n}', detail: "Declara una página de BC" },
      { label: "codeunit", kind: "kw", insert: 'codeunit 50100 "$0"\n{\n    \n}', detail: "Declara un codeunit de lógica" },
      { label: "exit", kind: "kw", insert: "exit($0);", detail: "Devuelve valor desde procedure" },
      { label: "IntegrationEvent", kind: "prop", insert: "[IntegrationEvent(false, false)]", detail: "Atributo de evento publicador" },
      { label: "EventSubscriber", kind: "prop", insert: "[EventSubscriber(ObjectType::Codeunit, Codeunit::$0, '', '', false, false)]", detail: "Atributo de suscriptor de evento" },
      { label: "DataClassification", kind: "prop", insert: "DataClassification = CustomerContent;", detail: "Clasificación RGPD obligatoria en campos" },
      { label: "ApplicationArea", kind: "prop", insert: "ApplicationArea = All;", detail: "Hace visible el campo/acción en BC" },
      { label: "enum", kind: "kw", insert: 'enum 50100 "$0"\n{\n    Extensible = true;\n    value(0; " ") { }\n}', detail: "Declara enumeración extensible de BC" },
      { label: "pageextension", kind: "kw", insert: 'pageextension 50100 "$0" extends ""\n{\n    layout\n    {\n        \n    }\n}', detail: "Extiende una página estándar de BC" },
      { label: "fields", kind: "kw", insert: "fields\n{\n    field(1; \"$0\"; Code[20]) { }\n}", detail: "Bloque de campos de tabla" },
      { label: "keys", kind: "kw", insert: 'keys\n{\n    key(PK; "$0") { Clustered = true; }\n}', detail: "Claves primarias y secundarias" },
      { label: "layout", kind: "kw", insert: "layout\n{\n    area(Content)\n    {\n        $0\n    }\n}", detail: "Estructura visual de página BC" },
      { label: "actions", kind: "kw", insert: "actions\n{\n    area(Processing)\n    {\n        action($0)\n        {\n            ApplicationArea = All;\n            trigger OnAction()\n            begin\n                \n            end;\n        }\n    }\n}", detail: "Botones de acción de página BC" },
      { label: "repeat", kind: "kw", insert: "repeat\n    $0\nuntil .Next() = 0;", detail: "Bucle estándar de recorrido de Record" },
      { label: "foreach", kind: "kw", insert: "foreach $0 in  do\n    ;", detail: "Recorre List o claves de Dictionary" },
      { label: "case", kind: "kw", insert: "case $0 of\n    else\n        ;\nend;", detail: "Selección múltiple con rangos en AL" },
      { label: "Confirm", kind: "fn", insert: "Confirm('$0', false)", detail: "Pregunta Sí/No al usuario" },
      { label: "Abs", kind: "fn", insert: "Abs($0)", detail: "Valor absoluto numérico" },
      { label: "StrLen", kind: "fn", insert: "StrLen($0)", detail: "Longitud de cadena Text/Code" },
      { label: "StrPos", kind: "fn", insert: "StrPos($0, '')", detail: "Posición base 1 de subcadena (0 si no existe)" },
      { label: "UpperCase", kind: "fn", insert: "UpperCase($0)", detail: "Convierte Text a mayúsculas" },
      { label: "LowerCase", kind: "fn", insert: "LowerCase($0)", detail: "Convierte Text a minúsculas" },
      { label: "PadStr", kind: "fn", insert: "PadStr($0, 10, ' ')", detail: "Rellena texto hasta longitud" },
      { label: "Today", kind: "fn", insert: "Today()", detail: "Fecha actual del sistema" },
      { label: "WorkDate", kind: "fn", insert: "WorkDate()", detail: "Fecha de trabajo activa en BC" },
      { label: "CalcDate", kind: "fn", insert: "CalcDate('<+30D>', $0)", detail: "Calcula fecha relativa (ej. +30D, CM)" },
      { label: "FindLast", kind: "fn", insert: "FindLast()", detail: "Obtiene el último registro del filtro" },
      { label: "IsEmpty", kind: "fn", insert: "IsEmpty()", detail: "True si no hay registros en el filtro" },
      { label: "Count", kind: "fn", insert: "Count()", detail: "Cuenta registros del filtro actual" },
      { label: "DeleteAll", kind: "fn", insert: "DeleteAll(true);", detail: "Elimina todos los registros filtrados" },
      { label: "ModifyAll", kind: "fn", insert: "ModifyAll($0, );", detail: "Modifica un campo en todos los filtrados" },
      { label: "SetCurrentKey", kind: "fn", insert: "SetCurrentKey($0);", detail: "Ordena el Record por los campos indicados" },
      { label: "SetAscending", kind: "fn", insert: "SetAscending($0, false);", detail: "Cambia sentido ascendente/descendente" },
      { label: "Clear", kind: "fn", insert: "Clear($0);", detail: "Reinicia variable o Record a valor inicial" },
      { label: "Record", kind: "type", insert: 'Record "$0"', detail: "Variable de tabla de Business Central" },
      { label: "List", kind: "type", insert: "List of [$0]", detail: "Lista dinámica base 1 en AL" },
      { label: "Dictionary", kind: "type", insert: "Dictionary of [$0, ]", detail: "Diccionario clave-valor en AL" },
      { label: "HttpClient", kind: "type", insert: "HttpClient", detail: "Cliente HTTP integrado en AL" },
      { label: "HttpResponseMessage", kind: "type", insert: "HttpResponseMessage", detail: "Respuesta HTTP de HttpClient" },
      { label: "JsonObject", kind: "type", insert: "JsonObject", detail: "Objeto JSON nativo en AL" },
      { label: "JsonArray", kind: "type", insert: "JsonArray", detail: "Array JSON (índice base 0 en AL)" },
      { label: "JsonToken", kind: "type", insert: "JsonToken", detail: "Nodo genérico JSON en AL" },
      { label: "Caption", kind: "prop", insert: "Caption = '$0';", detail: "Etiqueta visible del objeto o campo" },
      { label: "ToolTip", kind: "prop", insert: "ToolTip = '$0';", detail: "Texto de ayuda contextual en BC" },
      { label: "TableRelation", kind: "prop", insert: 'TableRelation = "$0";', detail: "Relación foránea con otra tabla BC" },
      { label: "OnOpenPage", kind: "fn", insert: "trigger OnOpenPage()\nbegin\n    $0\nend;", detail: "Se ejecuta al abrir una página BC" },
      { label: "OnAfterGetRecord", kind: "fn", insert: "trigger OnAfterGetRecord()\nbegin\n    $0\nend;", detail: "Se ejecuta por cada fila leída en página" },
      { label: "begin ... end", kind: "snip", insert: "begin\n    $0\nend;", detail: "Bloque de sentencias AL" },
      { label: "if ... then", kind: "snip", insert: "if $0 then begin\n    \nend;", detail: "Condicional con bloque begin/end" },
      { label: "for ... to", kind: "snip", insert: "for i := 1 to $0 do begin\n    \nend;", detail: "Bucle contador inclusivo en AL" },
      { label: "AddRange", kind: "fn", insert: "AddRange($0);", detail: "Añade varios elementos de golpe a una List" },
      { label: "ContainsKey", kind: "fn", insert: "ContainsKey($0)", detail: "Comprueba si una clave existe en Dictionary" },
      { label: "PageType", kind: "prop", insert: "PageType = $0;", detail: "Tipo de página BC (List, Card, Document...)" },
      { label: "SourceTable", kind: "prop", insert: 'SourceTable = "$0";', detail: "Tabla origen enlazada a una page" },
      { label: "UsageCategory", kind: "prop", insert: "UsageCategory = Lists;", detail: "Hace buscable la página en el buscador de BC" },
      { label: "addafter", kind: "kw", insert: 'addafter("$0")\n{\n    \n}', detail: "Inserta campos/acciones después de un control en pageextension" },
      { label: "addbefore", kind: "kw", insert: 'addbefore("$0")\n{\n    \n}', detail: "Inserta campos/acciones antes de un control en pageextension" },
      { label: "addlast", kind: "kw", insert: 'addlast($0)\n{\n    \n}', detail: "Añade al final de un grupo o área en pageextension" },
      { label: "modify", kind: "kw", insert: 'modify("$0")\n{\n    \n}', detail: "Modifica propiedades de un campo existente en pageextension" },
      { label: "group", kind: "kw", insert: 'group($0)\n{\n    \n}', detail: "Agrupa campos en una Card/Document page" },
      { label: "repeater", kind: "kw", insert: 'repeater($0)\n{\n    \n}', detail: "Tabla de filas en una List page" },
      { label: "ReadFrom", kind: "fn", insert: "ReadFrom($0)", detail: "Parsea texto JSON dentro de JsonObject/JsonArray" },
      { label: "WriteTo", kind: "fn", insert: "WriteTo($0);", detail: "Serializa JsonObject/JsonArray a Text" },
      { label: "AsValue", kind: "fn", insert: "AsValue()", detail: "Convierte JsonToken a JsonValue" },
      { label: "AsText", kind: "fn", insert: "AsText()", detail: "Extrae valor Text de un JsonValue" },
      { label: "AsInteger", kind: "fn", insert: "AsInteger()", detail: "Extrae valor Integer de un JsonValue" },
      { label: "AsDecimal", kind: "fn", insert: "AsDecimal()", detail: "Extrae valor Decimal de un JsonValue" },
      { label: "AsObject", kind: "fn", insert: "AsObject()", detail: "Convierte JsonToken a JsonObject" },
      { label: "IsSuccessStatusCode", kind: "prop", insert: "IsSuccessStatusCode()", detail: "True si HttpResponseMessage devolvió HTTP 2xx" },
    ],

    sql: [
      { label: "SELECT", kind: "kw", insert: "SELECT $0", detail: "Elige columnas o expresiones a proyectar" },
      { label: "FROM", kind: "kw", insert: "FROM $0", detail: "Tabla o subconsulta de origen" },
      { label: "WHERE", kind: "kw", insert: "WHERE $0", detail: "Filtra filas antes de agrupar" },
      { label: "ORDER BY", kind: "kw", insert: "ORDER BY $0 DESC", detail: "Ordena el resultado final" },
      { label: "OR", kind: "kw", insert: "OR ", detail: "Operador lógico O en condiciones" },
      { label: "ON", kind: "kw", insert: "ON $0", detail: "Condición de unión en JOIN" },
      { label: "OFFSET", kind: "kw", insert: "OFFSET $0", detail: "Salta N filas junto con LIMIT" },
      { label: "OVER", kind: "kw", insert: "OVER (PARTITION BY $0 ORDER BY )", detail: "Cláusula de función ventana" },
      { label: "GROUP BY", kind: "kw", insert: "GROUP BY $0", detail: "Agrupa filas para funciones agregadas" },
      { label: "HAVING", kind: "kw", insert: "HAVING $0", detail: "Filtra grupos ya agregados" },
      { label: "LIMIT", kind: "kw", insert: "LIMIT $0", detail: "Limita el número máximo de filas" },
      { label: "DISTINCT", kind: "kw", insert: "DISTINCT ", detail: "Elimina filas duplicadas" },
      { label: "INNER JOIN", kind: "kw", insert: "INNER JOIN $0 ON ", detail: "Cruza filas con coincidencia en ambas tablas" },
      { label: "LEFT JOIN", kind: "kw", insert: "LEFT JOIN $0 ON ", detail: "Conserva todas las filas de la tabla izquierda" },
      { label: "WITH", kind: "kw", insert: "WITH $0 AS (\n    SELECT \n)\nSELECT * FROM ;", detail: "Expresión de tabla común (CTE)" },
      { label: "CASE WHEN", kind: "kw", insert: "CASE WHEN $0 THEN '' ELSE '' END", detail: "Condicional por fila" },
      { label: "BETWEEN", kind: "kw", insert: "BETWEEN $0 AND ", detail: "Rango inclusivo de valores" },
      { label: "LIKE", kind: "kw", insert: "LIKE '%$0%'", detail: "Búsqueda por patrón (% y _)" },
      { label: "IS NULL", kind: "kw", insert: "IS NULL", detail: "Comprueba valor nulo" },
      { label: "IS NOT NULL", kind: "kw", insert: "IS NOT NULL", detail: "Comprueba valor no nulo" },
      { label: "UNION ALL", kind: "kw", insert: "UNION ALL\n", detail: "Combina resultados manteniendo duplicados" },
      { label: "INSERT INTO", kind: "kw", insert: "INSERT INTO $0 () VALUES ();", detail: "Inserta nuevas filas en una tabla" },
      { label: "UPDATE", kind: "kw", insert: "UPDATE $0 SET  WHERE ;", detail: "Modifica filas existentes" },
      { label: "DELETE FROM", kind: "kw", insert: "DELETE FROM $0 WHERE ;", detail: "Elimina filas que cumplen WHERE" },
      { label: "CREATE TABLE", kind: "kw", insert: "CREATE TABLE $0 (\n    id INTEGER PRIMARY KEY,\n    \n);", detail: "Crea una tabla con restricciones" },
      { label: "COUNT", kind: "fn", insert: "COUNT($0)", detail: "Cuenta filas o valores no nulos" },
      { label: "SUM", kind: "fn", insert: "SUM($0)", detail: "Suma valores de un grupo" },
      { label: "AVG", kind: "fn", insert: "AVG($0)", detail: "Media aritmética de un grupo" },
      { label: "MIN", kind: "fn", insert: "MIN($0)", detail: "Valor mínimo" },
      { label: "MAX", kind: "fn", insert: "MAX($0)", detail: "Valor máximo" },
      { label: "ROUND", kind: "fn", insert: "ROUND($0, 2)", detail: "Redondea a N decimales" },
      { label: "COALESCE", kind: "fn", insert: "COALESCE($0, 0)", detail: "Devuelve el primer valor no NULL" },
      { label: "IFNULL", kind: "fn", insert: "IFNULL($0, 0)", detail: "Sustituye NULL por valor por defecto" },
      { label: "LOWER", kind: "fn", insert: "LOWER($0)", detail: "Convierte texto a minúsculas" },
      { label: "UPPER", kind: "fn", insert: "UPPER($0)", detail: "Convierte texto a mayúsculas" },
      { label: "LENGTH", kind: "fn", insert: "LENGTH($0)", detail: "Longitud de cadena" },
      { label: "SUBSTR", kind: "fn", insert: "SUBSTR($0, 1, )", detail: "Subcadena (posición base 1)" },
      { label: "TRIM", kind: "fn", insert: "TRIM($0)", detail: "Quita espacios de los extremos" },
      { label: "REPLACE", kind: "fn", insert: "REPLACE($0, '', '')", detail: "Reemplaza subcadenas" },
      { label: "GROUP_CONCAT", kind: "fn", insert: "GROUP_CONCAT($0, ', ')", detail: "Concatena valores del grupo en texto" },
      { label: "ROW_NUMBER", kind: "fn", insert: "ROW_NUMBER() OVER (ORDER BY $0)", detail: "Numera filas secuencialmente" },
      { label: "RANK", kind: "fn", insert: "RANK() OVER (ORDER BY $0)", detail: "Ranking con saltos en empates" },
      { label: "DENSE_RANK", kind: "fn", insert: "DENSE_RANK() OVER (ORDER BY $0)", detail: "Ranking sin saltos en empates" },
      { label: "PRIMARY KEY", kind: "kw", insert: "PRIMARY KEY", detail: "Clave primaria de la tabla" },
      { label: "FOREIGN KEY", kind: "kw", insert: "FOREIGN KEY ($0) REFERENCES ()", detail: "Clave foránea referencial" },
      { label: "CHECK", kind: "kw", insert: "CHECK ($0)", detail: "Restricción de validación de columna" },
      { label: "DEFAULT", kind: "kw", insert: "DEFAULT ", detail: "Valor por defecto de columna" },
      { label: "AND", kind: "kw", insert: "AND ", detail: "Operador lógico Y" },
      { label: "NOT", kind: "kw", insert: "NOT ", detail: "Negación lógica" },
      { label: "IN", kind: "kw", insert: "IN ($0)", detail: "Pertenece a conjunto de valores o subconsulta" },
      { label: "NOT IN", kind: "kw", insert: "NOT IN ($0)", detail: "Excluye valores del conjunto" },
      { label: "EXISTS", kind: "kw", insert: "EXISTS (SELECT 1 FROM $0 WHERE )", detail: "True si la subconsulta devuelve filas" },
      { label: "NOT EXISTS", kind: "kw", insert: "NOT EXISTS (SELECT 1 FROM $0 WHERE )", detail: "True si la subconsulta no devuelve filas" },
      { label: "AS", kind: "kw", insert: "AS ", detail: "Alias de columna o tabla" },
      { label: "ASC", kind: "kw", insert: "ASC", detail: "Orden ascendente" },
      { label: "DESC", kind: "kw", insert: "DESC", detail: "Orden descendente" },
      { label: "CROSS JOIN", kind: "kw", insert: "CROSS JOIN $0", detail: "Producto cartesiano entre tablas" },
      { label: "UNION", kind: "kw", insert: "UNION\n", detail: "Une consultas eliminando duplicados" },
      { label: "INTERSECT", kind: "kw", insert: "INTERSECT\n", detail: "Filas presentes en ambas consultas" },
      { label: "EXCEPT", kind: "kw", insert: "EXCEPT\n", detail: "Filas de la primera que no están en la segunda" },
      { label: "RECURSIVE", kind: "kw", insert: "WITH RECURSIVE $0() AS (\n    \n)\nSELECT * FROM ;", detail: "CTE recursiva para jerarquías/series" },
      { label: "CAST", kind: "fn", insert: "CAST($0 AS REAL)", detail: "Convierte expresión a otro tipo SQL" },
      { label: "ABS", kind: "fn", insert: "ABS($0)", detail: "Valor absoluto" },
      { label: "NULLIF", kind: "fn", insert: "NULLIF($0, 0)", detail: "Devuelve NULL si dos valores son iguales (evita /0)" },
      { label: "IIF", kind: "fn", insert: "IIF($0, '', '')", detail: "Condicional corto SQLite (cond, si, no)" },
      { label: "INSTR", kind: "fn", insert: "INSTR($0, '')", detail: "Posición base 1 de subcadena" },
      { label: "TYPEOF", kind: "fn", insert: "TYPEOF($0)", detail: "Devuelve tipo real SQLite del valor" },
      { label: "DATE", kind: "fn", insert: "DATE($0)", detail: "Formatea o calcula fecha YYYY-MM-DD" },
      { label: "STRFTIME", kind: "fn", insert: "STRFTIME('%Y-%m', $0)", detail: "Extrae partes de fecha/hora con formato" },
      { label: "LAG", kind: "fn", insert: "LAG($0) OVER (ORDER BY )", detail: "Valor de la fila anterior en ventana" },
      { label: "LEAD", kind: "fn", insert: "LEAD($0) OVER (ORDER BY )", detail: "Valor de la fila siguiente en ventana" },
      { label: "PARTITION BY", kind: "kw", insert: "PARTITION BY $0", detail: "Reinicia función ventana por grupo" },
      { label: "CREATE VIEW", kind: "kw", insert: "CREATE VIEW $0 AS\nSELECT ;", detail: "Crea vista consultable" },
      { label: "CREATE INDEX", kind: "kw", insert: "CREATE INDEX idx_$0 ON ();", detail: "Crea índice para acelerar búsquedas" },
      { label: "DROP TABLE IF EXISTS", kind: "kw", insert: "DROP TABLE IF EXISTS $0;", detail: "Elimina tabla si existe" },
      { label: "ALTER TABLE", kind: "kw", insert: "ALTER TABLE $0 ADD COLUMN ;", detail: "Modifica estructura de tabla" },
      { label: "INSERT OR REPLACE", kind: "kw", insert: "INSERT OR REPLACE INTO $0 () VALUES ();", detail: "Upsert en SQLite por clave única" },
      { label: "NOT NULL", kind: "kw", insert: "NOT NULL", detail: "Prohíbe valores nulos en columna" },
      { label: "UNIQUE", kind: "kw", insert: "UNIQUE", detail: "Exige valores únicos en columna" },
      { label: "AUTOINCREMENT", kind: "kw", insert: "AUTOINCREMENT", detail: "Incremento automático estricto" },
      { label: "ON DELETE CASCADE", kind: "kw", insert: "ON DELETE CASCADE", detail: "Borra filas hijas al borrar la padre" },
      { label: "EXPLAIN QUERY PLAN", kind: "kw", insert: "EXPLAIN QUERY PLAN\nSELECT $0;", detail: "Muestra si SQLite usa índices o SCAN" },
      { label: "PRAGMA table_info", kind: "fn", insert: "PRAGMA table_info($0);", detail: "Inspecciona columnas de una tabla" },
      { label: "json_extract", kind: "fn", insert: "json_extract($0, '$.')", detail: "Extrae campo de texto JSON en SQLite" },
      { label: "json_each", kind: "fn", insert: "json_each($0)", detail: "Despliega array/objeto JSON en filas" },
      { label: "COUNT(*)", kind: "fn", insert: "COUNT(*)", detail: "Cuenta todas las filas del grupo (incluyendo NULL)" },
      { label: "COUNT(DISTINCT)", kind: "fn", insert: "COUNT(DISTINCT $0)", detail: "Cuenta valores distintos sin duplicados" },
      { label: "CREATE TABLE IF NOT EXISTS", kind: "kw", insert: "CREATE TABLE IF NOT EXISTS $0 (\n    id INTEGER PRIMARY KEY,\n    \n);", detail: "Crea la tabla solo si todavía no existe" },
      { label: "PRAGMA foreign_keys = ON", kind: "kw", insert: "PRAGMA foreign_keys = ON;", detail: "Activa la comprobación de claves foráneas en SQLite" },
      { label: "INSERT OR IGNORE", kind: "kw", insert: "INSERT OR IGNORE INTO $0 () VALUES ();", detail: "Inserta ignorando filas que violen clave única" },
      { label: "DATETIME", kind: "fn", insert: "DATETIME($0)", detail: "Formatea o calcula fecha y hora YYYY-MM-DD HH:MM:SS" },
      { label: "CURRENT_TIMESTAMP", kind: "prop", insert: "CURRENT_TIMESTAMP", detail: "Fecha y hora UTC actual en SQLite" },
      { label: "GLOB", kind: "kw", insert: "GLOB '$0*'", detail: "Patrón sensible a mayúsculas con * y ? en SQLite" },
      { label: "JSON_OBJECT", kind: "fn", insert: "JSON_OBJECT('$0', )", detail: "Construye un objeto JSON desde SQL" },
      { label: "JSON_ARRAY", kind: "fn", insert: "JSON_ARRAY($0)", detail: "Construye un array JSON desde SQL" },
    ],
  },
};
