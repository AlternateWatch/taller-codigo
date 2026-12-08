"""Curso interactivo de WPF (Windows Presentation Foundation): 14 lecciones en 5 módulos.

Ejecuta XAML real con `XamlReader.Parse` y renderiza vista previa PNG HiDPI en vivo
usando `RenderTargetBitmap` (.NET 10 WindowsDesktop), además de compilar y probar
ViewModels MVVM, `INotifyPropertyChanged`, `ObservableCollection<T>`, `ICommand`,
`IValueConverter`, `DataGrid` y conexión real a SQLite.
"""

from __future__ import annotations

WPF_DEMO_XAML = r'''<Border Background="#FFFFFF" BorderBrush="#0284C7"
        BorderThickness="2" CornerRadius="12"
        Padding="20">
  <StackPanel>
    <TextBlock Text="Hola WPF en vivo" FontSize="20"
               FontWeight="Bold" Foreground="#0F172A"/>
    <TextBlock Text="Render real con .NET 10 WPF"
               Foreground="#475569" Margin="0,4,0,14"/>
    <StackPanel Orientation="Horizontal">
      <Button Content="Aceptar" Padding="14,7"
              Background="#0284C7" Foreground="White"/>
      <Button Content="Cancelar" Padding="14,7"
              Margin="8,0,0,0" Background="#E2E8F0"/>
    </StackPanel>
  </StackPanel>
</Border>'''

MODULES = [
    {
        "name": "XAML y layouts",
        "accent": "maritime",
        "description": "Controles esenciales, Border, StackPanel, Grid con filas/columnas y composición tipo app.",
    },
    {
        "name": "Recursos y estilos",
        "accent": "indigo",
        "description": "Paletas con StaticResource, Style/Setter con herencia BasedOn y plantillas DataTemplate.",
    },
    {
        "name": "Data Binding",
        "accent": "teal",
        "description": "Enlaces Binding, Mode=TwoWay, StringFormat, ElementName y conversores IValueConverter.",
    },
    {
        "name": "Patrón MVVM",
        "accent": "ochre",
        "description": "INotifyPropertyChanged, ObservableCollection reactiva y comandos ICommand / RelayCommand.",
    },
    {
        "name": "Datos y proyecto final",
        "accent": "coral",
        "description": "Tablas DataGrid profesionales y proyecto final ViewModel MVVM conectado a SQLite real.",
    },
]

BIBLIO_SQL = """
CREATE TABLE libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    disponible INTEGER NOT NULL DEFAULT 1
);
INSERT INTO libros (titulo, autor, disponible) VALUES
    ('Pro WPF en C#', 'Matthew MacDonald', 1),
    ('Clean Code', 'Robert C. Martin', 1),
    ('C# en profundidad', 'Jon Skeet', 0);
"""

LESSONS = [
    # =========================================================================
    # MÓDULO 1: XAML Y LAYOUTS
    # =========================================================================
    {
        "id": "wpf-01-xaml-stack",
        "index": 1,
        "module": "XAML y layouts",
        "level": "Básico",
        "duration": "6 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "Vista.xaml",
        "title": "Tu primer XAML: Border y StackPanel",
        "summary": "Construye una tarjeta visual en XAML real y mírala renderizada al instante en la pestaña Vista previa.",
        "theory": [
            {
                "type": "p",
                "text": "XAML es un lenguaje basado en XML para declarar interfaces WPF. Cada etiqueta instancia un objeto real de .NET (<Button> crea un System.Windows.Controls.Button). Border solo admite un hijo (por ejemplo un StackPanel), mientras que StackPanel apila varios controles en vertical u horizontal."
            },
            {
                "type": "table",
                "headers": ["Propiedad", "Efecto visual", "Ejemplo"],
                "rows": [
                    ["Margin", "Espacio EXTERIOR alrededor del control", "Margin=\"0,8,0,0\" (izq,arr,der,abj)"],
                    ["Padding", "Espacio INTERIOR del control", "Padding=\"16\" o \"14,8\""],
                    ["x:Name", "Identificador del control para C# o bindings", "x:Name=\"BtnGuardar\""],
                    ["CornerRadius", "Esquinas redondeadas en Border", "CornerRadius=\"10\""],
                ]
            },
            {
                "type": "code",
                "label": "Tarjeta básica con StackPanel",
                "code": '<Border Background="White" BorderBrush="#CBD5E1" BorderThickness="1"\n        CornerRadius="10" Padding="18">\n    <StackPanel>\n        <TextBlock Text="Nuevo contacto" FontSize="18" FontWeight="Bold"/>\n        <TextBox x:Name="TxtEmail" Margin="0,10,0,0" Padding="6"/>\n        <Button x:Name="BtnEnviar" Content="Enviar" Margin="0,10,0,0"/>\n    </StackPanel>\n</Border>'
            },
            {
                "type": "tip",
                "text": "En este taller no hace falta escribir los xmlns en cada ejercicio (se añaden automáticamente si faltan), aunque puedes incluirlos si quieres practicar un archivo completo. Pulsa «Ejecutar» para ver tu diseño WPF real."
            }
        ],
        "quiz": {
            "question": "¿Cuál es la diferencia entre TextBlock y TextBox en WPF?",
            "options": [
                "TextBlock muestra texto de solo lectura; TextBox permite al usuario escribir texto",
                "TextBox es solo para números",
                "Son exactamente el mismo control"
            ],
            "answer": 0,
            "explanation": "TextBlock es ligero y de solo lectura (títulos, etiquetas); TextBox es un campo editable."
        },
        "task": "Crea una tarjeta de inicio de sesión dentro de un Border con esquinas redondeadas (CornerRadius=\"12\") y un StackPanel con título, campo de usuario y botón.",
        "requirements": [
            "El elemento raíz debe ser un Border con CornerRadius mayor que 0 y Padding mayor que 0.",
            "Dentro, un StackPanel (vertical por defecto) con al menos un TextBlock de título en negrita (FontWeight=\"Bold\").",
            "Un TextBox llamado exactamente x:Name=\"TxtUsuario\".",
            "Un Button llamado exactamente x:Name=\"BtnEntrar\" con Content=\"Entrar\"."
        ],
        "starter_code": '''<Border Background="#FFFFFF" BorderBrush="#CBD5E1" BorderThickness="1" Padding="16">
    <StackPanel>
        <TextBlock Text="Acceso al panel" FontSize="18"/>
        <!-- Añade CornerRadius al Border, FontWeight="Bold" al título,
             el TextBox TxtUsuario y el Button BtnEntrar -->
    </StackPanel>
</Border>
''',
        "hints": [
            "Añade CornerRadius=\"12\" en <Border ...> y FontWeight=\"Bold\" en <TextBlock ...>.",
            "Añade <TextBox x:Name=\"TxtUsuario\" Margin=\"0,10,0,0\" Padding=\"6\"/> y <Button x:Name=\"BtnEntrar\" Content=\"Entrar\" Margin=\"0,12,0,0\" Padding=\"14,8\" Background=\"#0284C7\" Foreground=\"White\"/>."
        ],
        "solution": '''<Border Background="#FFFFFF" BorderBrush="#CBD5E1" BorderThickness="1"
        CornerRadius="12" Padding="20">
    <StackPanel>
        <TextBlock Text="Acceso al panel" FontSize="19" FontWeight="Bold" Foreground="#0F172A"/>
        <TextBlock Text="Usuario" Margin="0,12,0,4" Foreground="#475569"/>
        <TextBox x:Name="TxtUsuario" Padding="7"/>
        <Button x:Name="BtnEntrar" Content="Entrar" Margin="0,14,0,0"
                Padding="16,8" Background="#0284C7" Foreground="White"
                HorizontalAlignment="Left"/>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var border = root as Border;
check("La raíz es un Border con CornerRadius y Padding > 0",
    border != null && border.CornerRadius.TopLeft > 0 && border.Padding.Left > 0,
    "Usa <Border CornerRadius=\"12\" Padding=\"20\"> como etiqueta raíz.");

var sp = _WpfHelpers.FindAll<StackPanel>(root).FirstOrDefault();
check("Contiene un StackPanel vertical", sp != null && sp.Orientation == Orientation.Vertical, "Añade un <StackPanel> dentro del Border.");

var boldTitle = _WpfHelpers.FindAll<TextBlock>(root).Any(t => t.FontWeight == FontWeights.Bold && !string.IsNullOrWhiteSpace(t.Text));
check("Incluye un TextBlock de título en negrita (FontWeight='Bold')", boldTitle, "Falta FontWeight=\"Bold\" en el título.");

var txt = _WpfHelpers.FindByName<TextBox>(root, "TxtUsuario");
check("Incluye TextBox con x:Name='TxtUsuario'", txt != null, "No se encontró <TextBox x:Name=\"TxtUsuario\"/>.");

var btn = _WpfHelpers.FindByName<Button>(root, "BtnEntrar");
check("Incluye Button con x:Name='BtnEntrar' y Content='Entrar'",
    btn != null && string.Equals(btn.Content?.ToString(), "Entrar", StringComparison.Ordinal),
    $"Obtenido: {(btn == null ? "no encontrado" : $"Content='{btn.Content}'")}");
'''
    },
    {
        "id": "wpf-02-grid",
        "index": 2,
        "module": "XAML y layouts",
        "level": "Básico",
        "duration": "7 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "Formulario.xaml",
        "title": "Formularios adaptables con Grid",
        "summary": "Domina RowDefinitions, ColumnDefinitions (Auto, *, 2*), Grid.Row, Grid.Column y Grid.ColumnSpan.",
        "theory": [
            {
                "type": "p",
                "text": "Grid es el panel más importante de WPF. Divide el espacio en filas y columnas con tres tipos de medida: fija (120), automática según contenido (Auto) y proporcional (*, 2*). Las filas y columnas empiezan a contarse desde 0."
            },
            {
                "type": "table",
                "headers": ["Medida", "Comportamiento", "Cuándo usarla"],
                "rows": [
                    ["Auto", "Se ajusta exactamente al tamaño del hijo", "Etiquetas de texto, botones, cabeceras"],
                    ["*", "Ocupa todo el espacio restante", "Campos TextBox, área principal"],
                    ["2* / 1*", "Reparte proporcionalmente (2/3 y 1/3)", "Paneles divididos responsivos"],
                ]
            },
            {
                "type": "code",
                "label": "Grid de 2 filas y 2 columnas",
                "code": '<Grid>\n    <Grid.ColumnDefinitions>\n        <ColumnDefinition Width="Auto"/>\n        <ColumnDefinition Width="*"/>\n    </Grid.ColumnDefinitions>\n    <Grid.RowDefinitions>\n        <RowDefinition Height="Auto"/>\n        <RowDefinition Height="Auto"/>\n    </Grid.RowDefinitions>\n    <TextBlock Text="Nombre:" Grid.Row="0" Grid.Column="0" VerticalAlignment="Center"/>\n    <TextBox Grid.Row="0" Grid.Column="1" Margin="10,0,0,0"/>\n    <Button Content="Guardar" Grid.Row="1" Grid.ColumnSpan="2" Margin="0,12,0,0"/>\n</Grid>'
            },
            {
                "type": "warn",
                "text": "Si olvidas indicar Grid.Row o Grid.Column en un control, WPF lo coloca en la celda (0, 0) encima del anterior."
            }
        ],
        "quiz": {
            "question": "En un Grid con 3 columnas de anchos Auto, 1* y 2*, ¿qué parte del espacio libre recibe la tercera columna?",
            "options": [
                "La mitad (1/2)",
                "Dos tercios (2/3) del espacio restante tras descontar la columna Auto",
                "200 píxeles fijos"
            ],
            "answer": 1,
            "explanation": "1* + 2* = 3 partes iguales del espacio libre; la columna 2* recibe 2 de esas 3 partes."
        },
        "task": "Diseña un formulario de alta de cliente con un Grid de 3 filas (Auto) y 2 columnas (Auto y *).",
        "requirements": [
            "Incluye un Grid con 3 RowDefinitions y 2 ColumnDefinitions (primera columna Auto, segunda columna proporcional *).",
            "Fila 0: TextBlock en columna 0 y TextBox x:Name=\"TxtNombre\" en Grid.Row=\"0\" Grid.Column=\"1\".",
            "Fila 1: TextBlock en columna 0 y TextBox x:Name=\"TxtEmail\" en Grid.Row=\"1\" Grid.Column=\"1\".",
            "Fila 2: Button x:Name=\"BtnGuardar\" en Grid.Row=\"2\" ocupando ambas columnas (Grid.ColumnSpan=\"2\")."
        ],
        "starter_code": '''<Border Background="White" Padding="18" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <Grid x:Name="GridForm">
        <!-- Define 2 columnas (Auto y *) y 3 filas (Auto) -->
        <TextBlock Text="Nombre:"/>
    </Grid>
</Border>
''',
        "hints": [
            "Usa <Grid.ColumnDefinitions><ColumnDefinition Width=\"Auto\"/><ColumnDefinition Width=\"*\"/></Grid.ColumnDefinitions>.",
            "Para que el botón ocupe todo el ancho añade Grid.Row=\"2\" Grid.Column=\"0\" Grid.ColumnSpan=\"2\"."
        ],
        "solution": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <Grid x:Name="GridForm">
        <Grid.ColumnDefinitions>
            <ColumnDefinition Width="Auto"/>
            <ColumnDefinition Width="*"/>
        </Grid.ColumnDefinitions>
        <Grid.RowDefinitions>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="Auto"/>
        </Grid.RowDefinitions>

        <TextBlock Text="Nombre:" Grid.Row="0" Grid.Column="0" VerticalAlignment="Center" Margin="0,0,12,10"/>
        <TextBox x:Name="TxtNombre" Grid.Row="0" Grid.Column="1" Padding="6" Margin="0,0,0,10"/>

        <TextBlock Text="Email:" Grid.Row="1" Grid.Column="0" VerticalAlignment="Center" Margin="0,0,12,12"/>
        <TextBox x:Name="TxtEmail" Grid.Row="1" Grid.Column="1" Padding="6" Margin="0,0,0,12"/>

        <Button x:Name="BtnGuardar" Content="Guardar cliente" Grid.Row="2" Grid.Column="0" Grid.ColumnSpan="2"
                Padding="14,8" Background="#0284C7" Foreground="White" FontWeight="SemiBold"/>
    </Grid>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var g = _WpfHelpers.FindAll<Grid>(root).FirstOrDefault();
check("Grid con 3 filas y 2 columnas",
    g != null && g.RowDefinitions.Count == 3 && g.ColumnDefinitions.Count == 2,
    g == null ? "Falta <Grid>." : $"Filas={g.RowDefinitions.Count}, Columnas={g.ColumnDefinitions.Count}");
if (g != null && g.ColumnDefinitions.Count == 2)
{
    check("Columna 0 es Auto y Columna 1 es proporcional (*)",
        g.ColumnDefinitions[0].Width.IsAuto && g.ColumnDefinitions[1].Width.IsStar,
        $"Col0={g.ColumnDefinitions[0].Width}, Col1={g.ColumnDefinitions[1].Width}");
}
var tn = _WpfHelpers.FindByName<TextBox>(root, "TxtNombre");
check("TxtNombre en fila 0, columna 1",
    tn != null && Grid.GetRow(tn) == 0 && Grid.GetColumn(tn) == 1,
    "Coloca <TextBox x:Name=\"TxtNombre\" Grid.Row=\"0\" Grid.Column=\"1\"/>.");
var te = _WpfHelpers.FindByName<TextBox>(root, "TxtEmail");
check("TxtEmail en fila 1, columna 1",
    te != null && Grid.GetRow(te) == 1 && Grid.GetColumn(te) == 1,
    "Coloca <TextBox x:Name=\"TxtEmail\" Grid.Row=\"1\" Grid.Column=\"1\"/>.");
var btn = _WpfHelpers.FindByName<Button>(root, "BtnGuardar");
check("BtnGuardar en fila 2 con Grid.ColumnSpan='2'",
    btn != null && Grid.GetRow(btn) == 2 && Grid.GetColumnSpan(btn) == 2,
    btn == null ? "Falta BtnGuardar." : $"Row={Grid.GetRow(btn)}, ColumnSpan={Grid.GetColumnSpan(btn)}");
'''
    },
    {
        "id": "wpf-03-dock-wrap",
        "index": 3,
        "module": "XAML y layouts",
        "level": "Básico",
        "duration": "7 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "ShellApp.xaml",
        "title": "Composición de ventana con DockPanel y WrapPanel",
        "summary": "Crea el esqueleto clásico de una aplicación de escritorio: cabecera, barra lateral, pie y contenido fluido.",
        "theory": [
            {
                "type": "p",
                "text": "DockPanel acopla cada hijo a un borde mediante la propiedad adjunta DockPanel.Dock (Top, Bottom, Left, Right). Con LastChildFill=\"True\" (activo por defecto), el último hijo rellena automáticamente todo el centro restante. WrapPanel coloca elementos en fila y salta de línea cuando no caben."
            },
            {
                "type": "code",
                "label": "Estructura de app con DockPanel",
                "code": '<DockPanel Height="220">\n    <Border DockPanel.Dock="Top" Background="#0F172A" Padding="10">\n        <TextBlock Text="Mi Aplicación" Foreground="White"/>\n    </Border>\n    <Border DockPanel.Dock="Left" Width="120" Background="#F1F5F9"/>\n    <!-- El último hijo llena el espacio sobrante -->\n    <Border Background="White" Padding="14"/>\n</DockPanel>'
            },
            {
                "type": "tip",
                "text": "El orden de los hijos dentro de DockPanel importa: si pones Top antes que Left, la cabecera cubre todo el ancho superior."
            }
        ],
        "quiz": {
            "question": "¿Qué hijo de un DockPanel ocupa automáticamente el área central restante cuando LastChildFill='True'?",
            "options": [
                "El primero",
                "El último hijo declarado en el XAML",
                "El que tenga mayor Width"
            ],
            "answer": 1,
            "explanation": "DockPanel reserva primero los bordes en orden de declaración y asigna al último hijo todo el centro libre."
        },
        "task": "Arma un esqueleto de aplicación dentro de un DockPanel (Height=\"240\") con cabecera superior, pie inferior, menú lateral izquierdo y un WrapPanel central con al menos 3 etiquetas/botones.",
        "requirements": [
            "Usa un DockPanel con Height mayor o igual a 200 y LastChildFill=\"True\".",
            "Declara un elemento acoplado arriba (x:Name=\"Cabecera\", DockPanel.Dock=\"Top\").",
            "Declara una barra de estado abajo (x:Name=\"Pie\", DockPanel.Dock=\"Bottom\").",
            "Declara un menú lateral izquierdo (x:Name=\"MenuLateral\", DockPanel.Dock=\"Left\").",
            "Como contenido central final, incluye un WrapPanel con al menos 3 controles dentro."
        ],
        "starter_code": '''<Border BorderBrush="#CBD5E1" BorderThickness="1" CornerRadius="10">
    <DockPanel Height="240" LastChildFill="True">
        <Border x:Name="Cabecera" DockPanel.Dock="Top" Background="#0F172A" Padding="12">
            <TextBlock Text="Gestor de Inventario" Foreground="White" FontWeight="Bold"/>
        </Border>
        <!-- Añade Pie (Bottom), MenuLateral (Left) y un WrapPanel central con 3 elementos -->
    </DockPanel>
</Border>
''',
        "hints": [
            "Añade <Border x:Name=\"Pie\" DockPanel.Dock=\"Bottom\" .../> y <Border x:Name=\"MenuLateral\" DockPanel.Dock=\"Left\" Width=\"130\" .../> ANTES del contenido central.",
            "Al final pon <Border Background=\"White\" Padding=\"14\"><WrapPanel>...</WrapPanel></Border> con 3 o más <Button> o <Border>."
        ],
        "solution": '''<Border BorderBrush="#CBD5E1" BorderThickness="1" CornerRadius="10">
    <DockPanel Height="240" LastChildFill="True">
        <Border x:Name="Cabecera" DockPanel.Dock="Top" Background="#0F172A" Padding="12">
            <TextBlock Text="Gestor de Inventario" Foreground="White" FontWeight="Bold"/>
        </Border>
        <Border x:Name="Pie" DockPanel.Dock="Bottom" Background="#E2E8F0" Padding="10,6">
            <TextBlock Text="Conectado a SQLite local" FontSize="11" Foreground="#334155"/>
        </Border>
        <Border x:Name="MenuLateral" DockPanel.Dock="Left" Width="125" Background="#F1F5F9" Padding="10">
            <StackPanel>
                <TextBlock Text="Inicio" FontWeight="SemiBold" Margin="0,4"/>
                <TextBlock Text="Clientes" Margin="0,4" Foreground="#475569"/>
                <TextBlock Text="Pedidos" Margin="0,4" Foreground="#475569"/>
            </StackPanel>
        </Border>
        <Border Background="White" Padding="14">
            <WrapPanel>
                <Button Content="Nuevo pedido" Padding="10,6" Margin="0,0,8,8" Background="#0284C7" Foreground="White"/>
                <Button Content="Exportar CSV" Padding="10,6" Margin="0,0,8,8"/>
                <Button Content="Sincronizar" Padding="10,6" Margin="0,0,8,8"/>
                <Button Content="Informes" Padding="10,6" Margin="0,0,8,8"/>
            </WrapPanel>
        </Border>
    </DockPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var dock = _WpfHelpers.FindAll<DockPanel>(root).FirstOrDefault();
check("Contiene un DockPanel con LastChildFill='True'", dock != null && dock.LastChildFill, "Falta DockPanel.");
var cab = _WpfHelpers.FindByName<FrameworkElement>(root, "Cabecera");
check("Cabecera acoplada en Top", cab != null && DockPanel.GetDock(cab) == Dock.Top, "Define x:Name=\"Cabecera\" DockPanel.Dock=\"Top\".");
var pie = _WpfHelpers.FindByName<FrameworkElement>(root, "Pie");
check("Pie acoplado en Bottom", pie != null && DockPanel.GetDock(pie) == Dock.Bottom, "Define x:Name=\"Pie\" DockPanel.Dock=\"Bottom\".");
var menu = _WpfHelpers.FindByName<FrameworkElement>(root, "MenuLateral");
check("MenuLateral acoplado en Left", menu != null && DockPanel.GetDock(menu) == Dock.Left, "Define x:Name=\"MenuLateral\" DockPanel.Dock=\"Left\".");
var wrap = _WpfHelpers.FindAll<WrapPanel>(root).FirstOrDefault();
check("Contenido central incluye WrapPanel con al menos 3 hijos",
    wrap != null && wrap.Children.Count >= 3,
    wrap == null ? "Falta <WrapPanel>." : $"Solo tiene {wrap.Children.Count} hijos.");
'''
    },

    # =========================================================================
    # MÓDULO 2: RECURSOS Y ESTILOS
    # =========================================================================
    {
        "id": "wpf-04-recursos",
        "index": 4,
        "module": "Recursos y estilos",
        "level": "Básico",
        "duration": "6 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "Recursos.xaml",
        "title": "Reutilizar colores con StaticResource",
        "summary": "Centraliza tu paleta de colores en un diccionario Resources con x:Key para mantener un diseño coherente.",
        "theory": [
            {
                "type": "p",
                "text": "Repetir códigos hexadecimales (#0284C7) por toda la app dificulta cambiar de tema. En WPF defines SolidColorBrush reutilizables dentro de *.Resources con una clave única x:Key y los consumes con {StaticResource Clave}."
            },
            {
                "type": "code",
                "label": "Diccionario de pinceles reutilizables",
                "code": '<Border Padding="18" Background="White">\n    <Border.Resources>\n        <SolidColorBrush x:Key="MarcaBrush" Color="#0284C7"/>\n    </Border.Resources>\n    <Button Content="Acción" Background="{StaticResource MarcaBrush}" Foreground="White"/>\n</Border>'
            },
            {
                "type": "warn",
                "text": "StaticResource se resuelve en orden de lectura: el recurso debe existir en el bloque Resources antes (o en un ancestro superior como App.xaml) del control que lo usa."
            }
        ],
        "quiz": {
            "question": "¿Qué atributo es obligatorio en cada elemento dentro de un ResourceDictionary (como Window.Resources)?",
            "options": [
                "x:Key (salvo en estilos implícitos con solo TargetType)",
                "Margin",
                "Grid.Row"
            ],
            "answer": 0,
            "explanation": "x:Key identifica de forma única cada recurso para poder recuperarlo con {StaticResource ...}."
        },
        "task": "Define dos pinceles SolidColorBrush en los recursos del Border raíz y aplícalos a tu tarjeta.",
        "requirements": [
            "Define <SolidColorBrush x:Key=\"ColorPrimario\" .../> y <SolidColorBrush x:Key=\"ColorSuperficie\" .../> en <Border.Resources>.",
            "Usa ColorSuperficie como Background del Border interior x:Name=\"Tarjeta\".",
            "Usa ColorPrimario como Background del Button x:Name=\"BtnAccion\" y como Foreground del TextBlock x:Name=\"TxtTitulo\"."
        ],
        "starter_code": '''<Border x:Name="Raiz" Background="White" Padding="18">
    <Border.Resources>
        <!-- Define ColorPrimario y ColorSuperficie -->
    </Border.Resources>
    <Border x:Name="Tarjeta" Padding="16" CornerRadius="10">
        <StackPanel>
            <TextBlock x:Name="TxtTitulo" Text="Paleta centralizada" FontSize="18" FontWeight="Bold"/>
            <Button x:Name="BtnAccion" Content="Confirmar" Margin="0,12,0,0" Padding="14,7" Foreground="White" HorizontalAlignment="Left"/>
        </StackPanel>
    </Border>
</Border>
''',
        "hints": [
            "Ejemplo: <SolidColorBrush x:Key=\"ColorPrimario\" Color=\"#0D9488\"/> y <SolidColorBrush x:Key=\"ColorSuperficie\" Color=\"#F0FDFA\"/>.",
            "Aplícalos con Background=\"{StaticResource ColorSuperficie}\" y Background=\"{StaticResource ColorPrimario}\"."
        ],
        "solution": '''<Border x:Name="Raiz" Background="White" Padding="18">
    <Border.Resources>
        <SolidColorBrush x:Key="ColorPrimario" Color="#0D9488"/>
        <SolidColorBrush x:Key="ColorSuperficie" Color="#F0FDFA"/>
    </Border.Resources>
    <Border x:Name="Tarjeta" Background="{StaticResource ColorSuperficie}"
            BorderBrush="{StaticResource ColorPrimario}" BorderThickness="1.5"
            Padding="18" CornerRadius="10">
        <StackPanel>
            <TextBlock x:Name="TxtTitulo" Text="Paleta centralizada"
                       Foreground="{StaticResource ColorPrimario}"
                       FontSize="18" FontWeight="Bold"/>
            <TextBlock Text="Un solo cambio en Resources actualiza toda la vista."
                       Margin="0,4,0,12" Foreground="#475569"/>
            <Button x:Name="BtnAccion" Content="Confirmar"
                    Background="{StaticResource ColorPrimario}" Foreground="White"
                    Padding="16,8" HorizontalAlignment="Left"/>
        </StackPanel>
    </Border>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var prim = root.TryFindResource("ColorPrimario") as SolidColorBrush;
var sup = root.TryFindResource("ColorSuperficie") as SolidColorBrush;
check("Recurso SolidColorBrush 'ColorPrimario' definido", prim != null, "Falta <SolidColorBrush x:Key=\"ColorPrimario\" Color=\"...\"/>.");
check("Recurso SolidColorBrush 'ColorSuperficie' definido", sup != null, "Falta <SolidColorBrush x:Key=\"ColorSuperficie\" Color=\"...\"/>.");

var tarj = _WpfHelpers.FindByName<Border>(root, "Tarjeta");
check("Tarjeta usa ColorSuperficie en Background",
    tarj != null && sup != null && tarj.Background is SolidColorBrush tb && tb.Color == sup.Color,
    "Aplica Background=\"{StaticResource ColorSuperficie}\" en Tarjeta.");

var btn = _WpfHelpers.FindByName<Button>(root, "BtnAccion");
var tit = _WpfHelpers.FindByName<TextBlock>(root, "TxtTitulo");
check("BtnAccion y TxtTitulo usan ColorPrimario",
    btn != null && tit != null && prim != null
    && btn.Background is SolidColorBrush bb && bb.Color == prim.Color
    && tit.Foreground is SolidColorBrush fb && fb.Color == prim.Color,
    "Asigna {StaticResource ColorPrimario} a BtnAccion.Background y TxtTitulo.Foreground.");
'''
    },
    {
        "id": "wpf-05-estilos",
        "index": 5,
        "module": "Recursos y estilos",
        "level": "Intermedio",
        "duration": "7 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "Estilos.xaml",
        "title": "Estilos (Style, Setter) y herencia con BasedOn",
        "summary": "Crea estilos reutilizables como en CSS y especializa variantes sin duplicar propiedades.",
        "theory": [
            {
                "type": "p",
                "text": "Un Style agrupa pares Setter (Property + Value) para un TargetType. Si heredas con BasedOn=\"{StaticResource BotonBase}\", el estilo hijo conserva padding, fuente y bordes del padre y solo sobrescribe lo diferente (por ejemplo el color rojo para un botón de eliminar)."
            },
            {
                "type": "code",
                "label": "Estilo base y variante heredada",
                "code": '<Style x:Key="BotonBase" TargetType="Button">\n    <Setter Property="Padding" Value="14,8"/>\n    <Setter Property="Foreground" Value="White"/>\n    <Setter Property="Background" Value="#2563EB"/>\n    <Setter Property="FontWeight" Value="SemiBold"/>\n</Style>\n\n<Style x:Key="BotonPeligro" TargetType="Button" BasedOn="{StaticResource BotonBase}">\n    <Setter Property="Background" Value="#DC2626"/>\n</Style>'
            },
            {
                "type": "tip",
                "text": "Si omites x:Key en un Style, WPF lo convierte en estilo implícito y lo aplica automáticamente a TODOS los controles de ese TargetType dentro del contenedor."
            }
        ],
        "quiz": {
            "question": "¿Cómo hereda un estilo WPF las propiedades de otro estilo con x:Key='BotonBase'?",
            "options": [
                "Extends=\"BotonBase\"",
                "BasedOn=\"{StaticResource BotonBase}\"",
                "Inherits=\"BotonBase\""
            ],
            "answer": 1,
            "explanation": "BasedOn apunta al estilo padre mediante StaticResource."
        },
        "task": "Define BotonBase (TargetType=\"Button\") y un estilo hijo BotonPeligro (usando BasedOn) con fondo rojo (#DC2626), y aplícalos a dos botones.",
        "requirements": [
            "Define Style x:Key=\"BotonBase\" TargetType=\"Button\" con al menos 2 Setters (incluyendo Padding y FontWeight=\"SemiBold\" o \"Bold\").",
            "Define Style x:Key=\"BotonPeligro\" TargetType=\"Button\" con BasedOn=\"{StaticResource BotonBase}\" cambiando Background a #DC2626.",
            "Aplica BotonBase a x:Name=\"BtnGuardar\" y BotonPeligro a x:Name=\"BtnEliminar\"."
        ],
        "starter_code": '''<Border Background="White" Padding="20" CornerRadius="10">
    <Border.Resources>
        <!-- Define BotonBase y BotonPeligro (con BasedOn) -->
    </Border.Resources>
    <StackPanel Orientation="Horizontal">
        <Button x:Name="BtnGuardar" Content="Guardar" Margin="0,0,10,0"/>
        <Button x:Name="BtnEliminar" Content="Eliminar"/>
    </StackPanel>
</Border>
''',
        "hints": [
            "En BotonBase añade Setters para Padding=\"16,8\", FontWeight=\"SemiBold\", Foreground=\"White\" y Background=\"#2563EB\".",
            "Aplica cada estilo con Style=\"{StaticResource BotonBase}\" y Style=\"{StaticResource BotonPeligro}\"."
        ],
        "solution": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <Border.Resources>
        <Style x:Key="BotonBase" TargetType="Button">
            <Setter Property="Padding" Value="16,8"/>
            <Setter Property="FontWeight" Value="SemiBold"/>
            <Setter Property="Foreground" Value="White"/>
            <Setter Property="Background" Value="#2563EB"/>
            <Setter Property="BorderThickness" Value="0"/>
        </Style>
        <Style x:Key="BotonPeligro" TargetType="Button" BasedOn="{StaticResource BotonBase}">
            <Setter Property="Background" Value="#DC2626"/>
        </Style>
    </Border.Resources>
    <StackPanel Orientation="Horizontal">
        <Button x:Name="BtnGuardar" Content="Guardar" Style="{StaticResource BotonBase}" Margin="0,0,10,0"/>
        <Button x:Name="BtnEliminar" Content="Eliminar" Style="{StaticResource BotonPeligro}"/>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var sBase = root.TryFindResource("BotonBase") as Style;
var sPel = root.TryFindResource("BotonPeligro") as Style;
check("Style 'BotonBase' definido para Button con >= 2 Setters",
    sBase != null && sBase.TargetType == typeof(Button) && sBase.Setters.Count >= 2,
    "Define <Style x:Key=\"BotonBase\" TargetType=\"Button\"> con al menos 2 Setter.");
check("Style 'BotonPeligro' hereda de BotonBase con BasedOn",
    sPel != null && sPel.TargetType == typeof(Button) && sPel.BasedOn == sBase,
    "Añade BasedOn=\"{StaticResource BotonBase}\" a BotonPeligro.");

var bg = _WpfHelpers.FindByName<Button>(root, "BtnGuardar");
var be = _WpfHelpers.FindByName<Button>(root, "BtnEliminar");
check("BtnGuardar usa BotonBase y BtnEliminar usa BotonPeligro",
    bg?.Style == sBase && be?.Style == sPel,
    "Asigna Style=\"{StaticResource ...}\" a ambos botones.");

var rojo = (Color)ColorConverter.ConvertFromString("#DC2626");
check("BtnEliminar hereda negrita/padding y tiene fondo #DC2626",
    be != null && be.Background is SolidColorBrush br && br.Color == rojo && be.Padding.Left > 0,
    "Verifica el Setter de Background=\"#DC2626\" en BotonPeligro y Padding en BotonBase.");
'''
    },
    {
        "id": "wpf-06-datatemplate",
        "index": 6,
        "module": "Recursos y estilos",
        "level": "Práctico",
        "duration": "8 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "ListaProductos.xaml",
        "title": "Plantillas de datos (DataTemplate) en ListBox",
        "summary": "Transforma una lista de objetos C# en filas visuales ricas usando ListBox.ItemTemplate.",
        "theory": [
            {
                "type": "p",
                "text": "Si enlazas una colección de objetos a un ListBox sin plantilla, WPF solo llama a .ToString(). Con ListBox.ItemTemplate y un DataTemplate describes el mini-layout que se repetirá automáticamente para cada elemento de ItemsSource."
            },
            {
                "type": "code",
                "label": "DataTemplate para cada producto",
                "code": '<ListBox ItemsSource="{Binding Productos}">\n    <ListBox.ItemTemplate>\n        <DataTemplate>\n            <StackPanel Margin="4">\n                <TextBlock Text="{Binding Nombre}" FontWeight="Bold"/>\n                <TextBlock Text="{Binding Precio, StringFormat={}{0:F2} EUR}" Foreground="#64748B"/>\n            </StackPanel>\n        </DataTemplate>\n    </ListBox.ItemTemplate>\n</ListBox>'
            },
            {
                "type": "tip",
                "text": "En esta lección el entorno inyecta automáticamente un DataContext real con Productos (Nombre, Categoria, Precio). Pulsa «Ejecutar» para verlos ya dibujados."
            }
        ],
        "quiz": {
            "question": "¿Cuál es el DataContext dentro de un DataTemplate de un ListBox?",
            "options": [
                "El ViewModel de la ventana completa",
                "Cada elemento individual de la colección ItemsSource",
                "Siempre null"
            ],
            "answer": 1,
            "explanation": "WPF establece cada ítem de la colección como DataContext de su propia instancia de DataTemplate."
        },
        "task": "Configura el ListBox x:Name=\"ListaProductos\" enlazado a {Binding Productos} con un DataTemplate que muestre Nombre, Categoria y Precio.",
        "requirements": [
            "Enlaza ItemsSource=\"{Binding Productos}\" en x:Name=\"ListaProductos\".",
            "Define <ListBox.ItemTemplate><DataTemplate>...</DataTemplate></ListBox.ItemTemplate>.",
            "Dentro del DataTemplate enlaza las propiedades Nombre, Categoria y Precio."
        ],
        "starter_code": '''<Border Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Catálogo de productos" FontSize="17" FontWeight="Bold" Margin="0,0,0,10"/>
        <ListBox x:Name="ListaProductos" BorderThickness="0">
            <!-- Enlaza ItemsSource y define ListBox.ItemTemplate -->
        </ListBox>
    </StackPanel>
</Border>
''',
        "hints": [
            "En el ListBox añade ItemsSource=\"{Binding Productos}\".",
            "Dentro de <DataTemplate> coloca TextBlocks con {Binding Nombre}, {Binding Categoria} y {Binding Precio, StringFormat={}{0:F2} EUR}."
        ],
        "solution": '''<Border Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Catálogo de productos" FontSize="17" FontWeight="Bold" Margin="0,0,0,10" Foreground="#0F172A"/>
        <ListBox x:Name="ListaProductos" ItemsSource="{Binding Productos}"
                 BorderThickness="0" HorizontalContentAlignment="Stretch">
            <ListBox.ItemTemplate>
                <DataTemplate>
                    <Border Background="#F8FAFC" BorderBrush="#E2E8F0" BorderThickness="1"
                            CornerRadius="8" Padding="12,8" Margin="0,0,0,6">
                        <DockPanel>
                            <TextBlock DockPanel.Dock="Right" VerticalAlignment="Center"
                                       Text="{Binding Precio, StringFormat={}{0:F2} EUR}"
                                       FontWeight="Bold" Foreground="#0284C7"/>
                            <StackPanel>
                                <TextBlock Text="{Binding Nombre}" FontWeight="SemiBold" Foreground="#0F172A"/>
                                <TextBlock Text="{Binding Categoria}" FontSize="11.5" Foreground="#64748B"/>
                            </StackPanel>
                        </DockPanel>
                    </Border>
                </DataTemplate>
            </ListBox.ItemTemplate>
        </ListBox>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": r'''
object dataContext = new
{
    Productos = new[]
    {
        new { Nombre = "Teclado mecánico", Categoria = "Periféricos", Precio = 79.90m },
        new { Nombre = "Monitor 27 IPS", Categoria = "Pantallas", Precio = 249.00m },
        new { Nombre = "Base USB-C", Categoria = "Accesorios", Precio = 39.50m },
    }
};
''',
        "tests_code": r'''
var lb = _WpfHelpers.FindByName<ListBox>(root, "ListaProductos");
var be = lb != null ? BindingOperations.GetBinding(lb, ItemsControl.ItemsSourceProperty) : null;
check("ListBox enlazado con ItemsSource='{Binding Productos}'",
    be != null && be.Path?.Path == "Productos",
    "Añade ItemsSource=\"{Binding Productos}\" a ListaProductos.");

check("Carga los 3 productos del DataContext real", lb != null && lb.Items.Count == 3, $"Items cargados: {lb?.Items.Count ?? 0}");
check("Define un ItemTemplate (DataTemplate)", lb?.ItemTemplate != null, "Falta <ListBox.ItemTemplate><DataTemplate>...");

if (lb?.ItemTemplate != null)
{
    var sample = lb.ItemTemplate.LoadContent() as DependencyObject;
    var paths = _WpfHelpers.FindAll<TextBlock>(sample)
        .Select(t => BindingOperations.GetBinding(t, TextBlock.TextProperty)?.Path?.Path)
        .Where(p => !string.IsNullOrEmpty(p))
        .ToHashSet();
    check("El DataTemplate enlaza Nombre, Categoria y Precio",
        paths.Contains("Nombre") && paths.Contains("Categoria") && paths.Contains("Precio"),
        $"Bindings encontrados: [{string.Join(", ", paths)}]");
}
'''
    },

    # =========================================================================
    # MÓDULO 3: DATA BINDING Y CONVERSORES
    # =========================================================================
    {
        "id": "wpf-07-binding-xaml",
        "index": 7,
        "module": "Data Binding",
        "level": "Básico",
        "duration": "7 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "FichaBinding.xaml",
        "title": "Data Binding: TwoWay, UpdateSourceTrigger y StringFormat",
        "summary": "Conecta controles de entrada y lectura al DataContext sin tocar code-behind.",
        "theory": [
            {
                "type": "p",
                "text": "El motor de Binding sincroniza propiedades de la UI con propiedades del DataContext. Para TextBox, Mode=TwoWay es el habitual, pero por defecto solo actualiza el origen al perder el foco (LostFocus). Si quieres actualización tecla a tecla, añade UpdateSourceTrigger=PropertyChanged."
            },
            {
                "type": "code",
                "label": "Modos y formato de Binding",
                "code": '<TextBox Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}"/>\n<TextBlock Text="{Binding Precio, StringFormat={}{0:F2} EUR}"/>\n<CheckBox Content="Activo" IsChecked="{Binding Disponible, Mode=TwoWay}"/>'
            },
            {
                "type": "tip",
                "text": "Cuando un StringFormat empieza por {0}, coloca {} delante ({}{0:F2} EUR) para que XAML no lo confunda con otra extensión de marcado."
            }
        ],
        "quiz": {
            "question": "¿Qué añade UpdateSourceTrigger=PropertyChanged en un TextBox?",
            "options": [
                "Hace que el TextBox sea de solo lectura",
                "Actualiza la propiedad del ViewModel con cada tecla pulsada en vez de esperar a perder el foco",
                "Convierte el texto a mayúsculas"
            ],
            "answer": 1,
            "explanation": "Por defecto TextBox.Text usa LostFocus; PropertyChanged es clave para buscadores en vivo y validaciones instantáneas."
        },
        "task": "Enlaza los controles de la ficha al DataContext inyectado (propiedades: Nombre, Precio y Disponible).",
        "requirements": [
            "TextBox x:Name=\"TxtNombre\": enlazado a Nombre con Mode=TwoWay y UpdateSourceTrigger=PropertyChanged.",
            "TextBlock x:Name=\"LblPrecio\": enlazado a Precio con StringFormat que incluya 'EUR'.",
            "CheckBox x:Name=\"ChkDisponible\": IsChecked enlazado a Disponible con Mode=TwoWay."
        ],
        "starter_code": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Editor de artículo" FontSize="18" FontWeight="Bold" Margin="0,0,0,12"/>
        <TextBlock Text="Nombre del artículo:" Foreground="#475569"/>
        <TextBox x:Name="TxtNombre" Padding="6" Margin="0,4,0,10"/>
        <TextBlock x:Name="LblPrecio" FontSize="16" FontWeight="SemiBold" Foreground="#0D9488" Margin="0,0,0,10"/>
        <CheckBox x:Name="ChkDisponible" Content="Disponible en tienda"/>
    </StackPanel>
</Border>
''',
        "hints": [
            "Text=\"{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}\".",
            "Text=\"{Binding Precio, StringFormat={}{0:F2} EUR}\" e IsChecked=\"{Binding Disponible, Mode=TwoWay}\"."
        ],
        "solution": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Editor de artículo" FontSize="18" FontWeight="Bold" Margin="0,0,0,12" Foreground="#0F172A"/>
        <TextBlock Text="Nombre del artículo:" Foreground="#475569"/>
        <TextBox x:Name="TxtNombre" Padding="7" Margin="0,4,0,12"
                 Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}"/>
        <TextBlock x:Name="LblPrecio" FontSize="17" FontWeight="Bold" Foreground="#0D9488" Margin="0,0,0,12"
                   Text="{Binding Precio, StringFormat={}{0:F2} EUR}"/>
        <CheckBox x:Name="ChkDisponible" Content="Disponible en tienda"
                  IsChecked="{Binding Disponible, Mode=TwoWay}"/>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": r'''
object dataContext = new _MutableArticulo { Nombre = "Auriculares Pro", Precio = 129.90m, Disponible = true };
''',
        "tests_code": r'''
var txt = _WpfHelpers.FindByName<TextBox>(root, "TxtNombre");
var bTxt = txt != null ? BindingOperations.GetBinding(txt, TextBox.TextProperty) : null;
check("TxtNombre enlazado a Nombre (TwoWay + PropertyChanged)",
    bTxt != null && bTxt.Path?.Path == "Nombre" && bTxt.Mode == BindingMode.TwoWay && bTxt.UpdateSourceTrigger == UpdateSourceTrigger.PropertyChanged,
    bTxt == null ? "Falta Binding en TxtNombre.Text." : $"Path={bTxt.Path?.Path}, Mode={bTxt.Mode}, Trigger={bTxt.UpdateSourceTrigger}");

var lbl = _WpfHelpers.FindByName<TextBlock>(root, "LblPrecio");
var bLbl = lbl != null ? BindingOperations.GetBinding(lbl, TextBlock.TextProperty) : null;
check("LblPrecio enlazado a Precio con StringFormat incluyendo 'EUR'",
    bLbl != null && bLbl.Path?.Path == "Precio" && (bLbl.StringFormat?.Contains("EUR") == true) && lbl.Text.Contains("EUR"),
    lbl == null ? "Falta LblPrecio." : $"Text renderizado='{lbl.Text}', StringFormat='{bLbl?.StringFormat}'");

var chk = _WpfHelpers.FindByName<CheckBox>(root, "ChkDisponible");
var bChk = chk != null ? BindingOperations.GetBinding(chk, CheckBox.IsCheckedProperty) : null;
check("ChkDisponible enlazado a Disponible (TwoWay) y marcado true",
    bChk != null && bChk.Path?.Path == "Disponible" && bChk.Mode == BindingMode.TwoWay && chk.IsChecked == true,
    "Configura IsChecked=\"{Binding Disponible, Mode=TwoWay}\".");
'''
    },
    {
        "id": "wpf-08-elementname",
        "index": 8,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "6 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "ElementName.xaml",
        "title": "Enlazar controles entre sí con ElementName",
        "summary": "Conecta directamente la propiedad de un control (como un Slider) a otro control solo con XAML.",
        "theory": [
            {
                "type": "p",
                "text": "No todos los bindings necesitan un ViewModel. Con ElementName puedes enlazar un Slider a la propiedad FontSize de un TextBlock, o un CheckBox.IsChecked a la propiedad IsEnabled de un Button, sin escribir una sola línea de C#."
            },
            {
                "type": "code",
                "label": "Enlace directo Slider -> TextBlock",
                "code": '<Slider x:Name="MiSlider" Minimum="12" Maximum="40" Value="24"/>\n<TextBlock Text="Texto dinámico"\n           FontSize="{Binding ElementName=MiSlider, Path=Value}"/>'
            },
            {
                "type": "tip",
                "text": "Cambia el valor inicial Value=\"28\" en el Slider y pulsa «Ejecutar» para comprobar en la vista previa cómo cambia el tamaño real de la fuente."
            }
        ],
        "quiz": {
            "question": "¿Qué propiedad se usa en un Binding para leer el valor de otro control de la misma vista?",
            "options": [
                "TargetControl",
                "ElementName",
                "ControlRef"
            ],
            "answer": 1,
            "explanation": "ElementName apunta al x:Name de otro FrameworkElement dentro del mismo namescope XAML."
        },
        "task": "Conecta un Slider (x:Name=\"SliderTamano\", Minimum=\"12\", Maximum=\"42\", Value=\"26\") al FontSize de TxtMuestra, y un CheckBox (x:Name=\"ChkAceptar\") al IsEnabled de BtnContinuar.",
        "requirements": [
            "Slider x:Name=\"SliderTamano\" con Value inicial de 26 (entre 12 y 42).",
            "TextBlock x:Name=\"TxtMuestra\" con FontSize enlazado a ElementName=SliderTamano, Path=Value.",
            "CheckBox x:Name=\"ChkAceptar\" y Button x:Name=\"BtnContinuar\" cuyo IsEnabled esté enlazado a ElementName=ChkAceptar, Path=IsChecked."
        ],
        "starter_code": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <Slider x:Name="SliderTamano" Minimum="12" Maximum="42" Value="26"/>
        <TextBlock x:Name="TxtMuestra" Text="Vista previa WPF" Margin="0,12,0,16" FontWeight="Bold"/>
        <CheckBox x:Name="ChkAceptar" Content="Acepto los términos" IsChecked="True" Margin="0,0,0,10"/>
        <Button x:Name="BtnContinuar" Content="Continuar" Padding="14,7" HorizontalAlignment="Left"/>
    </StackPanel>
</Border>
''',
        "hints": [
            "En TxtMuestra añade FontSize=\"{Binding ElementName=SliderTamano, Path=Value}\".",
            "En BtnContinuar añade IsEnabled=\"{Binding ElementName=ChkAceptar, Path=IsChecked}\"."
        ],
        "solution": '''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Ajusta el tamaño del texto:" Foreground="#475569" Margin="0,0,0,4"/>
        <Slider x:Name="SliderTamano" Minimum="12" Maximum="42" Value="26"/>
        <TextBlock x:Name="TxtMuestra" Text="Vista previa WPF"
                   FontSize="{Binding ElementName=SliderTamano, Path=Value}"
                   Margin="0,12,0,16" FontWeight="Bold" Foreground="#0284C7"/>
        <CheckBox x:Name="ChkAceptar" Content="Acepto los términos" IsChecked="True" Margin="0,0,0,10"/>
        <Button x:Name="BtnContinuar" Content="Continuar"
                IsEnabled="{Binding ElementName=ChkAceptar, Path=IsChecked}"
                Background="#0284C7" Foreground="White" Padding="16,8" HorizontalAlignment="Left"/>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": "",
        "tests_code": r'''
var sl = _WpfHelpers.FindByName<Slider>(root, "SliderTamano");
var tm = _WpfHelpers.FindByName<TextBlock>(root, "TxtMuestra");
var bFs = tm != null ? BindingOperations.GetBinding(tm, TextBlock.FontSizeProperty) : null;
check("TxtMuestra.FontSize enlazado a SliderTamano.Value",
    sl != null && bFs != null && bFs.ElementName == "SliderTamano" && bFs.Path?.Path == "Value",
    "Añade FontSize=\"{Binding ElementName=SliderTamano, Path=Value}\".");

if (sl != null && tm != null)
{
    sl.Value = 34;
    check("Cambiar el Slider a 34 actualiza FontSize automáticamente", Math.Abs(tm.FontSize - 34) < 0.01, $"FontSize actual={tm.FontSize}");
}

var chk = _WpfHelpers.FindByName<CheckBox>(root, "ChkAceptar");
var btn = _WpfHelpers.FindByName<Button>(root, "BtnContinuar");
var bEn = btn != null ? BindingOperations.GetBinding(btn, UIElement.IsEnabledProperty) : null;
check("BtnContinuar.IsEnabled enlazado a ChkAceptar.IsChecked",
    chk != null && bEn != null && bEn.ElementName == "ChkAceptar" && bEn.Path?.Path == "IsChecked",
    "Añade IsEnabled=\"{Binding ElementName=ChkAceptar, Path=IsChecked}\".");
if (chk != null && btn != null)
{
    chk.IsChecked = false;
    check("Desmarcar el CheckBox deshabilita el botón", btn.IsEnabled == false, $"IsEnabled={btn.IsEnabled}");
}
'''
    },
    {
        "id": "wpf-08b-trampas-stringformat-culture",
        "index": 9,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "9 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "CarneSocio.xaml",
        "title": "Path multinivel, StringFormat y ConverterCulture=es-ES",
        "summary": "Domina Path anidado (Text.Length), propiedades públicas frente a campos, LostFocus en decimales y las 3 trampas de StringFormat.",
        "theory": [
            {
                "type": "p",
                "text": "Un binding siempre se escribe en el control destino y puede bajar varios niveles en Path (por ejemplo ElementName=TxtNombre, Path=Text.Length para contar caracteres sin escribir C#). Cuando el origen es una clase modelo en DataContext (como Socio), WPF solo puede enlazar propiedades públicas con { get; set; }: un campo público como public int Edad; provoca que el binding no lo encuentre."
            },
            {
                "type": "code",
                "title": "Las 3 trampas de StringFormat y los formatos más usados",
                "code": r'''<!-- Formatos habituales: {0:N2} (34,50), {0:N0} (1.251), {0:dd/MM/yyyy}, {0:HH:mm} -->

<!-- Trampa 1: {} delante cuando el formato empieza por { -->
<!-- Trampa 2: ConverterCulture=es-ES en TextBlock Y en TextBox (si no, 40,25 se guarda como 4025) -->
<!-- Trampa 3: En cajas decimales deja UpdateSourceTrigger=LostFocus (con PropertyChanged desaparece la coma) -->
<TextBox Text="{Binding Cuota, ConverterCulture=es-ES}"/>
<TextBlock Text="{Binding Cuota, StringFormat='{}{0:N2} € al mes', ConverterCulture=es-ES}"/>

<!-- Contador de caracteres con Path multinivel -->
<TextBox x:Name="TxtNombre" Text="{Binding Nombre, UpdateSourceTrigger=PropertyChanged}"/>
<TextBlock Text="{Binding ElementName=TxtNombre, Path=Text.Length}"/>'''
            },
            {
                "type": "callout",
                "variant": "warn",
                "title": "Regla de oro: decimales en LostFocus y cultura es-ES",
                "text": "En TextBox de texto normal usa UpdateSourceTrigger=PropertyChanged para vista previa en vivo. En TextBox de números decimales (Cuota, Precio) déjalo en LostFocus (el valor por defecto) y añade siempre ConverterCulture=es-ES para que la coma decimal española funcione."
            }
        ],
        "quiz": {
            "question": "¿Por qué en un TextBox enlazado a un decimal conviene dejar UpdateSourceTrigger en LostFocus y añadir ConverterCulture=es-ES?",
            "options": [
                "Porque con PropertyChanged desaparece la coma decimal al teclear y sin es-ES escribir '40,25' se interpreta como 4025",
                "Porque LostFocus es obligatorio para que compile el XAML",
                "Porque TextBox usa Mode=OneWay por defecto",
                "Porque StringFormat no funciona con decimales"
            ],
            "answer": 0,
            "explanation": "Al escribir '40,' tecla a tecla con PropertyChanged, WPF reparsea el número y borra la coma; y sin ConverterCulture=es-ES la cultura invariante (en-US) interpreta la coma como separador de miles (4025)."
        },
        "task": "Completa la ficha del socio aplicando Path multinivel (Text.Length), UpdateSourceTrigger adecuado para texto vs decimales, StringFormat con {} delante y ConverterCulture=es-ES.",
        "requirements": [
            "TextBox x:Name=\"TxtNombre\" enlazado a Nombre con UpdateSourceTrigger=PropertyChanged.",
            "TextBlock x:Name=\"TxtContador\" enlazado con ElementName=TxtNombre y Path=Text.Length.",
            "TextBox x:Name=\"TxtCuota\" enlazado a Cuota con ConverterCulture=es-ES y SIN PropertyChanged (se queda en LostFocus).",
            "TextBlock x:Name=\"LblCuota\" enlazado a Cuota con StringFormat que empiece por '{}' e incluya 'N2' y '€', más ConverterCulture=es-ES."
        ],
        "hints": [
            "En TxtContador usa Text=\"{Binding ElementName=TxtNombre, Path=Text.Length}\".",
            "En LblCuota usa Text=\"{Binding Cuota, StringFormat='{}{0:N2} € al mes', ConverterCulture=es-ES}\" y en TxtCuota solo Text=\"{Binding Cuota, ConverterCulture=es-ES}\"."
        ],
        "datacontext_code": r'''
object dataContext = new _MutableArticulo { Nombre = "Lucía", Cuota = 34.50m };
''',
        "starter_code": r'''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
  <StackPanel>
    <TextBlock Text="Carné de socio" FontSize="18" FontWeight="Bold" Margin="0,0,0,10"/>
    <TextBox x:Name="TxtNombre" Padding="6" Margin="0,0,0,6"/>
    <TextBlock x:Name="TxtContador" Foreground="#64748B" Margin="0,0,0,12"/>
    <TextBox x:Name="TxtCuota" Padding="6" Margin="0,0,0,6"/>
    <TextBlock x:Name="LblCuota" FontSize="16" FontWeight="SemiBold" Foreground="#0284C7"/>
  </StackPanel>
</Border>''',
        "solution": r'''<Border Background="White" Padding="20" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
  <StackPanel>
    <TextBlock Text="Carné de socio" FontSize="18" FontWeight="Bold" Margin="0,0,0,10"/>
    <TextBox x:Name="TxtNombre" Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}" Padding="6" Margin="0,0,0,6"/>
    <TextBlock x:Name="TxtContador" Text="{Binding ElementName=TxtNombre, Path=Text.Length}" Foreground="#64748B" Margin="0,0,0,12"/>
    <TextBox x:Name="TxtCuota" Text="{Binding Cuota, Mode=TwoWay, ConverterCulture=es-ES}" Padding="6" Margin="0,0,0,6"/>
    <TextBlock x:Name="LblCuota" Text="{Binding Cuota, StringFormat='{}{0:N2} € al mes', ConverterCulture=es-ES}" FontSize="16" FontWeight="SemiBold" Foreground="#0284C7"/>
  </StackPanel>
</Border>''',
        "tests_code": r'''
var tn = _WpfHelpers.FindByName<TextBox>(root, "TxtNombre");
var bn = tn != null ? BindingOperations.GetBinding(tn, TextBox.TextProperty) : null;
check("TxtNombre enlazado a Nombre con UpdateSourceTrigger=PropertyChanged",
    bn != null && bn.Path?.Path == "Nombre" && bn.UpdateSourceTrigger == UpdateSourceTrigger.PropertyChanged,
    "Añade Text=\"{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}\" en TxtNombre.");

var tc = _WpfHelpers.FindByName<TextBlock>(root, "TxtContador");
var bc = tc != null ? BindingOperations.GetBinding(tc, TextBlock.TextProperty) : null;
check("TxtContador usa Path multinivel ElementName=TxtNombre, Path=Text.Length",
    bc != null && bc.ElementName == "TxtNombre" && bc.Path?.Path == "Text.Length",
    "Enlaza TxtContador a {Binding ElementName=TxtNombre, Path=Text.Length}.");

var tq = _WpfHelpers.FindByName<TextBox>(root, "TxtCuota");
var bq = tq != null ? BindingOperations.GetBinding(tq, TextBox.TextProperty) : null;
check("TxtCuota enlazado a Cuota con ConverterCulture=es-ES y sin PropertyChanged",
    bq != null && bq.Path?.Path == "Cuota" && bq.ConverterCulture?.Name == "es-ES" && bq.UpdateSourceTrigger != UpdateSourceTrigger.PropertyChanged,
    "Usa Text=\"{Binding Cuota, Mode=TwoWay, ConverterCulture=es-ES}\" dejando LostFocus para los decimales.");

var lq = _WpfHelpers.FindByName<TextBlock>(root, "LblCuota");
var blq = lq != null ? BindingOperations.GetBinding(lq, TextBlock.TextProperty) : null;
check("LblCuota usa StringFormat con N2, € y ConverterCulture=es-ES",
    blq != null && blq.Path?.Path == "Cuota" && blq.ConverterCulture?.Name == "es-ES"
    && (blq.StringFormat ?? "").Contains("N2") && (blq.StringFormat ?? "").Contains("€"),
    "Usa StringFormat='{}{0:N2} € al mes' y ConverterCulture=es-ES en LblCuota.");
'''
    },
    {
        "id": "wpf-06b-maestro-detalle-combobox",
        "index": 10,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "10 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "MaestroDetalle.xaml",
        "title": "Maestro-detalle, DisplayMemberPath y ComboBox enlazado",
        "summary": "Conecta una lista con una ficha editable mediante SelectedItem y enlaza opciones fijas en un ComboBox sin escribir C#.",
        "theory": [
            {
                "type": "p",
                "text": "En un ListBox con ItemsSource nunca mezcles Items.Add(...) (lanza InvalidOperationException). Si solo quieres mostrar una propiedad sin plantilla usa DisplayMemberPath=\"Nombre\" (sin él, WPF llama a ToString() y muestra el nombre de la clase; además DisplayMemberPath e ItemTemplate son incompatibles entre sí)."
            },
            {
                "type": "code",
                "title": "Ficha maestro-detalle enlazada a SelectedItem + ComboBox",
                "code": r'''<Grid x:Name="RaizLudoteca">
  <ListBox x:Name="LstJuegos"
           ItemsSource="{Binding Juegos}"
           DisplayMemberPath="Nombre"/>

  <!-- La ficha hereda como DataContext el objeto elegido (SelectedItem) -->
  <Border x:Name="PanelFicha"
          DataContext="{Binding ElementName=LstJuegos, Path=SelectedItem}">
    <StackPanel>
      <TextBox Text="{Binding Nombre, UpdateSourceTrigger=PropertyChanged}"/>
      <!-- ItemsSource = opciones fijas; SelectedItem = propiedad del objeto (TwoWay por defecto) -->
      <ComboBox ItemsSource="{Binding ElementName=RaizLudoteca, Path=DataContext.Categorias}"
                SelectedItem="{Binding Categoria}"/>
    </StackPanel>
  </Border>
</Grid>'''
            },
            {
                "type": "callout",
                "variant": "warn",
                "title": "Trampas de examen: SelectedItem, as y ComboBox",
                "text": "Sin selección, SelectedIndex vale -1 (RemoveAt(-1) lanza ArgumentOutOfRangeException) y SelectedItem vale null (en C# conviértelo con Juego? j = lst.SelectedItem as Juego;). En un ComboBox, el valor de la propiedad debe coincidir exactamente con una opción (mayúsculas incluidas) y evita conversores con cast directo (int)value porque sin selección reciben cadena vacía."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si un ListBox tiene asignado ItemsSource y en C# llamas a lstJuegos.Items.Add(nuevoJuego)?",
            "options": [
                "Lanza System.InvalidOperationException porque no se puede usar Items mientras ItemsSource esté en uso",
                "Se añade a la lista visual y también a la colección automáticamente",
                "Se ignora silenciosamente y aparece Error 40 en Salida",
                "Solo funciona si DisplayMemberPath está vacío"
            ],
            "answer": 0,
            "explanation": "Items e ItemsSource son excluyentes: cuando usas ItemsSource, las altas y bajas siempre se hacen sobre la colección (ObservableCollection<T>), nunca sobre control.Items."
        },
        "task": "Construye una pantalla maestro-detalle de ludoteca: un ListBox con DisplayMemberPath=\"Nombre\", un Border de ficha cuyo DataContext sea el SelectedItem de la lista, un TextBox para Nombre y un ComboBox enlazado a Categorias y a la propiedad Categoria.",
        "requirements": [
            "ListBox x:Name=\"LstJuegos\" con ItemsSource=\"{Binding Juegos}\" y DisplayMemberPath=\"Nombre\".",
            "Border x:Name=\"PanelFicha\" con DataContext=\"{Binding ElementName=LstJuegos, Path=SelectedItem}\".",
            "TextBox x:Name=\"TxtNombreJuego\" dentro de PanelFicha enlazado a Nombre con UpdateSourceTrigger=PropertyChanged.",
            "ComboBox x:Name=\"CmbCategoria\" dentro de PanelFicha con ItemsSource enlazado a DataContext.Categorias de RaizLudoteca y SelectedItem=\"{Binding Categoria}\"."
        ],
        "hints": [
            "Pon DataContext=\"{Binding ElementName=LstJuegos, Path=SelectedItem}\" en el Border PanelFicha.",
            "En CmbCategoria usa ItemsSource=\"{Binding ElementName=RaizLudoteca, Path=DataContext.Categorias}\" y SelectedItem=\"{Binding Categoria}\"."
        ],
        "datacontext_code": r'''
object dataContext = new
{
    Categorias = new[] { "Cartas", "Cooperativo", "Estrategia", "Familiar", "Party" },
    Juegos = new[]
    {
        new { Nombre = "Reinos de Arena", Categoria = "Estrategia" },
        new { Nombre = "Faro en la Niebla", Categoria = "Cooperativo" },
        new { Nombre = "Palabra Rápida", Categoria = "Party" }
    }
};
''',
        "starter_code": r'''<Grid x:Name="RaizLudoteca" Background="#F8FAFC" Margin="10">
  <Grid.ColumnDefinitions>
    <ColumnDefinition Width="*"/>
    <ColumnDefinition Width="1.2*"/>
  </Grid.ColumnDefinitions>

  <ListBox x:Name="LstJuegos" Grid.Column="0" Margin="0,0,12,0"/>

  <Border x:Name="PanelFicha" Grid.Column="1" Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
      <TextBlock Text="Ficha del juego" FontSize="16" FontWeight="Bold" Margin="0,0,0,10"/>
      <TextBox x:Name="TxtNombreJuego" Padding="6" Margin="0,0,0,10"/>
      <ComboBox x:Name="CmbCategoria" Padding="6"/>
    </StackPanel>
  </Border>
</Grid>''',
        "solution": r'''<Grid x:Name="RaizLudoteca" Background="#F8FAFC" Margin="10">
  <Grid.ColumnDefinitions>
    <ColumnDefinition Width="*"/>
    <ColumnDefinition Width="1.2*"/>
  </Grid.ColumnDefinitions>

  <ListBox x:Name="LstJuegos" Grid.Column="0" Margin="0,0,12,0"
           ItemsSource="{Binding Juegos}" DisplayMemberPath="Nombre"/>

  <Border x:Name="PanelFicha" Grid.Column="1" Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1"
          DataContext="{Binding ElementName=LstJuegos, Path=SelectedItem}">
    <StackPanel>
      <TextBlock Text="Ficha del juego" FontSize="16" FontWeight="Bold" Margin="0,0,0,10"/>
      <TextBox x:Name="TxtNombreJuego" Text="{Binding Nombre, Mode=OneWay, UpdateSourceTrigger=PropertyChanged}" Padding="6" Margin="0,0,0,10"/>
      <ComboBox x:Name="CmbCategoria"
                ItemsSource="{Binding ElementName=RaizLudoteca, Path=DataContext.Categorias}"
                SelectedItem="{Binding Categoria, Mode=OneWay}" Padding="6"/>
    </StackPanel>
  </Border>
</Grid>''',
        "tests_code": r'''
var lst = _WpfHelpers.FindByName<ListBox>(root, "LstJuegos");
var bSrc = lst != null ? BindingOperations.GetBinding(lst, ItemsControl.ItemsSourceProperty) : null;
check("LstJuegos enlazado a {Binding Juegos} con DisplayMemberPath='Nombre'",
    lst != null && bSrc?.Path?.Path == "Juegos" && lst.DisplayMemberPath == "Nombre" && lst.Items.Count == 3,
    "Añade ItemsSource=\"{Binding Juegos}\" DisplayMemberPath=\"Nombre\" en LstJuegos.");

var ficha = _WpfHelpers.FindByName<Border>(root, "PanelFicha");
var bDc = ficha != null ? BindingOperations.GetBinding(ficha, FrameworkElement.DataContextProperty) : null;
check("PanelFicha enlaza su DataContext a LstJuegos.SelectedItem",
    bDc != null && bDc.ElementName == "LstJuegos" && bDc.Path?.Path == "SelectedItem",
    "Añade DataContext=\"{Binding ElementName=LstJuegos, Path=SelectedItem}\" en PanelFicha.");

var txt = _WpfHelpers.FindByName<TextBox>(root, "TxtNombreJuego");
var bTxt = txt != null ? BindingOperations.GetBinding(txt, TextBox.TextProperty) : null;
check("TxtNombreJuego enlazado a Nombre con UpdateSourceTrigger=PropertyChanged",
    bTxt != null && bTxt.Path?.Path == "Nombre" && bTxt.UpdateSourceTrigger == UpdateSourceTrigger.PropertyChanged,
    "Enlaza TxtNombreJuego a Nombre con UpdateSourceTrigger=PropertyChanged.");

var cmb = _WpfHelpers.FindByName<ComboBox>(root, "CmbCategoria");
var bCmbSrc = cmb != null ? BindingOperations.GetBinding(cmb, ItemsControl.ItemsSourceProperty) : null;
var bCmbSel = cmb != null ? BindingOperations.GetBinding(cmb, System.Windows.Controls.Primitives.Selector.SelectedItemProperty) : null;
check("CmbCategoria enlaza ItemsSource a Categorias y SelectedItem a Categoria",
    bCmbSrc != null && (bCmbSrc.Path?.Path ?? "").Contains("Categorias") && bCmbSel?.Path?.Path == "Categoria",
    "Enlaza ItemsSource a DataContext.Categorias de RaizLudoteca y SelectedItem=\"{Binding Categoria}\".");
'''
    },
    {
        "id": "wpf-06c-itemscontrol-tarjetas",
        "index": 11,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "9 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "EstanteriaTarjetas.xaml",
        "title": "ItemsControl, ItemsPanel con WrapPanel y ScrollViewer",
        "summary": "Crea una estantería de tarjetas adaptable cambiando el panel interno de ItemsControl y añadiendo scroll vertical.",
        "theory": [
            {
                "type": "p",
                "text": "ItemsControl es el control de lista más ligero: tiene ItemsSource e ItemTemplate, pero NO tiene selección (SelectedItem da error CS1061) ni barra de desplazamiento propia. Por eso es perfecto para pintar estanterías de tarjetas sin el recuadro azul de selección de un ListBox."
            },
            {
                "type": "code",
                "title": "Estantería con ScrollViewer + ItemsControl + WrapPanel",
                "code": r'''<ScrollViewer VerticalScrollBarVisibility="Auto">
  <ItemsControl x:Name="IcJuegos" ItemsSource="{Binding Juegos}">
    <!-- Cambiar el StackPanel interno por un WrapPanel -->
    <ItemsControl.ItemsPanel>
      <ItemsPanelTemplate>
        <WrapPanel/>
      </ItemsPanelTemplate>
    </ItemsControl.ItemsPanel>

    <ItemsControl.ItemTemplate>
      <DataTemplate>
        <Border Width="180" Margin="6" Padding="12" CornerRadius="8" Background="White">
          <StackPanel>
            <TextBlock Text="{Binding Nombre}" FontWeight="Bold"/>
            <TextBlock Text="{Binding Categoria}" Foreground="#64748B"/>
            <Button Content="Ver ficha" Margin="0,8,0,0"/>
          </StackPanel>
        </Border>
      </DataTemplate>
    </ItemsControl.ItemTemplate>
  </ItemsControl>
</ScrollViewer>'''
            },
            {
                "type": "callout",
                "variant": "tip",
                "title": "Por qué NO tocar HorizontalScrollBarVisibility y cómo funciona sender.DataContext",
                "text": "Si activas HorizontalScrollBarVisibility=\"Auto\", el WrapPanel cree que tiene ancho infinito y coloca todas las tarjetas en una sola fila sin saltar de línea. Además, si pones un botón dentro del DataTemplate, un único handler en C# sabe qué tarjeta se pulsó leyendo ((Button)sender).DataContext."
            }
        ],
        "quiz": {
            "question": "¿Qué ocurre si envuelves un ItemsControl con WrapPanel en un ScrollViewer y le pones HorizontalScrollBarVisibility=\"Auto\"?",
            "options": [
                "Las tarjetas se colocan todas en una única fila horizontal sin saltar a la línea siguiente",
                "El WrapPanel reparte las tarjetas en 3 columnas automáticamente",
                "El programa lanza InvalidOperationException al arrancar",
                "Desaparece la barra vertical"
            ],
            "answer": 0,
            "explanation": "Al permitir scroll horizontal, el ScrollViewer ofrece ancho infinito al WrapPanel, por lo que nunca necesita saltar de línea. Deja la barra horizontal sin tocar y usa solo VerticalScrollBarVisibility=\"Auto\"."
        },
        "task": "Diseña una estantería de tarjetas dentro de un ScrollViewer con VerticalScrollBarVisibility=\"Auto\", un ItemsControl x:Name=\"IcJuegos\" enlazado a Juegos, un ItemsPanel con WrapPanel y un DataTemplate con Nombre, Categoria y un Button.",
        "requirements": [
            "ScrollViewer como contenedor con VerticalScrollBarVisibility=\"Auto\" (sin HorizontalScrollBarVisibility=\"Auto\").",
            "ItemsControl x:Name=\"IcJuegos\" con ItemsSource=\"{Binding Juegos}\".",
            "Define <ItemsControl.ItemsPanel><ItemsPanelTemplate><WrapPanel/></ItemsPanelTemplate></ItemsControl.ItemsPanel>.",
            "Define <ItemsControl.ItemTemplate><DataTemplate> mostrando Nombre, Categoria y un Button."
        ],
        "hints": [
            "Envuelve el ItemsControl en <ScrollViewer VerticalScrollBarVisibility=\"Auto\">...</ScrollViewer>.",
            "Añade <ItemsControl.ItemsPanel><ItemsPanelTemplate><WrapPanel/></ItemsPanelTemplate></ItemsControl.ItemsPanel> dentro de IcJuegos."
        ],
        "datacontext_code": r'''
object dataContext = new
{
    Juegos = new[]
    {
        new { Nombre = "Reinos de Arena", Categoria = "Estrategia" },
        new { Nombre = "Faro en la Niebla", Categoria = "Cooperativo" },
        new { Nombre = "Palabra Rápida", Categoria = "Party" }
    }
};
''',
        "starter_code": r'''<ScrollViewer>
  <ItemsControl x:Name="IcJuegos">
    <!-- TODO: añade ItemsSource, ItemsPanel con WrapPanel e ItemTemplate -->
  </ItemsControl>
</ScrollViewer>''',
        "solution": r'''<ScrollViewer VerticalScrollBarVisibility="Auto" Background="#F1F5F9" Padding="8">
  <ItemsControl x:Name="IcJuegos" ItemsSource="{Binding Juegos}">
    <ItemsControl.ItemsPanel>
      <ItemsPanelTemplate>
        <WrapPanel/>
      </ItemsPanelTemplate>
    </ItemsControl.ItemsPanel>
    <ItemsControl.ItemTemplate>
      <DataTemplate>
        <Border Width="180" Margin="6" Padding="12" CornerRadius="10" Background="White" BorderBrush="#CBD5E1" BorderThickness="1">
          <StackPanel>
            <TextBlock Text="{Binding Nombre}" FontWeight="Bold" FontSize="14"/>
            <TextBlock Text="{Binding Categoria}" Foreground="#64748B" Margin="0,2,0,8"/>
            <Button Content="Ver ficha" Padding="8,4"/>
          </StackPanel>
        </Border>
      </DataTemplate>
    </ItemsControl.ItemTemplate>
  </ItemsControl>
</ScrollViewer>''',
        "tests_code": r'''
var sv = root as ScrollViewer ?? _WpfHelpers.FindAll<ScrollViewer>(root).FirstOrDefault();
check("Envuelto en ScrollViewer con VerticalScrollBarVisibility=Auto y sin scroll horizontal Auto",
    sv != null && sv.VerticalScrollBarVisibility == ScrollBarVisibility.Auto && sv.HorizontalScrollBarVisibility != ScrollBarVisibility.Auto,
    "Usa <ScrollViewer VerticalScrollBarVisibility=\"Auto\"> sin activar HorizontalScrollBarVisibility=\"Auto\".");

var ic = _WpfHelpers.FindByName<ItemsControl>(root, "IcJuegos");
var bSrc = ic != null ? BindingOperations.GetBinding(ic, ItemsControl.ItemsSourceProperty) : null;
check("ItemsControl IcJuegos enlazado a {Binding Juegos} cargando los 3 juegos",
    ic != null && bSrc?.Path?.Path == "Juegos" && ic.Items.Count == 3,
    "Añade ItemsSource=\"{Binding Juegos}\" a IcJuegos.");

check("Define ItemsPanel con WrapPanel (ItemsPanelTemplate)",
    ic?.ItemsPanel != null && ic.ItemsPanel.LoadContent() is WrapPanel,
    "Añade <ItemsControl.ItemsPanel><ItemsPanelTemplate><WrapPanel/></ItemsPanelTemplate></ItemsControl.ItemsPanel>.");

check("Define ItemTemplate (DataTemplate) para pintar las tarjetas",
    ic?.ItemTemplate != null,
    "Añade <ItemsControl.ItemTemplate><DataTemplate>...</DataTemplate></ItemsControl.ItemTemplate>.");
'''
    },
    {
        "id": "wpf-09-converter",
        "index": 9,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "8 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "Converters.cs",
        "title": "Conversores con IValueConverter",
        "summary": "Traduce valores del ViewModel (int, bool) a propiedades visuales de WPF (Visibility, Brush, texto).",
        "theory": [
            {
                "type": "p",
                "text": "Un ViewModel bien diseñado nunca debería guardar objetos Visibility o SolidColorBrush de la UI. Para convertir datos puros (como stock entero) a elementos visuales se implementa System.Windows.Data.IValueConverter."
            },
            {
                "type": "code",
                "label": "Estructura de un IValueConverter",
                "code": 'using System.Globalization;\nusing System.Windows;\nusing System.Windows.Data;\n\npublic class BoolAVisibilidadConverter : IValueConverter\n{\n    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)\n        => value is true ? Visibility.Visible : Visibility.Collapsed;\n\n    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)\n        => value is Visibility.Visible;\n}'
            },
            {
                "type": "tip",
                "text": "Usa Visibility.Collapsed (no ocupa espacio en el layout) en lugar de Visibility.Hidden (deja el hueco vacío)."
            }
        ],
        "quiz": {
            "question": "¿Qué diferencia hay entre Visibility.Hidden y Visibility.Collapsed en WPF?",
            "options": [
                "Hidden oculta el control pero reserva su espacio; Collapsed lo oculta y libera el espacio del layout",
                "Collapsed borra el objeto de la memoria",
                "No hay diferencia"
            ],
            "answer": 0,
            "explanation": "Collapsed permite que StackPanel o Grid recoloquen los demás controles sin huecos."
        },
        "task": "Implementa dos conversores reales de WPF: StockAVisibilidadConverter y StockATextoConverter.",
        "requirements": [
            "StockAVisibilidadConverter : IValueConverter -> si value is int n && n > 0 devuelve Visibility.Visible; si no, Visibility.Collapsed.",
            "StockATextoConverter : IValueConverter -> si stock <= 0 devuelve \"Agotado\"; si está entre 1 y 5 devuelve \"Últimas unidades\"; si es > 5 devuelve \"En stock\"."
        ],
        "starter_code": '''using System.Globalization;
using System.Windows;
using System.Windows.Data;

public class StockAVisibilidadConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        return Visibility.Collapsed;
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotSupportedException();
}

public class StockATextoConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        return "";
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotSupportedException();
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var cTex = new StockATextoConverter();
        var cVis = new StockAVisibilidadConverter();
        foreach (var s in new[] { 0, 3, 15 })
            Console.WriteLine($"stock={s} -> {cTex.Convert(s, typeof(string), null, CultureInfo.InvariantCulture)} ({cVis.Convert(s, typeof(Visibility), null, CultureInfo.InvariantCulture)})");
    }
}
''',
        "hints": [
            "Usa pattern matching: if (value is int stock && stock > 0) return Visibility.Visible; return Visibility.Collapsed;",
            "Para texto usa una expresión switch: stock <= 0 => \"Agotado\", <= 5 => \"Últimas unidades\", _ => \"En stock\"."
        ],
        "solution": '''using System.Globalization;
using System.Windows;
using System.Windows.Data;

public class StockAVisibilidadConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        return value is int stock && stock > 0 ? Visibility.Visible : Visibility.Collapsed;
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotSupportedException();
}

public class StockATextoConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        if (value is not int stock || stock <= 0)
            return "Agotado";
        if (stock <= 5)
            return "Últimas unidades";
        return "En stock";
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotSupportedException();
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var cTex = new StockATextoConverter();
        var cVis = new StockAVisibilidadConverter();
        foreach (var s in new[] { 0, 3, 15 })
            Console.WriteLine($"stock={s} -> {cTex.Convert(s, typeof(string), null, CultureInfo.InvariantCulture)} ({cVis.Convert(s, typeof(Visibility), null, CultureInfo.InvariantCulture)})");
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "preview_code": r'''
var cTex = new StockATextoConverter();
var cVis = new StockAVisibilidadConverter();
var sp = new StackPanel();
sp.Children.Add(new TextBlock { Text = "Vista previa de conversores IValueConverter", FontSize = 15, FontWeight = FontWeights.Bold, Margin = new Thickness(0,0,0,10) });
foreach (var (nombre, st) in new[] { ("Teclado", 14), ("Monitor 27", 3), ("Webcam", 0) })
{
    var txt = cTex.Convert(st, typeof(string), null, CultureInfo.InvariantCulture)?.ToString() ?? "";
    var vis = (Visibility)cVis.Convert(st, typeof(Visibility), null, CultureInfo.InvariantCulture);
    var row = new DockPanel { Margin = new Thickness(0,0,0,6) };
    var btn = new Button { Content = "Comprar", Padding = new Thickness(10,4,10,4), Visibility = vis, Background = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#0D9488")), Foreground = Brushes.White };
    DockPanel.SetDock(btn, Dock.Right);
    row.Children.Add(btn);
    row.Children.Add(new TextBlock { Text = $"{nombre} ({st} uds) -> {txt}", VerticalAlignment = VerticalAlignment.Center });
    sp.Children.Add(new Border { Background = Brushes.White, BorderBrush = Brushes.LightGray, BorderThickness = new Thickness(1), CornerRadius = new CornerRadius(6), Padding = new Thickness(10), Margin = new Thickness(0,0,0,6), Child = row });
}
previewPng = _WpfHelpers.RenderToBase64Png(new Border { Background = new SolidColorBrush((Color)ColorConverter.ConvertFromString("#F1F5F9")), Padding = new Thickness(16), Width = 540, Child = sp }, 540);
''',
        "tests_code": r'''
var vis = new StockAVisibilidadConverter();
var ci = CultureInfo.InvariantCulture;
check("StockAVisibilidadConverter: > 0 -> Visible, 0 y -1 -> Collapsed",
    Equals(vis.Convert(5, typeof(Visibility), null, ci), Visibility.Visible)
    && Equals(vis.Convert(0, typeof(Visibility), null, ci), Visibility.Collapsed)
    && Equals(vis.Convert(-2, typeof(Visibility), null, ci), Visibility.Collapsed),
    "Revisa los casos stock=5, 0 y -2.");

var tex = new StockATextoConverter();
check("StockATextoConverter: 0 -> 'Agotado', 1..5 -> 'Últimas unidades', >5 -> 'En stock'",
    Equals(tex.Convert(0, typeof(string), null, ci), "Agotado")
    && Equals(tex.Convert(1, typeof(string), null, ci), "Últimas unidades")
    && Equals(tex.Convert(5, typeof(string), null, ci), "Últimas unidades")
    && Equals(tex.Convert(6, typeof(string), null, ci), "En stock"),
    $"0='{tex.Convert(0, typeof(string), null, ci)}', 5='{tex.Convert(5, typeof(string), null, ci)}', 6='{tex.Convert(6, typeof(string), null, ci)}'");

// Prueba real dentro de un Binding de WPF
var tb = new TextBlock { DataContext = new { Stock = 3 } };
tb.SetBinding(TextBlock.TextProperty, new Binding("Stock") { Converter = tex });
check("Funciona conectado a un TextBlock real con Binding", tb.Text == "Últimas unidades", $"TextBlock.Text='{tb.Text}'");
'''
    },
    {
        "id": "wpf-09b-depurar-bindings-color",
        "index": 11,
        "module": "Data Binding",
        "level": "Intermedio",
        "duration": "10 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "DepuracionYColor.cs",
        "title": "Conversores de color y depuración de bindings (Error 40 y 4)",
        "summary": "Devuelve pinceles (Brushes) con IValueConverter, regístralos en XAML y diagnostica errores 40, 4 y fallos silenciosos de Data Binding.",
        "theory": [
            {
                "type": "p",
                "text": "Un IValueConverter no solo devuelve texto: puede devolver cualquier tipo que espere la propiedad destino, como un Brush (Brushes.SeaGreen, Brushes.SteelBlue, Brushes.Firebrick) para Foreground. Para usarlo en XAML hacen falta 3 pasos: 1) declarar xmlns:converters=\"clr-namespace:...\", 2) instanciarlo en <Window.Resources> con x:Key y 3) referenciarlo con Converter={StaticResource ...}."
            },
            {
                "type": "code",
                "title": "Cómo depurar bindings en Visual Studio (Ver > Salida con F5)",
                "code": r'''// 1) System.Windows.Data Error: 40 -> 'NombreCompelto' property not found on 'object' ''Socio'
//    Causas: errata en Path, mayúsculas distintas, es un CAMPO (sin { get; set; }) o es private.
//
// 2) System.Windows.Data Error: 4  -> Cannot find source... 'ElementName=X'
//    Causas: x:Name mal escrito o el control origen no tiene x:Name.
//
// 3) Fallos que NO dejan mensaje en Salida:
//    - Todo sale vacío       -> Falta asignar DataContext = socio en el constructor.
//    - No se actualiza solo  -> Falta OnPropertyChanged en el set o aviso por propiedad calculada.
//    - Solo cambia al salir  -> Falta UpdateSourceTrigger=PropertyChanged en el TextBox.
//    - Decimales con punto   -> Falta ConverterCulture=es-ES.'''
            },
            {
                "type": "callout",
                "variant": "tip",
                "title": "Orden sistemático de depuración",
                "text": "Ejecuta siempre con F5 (no Ctrl+F5) para ver la ventana Salida. Pregúntate en orden: ¿sale vacío todo (DataContext) o solo un dato? → ¿hay Error 40 o Error 4 en Salida? → ¿sale al arrancar pero no cambia (INotifyPropertyChanged)? Arregla un fallo cada vez."
            }
        ],
        "quiz": {
            "question": "En la ventana Salida ves: System.Windows.Data Error: 40 : BindingExpression path error: 'Edad' property not found on 'object' ''Socio'. El XAML está bien escrito. ¿Cuál es la causa más probable?",
            "options": [
                "En la clase Socio, 'Edad' está declarada como campo (public int Edad;) o es private en lugar de propiedad pública { get; set; }",
                "Falta añadir x:Name='Edad' en el TextBlock",
                "No se ha asignado el DataContext en la ventana",
                "Falta ConverterCulture=es-ES en el binding"
            ],
            "answer": 0,
            "explanation": "Error 40 siempre indica que la propiedad pública no existe en la clase origen: si el nombre está bien escrito en XAML, revisa si es un campo sin { get; set; } o si es private."
        },
        "task": "Corrige los fallos silenciosos y de Error 40 en la clase Socio (convierte Edad en propiedad pública con INotifyPropertyChanged y avisa también por NombreCompleto) e implementa EdadAColorConverter devolviendo Brushes según la edad.",
        "requirements": [
            "Socio implementa INotifyPropertyChanged con propiedades públicas Nombre, Apellidos, Edad y la calculada NombreCompleto (\"Nombre Apellidos\").",
            "Cambiar Nombre o Apellidos notifica también nameof(NombreCompleto); cambiar Edad notifica nameof(Edad).",
            "EdadAColorConverter implementa IValueConverter: < 18 -> Brushes.SeaGreen, 18..64 -> Brushes.SteelBlue, >= 65 -> Brushes.Firebrick."
        ],
        "hints": [
            "Convierte el campo public int Edad; en una propiedad completa con campo privado _edad y OnPropertyChanged(nameof(Edad)) en el set.",
            "En EdadAColorConverter.Convert convierte value a int (int edad = System.Convert.ToInt32(value);) y devuelve Brushes.SeaGreen, Brushes.SteelBlue o Brushes.Firebrick."
        ],
        "starter_code": r'''using System;
using System.ComponentModel;
using System.Globalization;
using System.Windows.Data;
using System.Windows.Media;

public class Socio : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;
    private void OnPropertyChanged(string nombre) =>
        PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(nombre));

    // BUG 1 (causa Error 40): Edad es un campo, no una propiedad pública con notificación
    public int Edad;

    private string _nombre = "";
    public string Nombre
    {
        get => _nombre;
        set { _nombre = value; OnPropertyChanged(nameof(Nombre)); } // BUG 2: falta avisar por NombreCompleto
    }

    private string _apellidos = "";
    public string Apellidos
    {
        get => _apellidos;
        set { _apellidos = value; OnPropertyChanged(nameof(Apellidos)); }
    }

    public string NombreCompleto => $"{Nombre} {Apellidos}".Trim();
}

public class EdadAColorConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        // TODO: < 18 -> Brushes.SeaGreen, 18..64 -> Brushes.SteelBlue, >= 65 -> Brushes.Firebrick
        return Brushes.Black;
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotImplementedException();
}''',
        "solution": r'''using System;
using System.ComponentModel;
using System.Globalization;
using System.Windows.Data;
using System.Windows.Media;

public class Socio : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;
    private void OnPropertyChanged(string nombre) =>
        PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(nombre));

    private int _edad;
    public int Edad
    {
        get => _edad;
        set
        {
            if (_edad == value) return;
            _edad = value;
            OnPropertyChanged(nameof(Edad));
        }
    }

    private string _nombre = "";
    public string Nombre
    {
        get => _nombre;
        set
        {
            if (_nombre == value) return;
            _nombre = value;
            OnPropertyChanged(nameof(Nombre));
            OnPropertyChanged(nameof(NombreCompleto));
        }
    }

    private string _apellidos = "";
    public string Apellidos
    {
        get => _apellidos;
        set
        {
            if (_apellidos == value) return;
            _apellidos = value;
            OnPropertyChanged(nameof(Apellidos));
            OnPropertyChanged(nameof(NombreCompleto));
        }
    }

    public string NombreCompleto => $"{Nombre} {Apellidos}".Trim();
}

public class EdadAColorConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture)
    {
        int edad = value is int n ? n : System.Convert.ToInt32(value, culture);
        if (edad < 18) return Brushes.SeaGreen;
        if (edad < 65) return Brushes.SteelBlue;
        return Brushes.Firebrick;
    }

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture)
        => throw new NotImplementedException();
}''',
        "tests_code": r'''
var edadProp = typeof(Socio).GetProperty("Edad");
check("Edad es una propiedad pública (no un campo que provoque Error 40)",
    edadProp != null && edadProp.CanRead && edadProp.CanWrite,
    "Declara Edad como propiedad pública con get y set.");

var s = new Socio();
var avisos = new List<string>();
s.PropertyChanged += (_, e) => avisos.Add(e.PropertyName);

s.Edad = 20;
check("Cambiar Edad notifica 'Edad'", avisos.Contains("Edad"), $"Avisos: [{string.Join(", ", avisos)}]");

avisos.Clear();
s.Nombre = "Lucía";
check("Cambiar Nombre notifica 'Nombre' y la calculada 'NombreCompleto'",
    avisos.Contains("Nombre") && avisos.Contains("NombreCompleto"),
    $"Avisos: [{string.Join(", ", avisos)}]");

avisos.Clear();
s.Apellidos = "Gómez";
check("Cambiar Apellidos notifica 'Apellidos' y 'NombreCompleto'",
    avisos.Contains("Apellidos") && avisos.Contains("NombreCompleto") && s.NombreCompleto == "Lucía Gómez",
    $"Avisos: [{string.Join(", ", avisos)}], NombreCompleto='{s.NombreCompleto}'");

var conv = new EdadAColorConverter();
var ci = CultureInfo.InvariantCulture;
check("EdadAColorConverter devuelve SeaGreen (<18), SteelBlue (18..64) y Firebrick (>=65)",
    Equals(conv.Convert(12, typeof(Brush), null, ci), Brushes.SeaGreen)
    && Equals(conv.Convert(30, typeof(Brush), null, ci), Brushes.SteelBlue)
    && Equals(conv.Convert(70, typeof(Brush), null, ci), Brushes.Firebrick),
    "Revisa los tres tramos de edad y los Brushes exactos.");
'''
    },

    # =========================================================================
    # MÓDULO 4: PATRÓN MVVM
    # =========================================================================
    {
        "id": "wpf-10-inpc",
        "index": 10,
        "module": "Patrón MVVM",
        "level": "Intermedio",
        "duration": "9 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "ViewModel.cs",
        "title": "INotifyPropertyChanged y propiedades calculadas",
        "summary": "Avisa automáticamente a la interfaz WPF cada vez que cambia un valor o un total calculado.",
        "theory": [
            {
                "type": "p",
                "text": "Si cambias una propiedad normal en C#, la vista WPF NO se entera. El ViewModel debe implementar INotifyPropertyChanged y lanzar el evento PropertyChanged en el setter. Gracias a [CallerMemberName], el compilador rellena el nombre de la propiedad automáticamente."
            },
            {
                "type": "code",
                "label": "Clase base ViewModelBase con [CallerMemberName]",
                "code": 'using System.ComponentModel;\nusing System.Runtime.CompilerServices;\n\npublic abstract class ViewModelBase : INotifyPropertyChanged\n{\n    public event PropertyChangedEventHandler PropertyChanged;\n    protected void OnPropertyChanged([CallerMemberName] string name = null)\n        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));\n}'
            },
            {
                "type": "tip",
                "text": "Cuando Precio o Cantidad cambian, llama también a OnPropertyChanged(nameof(Total)) para que el TextBlock del total se actualice al instante."
            }
        ],
        "quiz": {
            "question": "¿Por qué conviene comprobar if (_precio == value) return; antes de lanzar PropertyChanged?",
            "options": [
                "Porque si no, C# no compila",
                "Para evitar notificaciones redundantes y ciclos innecesarios de redibujado en la UI",
                "Para impedir que el valor sea negativo"
            ],
            "answer": 1,
            "explanation": "Emitir PropertyChanged solo cuando el valor cambia realmente mantiene la interfaz fluida y limpia."
        },
        "task": "Completa LineaFacturaViewModel : INotifyPropertyChanged con Precio, Cantidad y la propiedad calculada Total (= Math.Round(Precio * Cantidad, 2)).",
        "requirements": [
            "Implementa INotifyPropertyChanged con el evento PropertyChanged.",
            "Al cambiar Precio a un valor distinto, notifica \"Precio\" y \"Total\". Si recibe el mismo valor, no notifica.",
            "Al cambiar Cantidad a un valor distinto, notifica \"Cantidad\" y \"Total\".",
            "Total devuelve Math.Round(Precio * Cantidad, 2)."
        ],
        "starter_code": '''using System.ComponentModel;
using System.Runtime.CompilerServices;

public class LineaFacturaViewModel : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;

    private decimal _precio;
    private int _cantidad;

    public decimal Precio
    {
        get => _precio;
        set { _precio = value; }
    }

    public int Cantidad
    {
        get => _cantidad;
        set { _cantidad = value; }
    }

    public decimal Total => 0m;

    protected void OnPropertyChanged([CallerMemberName] string prop = null)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(prop));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new LineaFacturaViewModel();
        vm.PropertyChanged += (_, e) => Console.WriteLine($"Notificado: {e.PropertyName}");
        vm.Precio = 25.50m;
        vm.Cantidad = 3;
        Console.WriteLine($"Total: {vm.Total} EUR");
    }
}
''',
        "hints": [
            "En Precio set: if (_precio == value) return; _precio = value; OnPropertyChanged(); OnPropertyChanged(nameof(Total));",
            "Haz lo mismo en Cantidad y define public decimal Total => Math.Round(_precio * _cantidad, 2);"
        ],
        "solution": '''using System.ComponentModel;
using System.Runtime.CompilerServices;

public class LineaFacturaViewModel : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;

    private decimal _precio;
    private int _cantidad;

    public decimal Precio
    {
        get => _precio;
        set
        {
            if (_precio == value) return;
            _precio = value;
            OnPropertyChanged();
            OnPropertyChanged(nameof(Total));
        }
    }

    public int Cantidad
    {
        get => _cantidad;
        set
        {
            if (_cantidad == value) return;
            _cantidad = value;
            OnPropertyChanged();
            OnPropertyChanged(nameof(Total));
        }
    }

    public decimal Total => Math.Round(_precio * _cantidad, 2);

    protected void OnPropertyChanged([CallerMemberName] string prop = null)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(prop));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new LineaFacturaViewModel();
        vm.PropertyChanged += (_, e) => Console.WriteLine($"Notificado: {e.PropertyName}");
        vm.Precio = 25.50m;
        vm.Cantidad = 3;
        Console.WriteLine($"Total: {vm.Total} EUR");
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "preview_code": r'''
var vm = new LineaFacturaViewModel { Precio = 29.90m, Cantidad = 3 };
var xaml = @"<Border xmlns=""http://schemas.microsoft.com/winfx/2006/xaml/presentation"" Background=""White"" BorderBrush=""#CBD5E1"" BorderThickness=""1"" CornerRadius=""10"" Padding=""18"">
  <StackPanel>
    <TextBlock Text=""Línea de factura (enlazada a tu ViewModel)"" FontSize=""15"" FontWeight=""Bold"" Margin=""0,0,0,10""/>
    <TextBlock Text=""{Binding Precio, StringFormat=Precio unitario: {0:F2} EUR}"" Margin=""0,2""/>
    <TextBlock Text=""{Binding Cantidad, StringFormat=Cantidad: {0} uds}"" Margin=""0,2""/>
    <Border Background=""#EFF6FF"" CornerRadius=""8"" Padding=""10"" Margin=""0,10,0,0"">
      <TextBlock Text=""{Binding Total, StringFormat=Total calculado: {0:F2} EUR}"" FontSize=""16"" FontWeight=""Bold"" Foreground=""#1D4ED8""/>
    </Border>
  </StackPanel>
</Border>";
var host = _WpfHelpers.WrapForRender(XamlReader.Parse(xaml), out var fe, 520);
fe.DataContext = vm;
previewPng = _WpfHelpers.RenderToBase64Png(host, 520);
''',
        "tests_code": r'''
var vm = new LineaFacturaViewModel();
var eventos = new List<string>();
vm.PropertyChanged += (_, e) => eventos.Add(e.PropertyName);

vm.Precio = 15.50m;
check("Cambiar Precio notifica 'Precio' y 'Total'",
    eventos.Contains("Precio") && eventos.Contains("Total"),
    $"Eventos recibidos: [{string.Join(", ", eventos)}]");

eventos.Clear();
vm.Precio = 15.50m;
check("Asignar el mismo Precio no dispara notificaciones innecesarias",
    eventos.Count == 0,
    $"Se dispararon {eventos.Count} eventos.");

eventos.Clear();
var tbTotal = new TextBlock { DataContext = vm };
tbTotal.SetBinding(TextBlock.TextProperty, new Binding("Total"));
vm.Cantidad = 4;
check("Cambiar Cantidad actualiza automáticamente un TextBlock enlazado a Total (62.00)",
    vm.Total == 62.00m && eventos.Contains("Cantidad") && eventos.Contains("Total") && tbTotal.Text.StartsWith("62"),
    $"Total={vm.Total}, TextBlock.Text='{tbTotal.Text}'");
'''
    },
    {
        "id": "wpf-11-observable",
        "index": 11,
        "module": "Patrón MVVM",
        "level": "Intermedio",
        "duration": "8 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "TareasViewModel.cs",
        "title": "Listas reactivas con ObservableCollection<T>",
        "summary": "Sincroniza automáticamente ListBox y DataGrid al añadir o eliminar elementos en tiempo real.",
        "theory": [
            {
                "type": "p",
                "text": "Si enlazas una List<T> normal a un ListBox y llamas a .Add(), la pantalla no se actualiza. ObservableCollection<T> (de System.Collections.ObjectModel) implementa INotifyCollectionChanged y avisa al control WPF cada vez que insertas, borras o limpias ítems."
            },
            {
                "type": "code",
                "label": "Colección observable en un ViewModel",
                "code": 'using System.Collections.ObjectModel;\n\npublic ObservableCollection<string> Tareas { get; } = new();\nTareas.Add("Diseñar XAML");  // El ListBox añade la fila solo'
            },
            {
                "type": "tip",
                "text": "Nunca reemplaces la instancia de Tareas si puedes usar .Clear() y .Add() — o notifica PropertyChanged si la sustituyes."
            }
        ],
        "quiz": {
            "question": "¿Por qué se usa ObservableCollection<T> en lugar de List<T> en un ViewModel WPF?",
            "options": [
                "Porque ordena los elementos automáticamente",
                "Porque notifica a la UI (INotifyCollectionChanged) al añadir o quitar elementos",
                "Porque guarda los datos en SQLite"
            ],
            "answer": 1,
            "explanation": "Los controles ItemsControl (ListBox, ComboBox, DataGrid) escuchan CollectionChanged para actualizarse al vuelo."
        },
        "task": "Completa TareasViewModel usando ObservableCollection<TareaItem> con Agregar(titulo), Completar(indice) y EliminarCompletadas().",
        "requirements": [
            "Agregar(string titulo): si está vacío o solo espacios, ignóralo y devuelve false; si no, añade new TareaItem(titulo.Trim(), false), notifica Pendientes y devuelve true.",
            "EliminarCompletadas(): elimina de Tareas todos los elementos con Hecha == true, devuelve cuántos se borraron y notifica Pendientes.",
            "Pendientes: propiedad calculada que devuelve Tareas.Count(t => !t.Hecha)."
        ],
        "starter_code": '''using System.Collections.ObjectModel;
using System.ComponentModel;

public record TareaItem(string Titulo, bool Hecha);

public class TareasViewModel : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;
    public ObservableCollection<TareaItem> Tareas { get; } = new();

    public int Pendientes => 0;

    public bool Agregar(string titulo)
    {
        return false;
    }

    public int EliminarCompletadas()
    {
        return 0;
    }

    private void Notify(string name)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new TareasViewModel();
        vm.Agregar("Crear DataTemplate");
        vm.Agregar("Probar SQLite");
        Console.WriteLine($"Total: {vm.Tareas.Count}, pendientes: {vm.Pendientes}");
    }
}
''',
        "hints": [
            "Para eliminar sin modificar la colección mientras la recorres: var borrar = Tareas.Where(t => t.Hecha).ToList(); foreach (var t in borrar) Tareas.Remove(t);",
            "Tras modificar Tareas llama siempre a Notify(nameof(Pendientes))."
        ],
        "solution": '''using System.Collections.ObjectModel;
using System.ComponentModel;

public record TareaItem(string Titulo, bool Hecha);

public class TareasViewModel : INotifyPropertyChanged
{
    public event PropertyChangedEventHandler PropertyChanged;
    public ObservableCollection<TareaItem> Tareas { get; } = new();

    public int Pendientes => Tareas.Count(t => !t.Hecha);

    public bool Agregar(string titulo)
    {
        if (string.IsNullOrWhiteSpace(titulo))
            return false;
        Tareas.Add(new TareaItem(titulo.Trim(), false));
        Notify(nameof(Pendientes));
        return true;
    }

    public int EliminarCompletadas()
    {
        var completadas = Tareas.Where(t => t.Hecha).ToList();
        foreach (var item in completadas)
            Tareas.Remove(item);
        if (completadas.Count > 0)
            Notify(nameof(Pendientes));
        return completadas.Count;
    }

    private void Notify(string name)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new TareasViewModel();
        vm.Agregar("Crear DataTemplate");
        vm.Agregar("Probar SQLite");
        Console.WriteLine($"Total: {vm.Tareas.Count}, pendientes: {vm.Pendientes}");
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "preview_code": r'''
var vm = new TareasViewModel();
vm.Agregar("Diseñar layout con Grid");
vm.Agregar("Conectar ObservableCollection");
vm.Tareas.Add(new TareaItem("Instalar .NET 10", true));
var xaml = @"<Border xmlns=""http://schemas.microsoft.com/winfx/2006/xaml/presentation"" Background=""White"" BorderBrush=""#CBD5E1"" BorderThickness=""1"" CornerRadius=""10"" Padding=""16"">
  <StackPanel>
    <TextBlock Text=""{Binding Pendientes, StringFormat=Tareas pendientes: {0}}"" FontSize=""15"" FontWeight=""Bold"" Margin=""0,0,0,8""/>
    <ListBox ItemsSource=""{Binding Tareas}"" BorderThickness=""0"">
      <ListBox.ItemTemplate>
        <DataTemplate>
          <CheckBox Content=""{Binding Titulo}"" IsChecked=""{Binding Hecha, Mode=OneWay}"" Margin=""0,3""/>
        </DataTemplate>
      </ListBox.ItemTemplate>
    </ListBox>
  </StackPanel>
</Border>";
var host = _WpfHelpers.WrapForRender(XamlReader.Parse(xaml), out var fe, 520);
fe.DataContext = vm;
previewPng = _WpfHelpers.RenderToBase64Png(host, 520);
''',
        "tests_code": r'''
var vm = new TareasViewModel();
var lb = new ListBox { ItemsSource = vm.Tareas };
int colEvents = 0;
vm.Tareas.CollectionChanged += (_, __) => colEvents++;

check("Agregar rechaza texto vacío/espacios", !vm.Agregar("   ") && vm.Tareas.Count == 0, "No debe añadir tareas vacías.");
check("Agregar añade con Trim y actualiza el ListBox en vivo",
    vm.Agregar("  Estudiar MVVM ") && lb.Items.Count == 1 && vm.Tareas[0].Titulo == "Estudiar MVVM" && colEvents == 1,
    $"Items={lb.Items.Count}, eventos={colEvents}");

vm.Tareas.Add(new TareaItem("Hecha 1", true));
vm.Tareas.Add(new TareaItem("Hecha 2", true));
check("Pendientes cuenta solo las no completadas", vm.Pendientes == 1, $"Obtenido {vm.Pendientes}");

int borradas = vm.EliminarCompletadas();
check("EliminarCompletadas borra exactamente las 2 hechas", borradas == 2 && vm.Tareas.Count == 1, $"Borradas={borradas}, restantes={vm.Tareas.Count}");
'''
    },
    {
        "id": "wpf-12-icommand",
        "index": 12,
        "module": "Patrón MVVM",
        "level": "Práctico",
        "duration": "9 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "RelayCommand.cs",
        "title": "Comandos ICommand y RelayCommand con CanExecute",
        "summary": "Sustituye eventos Click en code-behind por comandos reutilizables que habilitan y deshabilitan botones solos.",
        "theory": [
            {
                "type": "p",
                "text": "En MVVM un Button se enlaza con Command=\"{Binding GuardarCommand}\". Cuando el botón consulta ICommand.CanExecute(param), WPF deshabilita automáticamente el botón (IsEnabled = false) si devuelve false. Al llamar a RaiseCanExecuteChanged(), el botón se re-evalúa al instante."
            },
            {
                "type": "code",
                "label": "Interfaz System.Windows.Input.ICommand",
                "code": 'public interface ICommand\n{\n    event EventHandler CanExecuteChanged;\n    bool CanExecute(object parameter);\n    void Execute(object parameter);\n}'
            },
            {
                "type": "tip",
                "text": "En proyectos grandes puedes usar CommunityToolkit.Mvvm ([RelayCommand]), que genera exactamente esta clase automáticamente por ti."
            }
        ],
        "quiz": {
            "question": "¿Qué hace un Button de WPF cuando su Command.CanExecute() devuelve false?",
            "options": [
                "Desaparece de la ventana",
                "Se deshabilita automáticamente (IsEnabled = false) y no ejecuta Execute()",
                "Lanza una excepción"
            ],
            "answer": 1,
            "explanation": "La integración automática entre CanExecute y Button.IsEnabled es una de las mayores comodidades de MVVM."
        },
        "task": "Implementa la clase RelayCommand : ICommand aceptando un Action<object> execute y un Predicate<object> canExecute opcional.",
        "requirements": [
            "Si execute es null en el constructor, lanza ArgumentNullException.",
            "CanExecute(object parameter) devuelve true si canExecute es null, o el resultado de canExecute(parameter).",
            "Execute(object parameter) solo invoca execute(parameter) si CanExecute(parameter) es true.",
            "RaiseCanExecuteChanged() dispara el evento CanExecuteChanged."
        ],
        "starter_code": '''using System.Windows.Input;

public class RelayCommand : ICommand
{
    public event EventHandler CanExecuteChanged;

    public RelayCommand(Action<object> execute, Predicate<object> canExecute = null)
    {
        // Valida execute y guarda ambos delegados
    }

    public bool CanExecute(object parameter) => false;

    public void Execute(object parameter)
    {
    }

    public void RaiseCanExecuteChanged()
    {
    }
}

public static class Solucion
{
    public static void Ejecutar()
    {
        int contador = 0;
        bool permitido = false;
        var cmd = new RelayCommand(_ => contador++, _ => permitido);
        Console.WriteLine($"CanExecute inicial: {cmd.CanExecute(null)}");
        permitido = true;
        cmd.RaiseCanExecuteChanged();
        cmd.Execute(null);
        Console.WriteLine($"Contador tras Execute: {contador}");
    }
}
''',
        "hints": [
            "_execute = execute ?? throw new ArgumentNullException(nameof(execute));",
            "RaiseCanExecuteChanged(): CanExecuteChanged?.Invoke(this, EventArgs.Empty);"
        ],
        "solution": '''using System.Windows.Input;

public class RelayCommand : ICommand
{
    private readonly Action<object> _execute;
    private readonly Predicate<object> _canExecute;

    public event EventHandler CanExecuteChanged;

    public RelayCommand(Action<object> execute, Predicate<object> canExecute = null)
    {
        _execute = execute ?? throw new ArgumentNullException(nameof(execute));
        _canExecute = canExecute;
    }

    public bool CanExecute(object parameter)
        => _canExecute == null || _canExecute(parameter);

    public void Execute(object parameter)
    {
        if (CanExecute(parameter))
            _execute(parameter);
    }

    public void RaiseCanExecuteChanged()
        => CanExecuteChanged?.Invoke(this, EventArgs.Empty);
}

public static class Solucion
{
    public static void Ejecutar()
    {
        int contador = 0;
        bool permitido = false;
        var cmd = new RelayCommand(_ => contador++, _ => permitido);
        Console.WriteLine($"CanExecute inicial: {cmd.CanExecute(null)}");
        permitido = true;
        cmd.RaiseCanExecuteChanged();
        cmd.Execute(null);
        Console.WriteLine($"Contador tras Execute: {contador}");
    }
}
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "preview_code": "",
        "tests_code": r'''
bool lanzo = false;
try { _ = new RelayCommand(null); } catch (ArgumentNullException) { lanzo = true; }
check("Lanza ArgumentNullException si execute es null", lanzo, "Valida execute ?? throw new ArgumentNullException(...).");

int n = 0;
var simple = new RelayCommand(_ => n++);
check("Sin canExecute siempre devuelve CanExecute = true y ejecuta",
    simple.CanExecute(null) && ((Func<bool>)(() => { simple.Execute(null); return n == 1; }))(),
    $"CanExecute={simple.CanExecute(null)}, n={n}");

bool activo = false;
int ejecuciones = 0;
int cambios = 0;
var cmd = new RelayCommand(_ => ejecuciones++, _ => activo);
cmd.CanExecuteChanged += (_, __) => cambios++;

var btn = new Button { Command = cmd };
cmd.Execute(null);
check("No ejecuta ni habilita el Button cuando CanExecute es false",
    ejecuciones == 0 && btn.IsEnabled == false,
    $"ejecuciones={ejecuciones}, btn.IsEnabled={btn.IsEnabled}");

activo = true;
cmd.RaiseCanExecuteChanged();
cmd.Execute(null);
check("RaiseCanExecuteChanged habilita el Button real y permite Execute",
    cambios == 1 && btn.IsEnabled == true && ejecuciones == 1,
    $"cambios={cambios}, btn.IsEnabled={btn.IsEnabled}, ejecuciones={ejecuciones}");
'''
    },

    # =========================================================================
    # MÓDULO 5: DATOS Y PROYECTO FINAL
    # =========================================================================
    {
        "id": "wpf-13-datagrid",
        "index": 13,
        "module": "Datos y proyecto final",
        "level": "Práctico",
        "duration": "8 min",
        "kind": "xaml",
        "syntax": "xaml",
        "filename": "TablaLibros.xaml",
        "title": "Tablas profesionales con DataGrid",
        "summary": "Controla cabeceras, anchos, formato numérico y casillas desactivando AutoGenerateColumns.",
        "theory": [
            {
                "type": "p",
                "text": "DataGrid es el control estrella de aplicaciones de gestión. Desactiva AutoGenerateColumns=\"False\" y define tus columnas explícitas (DataGridTextColumn, DataGridCheckBoxColumn) para tener cabeceras en español, anchos proporcionales (*) y formato de moneda."
            },
            {
                "type": "code",
                "label": "DataGrid con columnas explícitas",
                "code": '<DataGrid ItemsSource="{Binding Libros}" AutoGenerateColumns="False" IsReadOnly="True">\n    <DataGrid.Columns>\n        <DataGridTextColumn Header="Título" Binding="{Binding Titulo}" Width="*"/>\n        <DataGridTextColumn Header="Precio" Binding="{Binding Precio, StringFormat={}{0:F2} EUR}" Width="95"/>\n        <DataGridCheckBoxColumn Header="Disp." Binding="{Binding Disponible}" Width="60"/>\n    </DataGrid.Columns>\n</DataGrid>'
            },
            {
                "type": "tip",
                "text": "Pulsa «Ejecutar» para ver tu DataGrid WPF renderizado con filas reales del catálogo."
            }
        ],
        "quiz": {
            "question": "¿Por qué solemos poner AutoGenerateColumns='False' en un DataGrid real?",
            "options": [
                "Porque si no, no muestra ninguna fila",
                "Para elegir exactamente qué columnas mostrar, su orden, cabecera, ancho y formato (evitando exponer IDs internos)",
                "Para impedir ordenar por columna"
            ],
            "answer": 1,
            "explanation": "Sin columnas explícitas aparecen columnas duplicadas o nombres técnicos de propiedades."
        },
        "task": "Configura el DataGrid x:Name=\"GridLibros\" enlazado a {Binding Libros} con 4 columnas explícitas (Título, Autor, Precio con 'EUR' y Disponible como CheckBox).",
        "requirements": [
            "ItemsSource=\"{Binding Libros}\", AutoGenerateColumns=\"False\" e IsReadOnly=\"True\".",
            "Define exactamente 4 columnas: 3 DataGridTextColumn (enlazadas a Titulo, Autor y Precio con StringFormat 'EUR') y 1 DataGridCheckBoxColumn (enlazada a Disponible)."
        ],
        "starter_code": '''<Border Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Catálogo de biblioteca" FontSize="17" FontWeight="Bold" Margin="0,0,0,10"/>
        <DataGrid x:Name="GridLibros" Height="170">
            <!-- Desactiva AutoGenerateColumns, activa IsReadOnly y añade las 4 columnas -->
        </DataGrid>
    </StackPanel>
</Border>
''',
        "hints": [
            "Atributos en DataGrid: ItemsSource=\"{Binding Libros}\" AutoGenerateColumns=\"False\" IsReadOnly=\"True\" HeadersVisibility=\"Column\".",
            "Para Disponible usa <DataGridCheckBoxColumn Header=\"Disponible\" Binding=\"{Binding Disponible}\" Width=\"80\"/>."
        ],
        "solution": '''<Border Background="White" Padding="16" CornerRadius="10" BorderBrush="#CBD5E1" BorderThickness="1">
    <StackPanel>
        <TextBlock Text="Catálogo de biblioteca" FontSize="17" FontWeight="Bold" Margin="0,0,0,10" Foreground="#0F172A"/>
        <DataGrid x:Name="GridLibros" Height="175"
                  ItemsSource="{Binding Libros}"
                  AutoGenerateColumns="False"
                  IsReadOnly="True"
                  HeadersVisibility="Column"
                  GridLinesVisibility="Horizontal"
                  BorderBrush="#CBD5E1" BorderThickness="1">
            <DataGrid.Columns>
                <DataGridTextColumn Header="Título" Binding="{Binding Titulo}" Width="*"/>
                <DataGridTextColumn Header="Autor" Binding="{Binding Autor}" Width="140"/>
                <DataGridTextColumn Header="Precio" Binding="{Binding Precio, StringFormat={}{0:F2} EUR}" Width="90"/>
                <DataGridCheckBoxColumn Header="Disponible" Binding="{Binding Disponible}" Width="78"/>
            </DataGrid.Columns>
        </DataGrid>
    </StackPanel>
</Border>
''',
        "sandbox_files": {},
        "api_endpoints": [],
        "datacontext_code": r'''
object dataContext = new
{
    Libros = new[]
    {
        new _MutableLibro { Titulo = "Pro WPF en C#", Autor = "Matthew MacDonald", Precio = 44.50m, Disponible = true },
        new _MutableLibro { Titulo = "Clean Code", Autor = "Robert C. Martin", Precio = 36.00m, Disponible = true },
        new _MutableLibro { Titulo = "CLR via C#", Autor = "Jeffrey Richter", Precio = 51.00m, Disponible = false },
    }
};
''',
        "tests_code": r'''
var dg = _WpfHelpers.FindByName<DataGrid>(root, "GridLibros");
var bSrc = dg != null ? BindingOperations.GetBinding(dg, ItemsControl.ItemsSourceProperty) : null;
check("GridLibros enlazado a {Binding Libros}, AutoGenerateColumns=False e IsReadOnly=True",
    dg != null && bSrc?.Path?.Path == "Libros" && !dg.AutoGenerateColumns && dg.IsReadOnly,
    dg == null ? "Falta GridLibros." : $"Path={bSrc?.Path?.Path}, AutoGen={dg.AutoGenerateColumns}, ReadOnly={dg.IsReadOnly}");

if (dg != null)
{
    check("Define exactamente 4 columnas", dg.Columns.Count == 4, $"Columnas actuales: {dg.Columns.Count}");
    var textCols = dg.Columns.OfType<DataGridTextColumn>().ToList();
    var chkCols = dg.Columns.OfType<DataGridCheckBoxColumn>().ToList();
    var textPaths = textCols.Select(c => (c.Binding as Binding)?.Path?.Path).ToHashSet();
    check("Incluye 3 DataGridTextColumn (Titulo, Autor, Precio con EUR)",
        textCols.Count == 3 && textPaths.Contains("Titulo") && textPaths.Contains("Autor") && textPaths.Contains("Precio")
        && textCols.Any(c => (c.Binding as Binding)?.Path?.Path == "Precio" && ((c.Binding as Binding)?.StringFormat?.Contains("EUR") == true)),
        $"TextColumns=[{string.Join(", ", textPaths)}]");
    check("Incluye 1 DataGridCheckBoxColumn enlazada a Disponible",
        chkCols.Count == 1 && (chkCols[0].Binding as Binding)?.Path?.Path == "Disponible",
        "Falta <DataGridCheckBoxColumn Binding=\"{Binding Disponible}\"/>.");
}
'''
    },
    {
        "id": "wpf-14-proyecto-mvvm-sqlite",
        "index": 14,
        "module": "Datos y proyecto final",
        "level": "Proyecto",
        "duration": "14 min",
        "kind": "csharp",
        "syntax": "csharp",
        "filename": "BibliotecaViewModel.cs",
        "title": "Proyecto final: ViewModel MVVM conectado a SQLite",
        "summary": "Une WPF y Acceso a Datos: ObservableCollection, INotifyPropertyChanged, ICommand y SQLite real.",
        "theory": [
            {
                "type": "p",
                "text": "Este es el patrón real de una aplicación WPF profesional: la vista XAML solo se enlaza al ViewModel (Libros, NuevoTitulo, NuevoAutor, CargarCommand, AgregarCommand). El ViewModel valida con CanExecute, ejecuta SQL parametrizado contra biblioteca.db y refresca su ObservableCollection sin ninguna referencia a botones ni ventanas."
            },
            {
                "type": "code",
                "label": "Flujo MVVM -> SQLite",
                "code": 'Vista XAML  --(Binding)-->  BibliotecaViewModel  --(ADO.NET)-->  biblioteca.db\n   Button   --(Command)-->     AgregarCommand     --(INSERT)--->   tabla libros'
            },
            {
                "type": "tip",
                "text": "Pulsa «Ejecutar» y mira tanto la pestaña «Vista previa» (tu ViewModel pintado en un DataGrid WPF real) como «Archivos y API» (tabla libros de biblioteca.db actualizada)."
            }
        ],
        "quiz": {
            "question": "Al escribir en TextBox enlazado a NuevoTitulo, ¿qué debe hacer su setter para que el botón Agregar se habilite?",
            "options": [
                "Reiniciar la conexión SQLite",
                "Llamar a OnPropertyChanged() y a AgregarCommand.RaiseCanExecuteChanged()",
                "Cerrar la ventana"
            ],
            "answer": 1,
            "explanation": "RaiseCanExecuteChanged avisa al Button enlazado para que vuelva a consultar CanExecute."
        },
        "task": "Completa BibliotecaViewModel conectado a biblioteca.db (tabla libros: id, titulo, autor, disponible).",
        "requirements": [
            "CargarCommand: limpia Libros y carga todos los registros de biblioteca.db ordenados por id ASC.",
            "AgregarCommand: solo habilitado (CanExecute == true) cuando NuevoTitulo y NuevoAutor no están vacíos ni en blanco.",
            "Al cambiar NuevoTitulo o NuevoAutor, notifica PropertyChanged y llama a _agregarCmd.RaiseCanExecuteChanged().",
            "Al ejecutar AgregarCommand: inserta con parámetros en SQLite (disponible = 1), añade el LibroItem a Libros y limpia NuevoTitulo y NuevoAutor (a \"\")."
        ],
        "starter_code": '''using System.Collections.ObjectModel;
using System.ComponentModel;
using System.Runtime.CompilerServices;
using System.Windows.Input;
using Microsoft.Data.Sqlite;

public record LibroItem(long Id, string Titulo, string Autor, bool Disponible);

public class SimpleCommand : ICommand
{
    private readonly Action _run;
    private readonly Func<bool> _can;
    public event EventHandler CanExecuteChanged;
    public SimpleCommand(Action run, Func<bool> can = null) { _run = run; _can = can; }
    public bool CanExecute(object p) => _can == null || _can();
    public void Execute(object p) { if (CanExecute(p)) _run(); }
    public void RaiseCanExecuteChanged() => CanExecuteChanged?.Invoke(this, EventArgs.Empty);
}

public class BibliotecaViewModel : INotifyPropertyChanged
{
    private readonly string _connStr;
    private string _nuevoTitulo = "";
    private string _nuevoAutor = "";
    private readonly SimpleCommand _agregarCmd;

    public event PropertyChangedEventHandler PropertyChanged;
    public ObservableCollection<LibroItem> Libros { get; } = new();
    public ICommand CargarCommand { get; }
    public ICommand AgregarCommand => _agregarCmd;

    public string NuevoTitulo
    {
        get => _nuevoTitulo;
        set { _nuevoTitulo = value ?? ""; OnPropertyChanged(); _agregarCmd.RaiseCanExecuteChanged(); }
    }

    public string NuevoAutor
    {
        get => _nuevoAutor;
        set { _nuevoAutor = value ?? ""; OnPropertyChanged(); _agregarCmd.RaiseCanExecuteChanged(); }
    }

    public BibliotecaViewModel(string dbPath)
    {
        _connStr = $"Data Source={dbPath}";
        CargarCommand = new SimpleCommand(Cargar);
        _agregarCmd = new SimpleCommand(Agregar, PuedeAgregar);
    }

    private bool PuedeAgregar() => false;

    private void Cargar()
    {
        // Lee todos los libros de SQLite en Libros
    }

    private void Agregar()
    {
        // Inserta en SQLite con parámetros, añade a Libros y limpia NuevoTitulo/NuevoAutor
    }

    private void OnPropertyChanged([CallerMemberName] string name = null)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new BibliotecaViewModel("biblioteca.db");
        vm.CargarCommand.Execute(null);
        vm.NuevoTitulo = "Patrones MVVM";
        vm.NuevoAutor = "Equipo .NET";
        vm.AgregarCommand.Execute(null);
        Console.WriteLine($"Libros en ViewModel: {vm.Libros.Count}");
    }
}
''',
        "hints": [
            "PuedeAgregar(): !string.IsNullOrWhiteSpace(NuevoTitulo) && !string.IsNullOrWhiteSpace(NuevoAutor).",
            "En Agregar(): INSERT INTO libros (titulo, autor, disponible) VALUES (@t, @a, 1); SELECT last_insert_rowid(); luego Libros.Add(new LibroItem(id, t, a, true)); NuevoTitulo = \"\"; NuevoAutor = \"\";."
        ],
        "solution": '''using System.Collections.ObjectModel;
using System.ComponentModel;
using System.Runtime.CompilerServices;
using System.Windows.Input;
using Microsoft.Data.Sqlite;

public record LibroItem(long Id, string Titulo, string Autor, bool Disponible);

public class SimpleCommand : ICommand
{
    private readonly Action _run;
    private readonly Func<bool> _can;
    public event EventHandler CanExecuteChanged;
    public SimpleCommand(Action run, Func<bool> can = null) { _run = run; _can = can; }
    public bool CanExecute(object p) => _can == null || _can();
    public void Execute(object p) { if (CanExecute(p)) _run(); }
    public void RaiseCanExecuteChanged() => CanExecuteChanged?.Invoke(this, EventArgs.Empty);
}

public class BibliotecaViewModel : INotifyPropertyChanged
{
    private readonly string _connStr;
    private string _nuevoTitulo = "";
    private string _nuevoAutor = "";
    private readonly SimpleCommand _agregarCmd;

    public event PropertyChangedEventHandler PropertyChanged;
    public ObservableCollection<LibroItem> Libros { get; } = new();
    public ICommand CargarCommand { get; }
    public ICommand AgregarCommand => _agregarCmd;

    public string NuevoTitulo
    {
        get => _nuevoTitulo;
        set
        {
            var v = value ?? "";
            if (_nuevoTitulo == v) return;
            _nuevoTitulo = v;
            OnPropertyChanged();
            _agregarCmd.RaiseCanExecuteChanged();
        }
    }

    public string NuevoAutor
    {
        get => _nuevoAutor;
        set
        {
            var v = value ?? "";
            if (_nuevoAutor == v) return;
            _nuevoAutor = v;
            OnPropertyChanged();
            _agregarCmd.RaiseCanExecuteChanged();
        }
    }

    public BibliotecaViewModel(string dbPath)
    {
        _connStr = $"Data Source={dbPath}";
        CargarCommand = new SimpleCommand(Cargar);
        _agregarCmd = new SimpleCommand(Agregar, PuedeAgregar);
    }

    private bool PuedeAgregar()
        => !string.IsNullOrWhiteSpace(NuevoTitulo) && !string.IsNullOrWhiteSpace(NuevoAutor);

    private void Cargar()
    {
        Libros.Clear();
        using var conn = new SqliteConnection(_connStr);
        conn.Open();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT id, titulo, autor, disponible FROM libros ORDER BY id ASC;";
        using var r = cmd.ExecuteReader();
        while (r.Read())
            Libros.Add(new LibroItem(r.GetInt64(0), r.GetString(1), r.GetString(2), r.GetInt32(3) == 1));
    }

    private void Agregar()
    {
        var t = NuevoTitulo.Trim();
        var a = NuevoAutor.Trim();
        using var conn = new SqliteConnection(_connStr);
        conn.Open();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = @"
            INSERT INTO libros (titulo, autor, disponible)
            VALUES (@t, @a, 1);
            SELECT last_insert_rowid();";
        cmd.Parameters.AddWithValue("@t", t);
        cmd.Parameters.AddWithValue("@a", a);
        var id = Convert.ToInt64(cmd.ExecuteScalar());
        Libros.Add(new LibroItem(id, t, a, true));
        NuevoTitulo = "";
        NuevoAutor = "";
    }

    private void OnPropertyChanged([CallerMemberName] string name = null)
        => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
}

public static class Solucion
{
    public static void Ejecutar()
    {
        var vm = new BibliotecaViewModel("biblioteca.db");
        vm.CargarCommand.Execute(null);
        vm.NuevoTitulo = "Patrones MVVM";
        vm.NuevoAutor = "Equipo .NET";
        vm.AgregarCommand.Execute(null);
        Console.WriteLine($"Libros en ViewModel: {vm.Libros.Count}");
    }
}
''',
        "sandbox_files": {},
        "sandbox_sqlite": {
            "biblioteca.db": BIBLIO_SQL
        },
        "api_endpoints": [],
        "preview_code": r'''
var vm = new BibliotecaViewModel("biblioteca.db");
vm.CargarCommand.Execute(null);
var xaml = @"<Border xmlns=""http://schemas.microsoft.com/winfx/2006/xaml/presentation"" Background=""White"" BorderBrush=""#CBD5E1"" BorderThickness=""1"" CornerRadius=""10"" Padding=""16"">
  <StackPanel>
    <TextBlock Text=""Biblioteca MVVM + SQLite (en vivo)"" FontSize=""16"" FontWeight=""Bold"" Foreground=""#0F172A"" Margin=""0,0,0,10""/>
    <DataGrid ItemsSource=""{Binding Libros}"" AutoGenerateColumns=""False"" IsReadOnly=""True"" Height=""175"" HeadersVisibility=""Column"" BorderBrush=""#CBD5E1"">
      <DataGrid.Columns>
        <DataGridTextColumn Header=""ID"" Binding=""{Binding Id}"" Width=""42""/>
        <DataGridTextColumn Header=""Título"" Binding=""{Binding Titulo}"" Width=""*""/>
        <DataGridTextColumn Header=""Autor"" Binding=""{Binding Autor}"" Width=""145""/>
        <DataGridCheckBoxColumn Header=""Disp."" Binding=""{Binding Disponible}"" Width=""56""/>
      </DataGrid.Columns>
    </DataGrid>
  </StackPanel>
</Border>";
var host = _WpfHelpers.WrapForRender(XamlReader.Parse(xaml), out var fe, 540);
fe.DataContext = vm;
previewPng = _WpfHelpers.RenderToBase64Png(host, 540);
''',
        "tests_code": r'''
var db = "biblio_grade.db";
using (var c = new SqliteConnection($"Data Source={db}"))
{
    c.Open();
    using var s = c.CreateCommand();
    s.CommandText = "CREATE TABLE libros (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT, autor TEXT, disponible INTEGER); INSERT INTO libros (titulo, autor, disponible) VALUES ('A','Autor A',1),('B','Autor B',0);";
    s.ExecuteNonQuery();
}

var vm = new BibliotecaViewModel(db);
var btnAdd = new Button { Command = vm.AgregarCommand };
check("AgregarCommand inicia deshabilitado si faltan datos", !btnAdd.IsEnabled && !vm.AgregarCommand.CanExecute(null), "CanExecute debe ser false con campos vacíos.");

vm.CargarCommand.Execute(null);
check("CargarCommand carga los 2 libros desde SQLite", vm.Libros.Count == 2 && vm.Libros[0].Titulo == "A", $"Libros={vm.Libros.Count}");

vm.NuevoTitulo = "WPF Real";
vm.NuevoAutor = "Ana Ruiz";
check("Rellenar título y autor habilita el Button real", btnAdd.IsEnabled, "Verifica PuedeAgregar y RaiseCanExecuteChanged.");

vm.AgregarCommand.Execute(null);
check("AgregarCommand persiste en SQLite, añade a Libros y limpia campos",
    vm.Libros.Count == 3 && vm.NuevoTitulo == "" && vm.NuevoAutor == "" && !btnAdd.IsEnabled,
    $"Count={vm.Libros.Count}, Titulo='{vm.NuevoTitulo}', Autor='{vm.NuevoAutor}'");

var vm2 = new BibliotecaViewModel(db);
vm2.CargarCommand.Execute(null);
check("Al recargar desde otro ViewModel el libro sigue persistido en SQLite",
    vm2.Libros.Count == 3 && vm2.Libros[2].Titulo == "WPF Real",
    $"En BD tras recarga: {vm2.Libros.Count} filas.");
'''
    },
]

PLAYGROUND_TEMPLATES = [
    {
        "id": "wpf-card",
        "name": "Tarjeta de perfil",
        "code": r'''<Border Background="White" BorderBrush="#CBD5E1" BorderThickness="1"
        CornerRadius="14" Padding="22">
    <DockPanel>
        <Border DockPanel.Dock="Left" Width="56" Height="56" CornerRadius="28"
                Background="#0284C7" Margin="0,0,16,0">
            <TextBlock Text="ER" Foreground="White" FontSize="20" FontWeight="Bold"
                       HorizontalAlignment="Center" VerticalAlignment="Center"/>
        </Border>
        <StackPanel VerticalAlignment="Center">
            <TextBlock Text="Elena Ruiz" FontSize="19" FontWeight="Bold" Foreground="#0F172A"/>
            <TextBlock Text="Desarrolladora .NET y WPF" Foreground="#475569" Margin="0,2,0,10"/>
            <StackPanel Orientation="Horizontal">
                <Button Content="Mensaje" Padding="14,6" Background="#0284C7" Foreground="White"/>
                <Button Content="Ver perfil" Padding="14,6" Margin="8,0,0,0" Background="#E2E8F0"/>
            </StackPanel>
        </StackPanel>
    </DockPanel>
</Border>'''
    },
    {
        "id": "wpf-form",
        "name": "Formulario con Grid",
        "code": r'''<Border Background="White" CornerRadius="12" Padding="20" BorderBrush="#CBD5E1" BorderThickness="1">
    <Grid>
        <Grid.ColumnDefinitions>
            <ColumnDefinition Width="Auto"/>
            <ColumnDefinition Width="*"/>
        </Grid.ColumnDefinitions>
        <Grid.RowDefinitions>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="Auto"/>
            <RowDefinition Height="Auto"/>
        </Grid.RowDefinitions>

        <TextBlock Text="Alta de producto" Grid.ColumnSpan="2" FontSize="18" FontWeight="Bold" Margin="0,0,0,14"/>
        <TextBlock Text="Nombre:" Grid.Row="1" VerticalAlignment="Center" Margin="0,0,12,10"/>
        <TextBox Text="Teclado mecánico" Grid.Row="1" Grid.Column="1" Padding="6" Margin="0,0,0,10"/>
        <TextBlock Text="Precio (EUR):" Grid.Row="2" VerticalAlignment="Center" Margin="0,0,12,12"/>
        <TextBox Text="79.90" Grid.Row="2" Grid.Column="1" Padding="6" Margin="0,0,0,12"/>
        <Button Content="Guardar en SQLite" Grid.Row="3" Grid.ColumnSpan="2"
                Padding="14,8" Background="#0D9488" Foreground="White" FontWeight="SemiBold"/>
    </Grid>
</Border>'''
    },
    {
        "id": "wpf-shell",
        "name": "Ventana tipo App",
        "code": r'''<Window Title="Gestor de Biblioteca — WPF" Background="#F8FAFC">
    <DockPanel Height="230">
        <Border DockPanel.Dock="Top" Background="#0284C7" Padding="14,10">
            <TextBlock Text="Panel principal" Foreground="White" FontWeight="Bold" FontSize="14"/>
        </Border>
        <Border DockPanel.Dock="Left" Width="125" Background="#E2E8F0" Padding="12">
            <StackPanel>
                <TextBlock Text="Catálogo" FontWeight="Bold" Margin="0,4"/>
                <TextBlock Text="Préstamos" Margin="0,4" Foreground="#334155"/>
                <TextBlock Text="Socios" Margin="0,4" Foreground="#334155"/>
                <TextBlock Text="Ajustes" Margin="0,4" Foreground="#334155"/>
            </StackPanel>
        </Border>
        <Border Padding="16" Background="White">
            <StackPanel>
                <TextBlock Text="Resumen del día" FontSize="16" FontWeight="Bold" Margin="0,0,0,10"/>
                <WrapPanel>
                    <Border Background="#EFF6FF" CornerRadius="8" Padding="12" Margin="0,0,8,8">
                        <StackPanel>
                            <TextBlock Text="128" FontSize="20" FontWeight="Bold" Foreground="#1D4ED8"/>
                            <TextBlock Text="Libros" FontSize="11" Foreground="#475569"/>
                        </StackPanel>
                    </Border>
                    <Border Background="#ECFDF5" CornerRadius="8" Padding="12" Margin="0,0,8,8">
                        <StackPanel>
                            <TextBlock Text="14" FontSize="20" FontWeight="Bold" Foreground="#059669"/>
                            <TextBlock Text="Disponibles" FontSize="11" Foreground="#475569"/>
                        </StackPanel>
                    </Border>
                </WrapPanel>
            </StackPanel>
        </Border>
    </DockPanel>
</Window>'''
    },
    {
        "id": "wpf-styles",
        "name": "Estilos y variantes",
        "code": r'''<Border Background="White" Padding="20" CornerRadius="12" BorderBrush="#CBD5E1" BorderThickness="1">
    <Border.Resources>
        <Style x:Key="BtnBase" TargetType="Button">
            <Setter Property="Padding" Value="15,8"/>
            <Setter Property="FontWeight" Value="SemiBold"/>
            <Setter Property="Foreground" Value="White"/>
            <Setter Property="Margin" Value="0,0,8,0"/>
            <Setter Property="BorderThickness" Value="0"/>
        </Style>
        <Style x:Key="BtnInfo" TargetType="Button" BasedOn="{StaticResource BtnBase}">
            <Setter Property="Background" Value="#0284C7"/>
        </Style>
        <Style x:Key="BtnOk" TargetType="Button" BasedOn="{StaticResource BtnBase}">
            <Setter Property="Background" Value="#059669"/>
        </Style>
        <Style x:Key="BtnDanger" TargetType="Button" BasedOn="{StaticResource BtnBase}">
            <Setter Property="Background" Value="#DC2626"/>
        </Style>
    </Border.Resources>
    <StackPanel>
        <TextBlock Text="Sistema de botones con BasedOn" FontWeight="Bold" FontSize="16" Margin="0,0,0,12"/>
        <StackPanel Orientation="Horizontal">
            <Button Content="Guardar" Style="{StaticResource BtnInfo}"/>
            <Button Content="Aprobar" Style="{StaticResource BtnOk}"/>
            <Button Content="Eliminar" Style="{StaticResource BtnDanger}"/>
        </StackPanel>
    </StackPanel>
</Border>'''
    },
]

CHEATSHEET = [
    {
        "category": "Layouts XAML",
        "items": [
            {"label": "Grid con Auto y *", "code": '<Grid.ColumnDefinitions>\n    <ColumnDefinition Width="Auto"/>\n    <ColumnDefinition Width="*"/>\n</Grid.ColumnDefinitions>'},
            {"label": "Posición y ColumnSpan", "code": '<Button Grid.Row="2" Grid.Column="0" Grid.ColumnSpan="2"/>'},
            {"label": "DockPanel (cabecera + pie)", "code": '<DockPanel LastChildFill="True">\n    <Border DockPanel.Dock="Top"/>\n    <Border DockPanel.Dock="Bottom"/>\n    <Grid/> <!-- rellena el centro -->\n</DockPanel>'},
            {"label": "Margin (izq,arr,der,abj)", "code": 'Margin="12,8,12,0"  Padding="16,8"'},
        ],
    },
    {
        "category": "Estilos y recursos",
        "items": [
            {"label": "Pincel reutilizable", "code": '<SolidColorBrush x:Key="Primario" Color="#0284C7"/>\n<!-- Uso -->\nBackground="{StaticResource Primario}"'},
            {"label": "Style con herencia BasedOn", "code": '<Style x:Key="BtnRojo" TargetType="Button"\n       BasedOn="{StaticResource BtnBase}">\n    <Setter Property="Background" Value="#DC2626"/>\n</Style>'},
            {"label": "DataTemplate en ListBox", "code": '<ListBox.ItemTemplate>\n    <DataTemplate>\n        <TextBlock Text="{Binding Nombre}"/>\n    </DataTemplate>\n</ListBox.ItemTemplate>'},
        ],
    },
    {
        "category": "Data Binding",
        "items": [
            {"label": "TwoWay tecla a tecla", "code": 'Text="{Binding Nombre, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}"'},
            {"label": "Formato moneda StringFormat", "code": 'Text="{Binding Precio, StringFormat={}{0:F2} EUR}"'},
            {"label": "Enlace entre controles", "code": 'FontSize="{Binding ElementName=SliderTam, Path=Value}"'},
            {"label": "Usar un conversor", "code": 'Visibility="{Binding Stock, Converter={StaticResource StockVis}}"'},
        ],
    },
    {
        "category": "MVVM e ICommand",
        "items": [
            {"label": "OnPropertyChanged", "code": 'protected void OnPropertyChanged([CallerMemberName] string p = null)\n    => PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(p));'},
            {"label": "Colección reactiva", "code": 'public ObservableCollection<Libro> Libros { get; } = new();'},
            {"label": "Re-evaluar CanExecute", "code": 'CanExecuteChanged?.Invoke(this, EventArgs.Empty);'},
        ],
    },
    {
        "category": "DataGrid",
        "items": [
            {"label": "Columnas explícitas", "code": '<DataGrid ItemsSource="{Binding Filas}" AutoGenerateColumns="False" IsReadOnly="True">\n    <DataGrid.Columns>\n        <DataGridTextColumn Header="Título" Binding="{Binding Titulo}" Width="*"/>\n        <DataGridCheckBoxColumn Header="Activo" Binding="{Binding Activo}" Width="65"/>\n    </DataGrid.Columns>\n</DataGrid>'},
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
    hidden_keys = ("tests_code", "sandbox_sqlite", "datacontext_code", "preview_code")
    for raw in LESSONS:
        pub = {k: v for k, v in raw.items() if k not in hidden_keys}
        files = dict(raw.get("sandbox_files", {}))
        for db_name, sql in (raw.get("sandbox_sqlite") or {}).items():
            files[db_name] = _cached_sql_preview(sql)
        pub["sandbox_files"] = files
        pub["has_preview"] = raw.get("kind") == "xaml" or bool(raw.get("preview_code"))
        if raw.get("sandbox_sqlite"):
            pub["has_sqlite"] = True
        lessons.append(pub)

    return {
        "modules": MODULES,
        "lessons": lessons,
        "playground": {
            "files": {},
            "syntax": "xaml",
            "has_preview": True,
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
    "id": "wpf",
    "name": "WPF",
    "short": "wpf",
    "syntax": "xaml",
    "extension": ".xaml",
    "default_filename": "Vista.xaml",
    "playground_filename": "Lienzo.xaml",
    "has_preview": True,
    "status": "available",
    "runtime": ".NET 10 WPF real",
    "level_range": "XAML y MVVM",
    "tagline": "Interfaces de escritorio reales con vista previa en vivo, Binding y MVVM",
    "description": (
        "Aprende WPF diseñando XAML real renderizado en vivo (.NET 10 WindowsDesktop): "
        "StackPanel, Grid, DockPanel, estilos, DataTemplate, Data Binding, IValueConverter, "
        "INotifyPropertyChanged, ObservableCollection, ICommand, DataGrid y MVVM con SQLite."
    ),
    "lesson_count": len(LESSONS),
    "module_count": len(MODULES),
    "estimated_minutes": sum(int("".join(ch for ch in l["duration"] if ch.isdigit()) or 8) for l in LESSONS),
    "highlights": ["Vista previa PNG real", "Grid y DockPanel", "Estilos y DataTemplate", "Data Binding", "MVVM e ICommand", "DataGrid + SQLite"],
    "theme": {
        "primary": "#0284C7",
        "primaryDeep": "#0369A1",
        "accent": "#F59E0B",
        "accentInk": "#0F172A",
        "heroStart": "#0C4A6E",
        "heroMid": "#0284C7",
        "heroEnd": "#0D9488",
        "badgeBg": "#0284C7",
        "badgeFg": "#FFFFFF",
        "badgeSub": "#E0F2FE",
        "cardTint": "#E0F2FE",
        "cardBorder": "#7DD3FC",
    },
    "demo_filename": "HolaWpf.xaml",
    "demo_code": WPF_DEMO_XAML,
    "playground_files": {},
    "get_curriculum": get_public_curriculum,
    "get_lesson": get_lesson_by_id,
}
