(() => {
  const STORAGE_KEY = "taller_codigo_v3";
  const LEGACY_V2_KEY = "cuaderno_python_v2";
  const LEGACY_V1_KEY = "cuaderno_python_v1";
  const RING_CIRCUMFERENCE = 2 * Math.PI * 46; // 289.0265
  const EDITOR_LINE_HEIGHT = 1.64;
  const EDITOR_PAD_TOP = 15;

  const DEFAULT_HERO_DEMO = `import platform

ruta = ["Fundamentos", "Archivos", "APIs REST"]
version = platform.python_version()

print(f"Python {version} listo en tu equipo")
for paso, tema in enumerate(ruta, start=1):
    print(f"  {paso}. {tema}")`;

  const MODULE_ICONS = {
    "Fundamentos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6.5 6L2.5 10l4 4M13.5 6l4 4-4 4M11.2 4.5l-2.4 11" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "Control y funciones":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="5.5" cy="5" r="2" stroke="currentColor" stroke-width="1.7"/><circle cx="14.5" cy="5" r="2" stroke="currentColor" stroke-width="1.7"/><circle cx="10" cy="15" r="2" stroke="currentColor" stroke-width="1.7"/><path d="M5.5 7v1.5A2.5 2.5 0 0 0 8 11h4a2.5 2.5 0 0 0 2.5-2.5V7M10 11v2" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "Estructuras de datos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="3" y="3.5" width="14" height="4" rx="1.2" stroke="currentColor" stroke-width="1.7"/><rect x="3" y="10.5" width="6" height="6" rx="1.2" stroke="currentColor" stroke-width="1.7"/><rect x="11" y="10.5" width="6" height="6" rx="1.2" stroke="currentColor" stroke-width="1.7"/></svg>',
    "Errores y clases":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 2.6l6.2 2.4v4.6c0 3.7-2.6 6.6-6.2 7.8-3.6-1.2-6.2-4.1-6.2-7.8V5L10 2.6Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M7.5 10.2l1.8 1.8 3.4-3.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "Archivos y persistencia":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M5.5 2.8h6.2l3.8 3.8v10.6a1.2 1.2 0 0 1-1.2 1.2H5.5a1.2 1.2 0 0 1-1.2-1.2V4a1.2 1.2 0 0 1 1.2-1.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M11.5 2.8V6.8h4M7.2 10.5h5.6M7.2 13.5h3.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "APIs y web":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="7" stroke="currentColor" stroke-width="1.7"/><ellipse cx="10" cy="10" rx="3.2" ry="7" stroke="currentColor" stroke-width="1.45"/><path d="M3.4 8h13.2M3.4 12h13.2" stroke="currentColor" stroke-width="1.45"/></svg>',
    "Base C# y modelos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 2.5L16.5 6v8L10 17.5 3.5 14V6L10 2.5Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M10 10l6.2-3.7M10 10v7.2M10 10L3.8 6.3" stroke="currentColor" stroke-width="1.45"/></svg>',
    "Ficheros y streams":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M5.5 2.8h6.2l3.8 3.8v10.6a1.2 1.2 0 0 1-1.2 1.2H5.5a1.2 1.2 0 0 1-1.2-1.2V4a1.2 1.2 0 0 1 1.2-1.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M11.5 2.8V6.8h4M7.2 10.5h5.6M7.2 13.5h3.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "JSON y XML":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M6.8 4.2C5.2 4.2 5 5.4 5 6.8v1.5c0 .9-.6 1.7-1.6 1.7 1 0 1.6.8 1.6 1.7v1.5c0 1.4.2 2.6 1.8 2.6M13.2 4.2c1.6 0 1.8 1.2 1.8 2.6v1.5c0 .9.6 1.7 1.6 1.7-1 0-1.6.8-1.6 1.7v1.5c0 1.4-.2 2.6-1.8 2.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "SQLite y ADO.NET":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><ellipse cx="10" cy="5" rx="6.2" ry="2.4" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 5v10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4V5" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4" stroke="currentColor" stroke-width="1.5"/></svg>',
    "APIs REST y proyecto":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="7" stroke="currentColor" stroke-width="1.7"/><ellipse cx="10" cy="10" rx="3.2" ry="7" stroke="currentColor" stroke-width="1.45"/><path d="M3.4 8h13.2M3.4 12h13.2" stroke="currentColor" stroke-width="1.45"/></svg>',
    "XAML y layouts":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="2.8" y="3.2" width="14.4" height="13.6" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="M2.8 7.5h14.4M8 7.5v9.3" stroke="currentColor" stroke-width="1.55"/></svg>',
    "Recursos y estilos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="6.8" stroke="currentColor" stroke-width="1.7"/><circle cx="7.4" cy="8.2" r="1.1" fill="currentColor"/><circle cx="10.4" cy="6.6" r="1.1" fill="currentColor"/><circle cx="13" cy="8.8" r="1.1" fill="currentColor"/><path d="M12.2 13.8a1.6 1.6 0 1 1 0-3.2 1.6 1.6 0 0 1 0 3.2Z" stroke="currentColor" stroke-width="1.3"/></svg>',
    "Data Binding":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M8.5 11.5l3-3M6.8 9.2l-1.5 1.5a3 3 0 0 0 4.2 4.2l1.5-1.5M13.2 10.8l1.5-1.5a3 3 0 0 0-4.2-4.2L9 6.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "Patrón MVVM":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="2.6" y="7" width="4.4" height="6" rx="1" stroke="currentColor" stroke-width="1.6"/><rect x="7.8" y="4" width="4.4" height="12" rx="1" stroke="currentColor" stroke-width="1.6"/><rect x="13" y="7" width="4.4" height="6" rx="1" stroke="currentColor" stroke-width="1.6"/></svg>',
    "Datos y proyecto final":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="3" y="3.5" width="14" height="13" rx="1.8" stroke="currentColor" stroke-width="1.7"/><path d="M3 8h14M3 12.2h14M8.5 8v8.5" stroke="currentColor" stroke-width="1.45"/></svg>',
    "Fundamentos y Null Safety":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 2.6l6.2 2.4v4.6c0 3.7-2.6 6.6-6.2 7.8-3.6-1.2-6.2-4.1-6.2-7.8V5L10 2.6Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M8.6 8.3a1.5 1.5 0 1 1 2.2 1.3c-.6.3-.8.7-.8 1.3M10 13.4h.01" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "Funciones idiomáticas":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M11.5 2.8L5.2 10.8h4.7L8.5 17.2l6.3-8h-4.7l1.4-6.4Z" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round"/></svg>',
    "Clases y colecciones":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 2.8l6.8 3.6L10 10 3.2 6.4 10 2.8Z" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round"/><path d="M3.2 10l6.8 3.6L16.8 10M3.2 13.6L10 17.2l6.8-3.6" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "Ficheros y datos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M5.5 2.8h6.2l3.8 3.8v10.6a1.2 1.2 0 0 1-1.2 1.2H5.5a1.2 1.2 0 0 1-1.2-1.2V4a1.2 1.2 0 0 1 1.2-1.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M11.5 2.8V6.8h4M7.2 10.5h5.6M7.2 13.5h3.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "Corrutinas y APIs":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M3.2 6.8h10.2m0 0L10.8 4.2m2.6 2.6-2.6 2.6M16.8 13.2H6.6m0 0 2.6-2.6m-2.6 2.6 2.6 2.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "Fundamentos VB.NET":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="3" y="3.5" width="14" height="13" rx="2.2" stroke="currentColor" stroke-width="1.7"/><path d="M6.3 7.4L9 13l2.7-5.6M13.3 7.5v5.4" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "Bucles y procedimientos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M15.4 7.8A5.8 5.8 0 0 0 5 6.4M4.6 12.2A5.8 5.8 0 0 0 15 13.6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M15.8 4.5v3.6h-3.6M4.2 15.5v-3.6h3.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "POO y LINQ":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M3.5 4.8h13l-5 5.8v4.6l-3-1.4v-3.2l-5-5.8Z" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round"/></svg>',
    "Archivos y JSON":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M5.5 2.8h6.2l3.8 3.8v10.6a1.2 1.2 0 0 1-1.2 1.2H5.5a1.2 1.2 0 0 1-1.2-1.2V4a1.2 1.2 0 0 1 1.2-1.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M11.5 2.8V6.8h4M7.2 10.5h5.6M7.2 13.5h3.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "SQLite, HTTP y proyecto":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><ellipse cx="10" cy="5" rx="6.2" ry="2.4" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 5v10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4V5" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4" stroke="currentColor" stroke-width="1.5"/></svg>',
    "Fundamentos de AL":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 2.5L16.8 6.4v7.2L10 17.5l-6.8-3.9V6.4L10 2.5Z" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round"/><circle cx="10" cy="10" r="2.2" stroke="currentColor" stroke-width="1.5"/></svg>',
    "Procedimientos y colecciones":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="3" y="3.5" width="14" height="4" rx="1.2" stroke="currentColor" stroke-width="1.7"/><rect x="3" y="10.5" width="6" height="6" rx="1.2" stroke="currentColor" stroke-width="1.7"/><rect x="11" y="10.5" width="6" height="6" rx="1.2" stroke="currentColor" stroke-width="1.7"/></svg>',
    "Tablas y extensiones":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="2.8" y="3.5" width="11.2" height="13" rx="1.6" stroke="currentColor" stroke-width="1.65"/><path d="M2.8 8h11.2M7.5 8v8.5M15.8 7.5v5M13.3 10h5" stroke="currentColor" stroke-width="1.55" stroke-linecap="round"/></svg>',
    "Páginas y Record SQLite":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><rect x="2.8" y="3.2" width="14.4" height="13.6" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="M2.8 7.6h14.4M8.4 7.6v9.2M11 11h3.8M11 13.8h2.6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    "Eventos, JSON y proyecto BC":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="5" cy="10" r="2.1" stroke="currentColor" stroke-width="1.6"/><circle cx="15" cy="5.5" r="2.1" stroke="currentColor" stroke-width="1.6"/><circle cx="15" cy="14.5" r="2.1" stroke="currentColor" stroke-width="1.6"/><path d="M7 9.1l6-2.7M7 10.9l6 2.7" stroke="currentColor" stroke-width="1.55" stroke-linecap="round"/></svg>',
    "Consultas y filtros":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="9" cy="9" r="5.4" stroke="currentColor" stroke-width="1.7"/><path d="M13.2 13.2L17 17" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "Agregaciones y grupos":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M3.5 15.5h13M5.5 15.5v-5M10 15.5v-9M14.5 15.5v-7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "JOIN, subconsultas y CTE":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="7.5" cy="10" r="4.5" stroke="currentColor" stroke-width="1.65"/><circle cx="12.5" cy="10" r="4.5" stroke="currentColor" stroke-width="1.65"/></svg>',
    "DML, tablas y proyecto":
      '<svg width="20" height="20" viewBox="0 0 20 20" fill="none"><ellipse cx="10" cy="5" rx="6.2" ry="2.4" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 5v10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4V5" stroke="currentColor" stroke-width="1.7"/><path d="M3.8 10c0 1.3 2.8 2.4 6.2 2.4s6.2-1.1 6.2-2.4" stroke="currentColor" stroke-width="1.5"/></svg>',
  };

  const CALLOUT_ICONS = {
    tip: '<svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M8 2a4 4 0 0 0-2.2 7.3c.5.4.8.9.9 1.5h2.6c.1-.6.4-1.1.9-1.5A4 4 0 0 0 8 2ZM6.6 13h2.8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    warn: '<svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M8 2.4L14 13H2L8 2.4Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M8 6.4v3M8 11.2h.01" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    quiz: '<svg width="14" height="14" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.6"/><path d="M6.4 6.2a1.7 1.7 0 0 1 3.2.7c0 1-1.6 1.2-1.6 2.2M8 11.5h.01" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
  };

  const PLAYGROUND_ENDPOINTS = [
    {
      method: "GET",
      url: "http://127.0.0.1:8765/api/mock/libros",
      description: "Catálogo de libros (soporta ?categoria=arquitectura y ?disponible=true).",
    },
    {
      method: "GET",
      url: "http://127.0.0.1:8765/api/mock/clima?ciudad=Málaga",
      description: "Clima local (Madrid, Bilbao, Valencia, Sevilla, Málaga).",
    },
    {
      method: "POST",
      url: "http://127.0.0.1:8765/api/mock/notas",
      description: "Crea una nota en memoria y devuelve HTTP 201 con su id.",
      sample_body: { titulo: "Nota de prueba", texto: "Creada desde el laboratorio" },
    },
    {
      method: "GET",
      url: "http://127.0.0.1:8765/api/mock/notas",
      description: "Lista todas las notas guardadas en esta sesión.",
    },
  ];

  const KEYBOARD_SHORTCUTS = [
    { action: "Búsqueda global y acciones rápidas", keys: "Ctrl + K" },
    { action: "Ejecutar el código actual", keys: "Ctrl + Enter" },
    { action: "Corregir ejercicio (en el taller)", keys: "Ctrl + Shift + Enter" },
    { action: "Buscar y reemplazar en el editor", keys: "Ctrl + H" },
    { action: "Comentar / descomentar línea(s)", keys: "Ctrl + /" },
    { action: "Duplicar la línea actual", keys: "Ctrl + D" },
    { action: "Mover línea arriba / abajo", keys: "Alt + ↑ / ↓" },
    { action: "Indentar / quitar indentación", keys: "Tab / Shift + Tab" },
    { action: "Girar tarjeta en Flashcards", keys: "Espacio" },
    { action: "Cerrar menús o ventanas", keys: "Esc" },
  ];

  function createEmptyLangProgress() {
    return {
      completed: [],
      quizzesDone: {},
      savedCode: {},
      notes: {},
      bookmarks: [],
      history: {},
      snippets: [],
      currentId: null,
      playgroundCode: "",
    };
  }

  const state = {
    view: "home", // "catalog" | "home" | "lesson" | "playground"
    languages: [],
    activeLangId: "python",
    activeLangMeta: null,
    byLang: {},

    // Datos cargados del curso activo
    modules: [],
    moduleAccentMap: {},
    lessons: [],
    playgroundMeta: { files: {}, templates: [] },
    cheatsheet: [],
    demoCode: DEFAULT_HERO_DEMO,
    demoFilename: "hola_python.py",

    // Preferencias globales
    activeDays: [],
    activityLog: {},
    pomoSessions: 0,
    pomoDate: "",
    quizBest: {},
    studentName: "",
    dailyGoal: 3,
    soundEnabled: true,
    flashcards: {},
    flashcardsReviewed: 0,
    sqlQueriesRun: 0,
    theme: "light",
    fontSize: 13.5,
    splitRatio: 48,
    focusMode: false,

    // Estado UI transitorio
    activeHelp: null,
    solutionMode: "code", // "code" | "diff"
    catalogIndex: [],
    cmdSelected: 0,
    cmdItems: [],
    qq: null,
    nbLang: "all",
    nbType: "all", // "all" | "notes" | "starred"
    cmpLeft: "python",
    cmpRight: "al",
    cmpTopic: "vars",
    fcScope: "all",
    fcQueue: [],
    fcIdx: 0,
    fcFlipped: false,
    asTab: "sql",
    dailyItem: null,
    homeFilter: "all",
    homeSearch: "",
    sidebarSearch: "",
    cheatsheetTab: "",
    busyLesson: false,
    busyPg: false,
    busyHeroDemo: false,

    // Cuenta y sincronización en la nube
    user: null,
    syncStatus: "idle", // "idle" | "saving" | "synced" | "error"
    lastSyncedAt: "",
  };

  function langProg(langId = state.activeLangId) {
    if (!state.byLang[langId]) {
      state.byLang[langId] = createEmptyLangProgress();
    }
    const p = state.byLang[langId];
    if (!Array.isArray(p.completed)) p.completed = [];
    if (!p.quizzesDone || typeof p.quizzesDone !== "object") p.quizzesDone = {};
    if (!p.savedCode || typeof p.savedCode !== "object") p.savedCode = {};
    if (!p.notes || typeof p.notes !== "object") p.notes = {};
    if (!Array.isArray(p.bookmarks)) p.bookmarks = [];
    if (!p.history || typeof p.history !== "object") p.history = {};
    if (!Array.isArray(p.snippets)) p.snippets = [];
    return p;
  }

  function isLessonStarred(lessonId, langId = state.activeLangId) {
    return langProg(langId).bookmarks.includes(lessonId);
  }

  function toggleLessonStar(lessonId, langId = state.activeLangId) {
    const p = langProg(langId);
    const i = p.bookmarks.indexOf(lessonId);
    if (i >= 0) {
      p.bookmarks.splice(i, 1);
      return false;
    }
    p.bookmarks.push(lessonId);
    return true;
  }

  function isLessonDone(lessonId, langId = state.activeLangId) {
    return langProg(langId).completed.includes(lessonId);
  }

  function markLessonDone(lessonId, langId = state.activeLangId) {
    const p = langProg(langId);
    if (!p.completed.includes(lessonId)) {
      p.completed.push(lessonId);
      return true;
    }
    return false;
  }

  const el = {
    viewTabs: Array.from(document.querySelectorAll(".view-tab")),
    brandHomeBtn: document.getElementById("brandHomeBtn"),
    langMenuWrap: document.getElementById("langMenuWrap"),
    langSwitcherBtn: document.getElementById("langSwitcherBtn"),
    langBadgeShort: document.getElementById("langBadgeShort"),
    langBadgeName: document.getElementById("langBadgeName"),
    langDropdown: document.getElementById("langDropdown"),
    langDdCount: document.getElementById("langDdCount"),
    langDropdownList: document.getElementById("langDropdownList"),
    openCatalogFromMenuBtn: document.getElementById("openCatalogFromMenuBtn"),
    globalSearchBtn: document.getElementById("globalSearchBtn"),
    pomoWrap: document.getElementById("pomoWrap"),
    pomoBtn: document.getElementById("pomoBtn"),
    pomoLabel: document.getElementById("pomoLabel"),
    pomoPopover: document.getElementById("pomoPopover"),
    pomoModeTitle: document.getElementById("pomoModeTitle"),
    pomoSessionsTag: document.getElementById("pomoSessionsTag"),
    pomoClock: document.getElementById("pomoClock"),
    pomoPresets: Array.from(document.querySelectorAll(".pomo-preset")),
    pomoToggleBtn: document.getElementById("pomoToggleBtn"),
    pomoResetBtn: document.getElementById("pomoResetBtn"),
    progressFill: document.getElementById("progressFill"),
    progressLabel: document.getElementById("progressLabel"),
    cheatsheetBtn: document.getElementById("cheatsheetBtn"),
    soundToggleBtn: document.getElementById("soundToggleBtn"),
    soundIconOn: document.getElementById("soundIconOn"),
    soundIconOff: document.getElementById("soundIconOff"),
    themeToggleBtn: document.getElementById("themeToggleBtn"),
    themePopover: document.getElementById("themePopover"),
    themeIconMoon: document.getElementById("themeIconMoon"),
    themeIconSun: document.getElementById("themeIconSun"),
    menuToggle: document.getElementById("menuToggle"),

    // Catalog view
    viewCatalog: document.getElementById("viewCatalog"),
    catalogContinueBtn: document.getElementById("catalogContinueBtn"),
    catalogContinueLabel: document.getElementById("catalogContinueLabel"),
    catalogQuizBtn: document.getElementById("catalogQuizBtn"),
    catalogPlaygroundBtn: document.getElementById("catalogPlaygroundBtn"),
    globalPctLabel: document.getElementById("globalPctLabel"),
    globalBarFill: document.getElementById("globalBarFill"),
    gStatQuizzes: document.getElementById("gStatQuizzes"),
    gStatSaved: document.getElementById("gStatSaved"),
    gStatStreak: document.getElementById("gStatStreak"),
    gStatGoalBtn: document.getElementById("gStatGoalBtn"),
    gStatGoal: document.getElementById("gStatGoal"),
    gStatHours: document.getElementById("gStatHours"),
    globalLangPills: document.getElementById("globalLangPills"),
    openCompareBtn: document.getElementById("openCompareBtn"),
    openFlashcardsBtn: document.getElementById("openFlashcardsBtn"),
    openSqlApiBtn: document.getElementById("openSqlApiBtn"),
    randomChallengeBtn: document.getElementById("randomChallengeBtn"),
    openNotebookBtn: document.getElementById("openNotebookBtn"),
    openCertBtn: document.getElementById("openCertBtn"),
    dailyChallengeCard: document.getElementById("dailyChallengeCard"),
    dailyBadge: document.getElementById("dailyBadge"),
    dailyDateLabel: document.getElementById("dailyDateLabel"),
    dailyDonePill: document.getElementById("dailyDonePill"),
    dailyTitle: document.getElementById("dailyTitle"),
    dailySummary: document.getElementById("dailySummary"),
    dailyOpenBtn: document.getElementById("dailyOpenBtn"),
    catalogCoursesCount: document.getElementById("catalogCoursesCount"),
    availableCoursesGrid: document.getElementById("availableCoursesGrid"),
    activityHeatmap: document.getElementById("activityHeatmap"),
    heatmapSummary: document.getElementById("heatmapSummary"),
    achievementsSummary: document.getElementById("achievementsSummary"),
    achievementsGrid: document.getElementById("achievementsGrid"),

    // Home view
    viewHome: document.getElementById("viewHome"),
    heroLangPill: document.getElementById("heroLangPill"),
    heroTitle: document.getElementById("heroTitle"),
    heroLead: document.getElementById("heroLead"),
    heroContinueBtn: document.getElementById("heroContinueBtn"),
    heroContinueLabel: document.getElementById("heroContinueLabel"),
    heroPlaygroundBtn: document.getElementById("heroPlaygroundBtn"),
    heroCatalogBtn: document.getElementById("heroCatalogBtn"),
    heroDemoFilename: document.getElementById("heroDemoFilename"),
    heroRunDemoBtn: document.getElementById("heroRunDemoBtn"),
    heroDemoGutter: document.getElementById("heroDemoGutter"),
    heroPreviewCode: document.getElementById("heroPreviewCode"),
    heroDemoTermLabel: document.getElementById("heroDemoTermLabel"),
    heroDemoStatus: document.getElementById("heroDemoStatus"),
    heroDemoOutput: document.getElementById("heroDemoOutput"),
    heroDemoPreviewWrap: document.getElementById("heroDemoPreviewWrap"),
    heroDemoPreviewImg: document.getElementById("heroDemoPreviewImg"),
    heroChipLessons: document.getElementById("heroChipLessons"),
    heroChipQuizzes: document.getElementById("heroChipQuizzes"),
    heroChipModules: document.getElementById("heroChipModules"),
    heroRingFill: document.getElementById("heroRingFill"),
    heroPercent: document.getElementById("heroPercent"),
    stripSubtitle: document.getElementById("stripSubtitle"),
    statCompleted: document.getElementById("statCompleted"),
    statQuizzes: document.getElementById("statQuizzes"),
    statRemaining: document.getElementById("statRemaining"),
    statStreak: document.getElementById("statStreak"),
    nextUpCard: document.querySelector(".next-up-card"),
    nextUpDuration: document.getElementById("nextUpDuration"),
    nextUpTitle: document.getElementById("nextUpTitle"),
    nextUpSummary: document.getElementById("nextUpSummary"),
    roadmapCount: document.getElementById("roadmapCount"),
    homeRandomBtn: document.getElementById("homeRandomBtn"),
    homeQuizBtn: document.getElementById("homeQuizBtn"),
    filterStarredPill: document.getElementById("filterStarredPill"),
    filterPills: Array.from(document.querySelectorAll(".filter-pill")),
    homeSearchInput: document.getElementById("homeSearchInput"),
    modulesGrid: document.getElementById("modulesGrid"),

    // Lesson workbench view
    viewLesson: document.getElementById("viewLesson"),
    sidebar: document.getElementById("sidebar"),
    sidebarTitle: document.getElementById("sidebarTitle"),
    sidebarBackdrop: document.getElementById("sidebarBackdrop"),
    closeSidebar: document.getElementById("closeSidebar"),
    sidebarSearchInput: document.getElementById("sidebarSearchInput"),
    curriculumNav: document.getElementById("curriculumNav"),
    exportProgressBtn: document.getElementById("exportProgressBtn"),
    importProgressBtn: document.getElementById("importProgressBtn"),
    importProgressInput: document.getElementById("importProgressInput"),
    resetProgressBtn: document.getElementById("resetProgressBtn"),
    splitResizer: document.getElementById("splitResizer"),

    lessonPane: document.getElementById("lessonPane"),
    lessonAccentBar: document.getElementById("lessonAccentBar"),
    lessonAccentWash: document.getElementById("lessonAccentWash"),
    lessonModuleTag: document.getElementById("lessonModuleTag"),
    lessonIndex: document.getElementById("lessonIndex"),
    lessonLevel: document.getElementById("lessonLevel"),
    lessonDuration: document.getElementById("lessonDuration"),
    lessonCompletedBadge: document.getElementById("lessonCompletedBadge"),
    bookmarkLessonBtn: document.getElementById("bookmarkLessonBtn"),
    bookmarkLessonLabel: document.getElementById("bookmarkLessonLabel"),
    lessonTitle: document.getElementById("lessonTitle"),
    lessonSummary: document.getElementById("lessonSummary"),
    lessonTheory: document.getElementById("lessonTheory"),
    lessonQuiz: document.getElementById("lessonQuiz"),
    challengeBox: document.getElementById("challengeBox"),
    challengeStatusTag: document.getElementById("challengeStatusTag"),
    lessonTask: document.getElementById("lessonTask"),
    lessonRequirements: document.getElementById("lessonRequirements"),
    hint1Btn: document.getElementById("hint1Btn"),
    hint2Btn: document.getElementById("hint2Btn"),
    solutionBtn: document.getElementById("solutionBtn"),
    hintPanel: document.getElementById("hintPanel"),
    notesBox: document.getElementById("notesBox"),
    lessonNotesInput: document.getElementById("lessonNotesInput"),
    notesSavedState: document.getElementById("notesSavedState"),
    prevLessonBtn: document.getElementById("prevLessonBtn"),
    nextLessonBtn: document.getElementById("nextLessonBtn"),

    modifiedDot: document.getElementById("modifiedDot"),
    editorFilename: document.getElementById("editorFilename"),
    editorCursorPos: document.getElementById("editorCursorPos"),
    focusModeBtn: document.getElementById("focusModeBtn"),
    fontDecBtn: document.getElementById("fontDecBtn"),
    fontIncBtn: document.getElementById("fontIncBtn"),
    toggleFindBtn: document.getElementById("toggleFindBtn"),
    copyCodeBtn: document.getElementById("copyCodeBtn"),
    downloadCodeBtn: document.getElementById("downloadCodeBtn"),
    resetCodeBtn: document.getElementById("resetCodeBtn"),
    lessonEditorShell: document.getElementById("lessonEditorShell"),
    nocodeShell: document.getElementById("nocodeShell"),
    lineNumbers: document.getElementById("lineNumbers"),
    activeLineBar: document.getElementById("activeLineBar"),
    codeHighlight: document.getElementById("codeHighlight"),
    codeEditor: document.getElementById("codeEditor"),
    runBtn: document.getElementById("runBtn"),
    gradeBtn: document.getElementById("gradeBtn"),
    runTimeBadge: document.getElementById("runTimeBadge"),
    runStatus: document.getElementById("runStatus"),
    tabButtons: Array.from(document.querySelectorAll(".tab-btn")),
    previewTabBtn: document.getElementById("previewTabBtn"),
    previewBadge: document.getElementById("previewBadge"),
    tabPreview: document.getElementById("tabPreview"),
    previewOutput: document.getElementById("previewOutput"),
    tabConsole: document.getElementById("tabConsole"),
    tabTests: document.getElementById("tabTests"),
    tabVariables: document.getElementById("tabVariables"),
    varsTabLabel: document.getElementById("varsTabLabel"),
    tabInspector: document.getElementById("tabInspector"),
    tabHistory: document.getElementById("tabHistory"),
    testsBadge: document.getElementById("testsBadge"),
    varsBadge: document.getElementById("varsBadge"),
    inspectorBadge: document.getElementById("inspectorBadge"),
    historyBadge: document.getElementById("historyBadge"),
    consoleOutput: document.getElementById("consoleOutput"),
    testsOutput: document.getElementById("testsOutput"),
    variablesOutput: document.getElementById("variablesOutput"),
    inspectorOutput: document.getElementById("inspectorOutput"),
    historyOutput: document.getElementById("historyOutput"),

    // Playground view
    viewPlayground: document.getElementById("viewPlayground"),
    pgTitle: document.getElementById("pgTitle"),
    pgSub: document.getElementById("pgSub"),
    pgFilename: document.getElementById("pgFilename"),
    pgCursorPos: document.getElementById("pgCursorPos"),
    pgTemplates: document.getElementById("pgTemplates"),
    pgOpenSqlApiBtn: document.getElementById("pgOpenSqlApiBtn"),
    pgSaveSnippetBtn: document.getElementById("pgSaveSnippetBtn"),
    pgToggleFindBtn: document.getElementById("pgToggleFindBtn"),
    pgCopyBtn: document.getElementById("pgCopyBtn"),
    pgDownloadBtn: document.getElementById("pgDownloadBtn"),
    pgClearBtn: document.getElementById("pgClearBtn"),
    pgLineNumbers: document.getElementById("pgLineNumbers"),
    pgActiveLineBar: document.getElementById("pgActiveLineBar"),
    pgCodeHighlight: document.getElementById("pgCodeHighlight"),
    pgCodeEditor: document.getElementById("pgCodeEditor"),
    pgRunBtn: document.getElementById("pgRunBtn"),
    pgTimeBadge: document.getElementById("pgTimeBadge"),
    pgStatus: document.getElementById("pgStatus"),
    pgTabButtons: Array.from(document.querySelectorAll(".pg-tab-btn")),
    pgPreviewTabBtn: document.getElementById("pgPreviewTabBtn"),
    pgTabPreview: document.getElementById("pgTabPreview"),
    pgPreviewOutput: document.getElementById("pgPreviewOutput"),
    pgTabConsole: document.getElementById("pgTabConsole"),
    pgTabVariables: document.getElementById("pgTabVariables"),
    pgVarsTabLabel: document.getElementById("pgVarsTabLabel"),
    pgTabInspector: document.getElementById("pgTabInspector"),
    pgVarsBadge: document.getElementById("pgVarsBadge"),
    pgFilesBadge: document.getElementById("pgFilesBadge"),
    pgConsoleOutput: document.getElementById("pgConsoleOutput"),
    pgVariablesOutput: document.getElementById("pgVariablesOutput"),
    pgInspectorOutput: document.getElementById("pgInspectorOutput"),

    // Drawer, modal & toast
    drawerBackdrop: document.getElementById("drawerBackdrop"),
    cheatsheetDrawer: document.getElementById("cheatsheetDrawer"),
    cheatsheetTitle: document.getElementById("cheatsheetTitle"),
    closeCheatsheetBtn: document.getElementById("closeCheatsheetBtn"),
    cheatsheetTabs: document.getElementById("cheatsheetTabs"),
    cheatsheetBody: document.getElementById("cheatsheetBody"),

    modalBackdrop: document.getElementById("modalBackdrop"),
    cmdPaletteModal: document.getElementById("cmdPaletteModal"),
    cmdSearchInput: document.getElementById("cmdSearchInput"),
    cmdResultsList: document.getElementById("cmdResultsList"),
    cmdCountLabel: document.getElementById("cmdCountLabel"),
    quickQuizModal: document.getElementById("quickQuizModal"),
    qqTitle: document.getElementById("qqTitle"),
    qqSub: document.getElementById("qqSub"),
    closeQqModalBtn: document.getElementById("closeQqModalBtn"),
    qqScopeBar: document.getElementById("qqScopeBar"),
    qqBody: document.getElementById("qqBody"),
    notebookModal: document.getElementById("notebookModal"),
    nbSub: document.getElementById("nbSub"),
    nbExportMdBtn: document.getElementById("nbExportMdBtn"),
    closeNbModalBtn: document.getElementById("closeNbModalBtn"),
    nbFilterBar: document.getElementById("nbFilterBar"),
    nbBody: document.getElementById("nbBody"),
    certificateModal: document.getElementById("certificateModal"),
    closeCertModalBtn: document.getElementById("closeCertModalBtn"),
    certNameInput: document.getElementById("certNameInput"),
    certDownloadSvgBtn: document.getElementById("certDownloadSvgBtn"),
    certPrintBtn: document.getElementById("certPrintBtn"),
    certCardHost: document.getElementById("certCardHost"),
    compareModal: document.getElementById("compareModal"),
    cmpLeftSelect: document.getElementById("cmpLeftSelect"),
    cmpRightSelect: document.getElementById("cmpRightSelect"),
    cmpSwapBtn: document.getElementById("cmpSwapBtn"),
    closeCmpModalBtn: document.getElementById("closeCmpModalBtn"),
    cmpTopicBar: document.getElementById("cmpTopicBar"),
    cmpBody: document.getElementById("cmpBody"),
    flashcardsModal: document.getElementById("flashcardsModal"),
    fcSub: document.getElementById("fcSub"),
    fcResetDeckBtn: document.getElementById("fcResetDeckBtn"),
    closeFcModalBtn: document.getElementById("closeFcModalBtn"),
    fcScopeBar: document.getElementById("fcScopeBar"),
    fcBody: document.getElementById("fcBody"),
    apiSqlModal: document.getElementById("apiSqlModal"),
    asTabSqlBtn: document.getElementById("asTabSqlBtn"),
    asTabRestBtn: document.getElementById("asTabRestBtn"),
    closeAsModalBtn: document.getElementById("closeAsModalBtn"),
    asSqlPane: document.getElementById("asSqlPane"),
    asRestPane: document.getElementById("asRestPane"),
    sqlSchemaRow: document.getElementById("sqlSchemaRow"),
    sqlPresetsRow: document.getElementById("sqlPresetsRow"),
    sqlInput: document.getElementById("sqlInput"),
    sqlRunBtn: document.getElementById("sqlRunBtn"),
    sqlResetBtn: document.getElementById("sqlResetBtn"),
    sqlStatus: document.getElementById("sqlStatus"),
    sqlResultHost: document.getElementById("sqlResultHost"),
    restPresetsRow: document.getElementById("restPresetsRow"),
    restMethodSelect: document.getElementById("restMethodSelect"),
    restUrlInput: document.getElementById("restUrlInput"),
    restSendBtn: document.getElementById("restSendBtn"),
    restBodyWrap: document.getElementById("restBodyWrap"),
    restBodyInput: document.getElementById("restBodyInput"),
    restCopySnippetBtn: document.getElementById("restCopySnippetBtn"),
    restResetNotasBtn: document.getElementById("restResetNotasBtn"),
    restStatusBadge: document.getElementById("restStatusBadge"),
    restLatency: document.getElementById("restLatency"),
    restOutput: document.getElementById("restOutput"),
    confettiLayer: document.getElementById("confettiLayer"),

    openExamBtn: document.getElementById("openExamBtn"),
    openCustomExBtn: document.getElementById("openCustomExBtn"),
    openHealthBtn: document.getElementById("openHealthBtn"),
    examBanner: document.getElementById("examBanner"),
    examProgressText: document.getElementById("examProgressText"),
    examDots: document.getElementById("examDots"),
    examTimerLabel: document.getElementById("examTimerLabel"),
    examNextBtn: document.getElementById("examNextBtn"),
    examFinishBtn: document.getElementById("examFinishBtn"),

    healthModal: document.getElementById("healthModal"),
    healthBody: document.getElementById("healthBody"),
    healthRefreshBtn: document.getElementById("healthRefreshBtn"),
    closeHealthModalBtn: document.getElementById("closeHealthModalBtn"),

    examModal: document.getElementById("examModal"),
    examModalTitle: document.getElementById("examModalTitle"),
    examModalSub: document.getElementById("examModalSub"),
    examModalBody: document.getElementById("examModalBody"),
    closeExamModalBtn: document.getElementById("closeExamModalBtn"),

    customExModal: document.getElementById("customExModal"),
    customExList: document.getElementById("customExList"),
    customExNewBtn: document.getElementById("customExNewBtn"),
    closeCustomExModalBtn: document.getElementById("closeCustomExModalBtn"),
    customExTitleInput: document.getElementById("customExTitleInput"),
    customExLangSelect: document.getElementById("customExLangSelect"),
    customExTaskInput: document.getElementById("customExTaskInput"),
    customExCodeInput: document.getElementById("customExCodeInput"),
    customExChecksInput: document.getElementById("customExChecksInput"),
    customExRunBtn: document.getElementById("customExRunBtn"),
    customExSaveBtn: document.getElementById("customExSaveBtn"),
    customExDeleteBtn: document.getElementById("customExDeleteBtn"),
    customExStatus: document.getElementById("customExStatus"),
    customExOutputWrap: document.getElementById("customExOutputWrap"),
    customExChecksOut: document.getElementById("customExChecksOut"),
    customExConsoleOut: document.getElementById("customExConsoleOut"),

    topbarTutorBtn: document.getElementById("topbarTutorBtn"),
    openTutorBtn: document.getElementById("openTutorBtn"),
    tutorDrawer: document.getElementById("tutorDrawer"),
    tutorEnginePill: document.getElementById("tutorEnginePill"),
    tutorSettingsBtn: document.getElementById("tutorSettingsBtn"),
    tutorClearBtn: document.getElementById("tutorClearBtn"),
    closeTutorBtn: document.getElementById("closeTutorBtn"),
    tutorEffortText: document.getElementById("tutorEffortText"),
    tutorSettingsBox: document.getElementById("tutorSettingsBox"),
    tutorCloudModelInput: document.getElementById("tutorCloudModelInput"),
    tutorApiKeyInput: document.getElementById("tutorApiKeyInput"),
    tutorSaveCfgBtn: document.getElementById("tutorSaveCfgBtn"),
    tutorCfgStatus: document.getElementById("tutorCfgStatus"),
    tutorMessages: document.getElementById("tutorMessages"),
    tutorInput: document.getElementById("tutorInput"),
    tutorSendBtn: document.getElementById("tutorSendBtn"),

    shortcutsBtn: document.getElementById("shortcutsBtn"),
    shortcutsModal: document.getElementById("shortcutsModal"),
    closeShortcutsModalBtn: document.getElementById("closeShortcutsModalBtn"),
    openStatsBtn: document.getElementById("openStatsBtn"),
    statsModal: document.getElementById("statsModal"),
    statsBody: document.getElementById("statsBody"),
    closeStatsModalBtn: document.getElementById("closeStatsModalBtn"),
    zenModeBtn: document.getElementById("zenModeBtn"),
    formatCodeBtn: document.getElementById("formatCodeBtn"),
    pgFormatBtn: document.getElementById("pgFormatBtn"),

    // Cuenta y sincronización
    accountBtn: document.getElementById("accountBtn"),
    accountAvatar: document.getElementById("accountAvatar"),
    accountIconGuest: document.getElementById("accountIconGuest"),
    accountBtnLabel: document.getElementById("accountBtnLabel"),
    accountSyncDot: document.getElementById("accountSyncDot"),
    accountModal: document.getElementById("accountModal"),
    accountModalTitle: document.getElementById("accountModalTitle"),
    accountModalSub: document.getElementById("accountModalSub"),
    closeAccountModalBtn: document.getElementById("closeAccountModalBtn"),
    accountGuestView: document.getElementById("accountGuestView"),
    accountSignedInView: document.getElementById("accountSignedInView"),
    accountTabLogin: document.getElementById("accountTabLogin"),
    accountTabRegister: document.getElementById("accountTabRegister"),
    accountErrorBox: document.getElementById("accountErrorBox"),
    accountOkBox: document.getElementById("accountOkBox"),
    accountLoginForm: document.getElementById("accountLoginForm"),
    loginIdentifier: document.getElementById("loginIdentifier"),
    loginPassword: document.getElementById("loginPassword"),
    loginSubmitBtn: document.getElementById("loginSubmitBtn"),
    accountRegisterForm: document.getElementById("accountRegisterForm"),
    regUsername: document.getElementById("regUsername"),
    regDisplayName: document.getElementById("regDisplayName"),
    regEmail: document.getElementById("regEmail"),
    regPassword: document.getElementById("regPassword"),
    regPassword2: document.getElementById("regPassword2"),
    regSubmitBtn: document.getElementById("regSubmitBtn"),
    accountCardAvatar: document.getElementById("accountCardAvatar"),
    accountCardName: document.getElementById("accountCardName"),
    accountCardMeta: document.getElementById("accountCardMeta"),
    accountSyncBadge: document.getElementById("accountSyncBadge"),
    accountProfileError: document.getElementById("accountProfileError"),
    accountProfileOk: document.getElementById("accountProfileOk"),
    accountLastSyncText: document.getElementById("accountLastSyncText"),
    accountSyncNowBtn: document.getElementById("accountSyncNowBtn"),
    accountProfileForm: document.getElementById("accountProfileForm"),
    profDisplayName: document.getElementById("profDisplayName"),
    profEmail: document.getElementById("profEmail"),
    profCurPassword: document.getElementById("profCurPassword"),
    profNewPassword: document.getElementById("profNewPassword"),
    profSaveBtn: document.getElementById("profSaveBtn"),
    accountLogoutBtn: document.getElementById("accountLogoutBtn"),

    toastStack: document.getElementById("toastStack"),
  };

  // ==========================================================================
  // Utilidades y formato seguro de texto técnico
  // ==========================================================================
  function showToast(message, variant = "default") {
    const t = document.createElement("div");
    t.className = variant === "pass" ? "toast is-pass" : "toast";
    t.textContent = message;
    el.toastStack.appendChild(t);
    setTimeout(() => {
      t.style.opacity = "0";
      t.style.transition = "opacity 0.2s ease";
      setTimeout(() => t.remove(), 220);
    }, 2300);
  }

  function escapeHtml(text) {
    return String(text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  const INLINE_CODE_RE =
    /(\b(?:with open|using var|try \/ except|if \/ elif \/ else|async\/await|data class|sealed interface|sealed class|data object|suspend fun|Option Strict On|Option Infer On|Select Case|For Each|End If|End Sub|End Function|End Module|End Using|Sub New|ReadOnly Property|IsNot Nothing|DataClassification|CustomerContent|ApplicationArea|SourceTable|PageType|UsageCategory|IntegrationEvent|EventSubscriber|local procedure|tableextension|pageextension|INSERT OR REPLACE|CREATE TABLE|Content-Type: application\/json|PropertyNameCaseInsensitive|WriteIndented|CultureInfo\.InvariantCulture|MidpointRounding\.AwayFromZero|NumberStyles\.Number|System\.Text\.Json|System\.Xml\.Linq|Microsoft\.Data\.Sqlite|JsonNamingPolicy\.CamelCase|Dispatchers\.IO|Dispatchers\.Default|URLEncoder\.encode|Mode=TwoWay|UpdateSourceTrigger=PropertyChanged|LastChildFill|AutoGenerateColumns|RowDefinitions|ColumnDefinitions|Grid\.Row|Grid\.ColumnSpan|Grid\.Column|DockPanel\.Dock|x:Name|x:Key)\b|\{Binding[^}]*\}|\{StaticResource[^}]*\}|\b[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+(?:\([^)]*\))?|\.[A-Za-z_][A-Za-z0-9_]*\([^)]*\)|\b[A-Za-z_][A-Za-z0-9_]*\([^)]{0,34}\)|\b(?:tareas\.txt|diario\.txt|inventario\.csv|resumen\.json|resumen\.txt|ultima_nota\.json|notas\.txt|ventas\.csv|codigo\.py|clientes\.txt|auditoria\.log|productos\.csv|productos\.json|en_stock\.json|pedidos\.json|catalogo\.xml|biblioteca\.db|catalogo_vb\.db|bc_sandbox\.db|resumen_vb\.txt|almacen\.db|banco\.db|crm\.db|sync\.db|reporte_sync\.json|clima_reporte\.txt|Program\.cs|App\.xaml|Main\.kt|Solucion\.vb|Objeto\.al|app\.json)\b|\b(?:__init__|ValueError|TypeError|KeyError|NameError|FileNotFoundError|HTTPError|URLError|ArgumentException|ArgumentNullException|ArgumentOutOfRangeException|FormatException|KeyNotFoundException|IllegalArgumentException|IllegalStateException|NullPointerException|SqliteConnection|SqliteCommand|SqliteDataReader|StreamReader|StreamWriter|IDisposable|XDocument|HttpClient|HttpResponseMessage|JsonObject|JsonArray|JsonToken|IClienteRepository|ClienteRepository|JsonSerializer|JsonSerializerOptions|StackPanel|DockPanel|WrapPanel|TextBlock|TextBox|CheckBox|ListBox|DataGrid|DataGridTextColumn|DataGridCheckBoxColumn|DataTemplate|ItemTemplate|ItemsSource|DataContext|StaticResource|SolidColorBrush|CornerRadius|FontWeight|StringFormat|ElementName|BasedOn|TargetType|IValueConverter|INotifyPropertyChanged|PropertyChanged|CallerMemberName|ObservableCollection|ICommand|RelayCommand|CanExecute|CanExecuteChanged|runBlocking|coroutineScope|useLines|readLines|writeText|appendText|awaitAll|AndAlso|OrElse|ByRef|ByVal|Optional|Decimal|Integer|Nothing|TryParse|TryGetValue|NameOf|vbLf|StrSubstNo|OnValidate|OnInsert|OnRun|ToolTip|IsHandled|SetRange|SetFilter|CalcSums|TestField|FindSet|FindFirst|DeleteAll|CopyStr|DelChr|IncStr|Evaluate|True|False|None|snake_case|reverse=True|ensure_ascii=False|camelCase|PascalCase)\b|\b[a-z]+_[a-z0-9_]+\b)/g;

  function formatRichText(raw) {
    const str = String(raw || "");
    const parts = str.split(/(`[^`\n]+`)/g);
    return parts
      .map((part) => {
        if (part.length >= 2 && part.startsWith("`") && part.endsWith("`")) {
          return `<code class="inline-code">${escapeHtml(part.slice(1, -1))}</code>`;
        }
        let out = "";
        let last = 0;
        let m;
        INLINE_CODE_RE.lastIndex = 0;
        const applyEmphasis = (txt) =>
          escapeHtml(txt)
            .replace(/\*\*([^*\n]+)\*\*/g, "<strong>$1</strong>")
            .replace(/(^|[^*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?!\*)/g, "$1<em>$2</em>");
        while ((m = INLINE_CODE_RE.exec(part)) !== null) {
          const before = part.slice(Math.max(0, m.index - 8), m.index);
          if (before.includes("://") || before.endsWith("/") || before.endsWith("http:")) {
            continue;
          }
          if (m.index > last) out += applyEmphasis(part.slice(last, m.index));
          out += `<code class="inline-code">${escapeHtml(m[0])}</code>`;
          last = INLINE_CODE_RE.lastIndex;
        }
        if (last < part.length) out += applyEmphasis(part.slice(last));
        return out;
      })
      .join("");
  }

  function todayKey() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function downloadFile(filename, content, mime = "text/plain;charset=utf-8") {
    const blob = new Blob([content], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }

  async function copyText(text, label = "Copiado al portapapeles") {
    try {
      await navigator.clipboard.writeText(text);
      showToast(label);
    } catch (_) {
      showToast("No se pudo copiar automáticamente");
    }
  }

  function parseMinutes(durationStr) {
    const m = String(durationStr || "").match(/\d+/);
    return m ? Number(m[0]) : 6;
  }

  // ==========================================================================
  // Persistencia local multi-lenguaje (migra v2 y v1 sin perder nada)
  // ==========================================================================
  function recordActivityDay(points = 0) {
    const today = todayKey();
    if (!state.activeDays.includes(today)) {
      state.activeDays.push(today);
      if (state.activeDays.length > 180) state.activeDays = state.activeDays.slice(-180);
    }
    if (!state.activityLog || typeof state.activityLog !== "object") state.activityLog = {};
    if (points > 0) {
      state.activityLog[today] = (state.activityLog[today] || 0) + points;
    } else if (!state.activityLog[today]) {
      state.activityLog[today] = 1;
    }
  }

  function computeStreakDays() {
    const set = new Set(state.activeDays || []);
    let streak = 0;
    const d = new Date();
    for (let i = 0; i < 180; i++) {
      const k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      if (set.has(k)) {
        streak++;
        d.setDate(d.getDate() - 1);
      } else {
        break;
      }
    }
    return Math.max(1, streak);
  }

  function loadStorage() {
    try {
      const rawV3 = localStorage.getItem(STORAGE_KEY);
      if (rawV3) {
        const d = JSON.parse(rawV3);
        if (typeof d.activeLangId === "string") state.activeLangId = d.activeLangId;
        if (d.byLang && typeof d.byLang === "object") state.byLang = d.byLang;
        if (Array.isArray(d.activeDays)) state.activeDays = d.activeDays;
        if (d.activityLog && typeof d.activityLog === "object") state.activityLog = d.activityLog;
        if (typeof d.pomoSessions === "number") state.pomoSessions = d.pomoSessions;
        if (typeof d.pomoDate === "string") state.pomoDate = d.pomoDate;
        if (d.quizBest && typeof d.quizBest === "object") state.quizBest = d.quizBest;
        if (typeof d.studentName === "string") state.studentName = d.studentName;
        if ([1, 2, 3, 5].includes(d.dailyGoal)) state.dailyGoal = d.dailyGoal;
        if (typeof d.soundEnabled === "boolean") state.soundEnabled = d.soundEnabled;
        if (d.flashcards && typeof d.flashcards === "object") state.flashcards = d.flashcards;
        if (typeof d.flashcardsReviewed === "number") state.flashcardsReviewed = d.flashcardsReviewed;
        if (typeof d.sqlQueriesRun === "number") state.sqlQueriesRun = d.sqlQueriesRun;
        if (["light", "sepia", "dark", "midnight", "forest"].includes(d.theme)) state.theme = d.theme;
        if (typeof d.fontSize === "number") state.fontSize = Math.min(18, Math.max(11.5, d.fontSize));
        if (typeof d.splitRatio === "number") state.splitRatio = Math.min(66, Math.max(30, d.splitRatio));
        if (typeof d.focusMode === "boolean") state.focusMode = d.focusMode;
      } else {
        // Migración automática desde cuaderno_python_v2
        const rawV2 = localStorage.getItem(LEGACY_V2_KEY);
        if (rawV2) {
          const d = JSON.parse(rawV2);
          const py = createEmptyLangProgress();
          if (Array.isArray(d.completed)) py.completed = d.completed;
          if (d.quizzesDone && typeof d.quizzesDone === "object") py.quizzesDone = d.quizzesDone;
          if (d.savedCode && typeof d.savedCode === "object") py.savedCode = d.savedCode;
          if (d.notes && typeof d.notes === "object") py.notes = d.notes;
          if (typeof d.currentId === "string") py.currentId = d.currentId;
          if (typeof d.playgroundCode === "string") py.playgroundCode = d.playgroundCode;
          state.byLang.python = py;
          if (Array.isArray(d.activeDays)) state.activeDays = d.activeDays;
          if (["light", "sepia", "dark", "midnight", "forest"].includes(d.theme)) state.theme = d.theme;
          if (typeof d.fontSize === "number") state.fontSize = Math.min(18, Math.max(11.5, d.fontSize));
          if (typeof d.splitRatio === "number") state.splitRatio = Math.min(66, Math.max(30, d.splitRatio));
          if (typeof d.focusMode === "boolean") state.focusMode = d.focusMode;
        } else {
          const rawV1 = localStorage.getItem(LEGACY_V1_KEY);
          if (rawV1) {
            const d = JSON.parse(rawV1);
            const mapIds = {
              "01-variables": "01-variables",
              "02-condicionales": "05-condicionales",
              "03-bucles": "06-bucles-for",
              "04-funciones": "08-funciones",
              "05-listas": "09-listas",
              "06-diccionarios": "11-diccionarios",
              "07-leer-archivos": "15-leer-archivos",
              "08-escribir-archivos": "16-escribir-archivos",
              "09-csv-json": "17-csv-json",
              "10-api-get": "18-api-get",
              "11-api-parametros-errores": "19-api-parametros",
              "12-api-post-proyecto": "20-api-post-proyecto",
            };
            const py = createEmptyLangProgress();
            if (Array.isArray(d.completed)) {
              d.completed.forEach((id) => {
                if (mapIds[id] && !py.completed.includes(mapIds[id])) py.completed.push(mapIds[id]);
              });
            }
            if (d.savedCode) {
              Object.entries(d.savedCode).forEach(([id, code]) => {
                if (mapIds[id]) py.savedCode[mapIds[id]] = code;
              });
            }
            state.byLang.python = py;
          }
        }
      }
    } catch (_) {
      // Ignorar almacenamiento corrupto
    }
    recordActivityDay();
  }

  let diskSyncTimer = null;
  let diskHydrated = false;

  function buildProgressSnapshot() {
    return {
      activeLangId: state.activeLangId,
      byLang: state.byLang,
      activeDays: state.activeDays,
      activityLog: state.activityLog,
      pomoSessions: state.pomoSessions,
      pomoDate: state.pomoDate,
      quizBest: state.quizBest,
      examBest: state.examBest || 0,
      studentName: state.studentName,
      dailyGoal: state.dailyGoal,
      soundEnabled: state.soundEnabled,
      flashcards: state.flashcards,
      flashcardsReviewed: state.flashcardsReviewed,
      sqlQueriesRun: state.sqlQueriesRun,
      theme: state.theme,
      fontSize: state.fontSize,
      splitRatio: state.splitRatio,
      focusMode: state.focusMode,
    };
  }

  function mergeRemoteProgress(d) {
    if (!d || typeof d !== "object") return false;
    if (d.byLang && typeof d.byLang === "object") {
      for (const [lid, dp] of Object.entries(d.byLang)) {
        if (!dp || typeof dp !== "object") continue;
        if (!state.byLang[lid]) {
          state.byLang[lid] = { ...createEmptyLangProgress(), ...dp };
        } else {
          const cur = state.byLang[lid];
          const comp = new Set([...(cur.completed || []), ...(dp.completed || [])]);
          const bm = new Set([...(cur.bookmarks || []), ...(dp.bookmarks || [])]);
          cur.completed = Array.from(comp);
          cur.bookmarks = Array.from(bm);

          if (dp.quizzesDone && typeof dp.quizzesDone === "object" && !Array.isArray(dp.quizzesDone)) {
            const curQ = (cur.quizzesDone && typeof cur.quizzesDone === "object" && !Array.isArray(cur.quizzesDone)) ? cur.quizzesDone : {};
            cur.quizzesDone = { ...dp.quizzesDone, ...curQ };
          }
          cur.savedCode = { ...(dp.savedCode || {}), ...(cur.savedCode || {}) };
          cur.notes = { ...(dp.notes || {}), ...(cur.notes || {}) };
          cur.history = { ...(dp.history || {}), ...(cur.history || {}) };
          if (Array.isArray(dp.snippets)) {
            const existingIds = new Set((cur.snippets || []).map((s) => s && s.id));
            const mergedSnips = [...(cur.snippets || [])];
            dp.snippets.forEach((s) => {
              if (s && !existingIds.has(s.id)) mergedSnips.push(s);
            });
            cur.snippets = mergedSnips;
          }
          if (!cur.playgroundCode && typeof dp.playgroundCode === "string") {
            cur.playgroundCode = dp.playgroundCode;
          }
          if (!cur.currentId && typeof dp.currentId === "string") {
            cur.currentId = dp.currentId;
          }
        }
      }
    }
    if (Array.isArray(d.activeDays)) {
      state.activeDays = Array.from(new Set([...(state.activeDays || []), ...d.activeDays])).sort();
    }
    if (d.activityLog && typeof d.activityLog === "object") {
      for (const [day, cnt] of Object.entries(d.activityLog)) {
        state.activityLog[day] = Math.max(Number(state.activityLog[day] || 0), Number(cnt || 0));
      }
    }
    if (d.quizBest && typeof d.quizBest === "object") {
      const curQB = (state.quizBest && typeof state.quizBest === "object") ? state.quizBest : {};
      for (const [k, v] of Object.entries(d.quizBest)) {
        curQB[k] = Math.max(Number(curQB[k] || 0), Number(v || 0));
      }
      state.quizBest = curQB;
    }
    if (typeof d.examBest === "number") state.examBest = Math.max(state.examBest || 0, d.examBest);
    if (typeof d.studentName === "string" && !state.studentName && d.studentName) state.studentName = d.studentName;
    if (d.flashcards && typeof d.flashcards === "object") {
      state.flashcards = { ...d.flashcards, ...(state.flashcards || {}) };
    }
    if (typeof d.flashcardsReviewed === "number") {
      state.flashcardsReviewed = Math.max(state.flashcardsReviewed || 0, d.flashcardsReviewed);
    }
    if (typeof d.sqlQueriesRun === "number") {
      state.sqlQueriesRun = Math.max(state.sqlQueriesRun || 0, d.sqlQueriesRun);
    }
    return true;
  }

  function updateSyncIndicator() {
    if (!el.accountSyncDot) return;
    const signedIn = Boolean(state.user);
    el.accountSyncDot.hidden = !signedIn;
    el.accountSyncDot.classList.remove("is-saving", "is-error");
    if (state.syncStatus === "saving") el.accountSyncDot.classList.add("is-saving");
    if (state.syncStatus === "error") el.accountSyncDot.classList.add("is-error");

    if (el.accountSyncBadge) {
      if (state.syncStatus === "saving") el.accountSyncBadge.textContent = "Guardando…";
      else if (state.syncStatus === "error") el.accountSyncBadge.textContent = "Sin conexión";
      else el.accountSyncBadge.textContent = "Sincronizado";
    }
    if (el.accountLastSyncText) {
      el.accountLastSyncText.textContent = state.lastSyncedAt
        ? `Última sincronización: ${state.lastSyncedAt} UTC`
        : "Tu progreso se guarda automáticamente en tu cuenta.";
    }
  }

  async function pushProgressNow() {
    if (state.user) {
      state.syncStatus = "saving";
      updateSyncIndicator();
    }
    try {
      const resp = await fetch("/api/progress", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(buildProgressSnapshot()),
      });
      if (!resp.ok) throw new Error("Error al sincronizar");
      const res = await resp.json();
      if (state.user && res && res.saved_at) {
        state.lastSyncedAt = res.saved_at;
        state.syncStatus = "synced";
        updateSyncIndicator();
      }
      return true;
    } catch (_) {
      if (state.user) {
        state.syncStatus = "error";
        updateSyncIndicator();
      }
      return false;
    }
  }

  function scheduleDiskProgressSync() {
    if (!diskHydrated) return;
    if (state.user) {
      state.syncStatus = "saving";
      updateSyncIndicator();
    }
    clearTimeout(diskSyncTimer);
    diskSyncTimer = setTimeout(() => {
      pushProgressNow();
    }, 900);
  }

  async function loadDiskProgress() {
    try {
      const resp = await fetch("/api/progress");
      if (!resp.ok) return;
      const payload = await resp.json();
      if (payload && payload.user) {
        state.user = payload.user;
        if (payload.updated_at) state.lastSyncedAt = payload.updated_at;
        state.syncStatus = "synced";
      }
      const d = payload && payload.data;
      if (d && typeof d === "object") {
        mergeRemoteProgress(d);
      }
    } catch (_) {
      // Silencioso si no hay progreso remoto previo
    } finally {
      diskHydrated = true;
      renderAccountUI();
      saveStorage();
    }
  }

  function saveStorage() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(buildProgressSnapshot()));
    } catch (_) {
      // Sin cuota
    }
    scheduleDiskProgressSync();
  }

  // ==========================================================================
  // Preferencias globales y tema cromático del lenguaje activo
  // ==========================================================================
  const DARK_SKINS = new Set(["dark", "midnight", "forest"]);

  function applyPreferences() {
    const skin = ["light", "sepia", "dark", "midnight", "forest"].includes(state.theme) ? state.theme : "light";
    const isDark = DARK_SKINS.has(skin);
    document.documentElement.setAttribute("data-theme", isDark ? "dark" : "light");
    document.documentElement.setAttribute("data-skin", skin);
    el.themeIconMoon.hidden = isDark;
    el.themeIconSun.hidden = !isDark;
    if (el.themePopover) {
      for (const btn of el.themePopover.querySelectorAll("[data-skin-pick]")) {
        btn.classList.toggle("is-active", btn.dataset.skinPick === skin);
      }
    }
    if (el.soundIconOn && el.soundIconOff && el.soundToggleBtn) {
      el.soundIconOn.hidden = !state.soundEnabled;
      el.soundIconOff.hidden = state.soundEnabled;
      el.soundToggleBtn.setAttribute("aria-pressed", String(state.soundEnabled));
    }
    document.documentElement.style.setProperty("--editor-font-size", `${state.fontSize}px`);
    document.documentElement.style.setProperty("--split-left", `${state.splitRatio}fr`);
    document.documentElement.style.setProperty(
      "--split-right",
      `${Math.round((100 - state.splitRatio) * 10) / 10}fr`
    );
    el.viewLesson.classList.toggle("is-focus", state.focusMode);
    el.focusModeBtn.classList.toggle("is-active", state.focusMode);
  }

  function applyLanguageTheme(lang) {
    if (!lang) return;
    const t = lang.theme || {};
    const root = document.documentElement.style;
    if (t.primary) root.setProperty("--lang-primary", t.primary);
    if (t.primaryDeep) root.setProperty("--lang-primary-deep", t.primaryDeep);
    if (t.accent) root.setProperty("--lang-accent", t.accent);
    if (t.heroStart) root.setProperty("--lang-hero-start", t.heroStart);
    if (t.heroMid) root.setProperty("--lang-hero-mid", t.heroMid);
    if (t.heroEnd) root.setProperty("--lang-hero-end", t.heroEnd);

    el.langBadgeShort.textContent = lang.short || lang.id;
    el.langBadgeShort.style.background = t.badgeBg || t.primary || "#2058ec";
    el.langBadgeShort.style.color = t.badgeSub || t.badgeFg || "#ffffff";
    el.langBadgeName.textContent = lang.name;

    el.sidebarTitle.textContent = `Temario de ${lang.name}`;
    el.pgTitle.textContent = `Laboratorio libre de ${lang.name}`;
    el.cheatsheetTitle.textContent = `Chuleta rápida de ${lang.name}`;
    el.editorFilename.textContent = lang.default_filename || "codigo.py";
    el.pgFilename.textContent = lang.playground_filename || "laboratorio.py";
    el.heroLangPill.textContent = `${lang.runtime || lang.name} en tu equipo`;
    el.heroTitle.textContent =
      lang.id === "csharp"
        ? "Aprende C# orientado a acceso a datos"
        : lang.id === "wpf"
        ? "Diseña interfaces reales con WPF y MVVM"
        : lang.id === "kotlin"
        ? "Aprende Kotlin moderno y corrutinas"
        : lang.id === "vb"
        ? "Aprende Visual Basic .NET moderno"
        : lang.id === "al"
        ? "Domina AL para Business Central"
        : lang.id === "sql"
        ? "Domina SQL con SQLite real"
        : lang.id === "adb"
        ? "Ampliación de Bases de Datos: Big Data, ETL y BI"
        : `Aprende ${lang.name} escribiendo código real`;
    if (lang.description) el.heroLead.textContent = lang.description;
    if (el.heroDemoTermLabel) {
      el.heroDemoTermLabel.textContent = `Salida real de ${lang.runtime || lang.name}`;
    }
    if (el.heroChipLessons) el.heroChipLessons.textContent = `${lang.lesson_count} ejercicios reales`;
    if (el.heroChipQuizzes) el.heroChipQuizzes.textContent = `${lang.lesson_count} preguntas rápidas`;
    if (el.heroChipModules) el.heroChipModules.textContent = `${lang.module_count} módulos`;
    if (el.pgSub) {
      el.pgSub.textContent =
        lang.id === "csharp"
          ? "Experimenta con .NET 10, ficheros (clientes.txt, productos.csv), SQLite real (biblioteca.db) y la API REST local."
          : lang.id === "wpf"
          ? "Diseña cualquier vista XAML y pulsa «Ejecutar código» para verla renderizada en vivo con .NET 10 WPF real."
          : lang.id === "kotlin"
          ? "Experimenta con Kotlin 2.2 (JVM 21), kotlinx.coroutines, ficheros (tareas.txt, ventas.csv) y la API REST local."
          : lang.id === "vb"
          ? "Experimenta con VB.NET (.NET 10, Option Strict On), LINQ, ficheros (tareas.txt, ventas.csv), SQLite real (biblioteca.db) y la API REST local."
          : lang.id === "al"
          ? "Experimenta con AL en local: Record sobre bc_sandbox.db (Customer e Item), vista previa visual de page, eventos y HttpClient local."
          : lang.id === "sql"
          ? "Experimenta con SQL real sobre SQLite 3 (empresa.db: clientes, productos, pedidos, empleados) con JOIN, CTE, ventanas y DDL."
          : lang.id === "adb"
          ? "Practica modelado en estrella (dim_clientes, dim_productos, hechos_ventas), ETL y calidad de datos BI en SQLite 3."
          : "Experimenta con Python 3, archivos de prueba (notas.txt, ventas.csv) y la API REST local.";
    }
    el.heroDemoOutput.hidden = false;
    el.heroDemoOutput.textContent = "Pulsa «Ejecutar» para comprobar tu entorno ahora mismo.";
    el.heroDemoOutput.classList.remove("is-live");
    if (el.heroDemoPreviewWrap) el.heroDemoPreviewWrap.hidden = true;
    el.heroDemoStatus.textContent = "Listo para probar";
    el.heroDemoStatus.classList.remove("is-ok");
  }

  // ==========================================================================
  // Menú desplegable de lenguajes y vista Catálogo (#lenguajes)
  // ==========================================================================
  function closeLangDropdown() {
    el.langDropdown.hidden = true;
    el.langSwitcherBtn.setAttribute("aria-expanded", "false");
  }

  function toggleLangDropdown() {
    const willOpen = el.langDropdown.hidden;
    el.langDropdown.hidden = !willOpen;
    el.langSwitcherBtn.setAttribute("aria-expanded", String(willOpen));
    if (willOpen) renderLangDropdown();
  }

  function renderLangDropdown() {
    const available = state.languages.filter((l) => l.status === "available");
    el.langDdCount.textContent = available.length === 1 ? "1 activo" : `${available.length} activos`;
    el.langDropdownList.innerHTML = "";

    for (const lang of available) {
      const t = lang.theme || {};
      const isCurrent = lang.id === state.activeLangId;
      const done = langProg(lang.id).completed.length;

      const btn = document.createElement("button");
      btn.type = "button";
      btn.role = "menuitem";
      btn.className = `lang-dd-item ${isCurrent ? "is-current" : ""}`;

      const icon = document.createElement("span");
      icon.className = "lang-dd-icon";
      icon.textContent = lang.short;
      icon.style.background = t.badgeBg || "#2058ec";
      icon.style.color = t.badgeFg || "#ffffff";

      const info = document.createElement("span");
      info.className = "lang-dd-info";
      info.innerHTML = `<strong>${escapeHtml(lang.name)}</strong><span>${done}/${lang.lesson_count} completadas</span>`;

      const tag = document.createElement("span");
      tag.className = "lang-dd-tag lang-dd-tag-live";
      tag.textContent = isCurrent ? "Activo" : "Abrir";

      btn.append(icon, info, tag);
      btn.addEventListener("click", async () => {
        closeLangDropdown();
        if (lang.id !== state.activeLangId) {
          await loadCourse(lang.id);
        }
        setView("home");
      });
      el.langDropdownList.appendChild(btn);
    }
  }

  function renderCatalogInsights(available) {
    let totalLessons = 0;
    let totalDone = 0;
    let totalQuizzes = 0;
    let totalSaved = 0;
    let totalMin = 0;
    let totalNotes = 0;
    let totalRuns = 0;
    let langsWithDone = 0;
    let langsTouched = 0;
    let fullCourseDone = false;

    for (const lang of available) {
      const p = langProg(lang.id);
      const count = lang.lesson_count || 0;
      const done = p.completed.length;
      const mins = lang.estimated_minutes || 0;
      totalLessons += count;
      totalDone += done;
      totalQuizzes += Object.keys(p.quizzesDone || {}).length;
      totalSaved += (p.bookmarks || []).length;
      totalNotes += Object.values(p.notes || {}).filter((v) => String(v || "").trim().length > 0).length;
      totalRuns += Object.values(p.history || {}).reduce((acc, arr) => acc + (Array.isArray(arr) ? arr.length : 0), 0);
      totalMin += count > 0 ? Math.round(mins * ((count - done) / count)) : 0;
      if (done > 0) langsWithDone++;
      if (done > 0 || Object.keys(p.savedCode || {}).length > 0 || Object.keys(p.quizzesDone || {}).length > 0) {
        langsTouched++;
      }
      if (count > 0 && done >= count) fullCourseDone = true;
    }

    const globalPct = totalLessons ? Math.round((totalDone / totalLessons) * 100) : 0;
    const streak = computeStreakDays();

    if (el.globalPctLabel) el.globalPctLabel.textContent = `${totalDone} / ${totalLessons} (${globalPct}%)`;
    if (el.globalBarFill) el.globalBarFill.style.width = `${globalPct}%`;
    if (el.gStatQuizzes) el.gStatQuizzes.textContent = String(totalQuizzes);
    if (el.gStatSaved) el.gStatSaved.textContent = String(totalSaved);
    if (el.gStatStreak) el.gStatStreak.textContent = streak === 1 ? "1 día" : `${streak} días`;
    const todayPts = (state.activityLog && state.activityLog[todayKey()]) || 0;
    const goal = state.dailyGoal || 3;
    const goalDone = Math.max(0, todayPts - 1); // descontar la visita inicial (1)
    if (el.gStatGoal) el.gStatGoal.textContent = `${goalDone}/${goal}`;
    if (el.gStatGoalBtn) el.gStatGoalBtn.classList.toggle("is-met", goalDone >= goal);
    if (el.gStatHours) {
      el.gStatHours.textContent =
        totalMin >= 120 ? `${(totalMin / 60).toFixed(1).replace(/\.0$/, "")} h` : `${totalMin} min`;
    }
    if (el.catalogCoursesCount) {
      el.catalogCoursesCount.textContent = `${available.length} lenguajes (${totalLessons} lecciones) listos para ejecutar y corregir en local`;
    }

    if (el.globalLangPills) {
      el.globalLangPills.innerHTML = "";
      for (const lang of available) {
        const t = lang.theme || {};
        const done = langProg(lang.id).completed.length;
        const pill = document.createElement("button");
        pill.type = "button";
        pill.className = "gl-pill";
        pill.style.setProperty("--gl-c", t.badgeBg || t.primary || "#2058ec");
        pill.style.setProperty("--gl-fg", t.badgeSub || t.badgeFg || "#ffffff");
        pill.title = `Abrir ${lang.name} (${done}/${lang.lesson_count})`;
        pill.innerHTML = `<span class="gl-pill-dot">${escapeHtml(lang.short)}</span><span>${done}/${lang.lesson_count}</span>`;
        pill.addEventListener("click", async () => {
          if (lang.id !== state.activeLangId) await loadCourse(lang.id);
          setView("home");
        });
        el.globalLangPills.appendChild(pill);
      }
    }

    // Heatmap de últimos 28 días
    if (el.activityHeatmap) {
      el.activityHeatmap.innerHTML = "";
      const todayStr = todayKey();
      const activeSet = new Set(state.activeDays || []);
      let active28 = 0;

      for (let offset = 27; offset >= 0; offset--) {
        const d = new Date();
        d.setDate(d.getDate() - offset);
        const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
        const pts = (state.activityLog && state.activityLog[key]) || (activeSet.has(key) ? 1 : 0);
        const lvl = pts >= 6 ? 3 : pts >= 3 ? 2 : pts >= 1 ? 1 : 0;
        if (lvl > 0) active28++;

        const cell = document.createElement("div");
        cell.className = `hm-cell hm-${lvl}${key === todayStr ? " is-today" : ""}`;
        cell.textContent = String(d.getDate());
        const pretty = d.toLocaleDateString("es-ES", { day: "numeric", month: "short" });
        cell.title = pts > 0 ? `${pretty}: ${pts} acción${pts === 1 ? "" : "es"}` : `${pretty}: sin actividad`;
        el.activityHeatmap.appendChild(cell);
      }

      if (el.heatmapSummary) {
        el.heatmapSummary.textContent = `${active28} día${active28 === 1 ? "" : "s"} activo${active28 === 1 ? "" : "s"} en las últimas 4 semanas`;
      }
    }

    // Logros deterministas
    if (el.achievementsGrid) {
      const hasBestQuiz = Object.values(state.quizBest || {}).some((v) => v >= 5);
      const achievements = [
        {
          title: "Primer paso",
          desc: "Completa tu primera lección",
          ok: totalDone >= 1,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M3 8.5l3.2 3.2L13 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
        },
        {
          title: "En racha",
          desc: "Completa 5 ejercicios",
          ok: totalDone >= 5,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M9.2 1.8L4 9h3.8l-1 5.2L12 7H8.2l1-5.2Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
        },
        {
          title: "Políglota",
          desc: "Supera lecciones en 2+ lenguajes",
          ok: langsWithDone >= 2,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.5"/><ellipse cx="8" cy="8" rx="2.8" ry="6" stroke="currentColor" stroke-width="1.3"/><path d="M2.4 8h11.2" stroke="currentColor" stroke-width="1.3"/></svg>',
        },
        {
          title: "Explorador total",
          desc: `Practica en los ${available.length} lenguajes`,
          ok: langsTouched >= available.length && available.length >= 2,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M8 2l1.8 3.7 4 .6-2.9 2.8.7 4L8 11.2 4.4 13.1l.7-4L2.2 6.3l4-.6L8 2Z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>',
        },
        {
          title: "Mente ágil",
          desc: "Responde 5+ quizzes o 5/6 en relámpago",
          ok: totalQuizzes >= 5 || hasBestQuiz,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="5.8" stroke="currentColor" stroke-width="1.5"/><path d="M6.4 6.2a1.6 1.6 0 1 1 2.9.9c-.4.5-1.3.8-1.3 1.6M8 11.4h.01" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
        },
        {
          title: "Cuaderno vivo",
          desc: "Guarda apuntes o marca lecciones",
          ok: totalNotes >= 1 || totalSaved >= 1,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M3 13l.8-3.2L11.1 2.5a1.3 1.3 0 0 1 1.9 0l.5.5a1.3 1.3 0 0 1 0 1.9L6.2 12.2 3 13Z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>',
        },
        {
          title: "Manos en el código",
          desc: "Ejecuta 10 pruebas en el taller",
          ok: totalRuns >= 10,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M5.5 4.5L2 8l3.5 3.5M10.5 4.5L14 8l-3.5 3.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
        },
        {
          title: "Curso completo",
          desc: "Termina el 100 % de un lenguaje",
          ok: fullCourseDone,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M4.5 2.5h7v4a3.5 3.5 0 0 1-7 0v-4ZM8 10v3.5M5.5 13.5h5" stroke="currentColor" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round"/></svg>',
        },
        {
          title: "Meta diaria",
          desc: "Alcanza tu objetivo de hoy",
          ok: goalDone >= goal,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="5.6" stroke="currentColor" stroke-width="1.45"/><circle cx="8" cy="8" r="2.2" fill="currentColor"/></svg>',
        },
        {
          title: "Arquitecto SQL",
          desc: "Lanza 3+ consultas SQLite",
          ok: (state.sqlQueriesRun || 0) >= 3,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><ellipse cx="8" cy="4.2" rx="4.5" ry="1.7" stroke="currentColor" stroke-width="1.4"/><path d="M3.5 4.2v7.6c0 .9 2 1.7 4.5 1.7s4.5-.8 4.5-1.7V4.2" stroke="currentColor" stroke-width="1.4"/></svg>',
        },
        {
          title: "Memoria activa",
          desc: "Repasa 5+ flashcards",
          ok: (state.flashcardsReviewed || 0) >= 5,
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><rect x="3" y="4" width="10" height="8" rx="1.4" stroke="currentColor" stroke-width="1.4"/><path d="M5 4V2.8A1 1 0 0 1 6 1.8h6a1 1 0 0 1 1 1V9" stroke="currentColor" stroke-width="1.2"/></svg>',
        },
        {
          title: "Coleccionista",
          desc: "Guarda un snippet propio",
          ok: available.some((l) => (langProg(l.id).snippets || []).length > 0),
          icon: '<svg width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M4 2.5h8a1 1 0 0 1 1 1v10l-5-3-5 3v-10a1 1 0 0 1 1-1Z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>',
        },
      ];

      const unlocked = achievements.filter((a) => a.ok).length;
      if (el.achievementsSummary) {
        el.achievementsSummary.textContent = `${unlocked} de ${achievements.length} desbloqueados`;
      }
      el.achievementsGrid.innerHTML = "";
      for (const a of achievements) {
        const div = document.createElement("div");
        div.className = `ach-item ${a.ok ? "is-unlocked" : ""}`;
        div.innerHTML = `
          <span class="ach-icon" aria-hidden="true">${a.icon}</span>
          <div class="ach-copy">
            <strong>${escapeHtml(a.title)}</strong>
            <span>${escapeHtml(a.desc)}</span>
          </div>
        `;
        el.achievementsGrid.appendChild(div);
      }
    }
  }

  function renderCatalogView() {
    const available = state.languages.filter((l) => l.status === "available");

    const activeLang = state.activeLangMeta || available[0];
    if (activeLang) {
      const done = langProg(activeLang.id).completed.length;
      el.catalogContinueLabel.textContent =
        done > 0 ? `Continuar con ${activeLang.name} (${done}/${activeLang.lesson_count})` : `Empezar con ${activeLang.name}`;
    }

    el.availableCoursesGrid.innerHTML = "";
    for (const lang of available) {
      const t = lang.theme || {};
      const done = langProg(lang.id).completed.length;
      const pct = lang.lesson_count ? Math.round((done / lang.lesson_count) * 100) : 0;

      const card = document.createElement("article");
      card.className = "lang-feature-card";
      card.style.setProperty("--lf-border", t.cardBorder || "var(--cobalt-border)");
      card.style.setProperty(
        "--lf-spine",
        `linear-gradient(180deg, ${t.heroMid || "#2563eb"}, ${t.heroEnd || "#0d9488"}, ${t.accent || "#f59e0b"})`
      );

      const badge = document.createElement("div");
      badge.className = "lang-feature-badge";
      badge.textContent = lang.short;
      badge.style.background = t.badgeBg || "#162a5a";
      badge.style.color = t.badgeSub || t.badgeFg || "#fcd34d";

      const body = document.createElement("div");
      body.className = "lang-feature-body";
      const chips = (lang.highlights || [])
        .map((c) => `<span class="lang-topic-chip">${escapeHtml(c)}</span>`)
        .join("");

      body.innerHTML = `
        <div class="lang-feature-top">
          <h3 class="lang-feature-name">${escapeHtml(lang.name)}</h3>
          <span class="badge-live">Activo</span>
          <span class="level-tag">${escapeHtml(lang.level_range || "")}</span>
          <span class="lesson-duration">${lang.lesson_count} lecciones, ${lang.estimated_minutes} min</span>
        </div>
        <p class="lang-feature-desc">${escapeHtml(lang.description)}</p>
        <div class="lang-chips-row">${chips}</div>
        <div class="lang-feature-prog">
          <div class="lang-feature-bar"><div style="width:${pct}%"></div></div>
          <span>${done} / ${lang.lesson_count} (${pct}%)</span>
        </div>
      `;

      const actions = document.createElement("div");
      actions.className = "lang-feature-actions";

      const openBtn = document.createElement("button");
      openBtn.type = "button";
      openBtn.className = "btn-grade";
      openBtn.style.justifyContent = "center";
      if (t.primary && t.primaryDeep) {
        openBtn.style.background = `linear-gradient(180deg, ${t.primary}, ${t.primaryDeep})`;
        openBtn.style.borderColor = t.primaryDeep;
      }
      openBtn.textContent = done > 0 ? "Continuar curso" : "Abrir curso";
      openBtn.addEventListener("click", async () => {
        if (lang.id !== state.activeLangId) await loadCourse(lang.id);
        setView("home");
      });

      const tallerBtn = document.createElement("button");
      tallerBtn.type = "button";
      tallerBtn.className = "secondary-btn";
      tallerBtn.textContent = "Ir directo al taller";
      tallerBtn.addEventListener("click", async () => {
        if (lang.id !== state.activeLangId) await loadCourse(lang.id);
        setView("lesson");
      });

      actions.append(openBtn, tallerBtn);
      card.append(badge, body, actions);
      el.availableCoursesGrid.appendChild(card);
    }

    renderCatalogInsights(available);
    renderDailyChallenge();
  }

  async function renderDailyChallenge() {
    if (!el.dailyChallengeCard) return;
    const pool = await ensureCatalogIndex();
    if (!pool.length) {
      el.dailyChallengeCard.hidden = true;
      return;
    }
    const key = todayKey();
    let hash = 0;
    for (let i = 0; i < key.length; i++) hash = (hash * 31 + key.charCodeAt(i)) >>> 0;
    const pick = pool[hash % pool.length];
    state.dailyItem = pick;
    const done = isLessonDone(pick.id, pick.lang_id);

    el.dailyChallengeCard.hidden = false;
    el.dailyChallengeCard.style.setProperty("--daily-c", pick.color || "#2058ec");
    el.dailyBadge.textContent = pick.lang_short;
    el.dailyBadge.style.background = pick.badge_bg || pick.color || "#2058ec";
    el.dailyBadge.style.color = pick.badge_fg || "#ffffff";
    el.dailyDateLabel.textContent = new Date().toLocaleDateString("es-ES", { day: "numeric", month: "short" });
    el.dailyDonePill.hidden = !done;
    el.dailyTitle.textContent = `${pick.lang_name}, ${pick.index}. ${pick.title}`;
    el.dailySummary.textContent = `${pick.summary} (${pick.level}, ${pick.duration})`;
    el.dailyOpenBtn.textContent = done ? "Repasar reto" : "Aceptar reto";
  }

  function closeAllModals() {
    el.modalBackdrop.hidden = true;
    if (el.cmdPaletteModal) el.cmdPaletteModal.hidden = true;
    if (el.quickQuizModal) el.quickQuizModal.hidden = true;
    if (el.notebookModal) el.notebookModal.hidden = true;
    if (el.certificateModal) el.certificateModal.hidden = true;
    if (el.compareModal) el.compareModal.hidden = true;
    if (el.flashcardsModal) el.flashcardsModal.hidden = true;
    if (el.apiSqlModal) el.apiSqlModal.hidden = true;
    if (el.healthModal) el.healthModal.hidden = true;
    if (el.examModal) el.examModal.hidden = true;
    if (el.customExModal) el.customExModal.hidden = true;
    if (el.shortcutsModal) el.shortcutsModal.hidden = true;
    if (el.statsModal) el.statsModal.hidden = true;
    if (el.accountModal) el.accountModal.hidden = true;
  }

  // ==========================================================================
  // Resaltado de sintaxis Python
  // ==========================================================================
  const PY_KEYWORDS = new Set([
    "False", "None", "True", "and", "as", "assert", "async", "await",
    "break", "class", "continue", "def", "del", "elif", "else", "except",
    "finally", "for", "from", "global", "if", "import", "in", "is",
    "lambda", "nonlocal", "not", "or", "pass", "raise", "return", "try",
    "while", "with", "yield",
  ]);

  const PY_BUILTINS = new Set([
    "print", "len", "range", "int", "float", "str", "bool", "list", "dict",
    "set", "tuple", "round", "sorted", "sum", "min", "max", "abs", "open",
    "enumerate", "zip", "type", "isinstance", "any", "all", "self",
    "ValueError", "TypeError", "KeyError", "FileNotFoundError", "Exception",
  ]);

  function highlightPython(code) {
    const tokenRe =
      /(#[^\n]*)|([fFrRbBuU]?"""[\s\S]*?"""|[fFrRbBuU]?'''[\s\S]*?'''|[fFrRbBuU]?"(?:\\.|[^"\\\n])*"|[fFrRbBuU]?'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;

    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        if (PY_KEYWORDS.has(ident)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (PY_BUILTINS.has(ident)) out += `<span class="tok-bi">${escapeHtml(ident)}</span>`;
        else if (code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  const CS_KEYWORDS = new Set([
    "abstract", "as", "async", "await", "base", "bool", "break", "byte", "case",
    "catch", "char", "class", "const", "continue", "decimal", "default", "do",
    "double", "else", "enum", "false", "finally", "float", "for", "foreach",
    "get", "if", "in", "init", "int", "interface", "internal", "is", "long",
    "namespace", "new", "not", "null", "object", "or", "out", "override",
    "params", "private", "protected", "public", "readonly", "record", "ref",
    "return", "sealed", "set", "short", "static", "string", "struct", "switch",
    "this", "throw", "true", "try", "typeof", "using", "var", "virtual", "void",
    "when", "where", "while", "with",
  ]);

  const CS_TYPES = new Set([
    "Console", "File", "Path", "Directory", "StreamReader", "StreamWriter",
    "Encoding", "UTF8Encoding", "List", "Dictionary", "IEnumerable", "Task",
    "Math", "Convert", "Environment", "StringComparer", "StringComparison",
    "CultureInfo", "NumberStyles", "HttpClient", "JsonSerializer",
    "JsonSerializerOptions", "JsonNamingPolicy", "JsonDocument",
    "JavaScriptEncoder", "XDocument", "XElement", "SqliteConnection",
    "SqliteCommand", "SqliteDataReader", "SqliteType", "ArgumentException",
    "Exception", "InvalidOperationException", "FileNotFoundException",
  ]);

  function highlightCSharp(code) {
    const tokenRe =
      /(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|((?:\$@|@\$|@)"(?:""|[^"])*"|\$?"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(\b\d+(?:\.\d+)?[mMdDfFlLuU]?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;

    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        if (CS_KEYWORDS.has(ident)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (CS_TYPES.has(ident)) out += `<span class="tok-bi">${escapeHtml(ident)}</span>`;
        else if (code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  function highlightXaml(code) {
    const tokenRe = /(<!--[\s\S]*?-->)|(<\/?[A-Za-z_][A-Za-z0-9_.:-]*)|(\/?>)|(\s+[A-Za-z_][A-Za-z0-9_.:-]*)(?=\s*=)|("(?:\{[^"]*\}|[^"])*")/g;
    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, tagOpen, tagClose, attrName, attrVal] = match;
      if (comment) {
        out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      } else if (tagOpen) {
        out += `<span class="tok-tag">${escapeHtml(tagOpen)}</span>`;
      } else if (tagClose) {
        out += `<span class="tok-tag">${escapeHtml(tagClose)}</span>`;
      } else if (attrName) {
        out += `<span class="tok-attr">${escapeHtml(attrName)}</span>`;
      } else if (attrVal) {
        if (attrVal.startsWith('"{') && attrVal.endsWith('}"')) {
          out += `<span class="tok-bind">${escapeHtml(attrVal)}</span>`;
        } else {
          out += `<span class="tok-str">${escapeHtml(attrVal)}</span>`;
        }
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  const KT_KEYWORDS = new Set([
    "abstract", "actual", "annotation", "as", "break", "by", "catch", "class",
    "companion", "const", "constructor", "continue", "crossinline", "data", "do",
    "else", "enum", "expect", "external", "false", "final", "finally", "for",
    "fun", "get", "if", "import", "in", "infix", "init", "inline", "inner",
    "interface", "internal", "is", "it", "lateinit", "noinline", "null", "object",
    "open", "operator", "out", "override", "package", "private", "protected",
    "public", "reified", "return", "sealed", "set", "super", "suspend", "tailrec",
    "this", "throw", "true", "try", "typealias", "val", "var", "vararg", "when",
    "where", "while",
  ]);

  const KT_BUILTINS = new Set([
    "println", "print", "readln", "listOf", "mutableListOf", "emptyList",
    "mapOf", "mutableMapOf", "emptyMap", "setOf", "mutableSetOf", "emptySet",
    "arrayOf", "buildString", "buildList", "require", "requireNotNull",
    "check", "error", "TODO", "run", "let", "apply", "also", "with",
    "runBlocking", "coroutineScope", "supervisorScope", "async", "launch",
    "delay", "awaitAll", "withContext", "Dispatchers", "Job", "Deferred",
    "measureTimeMillis", "String", "Int", "Double", "Float", "Long", "Short",
    "Byte", "Char", "Boolean", "Any", "Unit", "Nothing", "List", "MutableList",
    "Map", "MutableMap", "Set", "Sequence", "Pair", "Triple", "Regex",
    "MatchResult", "File", "Charsets", "URI", "URLEncoder", "HttpClient",
    "HttpRequest", "HttpResponse", "BodyHandlers", "KotlinVersion", "Exception",
    "IllegalArgumentException", "IllegalStateException", "NullPointerException",
    "NumberFormatException", "IndexOutOfBoundsException",
  ]);

  function highlightKotlin(code) {
    const tokenRe =
      /(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|("""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(\b\d[\d_]*(?:\.[\d_]+)?[fFlLuU]?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;

    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        if (KT_KEYWORDS.has(ident)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (KT_BUILTINS.has(ident)) out += `<span class="tok-bi">${escapeHtml(ident)}</span>`;
        else if (code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  const VB_KEYWORDS = new Set([
    "aggregate", "and", "andalso", "as", "ascending", "async", "await", "by",
    "byref", "byval", "case", "catch", "cbool", "cdbl", "cdec", "cint", "class",
    "clng", "compare", "const", "continue", "cstr", "ctype", "descending", "dim",
    "directcast", "distinct", "do", "each", "else", "elseif", "end", "enum",
    "exit", "explicit", "false", "finally", "for", "friend", "from", "function",
    "get", "group", "if", "imports", "in", "infer", "interface", "into", "is",
    "isnot", "let", "loop", "me", "mod", "module", "mustinherit", "mybase",
    "nameof", "namespace", "new", "next", "not", "nothing", "notinheritable",
    "of", "off", "on", "option", "optional", "or", "order", "orelse", "overridable",
    "overrides", "paramarray", "partial", "private", "property", "protected",
    "public", "readonly", "return", "select", "set", "shared", "skip", "step",
    "strict", "structure", "sub", "take", "then", "throw", "to", "true", "try",
    "trycast", "typeof", "until", "using", "where", "while", "with", "xor",
  ]);

  const VB_TYPES = new Set([
    "integer", "long", "short", "byte", "decimal", "double", "single", "boolean",
    "string", "char", "object", "date", "console", "math", "file", "path",
    "directory", "streamreader", "streamwriter", "encoding", "utf8encoding",
    "list", "dictionary", "ienumerable", "enumerable", "task", "httpclient",
    "jsonserializer", "jsonserializeroptions", "jsonnamingpolicy",
    "sqliteconnection", "sqlitecommand", "sqlitedatareader", "sqlitetype",
    "cultureinfo", "numberstyles", "midpointrounding", "stringcomparer",
    "stringsplitoptions", "controlchars", "environment", "convert", "exception",
    "argumentexception", "argumentoutofrangeexception", "formatexception",
    "vblf", "vbcrlf", "array",
  ]);

  function highlightVb(code) {
    const tokenRe =
      /('[^\n]*)|(\$?"(?:""|[^"\n])*"[cC]?)|(\b\d+(?:\.\d+)?[dDrRfFlLsSiI]?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;

    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        const low = ident.toLowerCase();
        if (VB_KEYWORDS.has(low)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (VB_TYPES.has(low)) out += `<span class="tok-bi">${escapeHtml(ident)}</span>`;
        else if (code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  const AL_KEYWORDS = new Set([
    "action", "actions", "addafter", "addbefore", "addfirst", "addlast", "and",
    "area", "array", "begin", "case", "codeunit", "column", "cuegroup",
    "dataitem", "dataset", "div", "do", "downto", "elements", "else", "end",
    "enum", "enumextension", "exit", "extends", "false", "field", "fieldgroups",
    "fields", "filter", "for", "foreach", "group", "if", "in", "internal",
    "key", "keys", "layout", "local", "mod", "modify", "namespace", "not", "of",
    "or", "page", "pageextension", "part", "permissionset", "procedure",
    "protected", "query", "repeat", "repeater", "report", "requestpage",
    "separator", "table", "tableextension", "temporary", "then", "to",
    "trigger", "true", "until", "using", "value", "var", "views", "while",
    "with", "xor",
  ]);

  const AL_BUILTINS = new Set([
    "abs", "biginteger", "boolean", "byte", "calcdate", "char", "clear", "code",
    "confirm", "convertstr", "copystr", "createguid", "database", "date",
    "date2dmy", "datetime", "decimal", "delchr", "dictionary", "dmy2date",
    "duration", "error", "evaluate", "format", "guid", "httpclient",
    "httpcontent", "httpheaders", "httprequestmessage", "httpresponsemessage",
    "incstr", "integer", "jsonarray", "jsonobject", "jsontoken", "jsonvalue",
    "label", "list", "lowercase", "maxstrlen", "message", "objecttype",
    "option", "padstr", "power", "rec", "record", "round", "strlen", "strpos",
    "strsubstno", "text", "time", "today", "uppercase", "variant", "xrec",
  ]);

  function highlightAl(code) {
    const tokenRe =
      /(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|('(?:''|[^'\n])*')|("(?:""|[^"\n])*")|(\b\d+(?:\.\d+)?[dDlL]?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;

    let out = "";
    let lastIndex = 0;
    let match;

    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, qIdent, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (qIdent) out += `<span class="tok-attr">${escapeHtml(qIdent)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        const low = ident.toLowerCase();
        if (AL_KEYWORDS.has(low)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (AL_BUILTINS.has(low)) out += `<span class="tok-bi">${escapeHtml(ident)}</span>`;
        else if (code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }

    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  const SQL_KEYWORDS = new Set([
    "SELECT", "FROM", "WHERE", "AND", "OR", "NOT", "IN", "IS", "NULL", "AS",
    "ORDER", "BY", "ASC", "DESC", "LIMIT", "OFFSET", "DISTINCT", "GROUP",
    "HAVING", "JOIN", "INNER", "LEFT", "RIGHT", "OUTER", "CROSS", "ON", "USING",
    "UNION", "ALL", "EXCEPT", "INTERSECT", "WITH", "RECURSIVE", "CASE", "WHEN",
    "THEN", "ELSE", "END", "LIKE", "GLOB", "BETWEEN", "EXISTS", "INSERT", "INTO",
    "VALUES", "UPDATE", "SET", "DELETE", "CREATE", "TABLE", "VIEW", "INDEX",
    "DROP", "ALTER", "ADD", "PRIMARY", "KEY", "FOREIGN", "REFERENCES", "UNIQUE",
    "CHECK", "DEFAULT", "AUTOINCREMENT", "IF", "OVER", "PARTITION", "ROWS",
    "INTEGER", "REAL", "TEXT", "BLOB", "NUMERIC", "REPLACE", "PRAGMA", "EXPLAIN",
  ]);

  const SQL_FUNCS = new Set([
    "COUNT", "SUM", "AVG", "MIN", "MAX", "ROUND", "COALESCE", "IFNULL", "NULLIF",
    "ABS", "LOWER", "UPPER", "LENGTH", "SUBSTR", "TRIM", "REPLACE", "INSTR",
    "CAST", "TYPEOF", "GROUP_CONCAT", "DATE", "TIME", "DATETIME", "STRFTIME",
    "ROW_NUMBER", "RANK", "DENSE_RANK", "LAG", "LEAD", "JSON_EXTRACT", "JSON_EACH",
  ]);

  function highlightSql(code) {
    const tokenRe =
      /(--[^\n]*|\/\*[\s\S]*?\*\/)|('(?:''|[^'])*'|"(?:""|[^"])*")|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_][A-Za-z0-9_]*\b)/g;
    let out = "";
    let lastIndex = 0;
    let match;
    while ((match = tokenRe.exec(code)) !== null) {
      if (match.index > lastIndex) out += escapeHtml(code.slice(lastIndex, match.index));
      const [full, comment, strLit, numLit, ident] = match;
      if (comment) out += `<span class="tok-com">${escapeHtml(comment)}</span>`;
      else if (strLit) out += `<span class="tok-str">${escapeHtml(strLit)}</span>`;
      else if (numLit) out += `<span class="tok-num">${escapeHtml(numLit)}</span>`;
      else if (ident) {
        const up = ident.toUpperCase();
        if (SQL_KEYWORDS.has(up)) out += `<span class="tok-kw">${escapeHtml(ident)}</span>`;
        else if (SQL_FUNCS.has(up) || code[tokenRe.lastIndex] === "(") out += `<span class="tok-fn">${escapeHtml(ident)}</span>`;
        else out += escapeHtml(ident);
      } else {
        out += escapeHtml(full);
      }
      lastIndex = tokenRe.lastIndex;
    }
    if (lastIndex < code.length) out += escapeHtml(code.slice(lastIndex));
    if (code.endsWith("\n") || code.length === 0) out += " ";
    return out;
  }

  function highlightCode(code, explicitSyntax) {
    const syntax = explicitSyntax || state.activeLangMeta?.syntax || state.activeLangId;
    if (syntax === "nocode") return escapeHtml(code);
    if (syntax === "xaml") return highlightXaml(code);
    if (syntax === "csharp") return highlightCSharp(code);
    if (syntax === "kotlin") return highlightKotlin(code);
    if (syntax === "vb") return highlightVb(code);
    if (syntax === "al") return highlightAl(code);
    if (syntax === "sql") return highlightSql(code);
    return highlightPython(code);
  }
  const BRACKET_OPEN_TO_CLOSE = { "(": ")", "[": "]", "{": "}" };
  const BRACKET_CLOSE_TO_OPEN = { ")": "(", "]": "[", "}": "{" };

  function buildIgnoredCharMask(code, syntax) {
    const n = code.length;
    const mask = new Uint8Array(n);
    let i = 0;
    while (i < n) {
      const ch = code[i];
      const next = i + 1 < n ? code[i + 1] : "";
      // Comentarios de bloque /* ... */ o <!-- ... -->
      if (syntax === "xaml" && code.startsWith("<!--", i)) {
        const end = code.indexOf("-->", i + 4);
        const stop = end === -1 ? n : end + 3;
        mask.fill(1, i, stop);
        i = stop;
        continue;
      }
      if ((syntax === "csharp" || syntax === "kotlin" || syntax === "al" || syntax === "sql") && ch === "/" && next === "*") {
        const end = code.indexOf("*/", i + 2);
        const stop = end === -1 ? n : end + 2;
        mask.fill(1, i, stop);
        i = stop;
        continue;
      }
      // Comentarios de línea
      if (
        ((syntax === "csharp" || syntax === "kotlin" || syntax === "al") && ch === "/" && next === "/") ||
        (syntax === "python" && ch === "#") ||
        (syntax === "sql" && ch === "-" && next === "-") ||
        (syntax === "vb" && ch === "'")
      ) {
        let stop = code.indexOf("\n", i);
        if (stop === -1) stop = n;
        mask.fill(1, i, stop);
        i = stop;
        continue;
      }
      // Cadenas con comillas dobles o simples
      if (ch === '"' || (ch === "'" && syntax !== "vb")) {
        const quote = ch;
        mask[i] = 1;
        i++;
        while (i < n) {
          mask[i] = 1;
          if (code[i] === "\\" && syntax !== "sql" && syntax !== "vb" && syntax !== "al" && i + 1 < n) {
            mask[i + 1] = 1;
            i += 2;
            continue;
          }
          if (code[i] === quote) {
            i++;
            break;
          }
          if (code[i] === "\n" && syntax !== "xaml") break;
          i++;
        }
        continue;
      }
      i++;
    }
    return mask;
  }

  function findMatchingBracket(code, cursorPos, syntax) {
    if (!code || cursorPos < 0 || cursorPos > code.length) return null;
    const isBracket = (c) => Boolean(BRACKET_OPEN_TO_CLOSE[c] || BRACKET_CLOSE_TO_OPEN[c]);
    let idx = -1;
    if (cursorPos < code.length && isBracket(code[cursorPos])) {
      idx = cursorPos;
    } else if (cursorPos > 0 && isBracket(code[cursorPos - 1])) {
      idx = cursorPos - 1;
    } else {
      return null;
    }
    const mask = buildIgnoredCharMask(code, syntax || "python");
    if (mask[idx]) return null;

    const ch = code[idx];
    if (BRACKET_OPEN_TO_CLOSE[ch]) {
      const target = BRACKET_OPEN_TO_CLOSE[ch];
      let depth = 0;
      for (let i = idx; i < code.length; i++) {
        if (mask[i]) continue;
        if (code[i] === ch) depth++;
        else if (code[i] === target) {
          depth--;
          if (depth === 0) return { a: idx, b: i, matched: true };
        }
      }
      return { a: idx, b: -1, matched: false };
    }
    const target = BRACKET_CLOSE_TO_OPEN[ch];
    let depth = 0;
    for (let i = idx; i >= 0; i--) {
      if (mask[i]) continue;
      if (code[i] === ch) depth++;
      else if (code[i] === target) {
        depth--;
        if (depth === 0) return { a: i, b: idx, matched: true };
      }
    }
    return { a: idx, b: -1, matched: false };
  }

  function applyBracketHighlightToHtml(html, posA, posB, isUnmatched) {
    const cls = isUnmatched ? "tok-bracket-unmatched" : "tok-bracket-match";
    const targets = new Set();
    if (posA >= 0) targets.add(posA);
    if (posB >= 0) targets.add(posB);
    if (!targets.size) return html;

    let out = "";
    let srcIdx = 0;
    let i = 0;
    const n = html.length;
    while (i < n) {
      const ch = html[i];
      if (ch === "<") {
        const end = html.indexOf(">", i);
        if (end === -1) {
          out += html.slice(i);
          break;
        }
        out += html.slice(i, end + 1);
        i = end + 1;
        continue;
      }
      let token;
      if (ch === "&") {
        const semi = html.indexOf(";", i);
        if (semi !== -1 && semi - i <= 8) {
          token = html.slice(i, semi + 1);
          i = semi + 1;
        } else {
          token = ch;
          i++;
        }
      } else {
        token = ch;
        i++;
      }
      if (targets.has(srcIdx)) {
        out += `<span class="${cls}">${token}</span>`;
      } else {
        out += token;
      }
      srcIdx++;
    }
    return out;
  }

  function createEditorController({ textarea, highlight, gutter, activeBar, cursorEl, getSyntax, onChange, onRun, onGrade, onFind }) {
    let errorLine = null;
    let lastBaseHtml = "";
    let lastBracketKey = "";

    function getActiveLine() {
      const pos = textarea.selectionStart || 0;
      return textarea.value.slice(0, pos).split("\n").length;
    }

    function updateCursorMeta() {
      if (!cursorEl) return;
      const val = textarea.value;
      const pos = textarea.selectionStart || 0;
      const before = val.slice(0, pos);
      const line = before.split("\n").length;
      const lastNl = before.lastIndexOf("\n");
      const col = pos - lastNl;
      const total = val.split("\n").length;
      cursorEl.textContent = `Ln ${line}, Col ${col} (${total} lín.)`;
    }

    function updateBracketHighlight(force = false) {
      const syn = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || state.activeLangId || "python";
      const hasCollapsedCaret = document.activeElement === textarea && textarea.selectionStart === textarea.selectionEnd;
      const match = hasCollapsedCaret
        ? findMatchingBracket(textarea.value, textarea.selectionStart || 0, syn)
        : null;
      const key = match ? `${match.a}:${match.b}:${match.matched ? 1 : 0}` : "";
      if (!force && key === lastBracketKey) return;
      lastBracketKey = key;
      highlight.innerHTML = match
        ? applyBracketHighlightToHtml(lastBaseHtml, match.a, match.b, !match.matched)
        : lastBaseHtml;
      highlight.scrollTop = textarea.scrollTop;
      highlight.scrollLeft = textarea.scrollLeft;
    }

    function updateActiveBar() {
      const line = getActiveLine();
      const lineHeightPx = state.fontSize * EDITOR_LINE_HEIGHT;
      const top = EDITOR_PAD_TOP + (line - 1) * lineHeightPx - textarea.scrollTop;
      activeBar.style.top = `${top}px`;
      activeBar.style.height = `${lineHeightPx}px`;

      const rows = gutter.children;
      for (let i = 0; i < rows.length; i++) {
        rows[i].classList.toggle("is-active", i + 1 === line);
        rows[i].classList.toggle("is-error", errorLine === i + 1);
      }
      updateCursorMeta();
      updateBracketHighlight();
    }

    function render() {
      const code = textarea.value;
      lastBaseHtml = highlightCode(code, getSyntax ? getSyntax() : undefined);
      lastBracketKey = "__dirty__";
      const count = code.split("\n").length;
      const active = getActiveLine();
      let html = "";
      for (let i = 1; i <= count; i++) {
        const cls = ["ln-row"];
        if (i === active) cls.push("is-active");
        if (i === errorLine) cls.push("is-error");
        html += `<div class="${cls.join(" ")}">${i}</div>`;
      }
      gutter.innerHTML = html;
      updateActiveBar();
      updateBracketHighlight(true);
    }

    function syncScroll() {
      highlight.scrollTop = textarea.scrollTop;
      highlight.scrollLeft = textarea.scrollLeft;
      gutter.scrollTop = textarea.scrollTop;
      updateActiveBar();
    }

    function setErrorLine(line) {
      errorLine = line || null;
      updateActiveBar();
    }

    function jumpToLine(lineNum) {
      if (!lineNum || lineNum < 1) return;
      const lines = textarea.value.split("\n");
      const target = Math.min(lineNum, lines.length);
      let pos = 0;
      for (let i = 0; i < target - 1; i++) pos += lines[i].length + 1;
      textarea.focus();
      textarea.selectionStart = pos;
      textarea.selectionEnd = pos + lines[target - 1].length;
      textarea.scrollTop = Math.max(0, (target - 3) * state.fontSize * EDITOR_LINE_HEIGHT);
      syncScroll();
    }

    // ------------------------------------------------------------------------
    // Autocompletado IDE flotante (todos los lenguajes + símbolos locales)
    // ------------------------------------------------------------------------
    const stageEl = textarea.parentElement;
    const acPopup = document.createElement("div");
    acPopup.className = "ac-popup";
    acPopup.hidden = true;
    acPopup.setAttribute("role", "listbox");
    acPopup.setAttribute("aria-label", "Sugerencias de autocompletado");
    const acList = document.createElement("div");
    acList.className = "ac-list";
    const acFoot = document.createElement("div");
    acFoot.className = "ac-foot";
    acFoot.innerHTML = "<span>Tab / Enter insertar · ↑↓ navegar</span><span>Ctrl+Espacio · Esc</span>";
    acPopup.append(acList, acFoot);
    if (stageEl) stageEl.appendChild(acPopup);

    const acState = { open: false, items: [], selected: 0, start: 0, end: 0, query: "" };
    const measureCanvas = document.createElement("canvas");
    const measureCtx = measureCanvas.getContext("2d");

    function closeAc() {
      if (!acState.open) return;
      acState.open = false;
      acState.items = [];
      acPopup.hidden = true;
    }

    function isInsideCommentOrString(lineBefore, syn) {
      if (syn === "python" && /#/.test(lineBefore.replace(/(["'])(?:\\.|[^\\])*?\1/g, ""))) return true;
      if (syn === "sql" && /--/.test(lineBefore.replace(/'(?:''|[^'])*'/g, ""))) return true;
      if ((syn === "csharp" || syn === "kotlin" || syn === "al") && /\/\//.test(lineBefore.replace(/(["'])(?:\\.|[^\\])*?\1/g, ""))) return true;
      if (syn === "vb" && /'/.test(lineBefore.replace(/"(?:""|[^"])*"/g, ""))) return true;
      const dq = (lineBefore.match(/(?<!\\)"/g) || []).length;
      if (dq % 2 === 1) return true;
      if (syn !== "vb") {
        const sq = (lineBefore.match(/(?<!\\)'/g) || []).length;
        if (sq % 2 === 1) return true;
      }
      return false;
    }

    function extractLocalSymbols(code, existingSet) {
      const locals = [];
      const seen = new Set(existingSet);
      const declRe = /\b(?:def|fun|function|sub|procedure|class|record|interface|table|object|val|var|const|dim)\s+([A-Za-z_][A-Za-z0-9_]*)/gi;
      let m;
      while ((m = declRe.exec(code)) !== null) {
        const name = m[1];
        const low = name.toLowerCase();
        if (name.length >= 2 && !seen.has(low)) {
          seen.add(low);
          locals.push({ label: name, kind: "var", insert: name, detail: "Definido aquí" });
        }
      }
      const xamlNameRe = /x:(?:Name|Key)\s*=\s*"([A-Za-z_][A-Za-z0-9_]*)"/g;
      while ((m = xamlNameRe.exec(code)) !== null) {
        const name = m[1];
        const low = name.toLowerCase();
        if (!seen.has(low)) {
          seen.add(low);
          locals.push({ label: name, kind: "prop", insert: name, detail: "Recurso / x:Name local" });
        }
      }
      const idRe = /\b([A-Za-z_][A-Za-z0-9_]{2,})\b/g;
      while ((m = idRe.exec(code)) !== null) {
        const name = m[1];
        const low = name.toLowerCase();
        if (!seen.has(low) && locals.length < 40) {
          seen.add(low);
          locals.push({ label: name, kind: "var", insert: name, detail: "En este archivo" });
        }
      }
      return locals;
    }

    function positionAcPopup() {
      if (!stageEl) return;
      const pos = textarea.selectionStart || 0;
      const before = textarea.value.slice(0, pos);
      const lines = before.split("\n");
      const lineIdx = lines.length - 1;
      const colText = lines[lineIdx] || "";
      const lineHeightPx = state.fontSize * EDITOR_LINE_HEIGHT;

      let charOffsetPx = colText.length * (state.fontSize * 0.6);
      if (measureCtx) {
        const cs = getComputedStyle(textarea);
        measureCtx.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
        charOffsetPx = measureCtx.measureText(colText).width;
      }

      const caretTop = EDITOR_PAD_TOP + lineIdx * lineHeightPx - textarea.scrollTop;
      const caretLeft = 14 + charOffsetPx - textarea.scrollLeft;

      const stageW = stageEl.clientWidth || 500;
      const stageH = stageEl.clientHeight || 320;
      const popW = Math.min(370, stageW - 16);
      const popH = acPopup.offsetHeight || 220;

      let top = caretTop + lineHeightPx + 4;
      if (top + popH > stageH - 6 && caretTop - popH - 4 > 4) {
        top = caretTop - popH - 4;
      }
      top = Math.max(6, Math.min(top, Math.max(6, stageH - popH - 6)));
      const left = Math.max(8, Math.min(caretLeft, Math.max(8, stageW - popW - 8)));

      acPopup.style.top = `${Math.round(top)}px`;
      acPopup.style.left = `${Math.round(left)}px`;
    }

    function highlightMatchLabel(label, query) {
      if (!query) return escapeHtml(label);
      const idx = label.toLowerCase().indexOf(query.toLowerCase());
      if (idx === -1) return escapeHtml(label);
      return (
        escapeHtml(label.slice(0, idx)) +
        `<mark>${escapeHtml(label.slice(idx, idx + query.length))}</mark>` +
        escapeHtml(label.slice(idx + query.length))
      );
    }

    function renderAcList() {
      acList.innerHTML = "";
      acState.items.forEach((item, idx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = `ac-item${idx === acState.selected ? " is-selected" : ""}`;
        btn.setAttribute("role", "option");
        btn.setAttribute("aria-selected", String(idx === acState.selected));
        btn.innerHTML = `<span class="ac-kind ac-kind-${escapeHtml(item.kind || "fn")}">${escapeHtml(item.kind || "fn")}</span><span class="ac-label">${highlightMatchLabel(item.label, acState.query)}</span><span class="ac-detail">${escapeHtml(item.detail || "")}</span>`;
        btn.addEventListener("mousedown", (e) => {
          e.preventDefault();
          acceptAcItem(idx);
        });
        acList.appendChild(btn);
      });
      const selEl = acList.children[acState.selected];
      if (selEl) selEl.scrollIntoView({ block: "nearest" });
    }

    function acceptAcItem(idx) {
      const item = acState.items[idx];
      if (!item) return;
      const val = textarea.value;
      const rawInsert = item.insert || item.label;
      const caretMark = rawInsert.indexOf("$0");
      const cleanInsert = caretMark === -1 ? rawInsert : rawInsert.replace("$0", "");

      let start = acState.start;
      let end = acState.end;

      // Si el cursor está en medio de una palabra (ej. pri|nt), absorber el resto del identificador
      while (end < val.length && /[A-Za-z0-9_]/.test(val[end])) {
        end += 1;
      }

      // Evitar duplicar prefijos ya escritos antes del token actual
      // (ej. <butt -> <Button, x:N -> x:Name, Mode=T -> Mode=TwoWay, ORDER B -> ORDER BY, data c -> data class)
      const beforeStart = val.slice(0, start);
      const beforeLow = beforeStart.toLowerCase();
      const insLow = cleanInsert.toLowerCase();
      const maxOverlap = Math.min(beforeStart.length, cleanInsert.length - 1);
      for (let len = maxOverlap; len >= 1; len--) {
        const pref = insLow.slice(0, len);
        if (beforeLow.endsWith(pref)) {
          const prevChar = beforeStart[beforeStart.length - len - 1] || "";
          const startsAtBoundary = !prevChar || /[\s([{,;<>'"=]/.test(prevChar);
          if (startsAtBoundary) {
            start -= len;
            break;
          }
        }
      }

      // Evitar duplicar cierre si el auto-cierre ya puso } o ] o > justo detrás del cursor
      const trailChar = cleanInsert[cleanInsert.length - 1];
      if (trailChar && "}>]".includes(trailChar) && val[end] === trailChar) {
        end += 1;
      }

      const newVal = val.slice(0, start) + cleanInsert + val.slice(end);
      const newPos = start + (caretMark === -1 ? cleanInsert.length : caretMark);

      textarea.value = newVal;
      textarea.focus();
      textarea.selectionStart = textarea.selectionEnd = newPos;
      closeAc();
      render();
      if (onChange) onChange(textarea.value);
    }

    function extractBalancedBlock(code, openBraceIdx) {
      let depth = 0;
      for (let i = openBraceIdx; i < code.length; i++) {
        const ch = code[i];
        if (ch === "{") depth++;
        else if (ch === "}") {
          depth--;
          if (depth === 0) return code.slice(openBraceIdx + 1, i);
        }
      }
      return code.slice(openBraceIdx + 1);
    }

    function extractBalancedParens(code, openParenIdx) {
      let depth = 0;
      for (let i = openParenIdx; i < code.length; i++) {
        const ch = code[i];
        if (ch === "(") depth++;
        else if (ch === ")") {
          depth--;
          if (depth === 0) return code.slice(openParenIdx + 1, i);
        }
      }
      return "";
    }

    function extractLocalTypeModel(code, syn) {
      const types = new Map(); // TypeName -> [{ label, kind, insert, detail, typeName }]
      const parents = new Map(); // ChildType -> ParentType
      const vars = new Map(); // varName -> TypeName
      const elemTypes = new Map(); // listVarName -> ElementType

      function addMember(typeName, member) {
        if (!typeName || !member || !member.label) return;
        if (!types.has(typeName)) types.set(typeName, []);
        const list = types.get(typeName);
        if (!list.some((m) => m.label === member.label && m.kind === member.kind)) {
          list.push(member);
        }
      }

      const cleanType = (raw) => {
        if (!raw) return "";
        return raw.trim().replace(/\?$/, "").split("<")[0].trim();
      };

      const extractGenericElem = (raw) => {
        if (!raw) return "";
        const m = raw.match(/(?:List|MutableList|Set|MutableSet|Sequence|Array|Iterable|IEnumerable|ObservableCollection|StateFlow|MutableStateFlow)\s*<\s*([A-Za-z_][A-Za-z0-9_]*)/);
        if (m) return m[1];
        const mVb = raw.match(/(?:List|IEnumerable)\s*\(\s*Of\s+([A-Za-z_][A-Za-z0-9_]*)/i);
        return mVb ? mVb[1] : "";
      };

      // 1) Clases, data class, sealed interface, object, enum class, record (Kotlin / C#)
      if (syn === "kotlin" || syn === "csharp") {
        const typeDeclRe = /(?:^|\s)(?:(?:public|private|internal|protected|open|abstract|sealed|data|inner|static|readonly|partial|enum)\s+)*(?:class|interface|object|record|struct)\s+([A-Za-z_][A-Za-z0-9_]*)/g;
        let m;
        while ((m = typeDeclRe.exec(code)) !== null) {
          const tName = m[1];
          if (!types.has(tName)) types.set(tName, []);
          let cursor = m.index + m[0].length;
          // Saltar genéricos <T> si hay
          while (cursor < code.length && /\s/.test(code[cursor])) cursor++;
          if (code[cursor] === "<") {
            const closeG = code.indexOf(">", cursor);
            if (closeG !== -1) cursor = closeG + 1;
          }
          while (cursor < code.length && /\s/.test(code[cursor])) cursor++;

          // Constructor primario (...) — Kotlin data class / C# record
          if (code[cursor] === "(") {
            const params = extractBalancedParens(code, cursor);
            cursor += params.length + 2;
            if (syn === "kotlin") {
              const ktPropRe = /\b(?:val|var)\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*([A-Za-z_][A-Za-z0-9_]*(?:<[^>]+>)?\??)/g;
              let pm;
              while ((pm = ktPropRe.exec(params)) !== null) {
                const pName = pm[1];
                const pType = cleanType(pm[2]);
                addMember(tName, {
                  label: pName,
                  kind: "prop",
                  insert: pName,
                  detail: `${pm[2].trim()} (propiedad de ${tName})`,
                  typeName: pType,
                });
              }
            } else {
              const csPropRe = /([A-Za-z_][A-Za-z0-9_<>?]*)\s+([A-Za-z_][A-Za-z0-9_]*)/g;
              let pm;
              while ((pm = csPropRe.exec(params)) !== null) {
                const pType = cleanType(pm[1]);
                const pName = pm[2];
                if (/^(in|out|ref|params)$/.test(pType)) continue;
                addMember(tName, {
                  label: pName,
                  kind: "prop",
                  insert: pName,
                  detail: `${pm[1].trim()} (propiedad de ${tName})`,
                  typeName: pType,
                });
              }
            }
          }

          // Herencia (: SuperClase) y detección exacta de cuerpo { ... } de ESTA clase
          const lineRestEnd = code.indexOf("\n", cursor);
          const sameLine = code.slice(cursor, lineRestEnd === -1 ? code.length : lineRestEnd);
          const inheritM = sameLine.match(/:\s*([A-Za-z_][A-Za-z0-9_]*)/);
          if (inheritM && inheritM[1] !== tName) {
            parents.set(tName, inheritM[1]);
          }
          // El cuerpo { solo pertenece a esta clase si está en la misma línea o justo tras la cabecera
          const braceInSameLine = sameLine.indexOf("{");
          const braceAbsIdx = braceInSameLine !== -1
            ? cursor + braceInSameLine
            : (lineRestEnd !== -1 && /^\s*\{/.test(code.slice(lineRestEnd + 1, lineRestEnd + 30))
                ? code.indexOf("{", lineRestEnd + 1)
                : -1);

          // Cuerpo { ... }
          if (braceAbsIdx !== -1) {
            const body = extractBalancedBlock(code, braceAbsIdx);
            if (syn === "kotlin") {
              // Propiedades val/var en cuerpo
              const bodyPropRe = /^\s*(?:override\s+|open\s+|private\s+|internal\s+)?(?:val|var)\s+([A-Za-z_][A-Za-z0-9_]*)(?:\s*:\s*([A-Za-z_][A-Za-z0-9_]*(?:<[^>]+>)?\??))?/gm;
              let bm;
              while ((bm = bodyPropRe.exec(body)) !== null) {
                const pName = bm[1];
                const rawT = (bm[2] || "").trim();
                addMember(tName, {
                  label: pName,
                  kind: "prop",
                  insert: pName,
                  detail: rawT ? `${rawT} (propiedad de ${tName})` : `Propiedad de ${tName}`,
                  typeName: cleanType(rawT),
                });
              }
              // Métodos fun en cuerpo
              const bodyFunRe = /^\s*(?:override\s+|open\s+|suspend\s+)?fun\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)/gm;
              while ((bm = bodyFunRe.exec(body)) !== null) {
                const fName = bm[1];
                const hasArgs = bm[2].trim().length > 0;
                addMember(tName, {
                  label: fName,
                  kind: "fn",
                  insert: hasArgs ? `${fName}($0)` : `${fName}()`,
                  detail: `Método de ${tName}`,
                  typeName: "",
                });
              }
              // Subtipos dentro de sealed interface / companion object
              const nestedTypeRe = /\b(?:data\s+)?(?:class|object)\s+([A-Za-z_][A-Za-z0-9_]*)/g;
              while ((bm = nestedTypeRe.exec(body)) !== null) {
                const subName = bm[1];
                addMember(tName, {
                  label: subName,
                  kind: "type",
                  insert: subName,
                  detail: `Variante de ${tName}`,
                  typeName: subName,
                });
              }
              // Constantes de enum class
              if (/\benum\s+class\b/.test(m[0])) {
                const enumVals = body.split(";")[0].split(",");
                for (const ev of enumVals) {
                  const em = ev.trim().match(/^([A-Za-z_][A-Za-z0-9_]*)/);
                  if (em) {
                    addMember(tName, {
                      label: em[1],
                      kind: "prop",
                      insert: em[1],
                      detail: `Valor de enum ${tName}`,
                      typeName: tName,
                    });
                  }
                }
              }
            } else {
              // C#: propiedades { get; set; } y métodos
              const csBodyPropRe = /^\s*(?:public|internal|protected)\s+(?:virtual\s+|override\s+|required\s+)?([A-Za-z_][A-Za-z0-9_<>?]*)\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?:\{|=>)/gm;
              let bm;
              while ((bm = csBodyPropRe.exec(body)) !== null) {
                addMember(tName, {
                  label: bm[2],
                  kind: "prop",
                  insert: bm[2],
                  detail: `${bm[1]} (propiedad de ${tName})`,
                  typeName: cleanType(bm[1]),
                });
              }
              const csBodyMetRe = /^\s*(?:public|internal|protected)\s+(?:static\s+|async\s+|virtual\s+|override\s+)?[A-Za-z_][A-Za-z0-9_<>?]*\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)/gm;
              while ((bm = csBodyMetRe.exec(body)) !== null) {
                const fName = bm[1];
                if (fName === tName) continue;
                const hasArgs = bm[2].trim().length > 0;
                addMember(tName, {
                  label: fName,
                  kind: "fn",
                  insert: hasArgs ? `${fName}($0)` : `${fName}()`,
                  detail: `Método de ${tName}`,
                  typeName: "",
                });
              }
            }
          }
        }
      } else if (syn === "python") {
        const pyClassRe = /^class\s+([A-Za-z_][A-Za-z0-9_]*)(?:\(([A-Za-z_][A-Za-z0-9_]*)\))?\s*:/gm;
        const classMatches = [...code.matchAll(pyClassRe)];
        for (let i = 0; i < classMatches.length; i++) {
          const cm = classMatches[i];
          const tName = cm[1];
          if (cm[2]) parents.set(tName, cm[2]);
          const startIdx = cm.index + cm[0].length;
          const endIdx = i + 1 < classMatches.length ? classMatches[i + 1].index : code.length;
          const body = code.slice(startIdx, endIdx);
          let bm;
          const selfAttrRe = /self\.([A-Za-z_][A-Za-z0-9_]*)\s*=/g;
          while ((bm = selfAttrRe.exec(body)) !== null) {
            addMember(tName, { label: bm[1], kind: "prop", insert: bm[1], detail: `Atributo de ${tName}`, typeName: "" });
          }
          const pyDefRe = /^\s+def\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)/gm;
          while ((bm = pyDefRe.exec(body)) !== null) {
            const fName = bm[1];
            if (fName.startsWith("__")) continue;
            const args = bm[2].split(",").map((s) => s.trim()).filter((s) => s && s !== "self");
            addMember(tName, {
              label: fName,
              kind: "fn",
              insert: args.length ? `${fName}($0)` : `${fName}()`,
              detail: `Método de ${tName}`,
              typeName: "",
            });
          }
        }
      } else if (syn === "vb") {
        const vbClassRe = /^\s*(?:Public\s+|Friend\s+)?Class\s+([A-Za-z_][A-Za-z0-9_]*)([\s\S]*?)^\s*End\s+Class/gim;
        let cm;
        while ((cm = vbClassRe.exec(code)) !== null) {
          const tName = cm[1];
          const body = cm[2];
          let bm;
          const vbPropRe = /^\s*(?:Public\s+|ReadOnly\s+|WriteOnly\s+)*Property\s+([A-Za-z_][A-Za-z0-9_]*)\s+As\s+([A-Za-z_][A-Za-z0-9_() ]*)/gim;
          while ((bm = vbPropRe.exec(body)) !== null) {
            addMember(tName, { label: bm[1], kind: "prop", insert: bm[1], detail: `${bm[2].trim()} (propiedad de ${tName})`, typeName: cleanType(bm[2]) });
          }
          const vbMetRe = /^\s*(?:Public\s+|Friend\s+)?(?:Function|Sub)\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)/gim;
          while ((bm = vbMetRe.exec(body)) !== null) {
            if (bm[1].toLowerCase() === "new") continue;
            const hasArgs = bm[2].trim().length > 0;
            addMember(tName, { label: bm[1], kind: "fn", insert: hasArgs ? `${bm[1]}($0)` : `${bm[1]}()`, detail: `Método de ${tName}`, typeName: "" });
          }
        }
      }

      // 2) Inferencia de tipos de variables y parámetros
      if (syn === "kotlin") {
        // Parámetros y declaraciones tipadas: nombre: Tipo o val nombre: Tipo
        const ktTypedRe = /\b([a-z_][A-Za-z0-9_]*)\s*:\s*([A-Z][A-Za-z0-9_]*(?:<[^>]+>)?\??)/g;
        let vm;
        while ((vm = ktTypedRe.exec(code)) !== null) {
          const vName = vm[1];
          const rawT = vm[2].trim();
          const baseT = cleanType(rawT);
          const elemT = extractGenericElem(rawT);
          if (elemT) elemTypes.set(vName, elemT);
          if (types.has(baseT)) vars.set(vName, baseT);
        }
        // Constructores / llamadas: val x = Alumno(...) o val xs = listOf(Pedido(...))
        const ktCtorRe = /\b(?:val|var)\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([A-Z][A-Za-z0-9_]*)\s*(?:\(|(?:\.[A-Za-z_][A-Za-z0-9_]*\s*\())/g;
        while ((vm = ktCtorRe.exec(code)) !== null) {
          if (types.has(vm[2])) vars.set(vm[1], vm[2]);
        }
        const ktListOfRe = /\b(?:val|var)\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(?:listOf|mutableListOf|setOf|mutableSetOf)\s*(?:<\s*([A-Z][A-Za-z0-9_]*)\s*>)?\s*\(\s*([A-Z][A-Za-z0-9_]*)?/g;
        while ((vm = ktListOfRe.exec(code)) !== null) {
          const et = vm[2] || vm[3] || "";
          if (et && types.has(et)) elemTypes.set(vm[1], et);
        }
        // Bucles for (item in lista)
        const ktForRe = /\bfor\s*\(\s*([A-Za-z_][A-Za-z0-9_]*)\s+in\s+([A-Za-z_][A-Za-z0-9_]*)\s*\)/g;
        while ((vm = ktForRe.exec(code)) !== null) {
          const et = elemTypes.get(vm[2]);
          if (et) vars.set(vm[1], et);
        }
      } else if (syn === "csharp") {
        const csTypedRe = /\b([A-Z][A-Za-z0-9_<>?]*)\s+([a-z_][A-Za-z0-9_]*)\b/g;
        let vm;
        while ((vm = csTypedRe.exec(code)) !== null) {
          const baseT = cleanType(vm[1]);
          const elemT = extractGenericElem(vm[1]);
          if (elemT) elemTypes.set(vm[2], elemT);
          if (types.has(baseT)) vars.set(vm[2], baseT);
        }
        const csNewRe = /\bvar\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*new\s+([A-Z][A-Za-z0-9_]*)\s*(?:\(|\{)/g;
        while ((vm = csNewRe.exec(code)) !== null) {
          if (types.has(vm[2])) vars.set(vm[1], vm[2]);
        }
      } else if (syn === "python") {
        const pyCtorRe = /\b([a-z_][A-Za-z0-9_]*)\s*=\s*([A-Z][A-Za-z0-9_]*)\s*\(/g;
        let vm;
        while ((vm = pyCtorRe.exec(code)) !== null) {
          if (types.has(vm[2])) vars.set(vm[1], vm[2]);
        }
        const pyAnnRe = /\b([a-z_][A-Za-z0-9_]*)\s*:\s*([A-Z][A-Za-z0-9_]*)/g;
        while ((vm = pyAnnRe.exec(code)) !== null) {
          if (types.has(vm[2])) vars.set(vm[1], vm[2]);
        }
      } else if (syn === "vb") {
        const vbDimRe = /\b(?:Dim|ByVal|ByRef)\s+([A-Za-z_][A-Za-z0-9_]*)\s+As\s+(?:New\s+)?([A-Za-z_][A-Za-z0-9_]*)/gi;
        let vm;
        while ((vm = vbDimRe.exec(code)) !== null) {
          if (types.has(vm[2])) vars.set(vm[1].toLowerCase(), vm[2]);
        }
      }

      function getAllMembersOfType(tName, visited = new Set()) {
        if (!tName || visited.has(tName)) return [];
        visited.add(tName);
        const own = types.get(tName) || [];
        const parent = parents.get(tName);
        if (!parent) return [...own];
        const inherited = getAllMembersOfType(parent, visited);
        const seen = new Set(own.map((m) => m.label));
        return [...own, ...inherited.filter((m) => !seen.has(m.label))];
      }

      return { types, parents, vars, elemTypes, getAllMembersOfType };
    }

    function resolveMemberSuggestions(code, pos, rawQuery, syn) {
      const model = extractLocalTypeModel(code, syn);
      if (model.types.size === 0) return [];
      const lastDotIdx = rawQuery.lastIndexOf(".");
      if (lastDotIdx === -1) return [];
      const chainRaw = rawQuery.slice(0, lastDotIdx).replace(/\?/g, "");
      const chain = chainRaw.split(".").filter(Boolean);
      if (!chain.length) return [];

      let curType = "";
      const head = chain[0];
      if (model.types.has(head)) {
        curType = head;
      } else if (model.vars.has(head)) {
        curType = model.vars.get(head);
      } else if (syn === "vb" && model.vars.has(head.toLowerCase())) {
        curType = model.vars.get(head.toLowerCase());
      } else if (syn === "kotlin" && head === "it") {
        // Detectar tipo del elemento dentro de lista.filter { it. } o similar
        const beforePos = code.slice(Math.max(0, pos - 400), pos);
        const lambdaM = beforePos.match(/([A-Za-z_][A-Za-z0-9_]*)\s*(?:\.[A-Za-z_][A-Za-z0-9_]*\s*(?:\([^)]*\))?\s*)*\.(?:filter|map|forEach|sortedBy|sortedByDescending|groupBy|sumOf|any|all|none|count|find|firstOrNull|mapNotNull|distinctBy|takeIf|let)\s*\{[^}]*$/);
        if (lambdaM && model.elemTypes.has(lambdaM[1])) {
          curType = model.elemTypes.get(lambdaM[1]);
        }
      }

      // Resolver propiedades encadenadas (ej. alumno.curso.profesor.)
      for (let i = 1; i < chain.length && curType; i++) {
        const seg = chain[i];
        const members = model.getAllMembersOfType(curType);
        const found = members.find((m) => m.label === seg || (syn === "vb" && m.label.toLowerCase() === seg.toLowerCase()));
        curType = found && found.typeName ? found.typeName : "";
      }

      if (curType && model.types.has(curType)) {
        return model.getAllMembersOfType(curType);
      }
      return [];
    }

    function updateAc(forceOpen = false) {
      const ext = window.TALLER_EXTRAS;
      if (!ext || !ext.completions) return;
      if (textarea.selectionStart !== textarea.selectionEnd) {
        closeAc();
        return;
      }
      const pos = textarea.selectionStart || 0;
      const val = textarea.value;
      const lineStart = val.lastIndexOf("\n", pos - 1) + 1;
      const lineBefore = val.slice(lineStart, pos);
      const syn = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || "python";

      if (!forceOpen && isInsideCommentOrString(lineBefore, syn)) {
        closeAc();
        return;
      }

      const TOP_LEVEL_ONLY_FNS = new Set([
        "print", "println", "open", "len", "range", "enumerate", "input", "isinstance", "type",
        "ord", "oct", "chr", "pow", "divmod", "hasattr", "getattr",
        "listof", "mutablelistof", "mapof", "mutablemapof", "setof", "mutablesetof",
        "emptylist", "emptymap", "emptyset", "linkedmapof", "arrayof", "sequenceof",
        "buildlist", "buildstring", "runblocking", "coroutinescope", "launch", "async",
        "delay", "withcontext", "require", "check", "repeat", "measuretimemillis",
        "column", "row", "box", "spacer", "scaffold", "text", "button", "icon", "image",
        "topappbar", "floatingactionbutton", "textfield", "outlinedtextfield",
        "lazycolumn", "lazyrow", "checkbox", "radiobutton", "switch", "slider",
        "navdisplay", "naventry", "remembernavbackstack", "entryprovider",
        "remember", "remembersaveable", "mutablestateof", "launchedeffect", "disposableeffect", "ondispose",
      ]);

      const tokRe = syn === "xaml" ? /[<{]?[A-Za-z_][A-Za-z0-9_.:=-]*$/ : /@?[A-Za-z_][A-Za-z0-9_.?]*$/;
      const tokMatch = lineBefore.match(tokRe);
      let rawQuery = tokMatch ? tokMatch[0] : "";
      // Soportar también encadenamiento tras ), ], }, " o ' (ej. nombre?.trim()?.isE o "hola".sp)
      const chainDotMatch = syn !== "xaml" ? lineBefore.match(/([)\]}"']\s*\??\.)([A-Za-z_][A-Za-z0-9_]*)?$/) : null;
      const chainedAfterExpr = Boolean(chainDotMatch);
      if (chainedAfterExpr) {
        rawQuery = "." + (chainDotMatch[2] || "");
      }
      const hasDot = rawQuery.includes(".");
      const lastDotIdx = rawQuery.lastIndexOf(".");
      const memberQuery = hasDot ? rawQuery.slice(lastDotIdx + 1) : rawQuery;

      if (!forceOpen && rawQuery.length < 1) {
        closeAc();
        return;
      }

      const rawBase = ext.completions[syn] || ext.completions.python || [];
      const baseByKey = new Map();
      const baseList = [];
      for (const item of rawBase) {
        const k = item.label.toLowerCase();
        if (!baseByKey.has(k)) {
          const copy = { ...item };
          baseByKey.set(k, copy);
          baseList.push(copy);
        } else if (item.member) {
          baseByKey.get(k).member = true;
        }
      }
      const baseSeen = new Set(baseByKey.keys());
      const locals = extractLocalSymbols(val, baseSeen).filter((x) => x.label.toLowerCase() !== rawQuery.toLowerCase());
      const pool = [...baseList, ...locals];

      const qFull = rawQuery.toLowerCase();
      const qMem = memberQuery.toLowerCase();
      const prefixMatches = [];
      const memberMatches = [];
      const subMatches = [];
      let replaceMemberOnly = false;

      // 1) Coincidencia directa sobre el token completo (ej. Console.W, json.l, open)
      for (const item of pool) {
        const lLow = item.label.toLowerCase();
        if (!qFull) {
          prefixMatches.push(item);
        } else if (lLow.startsWith(qFull)) {
          if (lLow !== qFull || forceOpen) prefixMatches.push(item);
        } else if (!hasDot && lLow.includes("." + qFull)) {
          memberMatches.push(item);
        } else if (!hasDot && qFull.length >= 2 && lLow.includes(qFull)) {
          subMatches.push(item);
        }
      }

      let matches = [...prefixMatches, ...memberMatches, ...subMatches];

      // 2) Si escribió "variable." o "variable.cur" o "expr().isE", sugerir primero propiedades/métodos
      if (hasDot && matches.length === 0) {
        replaceMemberOnly = true;
        const typeMembers = chainedAfterExpr ? [] : resolveMemberSuggestions(val, pos, rawQuery, syn);
        const typePrefix = [];
        const typeSub = [];
        const seenMember = new Set();
        for (const item of typeMembers) {
          const lLow = item.label.toLowerCase();
          if (seenMember.has(lLow)) continue;
          if (!qMem || lLow.startsWith(qMem)) {
            if (lLow !== qMem || forceOpen) {
              seenMember.add(lLow);
              typePrefix.push(item);
            }
          } else if (qMem.length >= 2 && lLow.includes(qMem)) {
            seenMember.add(lLow);
            typeSub.push(item);
          }
        }

        const prioDotPrefix = [];
        const dotPrefix = [];
        const prioDotSub = [];
        const dotSub = [];
        for (const item of baseList) {
          if (item.kind !== "fn" && item.kind !== "prop") continue;
          if (item.label.includes(".")) continue;
          const lLow = item.label.toLowerCase();
          if (seenMember.has(lLow)) continue;
          if (TOP_LEVEL_ONLY_FNS.has(lLow) && !item.member) continue;
          const isPrio = Boolean(item.member || item.kind === "prop");
          if (!qMem || lLow.startsWith(qMem)) {
            if (lLow !== qMem || forceOpen) {
              (isPrio ? prioDotPrefix : dotPrefix).push(item);
            }
          } else if (qMem.length >= 2 && lLow.includes(qMem)) {
            (isPrio ? prioDotSub : dotSub).push(item);
          }
        }
        matches = [...typePrefix, ...typeSub, ...prioDotPrefix, ...dotPrefix, ...prioDotSub, ...dotSub];
      }

      matches = matches.slice(0, 18);
      if (!matches.length) {
        closeAc();
        return;
      }

      acState.open = true;
      acState.items = matches;
      acState.selected = 0;
      acState.query = replaceMemberOnly ? memberQuery : rawQuery;
      acState.start = pos - (replaceMemberOnly ? memberQuery.length : rawQuery.length);
      acState.end = pos;
      acPopup.hidden = false;
      renderAcList();
      positionAcPopup();
    }

    textarea.addEventListener("input", () => {
      if (errorLine !== null) errorLine = null;
      render();
      updateAc(false);
      if (onChange) onChange(textarea.value);
    });

    textarea.addEventListener("scroll", () => {
      syncScroll();
      closeAc();
    });
    textarea.addEventListener("blur", () => {
      closeAc();
      updateBracketHighlight();
    });
    textarea.addEventListener("select", () => {
      updateBracketHighlight();
    });
    textarea.addEventListener("click", () => {
      closeAc();
      updateActiveBar();
    });
    textarea.addEventListener("keyup", (e) => {
      if (["ArrowLeft", "ArrowRight", "Home", "End", "PageUp", "PageDown"].includes(e.key)) {
        closeAc();
        updateActiveBar();
      } else if (!acState.open && ["ArrowUp", "ArrowDown"].includes(e.key)) {
        updateActiveBar();
      }
    });

    textarea.addEventListener("keydown", (e) => {
      // Ctrl + Espacio : abrir autocompletado manualmente
      if ((e.ctrlKey || e.metaKey) && (e.code === "Space" || e.key === " ")) {
        e.preventDefault();
        updateAc(true);
        return;
      }

      // Navegación del menú de autocompletado cuando está abierto
      if (acState.open) {
        if (e.key === "ArrowDown") {
          e.preventDefault();
          acState.selected = (acState.selected + 1) % acState.items.length;
          renderAcList();
          return;
        }
        if (e.key === "ArrowUp") {
          e.preventDefault();
          acState.selected = (acState.selected - 1 + acState.items.length) % acState.items.length;
          renderAcList();
          return;
        }
        if (e.key === "Tab" || (e.key === "Enter" && !e.ctrlKey && !e.metaKey && !e.shiftKey)) {
          e.preventDefault();
          acceptAcItem(acState.selected);
          return;
        }
        if (e.key === "Escape") {
          e.preventDefault();
          closeAc();
          return;
        }
      }

      // Shift + Alt + F : formatear código
      if (e.shiftKey && e.altKey && e.key.toLowerCase() === "f") {
        e.preventDefault();
        const syn = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || "python";
        const formatted = formatCodeBySyntax(textarea.value, syn);
        if (formatted !== textarea.value) {
          textarea.value = formatted;
          closeAc();
          render();
          if (onChange) onChange(textarea.value);
          showToast("Código formateado");
        }
        return;
      }

      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        if (e.shiftKey && onGrade) onGrade();
        else if (onRun) onRun();
        return;
      }

      // Ctrl + H : abrir buscar y reemplazar
      if ((e.ctrlKey || e.metaKey) && !e.shiftKey && e.key.toLowerCase() === "h" && onFind) {
        e.preventDefault();
        onFind();
        return;
      }

      // Auto-cierre inteligente de pares: () [] {} "" ''
      const synNow = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || "python";
      const pairs = { "(": ")", "[": "]", "{": "}", '"': '"', "'": "'" };
      if (!e.ctrlKey && !e.metaKey && !e.altKey && pairs[e.key] && !(e.key === "'" && synNow === "vb")) {
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        const val = textarea.value;
        const close = pairs[e.key];
        if (start !== end) {
          e.preventDefault();
          const sel = val.slice(start, end);
          textarea.value = val.slice(0, start) + e.key + sel + close + val.slice(end);
          textarea.selectionStart = start + 1;
          textarea.selectionEnd = end + 1;
          render();
          if (onChange) onChange(textarea.value);
          return;
        }
        const nextCh = val[start] || "";
        if ((e.key === '"' || e.key === "'") && nextCh === e.key) {
          e.preventDefault();
          textarea.selectionStart = textarea.selectionEnd = start + 1;
          updateActiveBar();
          return;
        }
        if (nextCh === "" || /[\s)\]}.,;:]/.test(nextCh)) {
          const prevCh = start > 0 ? val[start - 1] : "";
          if ((e.key === '"' || e.key === "'") && /[A-Za-z0-9_]/.test(prevCh)) {
            // No auto-cerrar en apóstrofos dentro de palabras
          } else {
            e.preventDefault();
            textarea.value = val.slice(0, start) + e.key + close + val.slice(end);
            textarea.selectionStart = textarea.selectionEnd = start + 1;
            render();
            if (onChange) onChange(textarea.value);
            return;
          }
        }
      }
      if (!e.ctrlKey && !e.metaKey && !e.altKey && [")", "]", "}"].includes(e.key)) {
        const pos = textarea.selectionStart;
        if (pos === textarea.selectionEnd && textarea.value[pos] === e.key) {
          e.preventDefault();
          textarea.selectionStart = textarea.selectionEnd = pos + 1;
          updateActiveBar();
          return;
        }
      }
      if (e.key === "Backspace" && textarea.selectionStart === textarea.selectionEnd && textarea.selectionStart > 0) {
        const pos = textarea.selectionStart;
        const val = textarea.value;
        if (pairs[val[pos - 1]] && pairs[val[pos - 1]] === val[pos]) {
          e.preventDefault();
          textarea.value = val.slice(0, pos - 1) + val.slice(pos + 1);
          textarea.selectionStart = textarea.selectionEnd = pos - 1;
          render();
          if (onChange) onChange(textarea.value);
          return;
        }
      }

      // Ctrl + / : comentar o descomentar línea(s) según lenguaje
      if ((e.ctrlKey || e.metaKey) && (e.key === "/" || e.code === "Slash" || e.code === "NumpadDivide")) {
        e.preventDefault();
        const syn = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || "python";
        const val = textarea.value;
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        const lineStart = val.lastIndexOf("\n", start - 1) + 1;
        const endNl = val.indexOf("\n", end);
        const lineEnd = endNl === -1 ? val.length : endNl;
        const block = val.slice(lineStart, lineEnd).split("\n");
        let updated;
        if (syn === "xaml") {
          const allCom = block.every((l) => !l.trim() || /^\s*<!--.*-->\s*$/.test(l));
          updated = block.map((l) => {
            if (!l.trim()) return l;
            if (allCom) return l.replace(/^(\s*)<!--\s?(.*?)\s?-->(\s*)$/, "$1$2$3");
            return l.replace(/^(\s*)(.*)$/, "$1<!-- $2 -->");
          });
        } else {
          const prefix = syn === "python" ? "#" : syn === "vb" ? "'" : syn === "sql" ? "--" : "//";
          const escP = prefix.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
          const reHas = new RegExp(`^\\s*${escP}`);
          const reRem = new RegExp(`^(\\s*)${escP} ?`);
          const allCom = block.every((l) => !l.trim() || reHas.test(l));
          updated = block.map((l) => {
            if (!l.trim()) return l;
            return allCom ? l.replace(reRem, "$1") : l.replace(/^(\s*)/, `$1${prefix} `);
          });
        }
        const rep = updated.join("\n");
        textarea.value = val.slice(0, lineStart) + rep + val.slice(lineEnd);
        textarea.selectionStart = lineStart;
        textarea.selectionEnd = lineStart + rep.length;
        render();
        if (onChange) onChange(textarea.value);
        return;
      }

      // Ctrl + D : duplicar línea actual
      if ((e.ctrlKey || e.metaKey) && !e.shiftKey && e.key.toLowerCase() === "d") {
        e.preventDefault();
        const val = textarea.value;
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        const ls = val.lastIndexOf("\n", start - 1) + 1;
        const nl = val.indexOf("\n", end);
        const le = nl === -1 ? val.length : nl;
        const chunk = val.slice(ls, le);
        textarea.value = val.slice(0, le) + "\n" + chunk + val.slice(le);
        textarea.selectionStart = start + chunk.length + 1;
        textarea.selectionEnd = end + chunk.length + 1;
        render();
        if (onChange) onChange(textarea.value);
        return;
      }

      // Alt + ArrowUp / ArrowDown : mover línea actual
      if (e.altKey && !e.ctrlKey && !e.metaKey && (e.key === "ArrowUp" || e.key === "ArrowDown")) {
        e.preventDefault();
        const val = textarea.value;
        const pos = textarea.selectionStart;
        const lines = val.split("\n");
        const curIdx = val.slice(0, pos).split("\n").length - 1;
        const targetIdx = e.key === "ArrowUp" ? curIdx - 1 : curIdx + 1;
        if (targetIdx < 0 || targetIdx >= lines.length) return;
        const col = pos - (val.lastIndexOf("\n", pos - 1) + 1);
        const tmpLine = lines[curIdx];
        lines[curIdx] = lines[targetIdx];
        lines[targetIdx] = tmpLine;
        const nextVal = lines.join("\n");
        let newStart = 0;
        for (let i = 0; i < targetIdx; i++) newStart += lines[i].length + 1;
        const newPos = newStart + Math.min(col, lines[targetIdx].length);
        textarea.value = nextVal;
        textarea.selectionStart = textarea.selectionEnd = newPos;
        render();
        if (onChange) onChange(textarea.value);
        return;
      }

      if (e.key === "Tab") {
        e.preventDefault();
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        const val = textarea.value;
        if (e.shiftKey) {
          const lineStart = val.lastIndexOf("\n", start - 1) + 1;
          const m = val.slice(lineStart, lineStart + 4).match(/^ {1,4}/);
          if (m) {
            const rem = m[0].length;
            textarea.value = val.slice(0, lineStart) + val.slice(lineStart + rem);
            textarea.selectionStart = Math.max(lineStart, start - rem);
            textarea.selectionEnd = Math.max(lineStart, end - rem);
            render();
            if (onChange) onChange(textarea.value);
          }
        } else {
          textarea.value = val.slice(0, start) + "    " + val.slice(end);
          textarea.selectionStart = textarea.selectionEnd = start + 4;
          render();
          if (onChange) onChange(textarea.value);
        }
        return;
      }

      if (e.key === "Enter") {
        const start = textarea.selectionStart;
        const val = textarea.value;
        const lineStart = val.lastIndexOf("\n", start - 1) + 1;
        const curLine = val.slice(lineStart, start);
        const indentMatch = curLine.match(/^ */);
        let indent = indentMatch ? indentMatch[0] : "";
        if (curLine.trimEnd().endsWith(":") || curLine.trimEnd().endsWith("{")) indent += "    ";
        if (indent.length > 0) {
          e.preventDefault();
          const end = textarea.selectionEnd;
          textarea.value = val.slice(0, start) + "\n" + indent + val.slice(end);
          textarea.selectionStart = textarea.selectionEnd = start + 1 + indent.length;
          render();
          if (onChange) onChange(textarea.value);
        }
      }
    });

    return { render, syncScroll, setErrorLine, jumpToLine, updateActiveBar };
  }

  let lessonEditorCtrl;
  let pgEditorCtrl;

  // ==========================================================================
  // Vistas y progreso global
  // ==========================================================================
  function setView(viewName, updateHash = true) {
    state.view = viewName;
    el.viewCatalog.hidden = viewName !== "catalog";
    el.viewHome.hidden = viewName !== "home";
    el.viewLesson.hidden = viewName !== "lesson";
    el.viewPlayground.hidden = viewName !== "playground";
    el.menuToggle.style.visibility = viewName === "lesson" ? "visible" : "hidden";

    for (const tab of el.viewTabs) {
      tab.classList.toggle("is-active", tab.dataset.view === viewName);
    }

    if (updateHash) {
      const hashMap = {
        catalog: "#lenguajes",
        home: "#inicio",
        lesson: "#taller",
        playground: "#laboratorio",
      };
      const nextHash = hashMap[viewName] || "#inicio";
      if (window.location.hash !== nextHash) {
        history.replaceState(null, "", nextHash);
      }
    }

    if (viewName === "catalog") {
      renderCatalogView();
      window.scrollTo({ top: 0 });
    } else if (viewName === "home") {
      renderHome();
      window.scrollTo({ top: 0 });
    } else if (viewName === "lesson") {
      lessonEditorCtrl.render();
      lessonEditorCtrl.syncScroll();
    } else if (viewName === "playground") {
      pgEditorCtrl.render();
      pgEditorCtrl.syncScroll();
    }
  }

  function nextRecommendedLesson() {
    return state.lessons.find((l) => !isLessonDone(l.id)) || state.lessons[0];
  }

  function updateGlobalProgress() {
    const total = state.lessons.length || 20;
    const done = state.lessons.filter((l) => isLessonDone(l.id)).length;
    el.progressLabel.textContent = `${done} / ${total}`;
    el.progressFill.style.width = `${Math.round((done / total) * 100)}%`;
  }

  // ==========================================================================
  // VISTA 1: PORTADA DEL CURSO ACTIVO
  // ==========================================================================
  function renderHeroDemoCode() {
    const lines = state.demoCode.split("\n");
    el.heroDemoFilename.textContent = state.demoFilename;
    el.heroDemoGutter.textContent = lines.map((_, i) => i + 1).join("\n");
    el.heroPreviewCode.innerHTML = highlightCode(state.demoCode);
  }

  async function runHeroDemo() {
    if (state.busyHeroDemo) return;
    state.busyHeroDemo = true;
    el.heroRunDemoBtn.disabled = true;
    el.heroDemoStatus.textContent = "Ejecutando...";
    el.heroDemoStatus.classList.remove("is-ok");

    try {
      const resp = await fetch("/api/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          language: state.activeLangId,
          lesson_id: "__sandbox__",
          code: state.demoCode,
        }),
      });
      const res = await resp.json();
      if (res.preview_image && el.heroDemoPreviewWrap && el.heroDemoPreviewImg) {
        el.heroDemoPreviewImg.src = res.preview_image;
        el.heroDemoPreviewWrap.hidden = false;
        el.heroDemoOutput.hidden = true;
      } else {
        if (el.heroDemoPreviewWrap) el.heroDemoPreviewWrap.hidden = true;
        el.heroDemoOutput.hidden = false;
        el.heroDemoOutput.textContent = (res.stdout || "").trim() || "(sin salida)";
        el.heroDemoOutput.classList.add("is-live");
      }
      el.heroDemoStatus.textContent = `OK (${res.duration_ms} ms)`;
      el.heroDemoStatus.classList.add("is-ok");
    } catch (err) {
      el.heroDemoOutput.textContent = `No se pudo ejecutar: ${err.message}`;
      el.heroDemoStatus.textContent = "Sin conexión";
    } finally {
      state.busyHeroDemo = false;
      el.heroRunDemoBtn.disabled = false;
    }
  }

  function renderHome() {
    renderHeroDemoCode();

    const prog = langProg();
    const total = state.lessons.length;
    const done = state.lessons.filter((l) => isLessonDone(l.id)).length;
    const pct = total ? Math.round((done / total) * 100) : 0;

    el.heroRingFill.style.strokeDasharray = String(RING_CIRCUMFERENCE);
    el.heroRingFill.style.strokeDashoffset = String(RING_CIRCUMFERENCE * (1 - pct / 100));
    el.heroPercent.textContent = `${pct}%`;

    if (done === 0) el.stripSubtitle.textContent = "Listo para empezar";
    else if (done === total) el.stripSubtitle.textContent = "Curso completado";
    else if (pct >= 50) el.stripSubtitle.textContent = "Más de la mitad superado";
    else el.stripSubtitle.textContent = "Buen ritmo de práctica";

    const quizzesCorrect = state.lessons.filter(
      (l) => l.quiz && prog.quizzesDone[l.id] === l.quiz.answer
    ).length;
    const remainingMin = state.lessons
      .filter((l) => !isLessonDone(l.id))
      .reduce((acc, l) => acc + parseMinutes(l.duration), 0);

    el.statCompleted.textContent = `${done}/${total}`;
    el.statQuizzes.textContent = `${quizzesCorrect}/${total}`;
    el.statRemaining.textContent = remainingMin > 0 ? `${remainingMin} min` : "0 min";
    const days = Math.max(1, state.activeDays.length);
    el.statStreak.textContent = days === 1 ? "1 día" : `${days} días`;

    const next = nextRecommendedLesson();
    if (next) {
      if (done === 0) el.heroContinueLabel.textContent = `Empezar lección ${next.index}`;
      else if (done === total) el.heroContinueLabel.textContent = "Repasar desde el principio";
      else el.heroContinueLabel.textContent = `Continuar lección ${next.index}`;

      el.nextUpTitle.textContent = `${next.index}. ${next.title}`;
      el.nextUpDuration.textContent = `${next.level}, ${next.duration}`;
      el.nextUpSummary.textContent = next.summary;
    }

    renderRoadmapGrid();
  }

  function renderRoadmapGrid() {
    const q = state.homeSearch.trim().toLowerCase();
    const filter = state.homeFilter;
    const prog = langProg();

    const savedCount = (prog.bookmarks || []).filter((id) => state.lessons.some((l) => l.id === id)).length;
    if (el.filterStarredPill) {
      el.filterStarredPill.textContent = savedCount > 0 ? `Guardadas (${savedCount})` : "Guardadas";
    }

    const matchesFilter = (lesson) => {
      const done = isLessonDone(lesson.id);
      if (filter === "done" && !done) return false;
      if (filter === "pending" && done) return false;
      if (filter === "starred" && !isLessonStarred(lesson.id)) return false;
      if (["Básico", "Intermedio", "Práctico", "Proyecto"].includes(filter) && lesson.level !== filter) {
        return false;
      }
      if (q) {
        const hay = `${lesson.title} ${lesson.summary} ${lesson.module} ${lesson.task}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    };

    el.modulesGrid.innerHTML = "";
    let visibleCount = 0;

    for (const mod of state.modules) {
      const modLessons = state.lessons.filter((l) => l.module === mod.name);
      const filtered = modLessons.filter(matchesFilter);
      if (filtered.length === 0) continue;

      visibleCount += filtered.length;
      const doneCount = modLessons.filter((l) => isLessonDone(l.id)).length;
      const modPct = modLessons.length ? Math.round((doneCount / modLessons.length) * 100) : 0;
      const iconSvg = MODULE_ICONS[mod.name] || MODULE_ICONS["Fundamentos"];

      const card = document.createElement("section");
      card.className = "module-section";
      card.dataset.accent = mod.accent;

      const head = document.createElement("div");
      head.className = "module-section-head";
      head.innerHTML = `
        <div class="module-head-row">
          <span class="module-icon-badge" aria-hidden="true">${iconSvg}</span>
          <div class="module-head-copy">
            <div class="module-section-top">
              <h3 class="module-section-name">${escapeHtml(mod.name)}</h3>
              <span class="module-section-progress">${doneCount}/${modLessons.length}</span>
            </div>
            <p class="module-section-desc">${escapeHtml(mod.description)}</p>
          </div>
        </div>
        <div class="module-bar-track"><div class="module-bar-fill" style="width:${modPct}%"></div></div>
      `;

      const list = document.createElement("div");
      list.className = "module-lesson-list";

      for (const lesson of filtered) {
        const isDone = isLessonDone(lesson.id);
        const isStarted =
          !isDone &&
          prog.savedCode[lesson.id] !== undefined &&
          prog.savedCode[lesson.id] !== lesson.starter_code;

        const row = document.createElement("button");
        row.type = "button";
        row.className = "map-lesson-row";

        const step = document.createElement("span");
        step.className = "map-step";
        step.textContent = String(lesson.index).padStart(2, "0");

        const main = document.createElement("div");
        main.className = "map-lesson-main";
        const title = document.createElement("span");
        title.className = "map-lesson-title";
        title.textContent = lesson.title;
        if (isLessonStarred(lesson.id)) {
          const st = document.createElement("span");
          st.className = "star-mini";
          st.textContent = "★";
          st.title = "Guardada para repasar";
          title.appendChild(st);
        }
        const meta = document.createElement("div");
        meta.className = "map-lesson-meta";

        const levelSpan = document.createElement("span");
        levelSpan.className = "meta-chip";
        levelSpan.textContent = lesson.level;

        const durSpan = document.createElement("span");
        durSpan.textContent = lesson.duration;

        meta.append(levelSpan, durSpan);
        if (state.activeLangId === "al" && lesson.has_preview) {
          const ptag = document.createElement("span");
          ptag.className = "meta-chip meta-chip-feature";
          ptag.textContent = "Page visual";
          meta.appendChild(ptag);
        }
        if (lesson.has_sqlite) {
          const stag = document.createElement("span");
          stag.className = "meta-chip meta-chip-feature";
          stag.textContent = "SQLite real";
          meta.appendChild(stag);
        } else if (lesson.kind === "xaml") {
          const xtag = document.createElement("span");
          xtag.className = "meta-chip meta-chip-feature";
          xtag.textContent = "XAML en vivo";
          meta.appendChild(xtag);
        } else if (lesson.kind === "csharp" && state.activeLangId === "wpf") {
          const ctag = document.createElement("span");
          ctag.className = "meta-chip meta-chip-feature";
          ctag.textContent = "C# MVVM";
          meta.appendChild(ctag);
        } else if (state.activeLangId === "kotlin" && (lesson.id === "kt-12-corrutinas-suspend" || lesson.id === "kt-14-proyecto-final")) {
          const ktag = document.createElement("span");
          ktag.className = "meta-chip meta-chip-feature";
          ktag.textContent = "Corrutinas";
          meta.appendChild(ktag);
        } else if (Object.keys(lesson.sandbox_files || {}).length > 0) {
          const ftag = document.createElement("span");
          ftag.className = "meta-chip meta-chip-feature";
          ftag.textContent = "Archivos reales";
          meta.appendChild(ftag);
        }
        if ((lesson.api_endpoints || []).length > 0) {
          const atag = document.createElement("span");
          atag.className = "meta-chip meta-chip-feature";
          atag.textContent = "API local";
          meta.appendChild(atag);
        }
        main.append(title, meta);

        const icon = document.createElement("span");
        icon.className = `map-status-icon ${isDone ? "is-done" : isStarted ? "is-started" : ""}`;
        if (isDone) {
          icon.innerHTML =
            '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" aria-label="Completada"><path d="M3.2 8.4l3.1 3.1L12.8 4.8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
        } else if (isStarted) {
          icon.innerHTML =
            '<svg width="8" height="8" viewBox="0 0 8 8" fill="currentColor" aria-label="En curso"><circle cx="4" cy="4" r="3.5"/></svg>';
        } else {
          icon.innerHTML =
            '<svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M6 3.5L10.5 8 6 12.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
        }

        row.append(step, main, icon);
        row.addEventListener("click", () => {
          selectLesson(lesson.id);
          setView("lesson");
        });
        list.appendChild(row);
      }

      card.append(head, list);
      el.modulesGrid.appendChild(card);
    }

    if (visibleCount === 0) {
      const empty = document.createElement("div");
      empty.className = "empty-roadmap";
      empty.textContent = "Ninguna lección coincide con ese filtro o búsqueda. Prueba a seleccionar «Todas».";
      el.modulesGrid.appendChild(empty);
    }

    el.roadmapCount.textContent =
      visibleCount === state.lessons.length
        ? `${state.lessons.length} lecciones en ${state.modules.length} módulos progresivos`
        : `Mostrando ${visibleCount} de ${state.lessons.length} lecciones`;
  }

  // ==========================================================================
  // VISTA 2: SIDEBAR Y LECCIÓN ACTUAL
  // ==========================================================================
  function currentLesson() {
    const cid = langProg().currentId;
    return state.lessons.find((l) => l.id === cid) || state.lessons[0];
  }

  function currentIndex() {
    const cid = langProg().currentId;
    return state.lessons.findIndex((l) => l.id === cid);
  }

  function renderSidebar() {
    el.curriculumNav.innerHTML = "";
    const q = state.sidebarSearch.trim().toLowerCase();
    const activeId = langProg().currentId;

    for (const mod of state.modules) {
      const modLessons = state.lessons.filter((l) => l.module === mod.name);
      const visible = q
        ? modLessons.filter((l) => `${l.index} ${l.title} ${l.module}`.toLowerCase().includes(q))
        : modLessons;
      if (visible.length === 0) continue;

      const doneCount = modLessons.filter((l) => isLessonDone(l.id)).length;
      const section = document.createElement("div");
      section.className = "module-group";
      section.dataset.accent = mod.accent;

      const hrow = document.createElement("div");
      hrow.className = "module-heading-row";
      hrow.innerHTML = `
        <h3 class="module-heading"><span class="module-dot"></span>${escapeHtml(mod.name)}</h3>
        <span class="module-count">${doneCount}/${modLessons.length}</span>
      `;
      section.appendChild(hrow);

      for (const lesson of visible) {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "lesson-nav-item";
        if (lesson.id === activeId) btn.classList.add("is-active");

        const num = document.createElement("span");
        num.className = "nav-num";
        num.textContent = String(lesson.index).padStart(2, "0");

        const title = document.createElement("span");
        title.textContent = lesson.title;
        if (isLessonStarred(lesson.id)) {
          const st = document.createElement("span");
          st.className = "star-mini";
          st.textContent = "★";
          st.setAttribute("aria-label", "Guardada");
          title.appendChild(st);
        }

        const check = document.createElement("span");
        check.className = "nav-check";
        if (isLessonDone(lesson.id)) {
          check.innerHTML =
            '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-label="Completada"><path d="M3.5 8.5L6.5 11.5L12.5 4.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
        }

        btn.append(num, title, check);
        btn.addEventListener("click", () => {
          selectLesson(lesson.id);
          closeMobileSidebar();
        });
        section.appendChild(btn);
      }
      el.curriculumNav.appendChild(section);
    }
  }

  function updateModifiedDot() {
    const lesson = currentLesson();
    if (!lesson) return;
    el.modifiedDot.classList.toggle("is-modified", el.codeEditor.value !== lesson.starter_code);
  }

  function selectLesson(lessonId) {
    const prog = langProg();
    prog.currentId = lessonId;
    state.activeHelp = null;
    state.solutionMode = "code";
    saveStorage();

    const lesson = currentLesson();
    if (!lesson) return;

    const accent = state.moduleAccentMap[lesson.module] || "cobalt";
    const isDone = isLessonDone(lesson.id);
    updateBookmarkButton(lesson.id);

    el.lessonAccentBar.dataset.accent = accent;
    el.lessonAccentWash.dataset.accent = accent;
    el.lessonModuleTag.textContent = lesson.module;
    el.lessonModuleTag.dataset.accent = accent;
    el.lessonIndex.textContent = `Lección ${lesson.index} de ${state.lessons.length}`;
    el.lessonLevel.textContent = lesson.level;
    el.lessonDuration.textContent = lesson.duration;
    el.lessonCompletedBadge.hidden = !isDone;
    el.challengeBox.classList.toggle("is-done", isDone);
    el.challengeStatusTag.textContent = isDone ? "Completado" : "Pendiente";
    el.challengeStatusTag.classList.toggle("is-done", isDone);
    el.lessonTitle.textContent = lesson.title;
    el.lessonSummary.textContent = lesson.summary;

    // Teoría
    el.lessonTheory.innerHTML = "";
    for (const block of lesson.theory) {
      if (block.type === "p") {
        const p = document.createElement("p");
        p.innerHTML = formatRichText(block.text);
        el.lessonTheory.appendChild(p);
      } else if (block.type === "table") {
        const wrap = document.createElement("div");
        wrap.className = "theory-table-wrap";
        const tbl = document.createElement("table");
        tbl.className = "theory-table";
        const thead = document.createElement("thead");
        const htr = document.createElement("tr");
        for (const h of block.headers) {
          const th = document.createElement("th");
          th.textContent = h;
          htr.appendChild(th);
        }
        thead.appendChild(htr);
        const tbody = document.createElement("tbody");
        for (const r of block.rows) {
          const tr = document.createElement("tr");
          for (const cell of r) {
            const td = document.createElement("td");
            td.innerHTML = formatRichText(cell);
            tr.appendChild(td);
          }
          tbody.appendChild(tr);
        }
        tbl.append(thead, tbody);
        wrap.appendChild(tbl);
        el.lessonTheory.appendChild(wrap);
      } else if (block.type === "code") {
        const wrap = document.createElement("div");
        wrap.className = "theory-code-wrap";
        const bar = document.createElement("div");
        bar.className = "theory-code-bar";
        const label = document.createElement("span");
        label.textContent = block.label || "Ejemplo";
        const actions = document.createElement("div");
        actions.className = "theory-code-actions";

        const tryBtn = document.createElement("button");
        tryBtn.type = "button";
        tryBtn.className = "copy-code-btn";
        tryBtn.textContent = "Probar en laboratorio";
        tryBtn.addEventListener("click", () => {
          el.pgCodeEditor.value = block.code + "\n";
          langProg().playgroundCode = el.pgCodeEditor.value;
          saveStorage();
          setView("playground");
          pgEditorCtrl.render();
          showToast("Ejemplo cargado en el laboratorio");
        });

        const copyBtn = document.createElement("button");
        copyBtn.type = "button";
        copyBtn.className = "copy-code-btn";
        copyBtn.textContent = "Copiar";
        copyBtn.addEventListener("click", () => copyText(block.code, "Ejemplo copiado"));

        actions.append(tryBtn, copyBtn);
        bar.append(label, actions);

        const pre = document.createElement("pre");
        pre.className = "theory-code";
        const snippetSyntax = block.code.trimStart().startsWith("<") ? "xaml" : (lesson.syntax || state.activeLangMeta?.syntax);
        pre.innerHTML = highlightCode(block.code, snippetSyntax);

        wrap.append(bar, pre);
        el.lessonTheory.appendChild(wrap);
      } else if (block.type === "tip" || block.type === "warn") {
        const box = document.createElement("div");
        box.className = `theory-callout ${block.type === "tip" ? "theory-tip" : "theory-warn"}`;

        const icon = document.createElement("span");
        icon.className = "callout-icon";
        icon.setAttribute("aria-hidden", "true");
        icon.innerHTML = block.type === "tip" ? CALLOUT_ICONS.tip : CALLOUT_ICONS.warn;

        const content = document.createElement("div");
        const title = document.createElement("span");
        title.className = "theory-callout-title";
        title.textContent = block.type === "tip" ? "Consejo práctico" : "Error frecuente";
        const body = document.createElement("span");
        body.innerHTML = formatRichText(block.text);
        content.append(title, body);

        box.append(icon, content);
        el.lessonTheory.appendChild(box);
      }
    }

    renderQuiz(lesson);

    el.lessonTask.innerHTML = formatRichText(lesson.task);
    el.lessonRequirements.innerHTML = "";
    for (const req of lesson.requirements) {
      const li = document.createElement("li");
      li.innerHTML = formatRichText(req);
      el.lessonRequirements.appendChild(li);
    }

    renderHelpPanel();

    const note = prog.notes[lesson.id] || "";
    el.lessonNotesInput.value = note;
    el.notesSavedState.textContent = note.trim() ? "Guardado" : "";
    el.notesBox.open = note.trim().length > 0;

    const idx = currentIndex();
    el.prevLessonBtn.disabled = idx <= 0;
    el.nextLessonBtn.disabled = idx >= state.lessons.length - 1;

    // Nombre de archivo y pestaña Vista previa (para WPF)
    el.editorFilename.textContent = lesson.filename || state.activeLangMeta?.default_filename || "codigo.py";
    const showPreview = Boolean(lesson.has_preview);
    el.previewTabBtn.hidden = !showPreview;
    el.previewBadge.hidden = true;
    el.previewOutput.className = "console-empty";
    el.previewOutput.textContent =
      state.activeLangId === "al"
        ? "Pulsa «Ejecutar» para ver la vista previa visual estilo Dynamics 365 Business Central."
        : "Pulsa «Ejecutar» para renderizar en vivo tu interfaz WPF real.";
    if (el.varsTabLabel) {
      const syn = lesson.syntax || state.activeLangMeta?.syntax;
      el.varsTabLabel.textContent =
        syn === "xaml"
          ? "Árbol XAML"
          : syn === "sql"
          ? "Tablas SQL"
          : state.activeLangId === "python"
          ? "Variables"
          : "Símbolos";
    }

    el.codeEditor.value =
      prog.savedCode[lesson.id] !== undefined ? prog.savedCode[lesson.id] : lesson.starter_code;
    const isNoCode = Boolean(lesson.nocode_exercise);
    toggleNoCodeMode(isNoCode, lesson);
    if (!isNoCode) {
      lessonEditorCtrl.setErrorLine(null);
      lessonEditorCtrl.render();
      el.codeEditor.scrollTop = 0;
      lessonEditorCtrl.syncScroll();
    } else {
      renderNoCodeExercise(lesson, el.codeEditor.value);
    }
    updateModifiedDot();

    el.runStatus.textContent = "";
    el.runTimeBadge.hidden = true;
    el.testsBadge.hidden = true;
    el.varsBadge.hidden = true;
    el.consoleOutput.className = "console-empty";
    el.consoleOutput.textContent = isNoCode
      ? "Completa tus selecciones en el panel visual superior y pulsa «Corregir ejercicio»."
      : "Pulsa «Ejecutar» para probar tu código o «Corregir ejercicio» para validar tu solución con las pruebas automáticas.";
    el.testsOutput.className = "console-empty";
    el.testsOutput.textContent = isNoCode
      ? "Todavía no has corregido este ejercicio visual. Completa las selecciones y pulsa «Corregir ejercicio»."
      : "Todavía no has corregido esta lección. Cuando termines, pulsa «Corregir ejercicio» (o Ctrl+Shift+Enter).";
    el.variablesOutput.className = "console-empty";
    el.variablesOutput.textContent =
      "Ejecuta tu script para inspeccionar en vivo las variables, tipos y funciones definidas.";

    const initialStatuses = {};
    for (const fname of Object.keys(lesson.sandbox_files || {})) initialStatuses[fname] = "unchanged";
    renderInspectorInto(
      el.inspectorOutput,
      el.inspectorBadge,
      lesson.sandbox_files || {},
      initialStatuses,
      lesson.api_endpoints || []
    );
    renderHistoryTab(lesson);
    switchLessonTab(isNoCode ? "tests" : (showPreview && lesson.kind === "xaml" ? "preview" : "console"));
    renderSidebar();
    el.lessonPane.scrollTop = 0;
  }

  function toggleNoCodeMode(isNoCode, lesson) {
    if (el.lessonEditorShell) el.lessonEditorShell.hidden = isNoCode;
    if (el.nocodeShell) el.nocodeShell.hidden = !isNoCode;
    const codeOnlyIds = ["formatCodeBtn", "fontDecBtn", "fontIncBtn", "toggleFindBtn", "copyCodeBtn", "downloadCodeBtn"];
    for (const id of codeOnlyIds) {
      const btn = document.getElementById(id);
      if (btn) btn.hidden = isNoCode;
    }
    if (el.runBtn) el.runBtn.hidden = isNoCode;
    if (el.editorCursorPos) el.editorCursorPos.hidden = isNoCode;
    if (isNoCode && lesson) {
      el.editorFilename.textContent = lesson.nocode_exercise?.title || "Ejercicio visual";
    }
  }

  function renderNoCodeExercise(lesson, rawJson) {
    const host = el.nocodeShell;
    const ex = lesson?.nocode_exercise;
    if (!host || !ex) return;

    let saved = {};
    try {
      const parsed = JSON.parse(rawJson || "{}");
      if (parsed && typeof parsed === "object") saved = parsed;
    } catch {
      saved = {};
    }

    host.innerHTML = "";
    const head = document.createElement("div");
    head.className = "nocode-head";
    head.innerHTML = `<h3>${escapeHtml(ex.title || "Ejercicio interactivo")}</h3>${ex.subtitle ? `<p>${escapeHtml(ex.subtitle)}</p>` : ""}`;
    host.appendChild(head);

    if (ex.source_table && Array.isArray(ex.source_table.headers)) {
      const card = document.createElement("div");
      card.className = "nocode-table-card";
      if (ex.source_table.caption) {
        const cap = document.createElement("div");
        cap.className = "nocode-table-caption";
        cap.textContent = ex.source_table.caption;
        card.appendChild(cap);
      }
      const scroll = document.createElement("div");
      scroll.className = "nocode-table-scroll";
      const tbl = document.createElement("table");
      tbl.className = "nocode-table";
      const thead = document.createElement("thead");
      const htr = document.createElement("tr");
      for (const h of ex.source_table.headers) {
        const th = document.createElement("th");
        th.textContent = h;
        htr.appendChild(th);
      }
      thead.appendChild(htr);
      // Detecta valores repetidos por columna para resaltar visualmente la redundancia
      const srcRows = ex.source_table.rows || [];
      const colCounts = (ex.source_table.headers || []).map((_, ci) => {
        const counts = new Map();
        for (const r of srcRows) {
          const val = String(r[ci] ?? "");
          counts.set(val, (counts.get(val) || 0) + 1);
        }
        return counts;
      });
      const tbody = document.createElement("tbody");
      for (const row of srcRows) {
        const tr = document.createElement("tr");
        row.forEach((cell, ci) => {
          const td = document.createElement("td");
          td.textContent = cell;
          if (ex.kind === "table_normalize" && colCounts[ci] && (colCounts[ci].get(String(cell ?? "")) || 0) > 1) {
            td.classList.add("is-dup");
            td.title = "Dato repetido (redundancia)";
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      }
      tbl.append(thead, tbody);
      scroll.appendChild(tbl);
      card.appendChild(scroll);
      host.appendChild(card);
    }

    const fields = ex.fields || [];
    const syncState = () => {
      const serialized = JSON.stringify(saved);
      el.codeEditor.value = serialized;
      if (!examState.active) {
        langProg().savedCode[lesson.id] = serialized;
        saveStorage();
      }
      updateModifiedDot();
    };

    // --- WORKSTATION VISUAL ARRASTRABLE PARA NORMALIZACIÓN / ESTRELLA ---
    if (ex.kind === "table_normalize" && fields.length >= 2) {
      const tableField = fields[0];
      const roleField = fields[1];
      const tableNames = tableField.options || [];
      const roleOptions = roleField.options || [];
      const items = ex.items || [];
      let selectedItemId = null;
      let draggedItemId = null;

      const shortRole = (opt) => {
        if (opt.startsWith("PK")) return "PK";
        if (opt.startsWith("FK")) return opt.includes("N:1") ? "FK (N:1)" : "FK";
        if (opt.startsWith("Medida")) return "Medida";
        if (opt.startsWith("Atributo de Dim")) return "Dimensión";
        return opt;
      };
      const roleClass = (opt) => {
        if (opt.startsWith("PK")) return "is-pk";
        if (opt.startsWith("FK")) return "is-fk";
        if (opt.startsWith("Medida")) return "is-measure";
        return "is-attr";
      };

      const guideBar = document.createElement("div");
      guideBar.className = "er-guide-bar";
      const guideTxt = document.createElement("span");
      guideTxt.textContent = "Arrastra cada campo a su tabla (o haz clic en un campo y luego en una tabla) y pulsa su rol.";
      const progressPill = document.createElement("span");
      progressPill.className = "er-progress-pill";
      guideBar.append(guideTxt, progressPill);
      host.appendChild(guideBar);

      const poolBox = document.createElement("div");
      poolBox.className = "er-pool";
      const poolTitle = document.createElement("div");
      poolTitle.className = "er-pool-title";
      poolTitle.textContent = "Campos sin asignar";
      const poolList = document.createElement("div");
      poolList.className = "er-pool-chips";
      poolBox.append(poolTitle, poolList);
      host.appendChild(poolBox);

      const canvas = document.createElement("div");
      canvas.className = "er-canvas";
      host.appendChild(canvas);

      const assignToTable = (itemId, targetTable) => {
        if (!itemId) return;
        if (!saved[itemId] || typeof saved[itemId] !== "object") saved[itemId] = {};
        if (targetTable) {
          saved[itemId][tableField.key] = targetTable;
        } else {
          delete saved[itemId][tableField.key];
          delete saved[itemId][roleField.key];
        }
        selectedItemId = null;
        syncState();
        drawBoard();
      };

      poolBox.addEventListener("dragover", (e) => {
        e.preventDefault();
        poolBox.classList.add("is-dragover");
      });
      poolBox.addEventListener("dragleave", () => poolBox.classList.remove("is-dragover"));
      poolBox.addEventListener("drop", (e) => {
        e.preventDefault();
        poolBox.classList.remove("is-dragover");
        const id = e.dataTransfer?.getData("text/plain") || draggedItemId;
        if (id) assignToTable(id, "");
      });

      function drawBoard() {
        poolList.innerHTML = "";
        canvas.innerHTML = "";

        let placedCount = 0;
        let readyCount = 0;
        for (const it of items) {
          const st = saved[it.id] || {};
          if (st[tableField.key]) placedCount++;
          if (st[tableField.key] && st[roleField.key]) readyCount++;
        }
        progressPill.textContent = `${readyCount} / ${items.length} completos`;
        progressPill.classList.toggle("is-complete", readyCount === items.length);

        const unassigned = items.filter((it) => !(saved[it.id] && saved[it.id][tableField.key]));
        if (unassigned.length === 0) {
          const doneMsg = document.createElement("span");
          doneMsg.className = "er-pool-empty";
          doneMsg.textContent = "Todos los campos están colocados en tablas. Revisa sus roles (PK/FK/Atributo) y pulsa «Corregir ejercicio».";
          poolList.appendChild(doneMsg);
        } else {
          for (const it of unassigned) {
            const chip = document.createElement("div");
            chip.className = "er-chip";
            chip.draggable = true;
            chip.dataset.itemId = it.id;
            chip.dataset.itemLabel = it.label;
            if (selectedItemId === it.id) chip.classList.add("is-selected");
            chip.title = it.hint || "Arrastra este campo a una tabla";
            chip.innerHTML = `<span class="er-grip" aria-hidden="true">⋮⋮</span><div class="er-chip-text"><strong>${escapeHtml(it.label)}</strong>${it.hint ? `<span>${escapeHtml(it.hint)}</span>` : ""}</div>`;
            chip.addEventListener("dragstart", (e) => {
              draggedItemId = it.id;
              chip.classList.add("is-dragging");
              e.dataTransfer?.setData("text/plain", it.id);
            });
            chip.addEventListener("dragend", () => {
              draggedItemId = null;
              chip.classList.remove("is-dragging");
            });
            chip.addEventListener("click", () => {
              selectedItemId = selectedItemId === it.id ? null : it.id;
              drawBoard();
            });
            poolList.appendChild(chip);
          }
        }

        for (const tName of tableNames) {
          const isFact = /hechos/i.test(tName);
          const isBridge = /intermedia|matr[ií]culas/i.test(tName);
          const card = document.createElement("div");
          card.className = "er-table-card";
          if (isFact) card.classList.add("is-fact");
          else if (isBridge) card.classList.add("is-bridge");
          if (selectedItemId) card.classList.add("is-targetable");

          const assignedHere = items.filter((it) => saved[it.id] && saved[it.id][tableField.key] === tName);

          const hdr = document.createElement("div");
          hdr.className = "er-table-head";
          const tagText = isFact ? "★ Hechos (N:1)" : isBridge ? "⇄ Tabla N:M" : /^Dim_/i.test(tName) ? "◆ Dimensión (1)" : "▤ Entidad";
          hdr.innerHTML = `<div class="er-table-title-wrap"><span class="er-table-tag">${tagText}</span><strong>${escapeHtml(tName)}</strong></div><span class="er-table-count">${assignedHere.length}</span>`;
          card.appendChild(hdr);

          const body = document.createElement("div");
          body.className = "er-table-body";
          if (assignedHere.length === 0) {
            const ph = document.createElement("div");
            ph.className = "er-drop-placeholder";
            ph.textContent = selectedItemId ? "Haz clic aquí para colocar el campo seleccionado" : "Suelta aquí sus campos";
            body.appendChild(ph);
          } else {
            for (const it of assignedHere) {
              const curRole = (saved[it.id] && saved[it.id][roleField.key]) || "";
              const row = document.createElement("div");
              row.className = "er-placed-row";
              row.draggable = true;
              row.dataset.itemId = it.id;
              row.dataset.itemLabel = it.label;

              row.addEventListener("dragstart", (e) => {
                draggedItemId = it.id;
                row.classList.add("is-dragging");
                e.dataTransfer?.setData("text/plain", it.id);
              });
              row.addEventListener("dragend", () => {
                draggedItemId = null;
                row.classList.remove("is-dragging");
              });

              const rTop = document.createElement("div");
              rTop.className = "er-placed-top";
              const rName = document.createElement("span");
              rName.className = "er-placed-name";
              rName.innerHTML = `<span class="er-grip" aria-hidden="true">⋮⋮</span> ${escapeHtml(it.label)}`;
              const rActions = document.createElement("div");
              rActions.className = "er-placed-actions";
              const rStatus = document.createElement("span");
              rStatus.className = "nocode-item-status";
              const rmBtn = document.createElement("button");
              rmBtn.type = "button";
              rmBtn.className = "er-remove-btn";
              rmBtn.title = "Devolver a campos sin asignar";
              rmBtn.textContent = "×";
              rmBtn.addEventListener("click", (e) => {
                e.stopPropagation();
                assignToTable(it.id, "");
              });
              rActions.append(rStatus, rmBtn);
              rTop.append(rName, rActions);
              row.appendChild(rTop);

              const pills = document.createElement("div");
              pills.className = "er-role-pills";
              for (const optVal of roleOptions) {
                const pBtn = document.createElement("button");
                pBtn.type = "button";
                pBtn.className = `er-role-pill ${roleClass(optVal)}`;
                if (curRole === optVal) pBtn.classList.add("is-active");
                pBtn.textContent = shortRole(optVal);
                pBtn.title = optVal;
                pBtn.addEventListener("click", (e) => {
                  e.stopPropagation();
                  if (!saved[it.id] || typeof saved[it.id] !== "object") saved[it.id] = {};
                  saved[it.id][roleField.key] = optVal;
                  syncState();
                  drawBoard();
                });
                pills.appendChild(pBtn);
              }
              row.appendChild(pills);
              body.appendChild(row);
            }
          }
          card.appendChild(body);

          card.addEventListener("dragover", (e) => {
            e.preventDefault();
            card.classList.add("is-dragover");
          });
          card.addEventListener("dragleave", (e) => {
            if (!card.contains(e.relatedTarget)) card.classList.remove("is-dragover");
          });
          card.addEventListener("drop", (e) => {
            e.preventDefault();
            card.classList.remove("is-dragover");
            const id = e.dataTransfer?.getData("text/plain") || draggedItemId;
            if (id) assignToTable(id, tName);
          });
          card.addEventListener("click", () => {
            if (selectedItemId) assignToTable(selectedItemId, tName);
          });

          canvas.appendChild(card);
        }
      }

      drawBoard();
      return;
    }

    const list = document.createElement("div");
    list.className = "nocode-items";

    for (const item of ex.items || []) {
      const rowEl = document.createElement("div");
      rowEl.className = "nocode-item";
      rowEl.dataset.itemId = item.id;
      rowEl.dataset.itemLabel = item.label;

      const top = document.createElement("div");
      top.className = "nocode-item-top";
      const lbl = document.createElement("div");
      lbl.className = "nocode-item-label";
      lbl.textContent = item.label;
      const statusSpan = document.createElement("span");
      statusSpan.className = "nocode-item-status";
      top.append(lbl, statusSpan);
      rowEl.appendChild(top);

      if (item.hint) {
        const h = document.createElement("div");
        h.className = "nocode-item-hint";
        h.textContent = item.hint;
        rowEl.appendChild(h);
      }

      const controls = document.createElement("div");
      controls.className = "nocode-controls";
      for (const f of fields) {
        const wrap = document.createElement("div");
        wrap.className = "nocode-field";
        const fl = document.createElement("label");
        fl.textContent = f.label;
        const sel = document.createElement("select");
        sel.className = "nocode-select";
        const emptyOpt = document.createElement("option");
        emptyOpt.value = "";
        emptyOpt.textContent = "— Selecciona una opción —";
        sel.appendChild(emptyOpt);
        for (const optVal of f.options || []) {
          const opt = document.createElement("option");
          opt.value = optVal;
          opt.textContent = optVal;
          sel.appendChild(opt);
        }
        const currentVal = (saved[item.id] && saved[item.id][f.key]) || "";
        sel.value = currentVal;
        sel.addEventListener("change", () => {
          if (!saved[item.id] || typeof saved[item.id] !== "object") saved[item.id] = {};
          saved[item.id][f.key] = sel.value;
          rowEl.classList.remove("is-correct", "is-wrong");
          statusSpan.textContent = "";
          syncState();
        });
        wrap.append(fl, sel);
        controls.appendChild(wrap);
      }
      rowEl.appendChild(controls);
      list.appendChild(rowEl);
    }
    host.appendChild(list);
  }

  function applyNoCodeFeedback(tests) {
    const host = el.nocodeShell;
    if (!host || !Array.isArray(tests)) return;
    const byLabel = new Map();
    for (const t of tests) {
      byLabel.set(t.name, t);
    }
    const nodes = Array.from(host.querySelectorAll(".nocode-item, .er-placed-row, .er-chip"));
    nodes.forEach((node) => {
      const t = byLabel.get(node.dataset.itemLabel);
      if (!t) return;
      node.classList.toggle("is-correct", Boolean(t.passed));
      node.classList.toggle("is-wrong", !t.passed);
      const st = node.querySelector(".nocode-item-status");
      if (st) st.textContent = t.passed ? "✓" : "✕";
    });
  }

  function renderQuiz(lesson) {
    const q = lesson.quiz;
    if (!q) {
      el.lessonQuiz.hidden = true;
      return;
    }
    const prog = langProg();
    el.lessonQuiz.hidden = false;
    el.lessonQuiz.innerHTML = "";

    const head = document.createElement("div");
    head.className = "quiz-head";
    const titleRow = document.createElement("div");
    titleRow.className = "quiz-title-row";
    titleRow.innerHTML = `<span class="section-icon section-icon-iris" aria-hidden="true">${CALLOUT_ICONS.quiz}</span><h3 class="quiz-title">Comprueba la idea</h3>`;
    head.appendChild(titleRow);

    const savedPick = prog.quizzesDone[lesson.id];
    if (savedPick === q.answer) {
      const tag = document.createElement("span");
      tag.className = "status-pill status-pill-pass";
      tag.textContent = "Acertada";
      head.appendChild(tag);
    }

    const question = document.createElement("p");
    question.className = "quiz-question";
    question.innerHTML = formatRichText(q.question);

    const optionsWrap = document.createElement("div");
    optionsWrap.className = "quiz-options";

    const feedback = document.createElement("p");
    feedback.className = "quiz-feedback";
    feedback.hidden = savedPick === undefined;
    if (savedPick !== undefined) {
      feedback.innerHTML =
        savedPick === q.answer
          ? `<strong>Correcto.</strong> ${formatRichText(q.explanation)}`
          : `<strong>No exactamente.</strong> ${formatRichText(q.explanation)}`;
    }

    const letters = ["A", "B", "C", "D"];
    q.options.forEach((optText, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "quiz-option";

      const badge = document.createElement("span");
      badge.className = "quiz-letter";
      badge.textContent = letters[i] || String(i + 1);

      const txt = document.createElement("span");
      txt.innerHTML = formatRichText(optText);

      if (savedPick !== undefined) {
        if (i === q.answer) {
          btn.classList.add("is-correct");
          badge.textContent = "✓";
        } else if (i === savedPick) {
          btn.classList.add("is-wrong");
          badge.textContent = "✕";
        }
      }

      btn.append(badge, txt);
      btn.addEventListener("click", () => {
        prog.quizzesDone[lesson.id] = i;
        if (i === q.answer) recordActivityDay(1);
        saveStorage();
        renderQuiz(lesson);
        if (i === q.answer) showToast("Respuesta correcta", "pass");
      });
      optionsWrap.appendChild(btn);
    });

    el.lessonQuiz.append(head, question, optionsWrap, feedback);
  }

  function toggleHelp(kind) {
    state.activeHelp = state.activeHelp === kind ? null : kind;
    renderHelpPanel();
  }

  function updateBookmarkButton(lessonId) {
    if (!el.bookmarkLessonBtn) return;
    const saved = isLessonStarred(lessonId);
    el.bookmarkLessonBtn.classList.toggle("is-saved", saved);
    el.bookmarkLessonBtn.setAttribute("aria-pressed", String(saved));
    if (el.bookmarkLessonLabel) {
      el.bookmarkLessonLabel.textContent = saved ? "Guardada" : "Guardar";
    }
  }

  function computeLineDiff(userText, solText) {
    const a = String(userText || "").replace(/\r\n/g, "\n").split("\n");
    const b = String(solText || "").replace(/\r\n/g, "\n").split("\n");
    const m = a.length;
    const n = b.length;
    if (m * n > 90000) {
      return [
        ...a.map((text) => ({ kind: "del", text })),
        ...b.map((text) => ({ kind: "add", text })),
      ];
    }
    const dp = Array.from({ length: m + 1 }, () => new Int32Array(n + 1));
    for (let i = m - 1; i >= 0; i--) {
      for (let j = n - 1; j >= 0; j--) {
        dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
      }
    }
    const out = [];
    let i = 0;
    let j = 0;
    while (i < m && j < n) {
      if (a[i] === b[j]) {
        out.push({ kind: "ctx", text: a[i] });
        i++;
        j++;
      } else if (dp[i + 1][j] >= dp[i][j + 1]) {
        out.push({ kind: "del", text: a[i++] });
      } else {
        out.push({ kind: "add", text: b[j++] });
      }
    }
    while (i < m) out.push({ kind: "del", text: a[i++] });
    while (j < n) out.push({ kind: "add", text: b[j++] });
    return out;
  }

  function renderHelpPanel() {
    const lesson = currentLesson();
    el.hint1Btn.classList.toggle("is-active", state.activeHelp === "hint1");
    el.hint2Btn.classList.toggle("is-active", state.activeHelp === "hint2");
    el.solutionBtn.classList.toggle("is-active", state.activeHelp === "solution");

    if (!state.activeHelp || !lesson) {
      el.hintPanel.hidden = true;
      el.hintPanel.innerHTML = "";
      return;
    }

    el.hintPanel.hidden = false;
    el.hintPanel.innerHTML = "";
    const title = document.createElement("p");
    title.className = "hint-panel-title";

    if (state.activeHelp === "hint1" || state.activeHelp === "hint2") {
      const idx = state.activeHelp === "hint1" ? 0 : 1;
      title.textContent = `Pista ${idx + 1}`;
      const body = document.createElement("div");
      body.innerHTML = formatRichText(lesson.hints[idx] || "");
      el.hintPanel.append(title, body);
    } else if (state.activeHelp === "solution") {
      const toolbar = document.createElement("div");
      toolbar.className = "solution-toolbar";
      title.textContent = "Solución de referencia";
      title.style.margin = "0";

      const modeWrap = document.createElement("div");
      modeWrap.className = "solution-mode-tabs";
      const btnCode = document.createElement("button");
      btnCode.type = "button";
      btnCode.className = `sol-mode-btn ${state.solutionMode === "code" ? "is-active" : ""}`;
      btnCode.textContent = "Solución";
      btnCode.addEventListener("click", () => {
        state.solutionMode = "code";
        renderHelpPanel();
      });
      const btnDiff = document.createElement("button");
      btnDiff.type = "button";
      btnDiff.className = `sol-mode-btn ${state.solutionMode === "diff" ? "is-active" : ""}`;
      btnDiff.textContent = "Comparar con mi código";
      btnDiff.addEventListener("click", () => {
        state.solutionMode = "diff";
        renderHelpPanel();
      });
      modeWrap.append(btnCode, btnDiff);
      toolbar.append(title, modeWrap);
      el.hintPanel.appendChild(toolbar);

      if (state.solutionMode === "diff") {
        const diffRows = computeLineDiff(el.codeEditor.value.trimEnd(), lesson.solution.trimEnd());
        const adds = diffRows.filter((r) => r.kind === "add").length;
        const dels = diffRows.filter((r) => r.kind === "del").length;
        const eqs = diffRows.filter((r) => r.kind === "ctx").length;

        const stats = document.createElement("div");
        stats.className = "diff-stats";
        stats.innerHTML =
          adds === 0 && dels === 0
            ? '<span class="diff-stat-add">Tu código coincide exactamente con la solución.</span>'
            : `<span class="diff-stat-add">+${adds} de solución</span><span class="diff-stat-del">-${dels} en tu editor</span><span class="diff-stat-eq">${eqs} iguales</span>`;
        el.hintPanel.appendChild(stats);

        const view = document.createElement("div");
        view.className = "diff-view";
        for (const r of diffRows) {
          const lineEl = document.createElement("div");
          lineEl.className = `diff-line diff-${r.kind}`;
          const sign = r.kind === "add" ? "+" : r.kind === "del" ? "-" : " ";
          lineEl.innerHTML = `<span class="diff-sign">${sign}</span><span>${escapeHtml(r.text || " ")}</span>`;
          view.appendChild(lineEl);
        }
        el.hintPanel.appendChild(view);
      } else {
        const pre = document.createElement("pre");
        pre.innerHTML = highlightCode(lesson.solution, lesson.syntax);
        el.hintPanel.appendChild(pre);
      }

      const actionsRow = document.createElement("div");
      actionsRow.className = "solution-actions-row";
      const applyBtn = document.createElement("button");
      applyBtn.type = "button";
      applyBtn.className = "apply-solution-btn";
      applyBtn.textContent = "Cargar solución en el editor";
      applyBtn.addEventListener("click", () => {
        el.codeEditor.value = lesson.solution;
        langProg().savedCode[lesson.id] = lesson.solution;
        saveStorage();
        lessonEditorCtrl.setErrorLine(null);
        lessonEditorCtrl.render();
        updateModifiedDot();
        if (state.solutionMode === "diff") renderHelpPanel();
        showToast("Solución cargada en el editor");
      });
      const copyBtn = document.createElement("button");
      copyBtn.type = "button";
      copyBtn.className = "ghost-btn";
      copyBtn.textContent = "Copiar solución";
      copyBtn.addEventListener("click", () => copyText(lesson.solution, "Solución copiada"));
      actionsRow.append(applyBtn, copyBtn);
      el.hintPanel.appendChild(actionsRow);
    }
  }

  // ==========================================================================
  // Salidas (Consola, Variables, Archivos/API, Pruebas)
  // ==========================================================================
  function buildErrorBox(err, editorCtrl) {
    const box = document.createElement("div");
    box.className = "error-box";

    const head = document.createElement("div");
    head.className = "error-head";
    const typeSpan = document.createElement("span");
    typeSpan.textContent = err.type;
    head.appendChild(typeSpan);

    if (err.line) {
      const jumpBtn = document.createElement("button");
      jumpBtn.type = "button";
      jumpBtn.className = "error-line-btn";
      jumpBtn.textContent = `Ir a línea ${err.line}`;
      jumpBtn.addEventListener("click", () => editorCtrl.jumpToLine(err.line));
      head.appendChild(jumpBtn);
    }

    const msg = document.createElement("div");
    msg.className = "error-msg";
    msg.textContent = err.message;

    const hint = document.createElement("p");
    hint.className = "error-hint";
    hint.textContent = err.hint;

    box.append(head, msg, hint);
    return box;
  }

  function renderConsoleInto(container, result, editorCtrl) {
    container.className = "";
    container.innerHTML = "";

    const hasStdout = result.stdout && result.stdout.length > 0;
    const hasStderr = result.stderr && result.stderr.length > 0;

    if (hasStdout) {
      const pre = document.createElement("pre");
      pre.className = "console-pre";
      pre.textContent = result.stdout;
      container.appendChild(pre);
    }

    if (hasStderr) {
      const pre = document.createElement("pre");
      pre.className = "console-pre";
      pre.style.marginTop = hasStdout ? "8px" : "0";
      pre.textContent = result.stderr;
      container.appendChild(pre);
    }

    if (result.error) container.appendChild(buildErrorBox(result.error, editorCtrl));

    if (!hasStdout && !hasStderr && !result.error) {
      const empty = document.createElement("div");
      empty.className = "console-empty";
      empty.textContent = "El código se ejecutó sin errores (no imprimió nada en consola).";
      container.appendChild(empty);
    }
  }

  function renderVariablesInto(container, badge, variables) {
    const list = variables || [];
    container.innerHTML = "";
    if (list.length === 0) {
      badge.hidden = true;
      container.className = "console-empty";
      container.textContent = "No hay variables o funciones definidas en el ámbito global tras esta ejecución.";
      return;
    }

    badge.hidden = false;
    badge.textContent = String(list.length);
    container.className = "";

    const tbl = document.createElement("table");
    tbl.className = "vars-table";
    tbl.innerHTML = "<thead><tr><th>Nombre</th><th>Tipo</th><th>Valor</th></tr></thead>";
    const tbody = document.createElement("tbody");

    for (const v of list) {
      const tr = document.createElement("tr");
      const tdName = document.createElement("td");
      tdName.className = "var-name";
      tdName.textContent = v.name;
      const tdType = document.createElement("td");
      const pill = document.createElement("span");
      pill.className = "var-type";
      pill.textContent = v.type;
      tdType.appendChild(pill);
      const tdVal = document.createElement("td");
      tdVal.className = "var-val";
      tdVal.textContent = v.preview;
      tr.append(tdName, tdType, tdVal);
      tbody.appendChild(tr);
    }
    tbl.appendChild(tbody);
    container.appendChild(tbl);
  }

  function renderInspectorInto(container, badge, files, fileStatuses, endpoints) {
    container.innerHTML = "";
    const fileEntries = Object.entries(files || {});
    const eps = endpoints || [];
    const total = fileEntries.length + eps.length;

    if (total > 0) {
      badge.hidden = false;
      badge.textContent = String(total);
    } else {
      badge.hidden = true;
    }

    if (total === 0) {
      const empty = document.createElement("div");
      empty.className = "console-empty";
      empty.textContent =
        "Esta lección no requiere archivos ni endpoints de API. Si tu script crea un archivo en disco, aparecerá aquí automáticamente.";
      container.appendChild(empty);
      return;
    }

    if (fileEntries.length > 0) {
      const sec = document.createElement("div");
      sec.className = "inspector-section";
      const h = document.createElement("h4");
      h.className = "inspector-title";
      h.textContent = "Archivos en tu carpeta de trabajo";
      sec.appendChild(h);

      const statusLabels = {
        created: ["Nuevo", "file-badge-created"],
        modified: ["Modificado", "file-badge-modified"],
        unchanged: ["Original", "file-badge-unchanged"],
      };

      for (const [name, content] of fileEntries) {
        const st = (fileStatuses && fileStatuses[name]) || "unchanged";
        const [label, cls] = statusLabels[st] || statusLabels.unchanged;
        const card = document.createElement("div");
        card.className = "file-card";
        const head = document.createElement("div");
        head.className = "file-card-head";
        const fname = document.createElement("span");
        fname.textContent = name;
        const fbadge = document.createElement("span");
        fbadge.className = `file-badge ${cls}`;
        fbadge.textContent = label;
        head.append(fname, fbadge);

        const body = document.createElement("pre");
        body.className = "file-card-body";
        body.textContent = content || "(archivo vacío)";
        card.append(head, body);
        sec.appendChild(card);
      }
      container.appendChild(sec);
    }

    if (eps.length > 0) {
      const sec = document.createElement("div");
      sec.className = "inspector-section";

      const headRow = document.createElement("div");
      headRow.className = "inspector-head-row";
      const h = document.createElement("h4");
      h.className = "inspector-title";
      h.textContent = "Probador de API local";
      headRow.appendChild(h);

      if (eps.some((e) => e.url.includes("/notas"))) {
        const resetApiBtn = document.createElement("button");
        resetApiBtn.type = "button";
        resetApiBtn.className = "text-btn";
        resetApiBtn.textContent = "Reiniciar notas";
        resetApiBtn.addEventListener("click", async () => {
          await fetch("/api/mock/reset", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: "{}",
          });
          showToast("Notas de la API restauradas");
        });
        headRow.appendChild(resetApiBtn);
      }
      sec.appendChild(headRow);

      for (const ep of eps) {
        const card = document.createElement("div");
        card.className = "api-card";

        const top = document.createElement("div");
        top.className = "api-card-top";
        const method = document.createElement("span");
        method.className = `api-method ${ep.method === "POST" ? "is-post" : ""}`;
        method.textContent = ep.method;
        const urlSpan = document.createElement("span");
        urlSpan.className = "api-url";
        urlSpan.textContent = ep.url;
        top.append(method, urlSpan);

        const desc = document.createElement("p");
        desc.className = "api-desc";
        desc.textContent = ep.description;
        card.append(top, desc);

        let bodyInput = null;
        if (ep.method === "POST") {
          bodyInput = document.createElement("textarea");
          bodyInput.className = "api-body-input";
          bodyInput.rows = 3;
          bodyInput.value = JSON.stringify(
            ep.sample_body || { titulo: "Prueba", texto: "Hola API" },
            null,
            2
          );
          card.appendChild(bodyInput);
        }

        const tryBtn = document.createElement("button");
        tryBtn.type = "button";
        tryBtn.className = "api-try-btn";
        tryBtn.textContent = ep.method === "POST" ? "Enviar POST de prueba" : "Probar petición GET";

        const resPre = document.createElement("pre");
        resPre.className = "api-response-pre";
        resPre.hidden = true;

        tryBtn.addEventListener("click", async () => {
          tryBtn.disabled = true;
          try {
            const opts = { method: ep.method };
            if (ep.method === "POST" && bodyInput) {
              opts.headers = { "Content-Type": "application/json" };
              opts.body = bodyInput.value;
            }
            const resp = await fetch(ep.url, opts);
            const data = await resp.json();
            resPre.hidden = false;
            resPre.textContent = `HTTP ${resp.status}\n${JSON.stringify(data, null, 2)}`;
          } catch (err) {
            resPre.hidden = false;
            resPre.textContent = `Error: ${err.message}`;
          } finally {
            tryBtn.disabled = false;
          }
        });

        card.append(tryBtn, resPre);
        sec.appendChild(card);
      }
      container.appendChild(sec);
    }
  }

  function renderTests(result, lesson) {
    el.testsOutput.className = "";
    el.testsOutput.innerHTML = "";

    if (result.error) {
      el.testsBadge.hidden = false;
      el.testsBadge.className = "tab-badge is-fail";
      el.testsBadge.textContent = "Error";

      const banner = document.createElement("div");
      banner.className = "grade-banner is-fail";
      banner.textContent = `No se pudieron ejecutar las pruebas por un ${result.error.type}.`;
      el.testsOutput.append(banner, buildErrorBox(result.error, lessonEditorCtrl));
      return;
    }

    const tests = result.tests || [];
    const passed = tests.filter((t) => t.passed).length;

    el.testsBadge.hidden = false;
    el.testsBadge.className = `tab-badge ${result.all_passed ? "is-pass" : "is-fail"}`;
    el.testsBadge.textContent = `${passed}/${tests.length}`;

    const track = document.createElement("div");
    track.className = "grade-bar-track";
    const fill = document.createElement("div");
    fill.className = "grade-bar-fill";
    fill.style.width = `${tests.length ? Math.round((passed / tests.length) * 100) : 0}%`;
    track.appendChild(fill);
    el.testsOutput.appendChild(track);

    const banner = document.createElement("div");
    banner.className = `grade-banner ${result.all_passed ? "is-pass" : "is-fail"}`;

    const left = document.createElement("div");
    left.className = "grade-banner-left";

    if (result.all_passed) {
      const wasNew = markLessonDone(lesson.id);
      left.innerHTML =
        '<span class="grade-check-ring" aria-hidden="true"><svg width="13" height="13" viewBox="0 0 16 16" fill="none"><path d="M3 8.4l3.3 3.3L13 4.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>Ejercicio correcto. Has superado todas las pruebas.</span>';
      recordActivityDay(wasNew ? 2 : 1);
      saveStorage();
      updateGlobalProgress();
      renderSidebar();
      el.lessonCompletedBadge.hidden = false;
      el.challengeBox.classList.add("is-done");
      el.challengeStatusTag.textContent = "Completado";
      el.challengeStatusTag.classList.add("is-done");
      if (examState.active) {
        onExamLessonPassed(state.activeLangId, lesson.id);
      }
      if (wasNew) {
        const doneNow = langProg().completed.length;
        playVictorySound();
        launchConfetti();
        showToast(
          doneNow === state.lessons.length
            ? `Has completado todo el curso de ${state.activeLangMeta?.name || "Python"}`
            : `Lección ${lesson.index} completada`,
          "pass"
        );
      }
    } else {
      left.textContent = `Has superado ${passed} de ${tests.length} comprobaciones. Revisa los detalles abajo.`;
    }
    banner.appendChild(left);

    if (result.all_passed && currentIndex() < state.lessons.length - 1) {
      const nextBtn = document.createElement("button");
      nextBtn.type = "button";
      nextBtn.className = "btn-next-inline";
      nextBtn.textContent = "Siguiente lección";
      nextBtn.addEventListener("click", () => {
        const next = state.lessons[currentIndex() + 1];
        if (next) selectLesson(next.id);
      });
      banner.appendChild(nextBtn);
    }

    el.testsOutput.appendChild(banner);

    const list = document.createElement("ul");
    list.className = "test-list";

    for (const test of tests) {
      const li = document.createElement("li");
      li.className = `test-item ${test.passed ? "is-pass" : "is-fail"}`;

      const row = document.createElement("div");
      row.className = "test-row";
      const mark = document.createElement("span");
      mark.className = "test-mark";
      mark.textContent = test.passed ? "✓" : "✕";
      const name = document.createElement("span");
      name.textContent = test.name;
      row.append(mark, name);
      li.appendChild(row);

      if (!test.passed && test.detail) {
        const detail = document.createElement("div");
        detail.className = "test-detail";
        detail.textContent = test.detail;
        li.appendChild(detail);
      }
      list.appendChild(li);
    }
    el.testsOutput.appendChild(list);
  }

  function renderPreviewInto(container, badge, imageUrl, errorInfo) {
    container.innerHTML = "";
    if (imageUrl) {
      const isSvg = imageUrl.startsWith("data:image/svg+xml");
      container.className = "";
      if (badge) {
        badge.hidden = false;
        badge.className = "tab-badge is-pass";
        badge.textContent = isSvg ? "SVG" : "PNG";
      }
      const stage = document.createElement("div");
      stage.className = "wpf-preview-stage";
      const img = document.createElement("img");
      img.className = "wpf-preview-img";
      img.src = imageUrl;
      img.alt = isSvg
        ? "Vista previa visual de página Business Central (AL)"
        : "Vista previa renderizada con WPF (.NET 10)";
      const cap = document.createElement("span");
      cap.className = "wpf-preview-caption";
      cap.textContent = isSvg
        ? "Vista previa visual generada desde el layout/actions AL (estilo Dynamics 365 Business Central)"
        : "Renderizado real con .NET 10 WPF (RenderTargetBitmap a 144 DPI)";
      stage.append(img, cap);
      container.appendChild(stage);
      return;
    }
    if (badge) badge.hidden = true;
    container.className = "console-empty";
    container.textContent = errorInfo
      ? "Corrige el error en la pestaña Consola para generar la vista previa WPF."
      : "Esta ejecución no generó una vista previa gráfica.";
  }

  function recordLessonAttempt(lesson, mode, code, result) {
    const p = langProg();
    if (!p.history[lesson.id]) p.history[lesson.id] = [];
    const tests = result.tests || [];
    const passed = tests.filter((t) => t.passed).length;
    let statusKind = "run";
    let statusLabel = "Ejecutado";
    if (result.error) {
      statusKind = "fail";
      statusLabel = result.error.type || "Error";
    } else if (mode === "grade") {
      statusKind = result.all_passed ? "pass" : "fail";
      statusLabel = `${passed}/${tests.length} OK`;
    } else if (result.preview_image) {
      statusKind = "pass";
      statusLabel = result.preview_image.startsWith("data:image/svg+xml") ? "SVG" : "PNG";
    }
    const previewText = result.error
      ? result.error.message || ""
      : (result.stdout || "").trim().split("\n")[0] || "(sin salida en consola)";
    const now = new Date();
    const timeStr = `${String(now.getHours()).padStart(2, "0")}:${String(now.getMinutes()).padStart(2, "0")}:${String(now.getSeconds()).padStart(2, "0")}`;
    p.history[lesson.id].unshift({
      time: timeStr,
      mode,
      kind: statusKind,
      label: statusLabel,
      ms: typeof result.duration_ms === "number" ? result.duration_ms : null,
      preview: previewText.slice(0, 120),
      code,
    });
    if (p.history[lesson.id].length > 8) {
      p.history[lesson.id] = p.history[lesson.id].slice(0, 8);
    }
    recordActivityDay(1);
    saveStorage();
    renderHistoryTab(lesson);
  }

  function renderHistoryTab(lesson) {
    if (!el.historyOutput) return;
    const entries = (lesson && langProg().history[lesson.id]) || [];
    if (el.historyBadge) {
      el.historyBadge.hidden = entries.length === 0;
      el.historyBadge.textContent = String(entries.length);
      el.historyBadge.className = "tab-badge";
    }
    if (entries.length === 0) {
      el.historyOutput.className = "console-empty";
      el.historyOutput.textContent =
        "Aquí se guardan tus últimos 8 intentos de esta lección para revisar salidas o restaurar una versión anterior.";
      return;
    }
    el.historyOutput.className = "history-list";
    el.historyOutput.innerHTML = "";
    entries.forEach((item, idx) => {
      const card = document.createElement("div");
      card.className = "history-item";
      const head = document.createElement("div");
      head.className = "history-head";
      const meta = document.createElement("div");
      meta.className = "history-meta";
      const modeLbl = item.mode === "grade" ? "Corrección" : "Ejecución";
      const msStr = item.ms !== null ? `${item.ms} ms` : "";
      meta.innerHTML = `
        <span class="history-pill is-${item.kind}">${escapeHtml(item.label)}</span>
        <span>${modeLbl}</span>
        <span>${escapeHtml(item.time)}</span>
        ${msStr ? `<span>${escapeHtml(msStr)}</span>` : ""}
      `;
      const restoreBtn = document.createElement("button");
      restoreBtn.type = "button";
      restoreBtn.className = "copy-code-btn";
      restoreBtn.textContent = idx === 0 ? "Último código" : "Restaurar";
      restoreBtn.addEventListener("click", () => {
        el.codeEditor.value = item.code;
        langProg().savedCode[lesson.id] = item.code;
        saveStorage();
        lessonEditorCtrl.setErrorLine(null);
        lessonEditorCtrl.render();
        updateModifiedDot();
        showToast(`Código de las ${item.time} restaurado`);
      });
      head.append(meta, restoreBtn);

      const prev = document.createElement("p");
      prev.className = "history-preview";
      prev.textContent = item.preview;

      card.append(head, prev);
      el.historyOutput.appendChild(card);
    });
  }

  function switchLessonTab(name) {
    for (const btn of el.tabButtons) {
      const active = btn.dataset.tab === name;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-selected", String(active));
    }
    el.tabPreview.hidden = name !== "preview";
    el.tabConsole.hidden = name !== "console";
    el.tabTests.hidden = name !== "tests";
    el.tabVariables.hidden = name !== "variables";
    el.tabInspector.hidden = name !== "inspector";
    if (el.tabHistory) el.tabHistory.hidden = name !== "history";
  }

  function switchPgTab(name) {
    for (const btn of el.pgTabButtons) {
      const active = btn.dataset.pgTab === name;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-selected", String(active));
    }
    el.pgTabPreview.hidden = name !== "preview";
    el.pgTabConsole.hidden = name !== "console";
    el.pgTabVariables.hidden = name !== "variables";
    el.pgTabInspector.hidden = name !== "inspector";
  }

  // ==========================================================================
  // Ejecución y corrección contra el servidor
  // ==========================================================================
  async function runLessonCode(mode) {
    if (state.busyLesson) return;
    const lesson = currentLesson();
    if (!lesson) return;

    state.busyLesson = true;
    el.runBtn.disabled = true;
    el.gradeBtn.disabled = true;
    el.runStatus.textContent = mode === "grade" ? "Corrigiendo..." : "Ejecutando...";

    const code = el.codeEditor.value;
    langProg().savedCode[lesson.id] = code;
    saveStorage();

    try {
      const endpoint = mode === "grade" ? "/api/grade" : "/api/run";
      const resp = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ language: state.activeLangId, lesson_id: lesson.id, code }),
      });
      const result = await resp.json();

      lessonEditorCtrl.setErrorLine(result.error ? result.error.line : null);
      if (typeof result.duration_ms === "number") {
        el.runTimeBadge.hidden = false;
        el.runTimeBadge.textContent = `${result.duration_ms} ms`;
      }

      renderConsoleInto(el.consoleOutput, result, lessonEditorCtrl);
      renderVariablesInto(el.variablesOutput, el.varsBadge, result.variables);
      if (lesson.has_preview || result.preview_image) {
        el.previewTabBtn.hidden = false;
        renderPreviewInto(el.previewOutput, el.previewBadge, result.preview_image, result.error);
      }
      renderInspectorInto(
        el.inspectorOutput,
        el.inspectorBadge,
        result.files || {},
        result.file_statuses || {},
        lesson.api_endpoints || []
      );

      if (mode === "grade") {
        renderTests(result, lesson);
        switchLessonTab("tests");
        el.runStatus.textContent = result.all_passed ? "Pruebas superadas" : "Hay puntos por ajustar";
      } else if (result.preview_image && !result.error) {
        switchLessonTab("preview");
        el.runStatus.textContent = "Renderizado";
      } else {
        switchLessonTab("console");
        el.runStatus.textContent = result.error ? "Ejecución con error" : "Ejecutado";
      }
      tutorState.lastResults[lesson.id] = { error: result.error || null, tests: result.tests || [] };
      if (mode === "grade") {
        if (lesson.nocode_exercise) {
          applyNoCodeFeedback(result.tests || []);
        }
        recordLessonAttempt(lesson, mode, code, result);
        tutorState.attempts[lesson.id] = (tutorState.attempts[lesson.id] || 0) + 1;
      }
      updateTutorEffortBadge();
    } catch (err) {
      el.consoleOutput.className = "";
      el.consoleOutput.innerHTML = `<div class="error-box"><div class="error-head">Error de conexión</div><p class="error-hint">No se pudo contactar con el servidor local (${escapeHtml(err.message)}). Comprueba que server.py sigue activo.</p></div>`;
      switchLessonTab("console");
      el.runStatus.textContent = "Sin conexión";
    } finally {
      state.busyLesson = false;
      el.runBtn.disabled = false;
      el.gradeBtn.disabled = false;
    }
  }

  async function runPlaygroundCode() {
    if (state.busyPg) return;
    state.busyPg = true;
    el.pgRunBtn.disabled = true;
    el.pgStatus.textContent = "Ejecutando...";

    const code = el.pgCodeEditor.value;
    langProg().playgroundCode = code;
    saveStorage();

    try {
      const resp = await fetch("/api/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ language: state.activeLangId, lesson_id: "__sandbox__", code }),
      });
      const result = await resp.json();
      pgEditorCtrl.setErrorLine(result.error ? result.error.line : null);

      if (typeof result.duration_ms === "number") {
        el.pgTimeBadge.hidden = false;
        el.pgTimeBadge.textContent = `${result.duration_ms} ms`;
      }

      renderConsoleInto(el.pgConsoleOutput, result, pgEditorCtrl);
      renderVariablesInto(el.pgVariablesOutput, el.pgVarsBadge, result.variables);
      if (state.playgroundMeta.has_preview || result.preview_image) {
        el.pgPreviewTabBtn.hidden = false;
        renderPreviewInto(el.pgPreviewOutput, null, result.preview_image, result.error);
        if (result.preview_image && !result.error) switchPgTab("preview");
        else if (result.error) switchPgTab("console");
      }
      renderInspectorInto(
        el.pgInspectorOutput,
        el.pgFilesBadge,
        result.files || {},
        result.file_statuses || {},
        PLAYGROUND_ENDPOINTS
      );
      el.pgStatus.textContent = result.error ? "Con error" : (result.preview_image ? "Renderizado" : "Ejecutado");
    } catch (err) {
      el.pgConsoleOutput.textContent = `Error de conexión: ${err.message}`;
      el.pgStatus.textContent = "Sin conexión";
    } finally {
      state.busyPg = false;
      el.pgRunBtn.disabled = false;
    }
  }

  function renderPlaygroundTemplates() {
    el.pgTemplates.innerHTML = "";
    const templates = state.playgroundMeta.templates || [];
    for (const tpl of templates) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pg-tpl-btn";
      btn.textContent = tpl.name;
      btn.addEventListener("click", () => {
        el.pgCodeEditor.value = tpl.code;
        langProg().playgroundCode = tpl.code;
        saveStorage();
        pgEditorCtrl.setErrorLine(null);
        pgEditorCtrl.render();
        showToast(`Plantilla «${tpl.name}» cargada`);
      });
      el.pgTemplates.appendChild(btn);
    }
    const saved = langProg().snippets || [];
    for (const snip of saved) {
      const wrap = document.createElement("span");
      wrap.className = "pg-tpl-wrap";
      const loadBtn = document.createElement("button");
      loadBtn.type = "button";
      loadBtn.className = "pg-tpl-custom";
      loadBtn.textContent = snip.name;
      loadBtn.title = "Snippet guardado por ti";
      loadBtn.addEventListener("click", () => {
        el.pgCodeEditor.value = snip.code;
        langProg().playgroundCode = snip.code;
        saveStorage();
        pgEditorCtrl.setErrorLine(null);
        pgEditorCtrl.render();
        showToast(`Snippet «${snip.name}» cargado`);
      });
      const delBtn = document.createElement("button");
      delBtn.type = "button";
      delBtn.className = "pg-tpl-del";
      delBtn.textContent = "✕";
      delBtn.title = `Eliminar snippet «${snip.name}»`;
      delBtn.setAttribute("aria-label", `Eliminar ${snip.name}`);
      delBtn.addEventListener("click", () => {
        const p = langProg();
        p.snippets = (p.snippets || []).filter((s) => s.name !== snip.name);
        saveStorage();
        renderPlaygroundTemplates();
        showToast(`Snippet «${snip.name}» eliminado`);
      });
      wrap.append(loadBtn, delBtn);
      el.pgTemplates.appendChild(wrap);
    }
  }

  function initPlaygroundUI() {
    renderPlaygroundTemplates();
    const templates = state.playgroundMeta.templates || [];

    const pgHasPreview = Boolean(state.playgroundMeta.has_preview);
    el.pgPreviewTabBtn.hidden = !pgHasPreview;
    el.pgPreviewOutput.className = "console-empty";
    el.pgPreviewOutput.textContent = "Pulsa «Ejecutar código» para renderizar tu diseño XAML real.";
    if (el.pgVarsTabLabel) {
      el.pgVarsTabLabel.textContent =
        state.playgroundMeta.syntax === "xaml"
          ? "Árbol XAML"
          : state.playgroundMeta.syntax === "sql"
          ? "Tablas SQL"
          : state.activeLangId === "python"
          ? "Variables"
          : "Símbolos";
    }
    switchPgTab(pgHasPreview ? "preview" : "console");

    const initialCode = langProg().playgroundCode || (templates[0] ? templates[0].code : "");
    el.pgCodeEditor.value = initialCode;
    pgEditorCtrl.render();

    const initStatuses = {};
    for (const f of Object.keys(state.playgroundMeta.files || {})) initStatuses[f] = "unchanged";
    renderInspectorInto(
      el.pgInspectorOutput,
      el.pgFilesBadge,
      state.playgroundMeta.files || {},
      initStatuses,
      PLAYGROUND_ENDPOINTS
    );
  }

  // ==========================================================================
  // Drawer: Chuleta rápida
  // ==========================================================================
  function openCheatsheet() {
    el.drawerBackdrop.hidden = false;
    el.cheatsheetDrawer.hidden = false;
    if (!state.cheatsheetTab && state.cheatsheet.length > 0) {
      state.cheatsheetTab = state.cheatsheet[0].category;
    }
    renderCheatsheet();
  }

  function closeCheatsheet() {
    el.drawerBackdrop.hidden = true;
    el.cheatsheetDrawer.hidden = true;
  }

  function renderCheatsheet() {
    const categories = [...state.cheatsheet.map((c) => c.category), "Atajos"];
    el.cheatsheetTabs.innerHTML = "";
    for (const cat of categories) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `drawer-tab ${state.cheatsheetTab === cat ? "is-active" : ""}`;
      btn.textContent = cat;
      btn.addEventListener("click", () => {
        state.cheatsheetTab = cat;
        renderCheatsheet();
      });
      el.cheatsheetTabs.appendChild(btn);
    }

    el.cheatsheetBody.innerHTML = "";
    if (state.cheatsheetTab === "Atajos") {
      for (const sc of KEYBOARD_SHORTCUTS) {
        const row = document.createElement("div");
        row.className = "shortcut-row";
        row.innerHTML = `<span>${escapeHtml(sc.action)}</span><span class="kbd">${escapeHtml(sc.keys)}</span>`;
        el.cheatsheetBody.appendChild(row);
      }
      return;
    }

    const active = state.cheatsheet.find((c) => c.category === state.cheatsheetTab);
    if (!active) return;

    for (const item of active.items) {
      const card = document.createElement("div");
      card.className = "cheat-item";
      const head = document.createElement("div");
      head.className = "cheat-head";
      const lbl = document.createElement("span");
      lbl.textContent = item.label;
      const copyBtn = document.createElement("button");
      copyBtn.type = "button";
      copyBtn.className = "cheat-copy";
      copyBtn.textContent = "Copiar";
      copyBtn.addEventListener("click", () => copyText(item.code, "Fragmento copiado"));
      head.append(lbl, copyBtn);

      const pre = document.createElement("pre");
      pre.className = "cheat-code";
      const cheatSyntax =
        state.activeLangId === "wpf"
          ? (item.code.trimStart().startsWith("<") || item.code.includes("=\"") ? "xaml" : "csharp")
          : state.activeLangMeta?.syntax;
      pre.innerHTML = highlightCode(item.code, cheatSyntax);
      card.append(head, pre);
      el.cheatsheetBody.appendChild(card);
    }
  }

  // ==========================================================================
  // Divisor redimensionable del taller
  // ==========================================================================
  function initSplitResizer() {
    let dragging = false;

    const onMove = (clientX) => {
      const sidebarWidth =
        window.innerWidth > 1120 && !state.focusMode ? el.sidebar.getBoundingClientRect().width : 0;
      const available = window.innerWidth - sidebarWidth - 6;
      if (available <= 0) return;
      const ratio = ((clientX - sidebarWidth) / available) * 100;
      state.splitRatio = Math.min(66, Math.max(30, Math.round(ratio * 10) / 10));
      document.documentElement.style.setProperty("--split-left", `${state.splitRatio}fr`);
      document.documentElement.style.setProperty(
        "--split-right",
        `${Math.round((100 - state.splitRatio) * 10) / 10}fr`
      );
    };

    el.splitResizer.addEventListener("pointerdown", (e) => {
      dragging = true;
      el.splitResizer.classList.add("is-dragging");
      el.splitResizer.setPointerCapture(e.pointerId);
    });

    el.splitResizer.addEventListener("pointermove", (e) => {
      if (dragging) onMove(e.clientX);
    });

    const stop = () => {
      if (!dragging) return;
      dragging = false;
      el.splitResizer.classList.remove("is-dragging");
      saveStorage();
    };
    el.splitResizer.addEventListener("pointerup", stop);
    el.splitResizer.addEventListener("pointercancel", stop);

    el.splitResizer.addEventListener("keydown", (e) => {
      if (e.key === "ArrowLeft") {
        state.splitRatio = Math.max(30, state.splitRatio - 2);
        applyPreferences();
        saveStorage();
      } else if (e.key === "ArrowRight") {
        state.splitRatio = Math.min(66, state.splitRatio + 2);
        applyPreferences();
        saveStorage();
      }
    });
  }

  function openMobileSidebar() {
    el.sidebar.classList.add("is-open");
    el.sidebarBackdrop.hidden = false;
    el.menuToggle.setAttribute("aria-expanded", "true");
  }

  function closeMobileSidebar() {
    el.sidebar.classList.remove("is-open");
    el.sidebarBackdrop.hidden = true;
    el.menuToggle.setAttribute("aria-expanded", "false");
  }

  // ==========================================================================
  // Carga dinámica de curso por lenguaje
  // ==========================================================================
  async function loadCourse(langId) {
    const resp = await fetch(`/api/courses/${encodeURIComponent(langId)}`);
    if (!resp.ok) throw new Error(`No se pudo cargar el curso '${langId}'`);
    const data = await resp.json();

    state.activeLangId = langId;
    state.activeLangMeta = data.language || state.languages.find((l) => l.id === langId) || null;
    state.modules = data.modules || [];
    state.lessons = data.lessons || [];
    state.playgroundMeta = data.playground || { files: {}, templates: [] };
    state.cheatsheet = data.cheatsheet || [];
    state.cheatsheetTab = "";
    state.demoCode = state.activeLangMeta?.demo_code || DEFAULT_HERO_DEMO;
    state.demoFilename = state.activeLangMeta?.demo_filename || "hola_python.py";
    state.moduleAccentMap = {};
    for (const m of state.modules) state.moduleAccentMap[m.name] = m.accent;

    applyLanguageTheme(state.activeLangMeta);
    updateGlobalProgress();
    saveStorage();

    const savedId = langProg(langId).currentId;
    const initialId =
      savedId && state.lessons.some((l) => l.id === savedId) ? savedId : state.lessons[0]?.id;
    if (initialId) selectLesson(initialId);
    initPlaygroundUI();
  }

  // ==========================================================================
  // Búsqueda global (Ctrl + K), Quiz relámpago y Temporizador Pomodoro
  // ==========================================================================
  async function ensureCatalogIndex() {
    if (state.catalogIndex && state.catalogIndex.length > 0) return state.catalogIndex;
    try {
      const r = await fetch("/api/search-index");
      if (r.ok) {
        const d = await r.json();
        state.catalogIndex = d.items || [];
      }
    } catch (_) {
      // Silencioso: si falla usa las lecciones del curso activo
    }
    return state.catalogIndex;
  }

  async function openCmdPalette() {
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    if (el.quickQuizModal) el.quickQuizModal.hidden = true;
    el.modalBackdrop.hidden = false;
    el.cmdPaletteModal.hidden = false;
    el.cmdSearchInput.value = "";
    state.cmdSelected = 0;
    await ensureCatalogIndex();
    renderCmdResults("");
    setTimeout(() => el.cmdSearchInput.focus(), 10);
  }

  function renderCmdResults(rawQuery) {
    const q = String(rawQuery || "").trim().toLowerCase();
    const actions = [
      {
        kind: "action",
        badge: "QZ",
        bg: "#f59e0b",
        fg: "#111a2e",
        title: "Iniciar quiz relámpago",
        sub: "6 preguntas aleatorias de repaso rápido",
        run: () => openQuickQuiz("active"),
      },
      {
        kind: "action",
        badge: "LAB",
        bg: "#0d9488",
        fg: "#ffffff",
        title: `Abrir laboratorio libre de ${state.activeLangMeta?.name || "código"}`,
        sub: "Prueba código y plantillas sin restricciones",
        run: () => {
          closeAllModals();
          setView("playground");
        },
      },
      {
        kind: "action",
        badge: "CH",
        bg: "#6d28d9",
        fg: "#ffffff",
        title: "Abrir chuleta rápida",
        sub: "Sintaxis esencial lista para copiar",
        run: () => {
          closeAllModals();
          openCheatsheet();
        },
      },
      {
        kind: "action",
        badge: "TM",
        bg: "#1e293b",
        fg: "#f8fafc",
        title: state.theme === "light" ? "Activar tema oscuro" : "Activar tema claro",
        sub: "Cambia la apariencia de toda la academia",
        run: () => {
          state.theme = state.theme === "light" ? "dark" : "light";
          applyPreferences();
          saveStorage();
          closeAllModals();
        },
      },
      {
        kind: "action",
        badge: "EQ",
        bg: "#7c3aed",
        fg: "#ffffff",
        title: "Comparar sintaxis (Equivalencias)",
        sub: "Ver 2 lenguajes lado a lado en 8 temas clave",
        run: () => openCompareModal(),
      },
      {
        kind: "action",
        badge: "FC",
        bg: "#059669",
        fg: "#ffffff",
        title: "Abrir Flashcards de repaso",
        sub: "Tarjetas con repetición espaciada (Espacio para girar)",
        run: () => openFlashcardsModal("all"),
      },
      {
        kind: "action",
        badge: "DB",
        bg: "#0f766e",
        fg: "#ffffff",
        title: "Consola SQLite y cliente HTTP REST",
        sub: "Ejecuta SQL real en memoria o prueba /api/mock/...",
        run: () => openApiSqlModal("sql"),
      },
      {
        kind: "action",
        badge: "RN",
        bg: "#b45309",
        fg: "#fef3c7",
        title: "Abrir reto aleatorio",
        sub: "Elige una lección pendiente al azar entre los 8 cursos",
        run: () => {
          closeAllModals();
          launchRandomChallenge("all");
        },
      },
      {
        kind: "action",
        badge: "IA",
        bg: "#6d28d9",
        fg: "#ffffff",
        title: "Abrir Tutor IA (Gemini)",
        sub: "Pide pistas adaptadas a tu avance sin spoilers ni solución regalada",
        run: () => {
          closeAllModals();
          openTutorDrawer();
        },
      },
      {
        kind: "action",
        badge: "EX",
        bg: "#e11d48",
        fg: "#ffffff",
        title: "Modo examen cronometrado",
        sub: "3 o 5 ejercicios reales sin pistas ni solución, nota sobre 10",
        run: () => openExamModal(),
      },
      {
        kind: "action",
        badge: "+E",
        bg: "#0d9488",
        fg: "#ffffff",
        title: "Creador de ejercicios propios",
        sub: "Crea, ejecuta y corrige tus propios retos guardados en disco",
        run: () => openCustomExModal(),
      },
      {
        kind: "action",
        badge: "ST",
        bg: "#0284c7",
        fg: "#ffffff",
        title: "Ver estadísticas detalladas",
        sub: "Progreso por lenguaje, récords y siguiente curso recomendado",
        run: () => openStatsModal(),
      },
      {
        kind: "action",
        badge: "KB",
        bg: "#475569",
        fg: "#ffffff",
        title: "Atajos de teclado del editor",
        sub: "Ctrl+Espacio, Shift+Alt+F, Ctrl+/, Ctrl+D y más",
        run: () => openShortcutsModal(),
      },
      {
        kind: "action",
        badge: "OK",
        bg: "#334155",
        fg: "#ffffff",
        title: "Diagnóstico del entorno local",
        sub: "Comprueba Python, SQLite, .NET 10, Kotlin y autoguardado",
        run: () => openHealthModal(false),
      },
      {
        kind: "action",
        badge: "NB",
        bg: "#0284c7",
        fg: "#ffffff",
        title: "Abrir mi cuaderno de apuntes",
        sub: "Ver apuntes y lecciones guardadas + exportar a Markdown",
        run: () => openNotebookModal(),
      },
      {
        kind: "action",
        badge: "DP",
        bg: "#e11d48",
        fg: "#ffffff",
        title: "Ver diploma y resumen imprimible",
        sub: "Descarga tu progreso en SVG o imprímelo en PDF",
        run: () => openCertificateModal(),
      },
      {
        kind: "action",
        badge: "25",
        bg: "#059669",
        fg: "#ffffff",
        title: "Iniciar temporizador Pomodoro (25 min)",
        sub: "Sesión de enfoque sin distracciones",
        run: () => {
          closeAllModals();
          startPomoPreset(25, "focus", true);
        },
      },
    ];

    const matchedActions = q
      ? actions.filter((a) => `${a.title} ${a.sub}`.toLowerCase().includes(q))
      : actions.slice(0, 3);

    const pool = state.catalogIndex || [];
    const matchedLessons = (q
      ? pool.filter((item) =>
          `${item.lang_name} ${item.lang_short} ${item.index} ${item.title} ${item.module} ${item.level} ${item.summary}`
            .toLowerCase()
            .includes(q)
        )
      : pool.filter((item) => item.lang_id === state.activeLangId).slice(0, 8)
    ).slice(0, 18);

    const flat = [];
    el.cmdResultsList.innerHTML = "";

    const appendGroup = (label, rows) => {
      if (!rows.length) return;
      const g = document.createElement("div");
      g.className = "cmd-group-label";
      g.textContent = label;
      el.cmdResultsList.appendChild(g);
      for (const r of rows) {
        const idx = flat.length;
        flat.push(r);
        const btn = document.createElement("button");
        btn.type = "button";
        btn.role = "option";
        btn.dataset.cmdIdx = String(idx);
        btn.className = `cmd-item ${idx === state.cmdSelected ? "is-active" : ""}`;
        btn.innerHTML = `
          <span class="cmd-badge" style="background:${escapeHtml(r.bg)};color:${escapeHtml(r.fg)}">${escapeHtml(r.badge)}</span>
          <span class="cmd-item-copy">
            <strong>${escapeHtml(r.title)}</strong>
            <span>${escapeHtml(r.sub)}</span>
          </span>
          ${r.tag ? `<span class="cmd-item-tag ${r.done ? "is-done" : ""}">${escapeHtml(r.tag)}</span>` : ""}
        `;
        btn.addEventListener("mouseenter", () => {
          state.cmdSelected = idx;
          updateCmdSelection();
        });
        btn.addEventListener("click", () => r.run());
        el.cmdResultsList.appendChild(btn);
      }
    };

    appendGroup(
      q ? `Lecciones (${matchedLessons.length})` : `Lecciones de ${state.activeLangMeta?.name || "tu curso"}`,
      matchedLessons.map((item) => {
        const done = isLessonDone(item.id, item.lang_id);
        const star = isLessonStarred(item.id, item.lang_id);
        return {
          badge: item.lang_short,
          bg: item.badge_bg || item.color || "#2058ec",
          fg: item.badge_fg || "#ffffff",
          title: `${item.index}. ${item.title}${star ? " ★" : ""}`,
          sub: `${item.lang_name}, ${item.module} (${item.level})`,
          tag: done ? "Completada" : item.duration,
          done,
          run: async () => {
            closeAllModals();
            if (item.lang_id !== state.activeLangId) {
              await loadCourse(item.lang_id);
            }
            selectLesson(item.id);
            setView("lesson");
          },
        };
      })
    );

    appendGroup("Acciones rápidas", matchedActions);

    if (flat.length === 0) {
      el.cmdResultsList.innerHTML =
        '<div class="console-empty">No hay lecciones ni acciones que coincidan con esa búsqueda.</div>';
    }

    state.cmdItems = flat;
    state.cmdSelected = Math.min(state.cmdSelected, Math.max(0, flat.length - 1));
    updateCmdSelection();
    if (el.cmdCountLabel) {
      el.cmdCountLabel.textContent = `${pool.length} lecciones indexadas`;
    }
  }

  function updateCmdSelection() {
    const nodes = el.cmdResultsList.querySelectorAll(".cmd-item");
    nodes.forEach((n) => {
      const active = Number(n.dataset.cmdIdx) === state.cmdSelected;
      n.classList.toggle("is-active", active);
      if (active) n.scrollIntoView({ block: "nearest" });
    });
  }

  // --- Quiz relámpago ---
  async function openQuickQuiz(initialScope = "all") {
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    if (el.cmdPaletteModal) el.cmdPaletteModal.hidden = true;
    await ensureCatalogIndex();
    const scope = initialScope === "active" ? state.activeLangId : initialScope;
    el.modalBackdrop.hidden = false;
    el.quickQuizModal.hidden = false;
    startQuickQuiz(scope);
  }

  function startQuickQuiz(scope) {
    const pool = (state.catalogIndex || []).filter(
      (item) => item.quiz && (scope === "all" || item.lang_id === scope)
    );
    const shuffled = [...pool].sort(() => Math.random() - 0.5).slice(0, Math.min(6, pool.length));
    state.qq = {
      scope,
      questions: shuffled,
      idx: 0,
      score: 0,
      picked: null,
      done: false,
    };
    renderQqScopeBar();
    renderQqBody();
  }

  function renderQqScopeBar() {
    if (!el.qqScopeBar || !state.qq) return;
    el.qqScopeBar.innerHTML = "";
    const scopes = [
      { id: "all", label: "Todos (mezcla)" },
      ...state.languages.map((l) => ({ id: l.id, label: l.name })),
    ];
    for (const s of scopes) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `qq-scope-pill ${state.qq.scope === s.id ? "is-active" : ""}`;
      btn.textContent = s.label;
      btn.addEventListener("click", () => startQuickQuiz(s.id));
      el.qqScopeBar.appendChild(btn);
    }
  }

  function renderQqBody() {
    const qq = state.qq;
    if (!qq || !el.qqBody) return;
    el.qqBody.innerHTML = "";

    if (qq.questions.length === 0) {
      el.qqBody.innerHTML = '<div class="console-empty">No se encontraron preguntas para este filtro.</div>';
      return;
    }

    if (qq.done) {
      const total = qq.questions.length;
      const pct = Math.round((qq.score / total) * 100);
      const prevBest = state.quizBest[qq.scope] || 0;
      if (qq.score > prevBest) {
        state.quizBest[qq.scope] = qq.score;
        saveStorage();
      }
      if (pct === 100 && !qq.celebrated) {
        qq.celebrated = true;
        playVictorySound();
        launchConfetti();
      }
      const best = Math.max(prevBest, qq.score);
      const msg =
        pct === 100
          ? "Puntuación perfecta. Dominas estos conceptos."
          : pct >= 67
          ? "Buen resultado. Sigue afianzando los detalles."
          : "Repasa las lecciones falladas y prueba otra tanda.";

      const box = document.createElement("div");
      box.className = "qq-summary";
      box.innerHTML = `
        <span class="level-tag">Récord en este modo: ${best} / ${total}</span>
        <div class="qq-score-big">${qq.score} / ${total}</div>
        <p class="qq-sub">${escapeHtml(msg)} (${pct}%)</p>
      `;
      const acts = document.createElement("div");
      acts.className = "qq-summary-actions";
      const againBtn = document.createElement("button");
      againBtn.type = "button";
      againBtn.className = "btn-grade";
      againBtn.textContent = "Nueva tanda aleatoria";
      againBtn.addEventListener("click", () => startQuickQuiz(qq.scope));
      const closeBtn = document.createElement("button");
      closeBtn.type = "button";
      closeBtn.className = "secondary-btn";
      closeBtn.textContent = "Cerrar";
      closeBtn.addEventListener("click", closeAllModals);
      acts.append(againBtn, closeBtn);
      box.appendChild(acts);
      el.qqBody.appendChild(box);
      return;
    }

    const item = qq.questions[qq.idx];
    const q = item.quiz;
    const pctBar = Math.round(((qq.idx + (qq.picked !== null ? 1 : 0)) / qq.questions.length) * 100);

    const meta = document.createElement("div");
    meta.className = "qq-meta-row";
    meta.innerHTML = `
      <span><strong>${escapeHtml(item.lang_name)}</strong>, lección ${item.index}: ${escapeHtml(item.title)}</span>
      <span>Pregunta ${qq.idx + 1} de ${qq.questions.length} (${qq.score} aciertos)</span>
    `;

    const bar = document.createElement("div");
    bar.className = "qq-bar-track";
    bar.innerHTML = `<div class="qq-bar-fill" style="width:${pctBar}%"></div>`;

    const question = document.createElement("p");
    question.className = "quiz-question";
    question.innerHTML = formatRichText(q.question);

    const opts = document.createElement("div");
    opts.className = "quiz-options";
    const letters = ["A", "B", "C", "D"];
    q.options.forEach((optText, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "quiz-option";
      const badge = document.createElement("span");
      badge.className = "quiz-letter";
      badge.textContent = letters[i] || String(i + 1);
      const txt = document.createElement("span");
      txt.innerHTML = formatRichText(optText);

      if (qq.picked !== null) {
        btn.disabled = true;
        if (i === q.answer) {
          btn.classList.add("is-correct");
          badge.textContent = "✓";
        } else if (i === qq.picked) {
          btn.classList.add("is-wrong");
          badge.textContent = "✕";
        }
      }
      btn.append(badge, txt);
      btn.addEventListener("click", () => {
        if (qq.picked !== null) return;
        qq.picked = i;
        if (i === q.answer) {
          qq.score++;
          recordActivityDay(1);
          langProg(item.lang_id).quizzesDone[item.id] = i;
          saveStorage();
        }
        renderQqBody();
      });
      opts.appendChild(btn);
    });

    el.qqBody.append(meta, bar, question, opts);

    if (qq.picked !== null) {
      const fb = document.createElement("p");
      fb.className = "quiz-feedback";
      fb.innerHTML =
        qq.picked === q.answer
          ? `<strong>Correcto.</strong> ${formatRichText(q.explanation)}`
          : `<strong>No exactamente.</strong> ${formatRichText(q.explanation)}`;
      el.qqBody.appendChild(fb);

      const foot = document.createElement("div");
      foot.className = "qq-footer-row";
      const goLessonBtn = document.createElement("button");
      goLessonBtn.type = "button";
      goLessonBtn.className = "ghost-btn";
      goLessonBtn.textContent = "Abrir esta lección";
      goLessonBtn.addEventListener("click", async () => {
        closeAllModals();
        if (item.lang_id !== state.activeLangId) await loadCourse(item.lang_id);
        selectLesson(item.id);
        setView("lesson");
      });
      const nextBtn = document.createElement("button");
      nextBtn.type = "button";
      nextBtn.className = "btn-grade";
      nextBtn.textContent = qq.idx + 1 < qq.questions.length ? "Siguiente pregunta" : "Ver resultado";
      nextBtn.addEventListener("click", () => {
        if (qq.idx + 1 < qq.questions.length) {
          qq.idx++;
          qq.picked = null;
        } else {
          qq.done = true;
        }
        renderQqBody();
      });
      foot.append(goLessonBtn, nextBtn);
      el.qqBody.appendChild(foot);
    }
  }

  // --- Temporizador Pomodoro ---
  const pomo = {
    mode: "focus",
    totalSec: 25 * 60,
    leftSec: 25 * 60,
    running: false,
    timerId: null,
  };

  function formatMMSS(sec) {
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${String(m).padStart(2, "0")}:${String(r).padStart(2, "0")}`;
  }

  function renderPomoUI() {
    if (!el.pomoBtn) return;
    const today = todayKey();
    if (state.pomoDate !== today) {
      state.pomoDate = today;
      state.pomoSessions = 0;
    }
    const text = formatMMSS(pomo.leftSec);
    if (el.pomoLabel) el.pomoLabel.textContent = text;
    if (el.pomoClock) el.pomoClock.textContent = text;
    if (el.pomoModeTitle) {
      el.pomoModeTitle.textContent = pomo.mode === "break" ? "Pausa breve" : "Sesión de enfoque";
    }
    if (el.pomoSessionsTag) {
      el.pomoSessionsTag.textContent = `${state.pomoSessions} hoy`;
    }
    if (el.pomoToggleBtn) {
      el.pomoToggleBtn.textContent = pomo.running ? "Pausar" : "Iniciar";
    }
    el.pomoBtn.classList.toggle("is-running", pomo.running && pomo.mode === "focus");
    el.pomoBtn.classList.toggle("is-break", pomo.running && pomo.mode === "break");
  }

  function playGentleChime() {
    if (!state.soundEnabled) return;
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(587.33, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(880, ctx.currentTime + 0.18);
      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.45);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.46);
    } catch (_) {
      // Sin audio disponible
    }
  }

  function stopPomoInterval() {
    if (pomo.timerId) {
      clearInterval(pomo.timerId);
      pomo.timerId = null;
    }
    pomo.running = false;
  }

  function startPomoPreset(mins, mode, autoStart = false) {
    stopPomoInterval();
    pomo.mode = mode;
    pomo.totalSec = mins * 60;
    pomo.leftSec = mins * 60;
    el.pomoPresets.forEach((b) => b.classList.toggle("is-active", Number(b.dataset.mins) === mins));
    if (autoStart) togglePomoRunning();
    else renderPomoUI();
  }

  function togglePomoRunning() {
    if (pomo.running) {
      stopPomoInterval();
      renderPomoUI();
      return;
    }
    if (pomo.leftSec <= 0) pomo.leftSec = pomo.totalSec;
    pomo.running = true;
    pomo.timerId = setInterval(() => {
      pomo.leftSec--;
      if (pomo.leftSec <= 0) {
        stopPomoInterval();
        playGentleChime();
        if (pomo.mode === "focus") {
          state.pomoDate = todayKey();
          state.pomoSessions = (state.pomoSessions || 0) + 1;
          recordActivityDay(2);
          saveStorage();
          showToast("Sesión de enfoque completada. Tómate 5 min de pausa.", "pass");
          startPomoPreset(5, "break", false);
        } else {
          showToast("Pausa terminada. Listo para volver al código.", "pass");
          startPomoPreset(25, "focus", false);
        }
        return;
      }
      renderPomoUI();
    }, 1000);
    renderPomoUI();
  }

  function closePomoPopover() {
    if (!el.pomoPopover) return;
    el.pomoPopover.hidden = true;
    el.pomoBtn.setAttribute("aria-expanded", "false");
  }

  // --- Reto aleatorio inteligente ---
  async function launchRandomChallenge(scope = "all") {
    await ensureCatalogIndex();
    const pool = (state.catalogIndex || []).filter(
      (item) => scope === "all" || item.lang_id === scope
    );
    if (!pool.length) {
      showToast("No hay lecciones disponibles");
      return;
    }
    const starredPending = pool.filter(
      (x) => isLessonStarred(x.id, x.lang_id) && !isLessonDone(x.id, x.lang_id)
    );
    const pending = pool.filter((x) => !isLessonDone(x.id, x.lang_id));
    const candidates = starredPending.length ? starredPending : (pending.length ? pending : pool);
    const pick = candidates[Math.floor(Math.random() * candidates.length)];
    if (pick.lang_id !== state.activeLangId) {
      await loadCourse(pick.lang_id);
    }
    selectLesson(pick.id);
    setView("lesson");
    showToast(`Reto elegido: ${pick.lang_name} — ${pick.index}. ${pick.title}`);
  }

  // --- Cuaderno global de apuntes y guardadas (.md export) ---
  async function openNotebookModal() {
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    if (el.cmdPaletteModal) el.cmdPaletteModal.hidden = true;
    if (el.quickQuizModal) el.quickQuizModal.hidden = true;
    if (el.certificateModal) el.certificateModal.hidden = true;
    await ensureCatalogIndex();
    el.modalBackdrop.hidden = false;
    el.notebookModal.hidden = false;
    renderNotebookModal();
  }

  function collectNotebookEntries() {
    const out = [];
    for (const item of state.catalogIndex || []) {
      const p = langProg(item.lang_id);
      const note = String(p.notes?.[item.id] || "").trim();
      const starred = (p.bookmarks || []).includes(item.id);
      if (note || starred) {
        out.push({ item, note, starred, done: isLessonDone(item.id, item.lang_id) });
      }
    }
    return out;
  }

  function renderNotebookModal() {
    if (!el.nbFilterBar || !el.nbBody) return;
    const all = collectNotebookEntries();
    if (el.nbSub) {
      const nNotes = all.filter((e) => e.note).length;
      const nStars = all.filter((e) => e.starred).length;
      el.nbSub.textContent = `${nNotes} apunte${nNotes === 1 ? "" : "s"} y ${nStars} lección${nStars === 1 ? "" : "es"} guardada${nStars === 1 ? "" : "s"} en ${state.languages.length} lenguajes.`;
    }

    el.nbFilterBar.innerHTML = "";
    const types = [
      { id: "all", label: "Todo" },
      { id: "notes", label: "Con apuntes" },
      { id: "starred", label: "Guardadas ★" },
    ];
    for (const tp of types) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = `qq-scope-pill ${state.nbType === tp.id ? "is-active" : ""}`;
      b.textContent = tp.label;
      b.addEventListener("click", () => {
        state.nbType = tp.id;
        renderNotebookModal();
      });
      el.nbFilterBar.appendChild(b);
    }

    const langScopes = [{ id: "all", label: "Todos" }, ...state.languages.map((l) => ({ id: l.id, label: l.short.toUpperCase() }))];
    for (const ls of langScopes) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = `qq-scope-pill ${state.nbLang === ls.id ? "is-active" : ""}`;
      b.textContent = ls.label;
      b.addEventListener("click", () => {
        state.nbLang = ls.id;
        renderNotebookModal();
      });
      el.nbFilterBar.appendChild(b);
    }

    const filtered = all.filter((e) => {
      if (state.nbLang !== "all" && e.item.lang_id !== state.nbLang) return false;
      if (state.nbType === "notes" && !e.note) return false;
      if (state.nbType === "starred" && !e.starred) return false;
      return true;
    });

    el.nbBody.innerHTML = "";
    if (!filtered.length) {
      el.nbBody.innerHTML =
        '<div class="console-empty">Todavía no tienes apuntes ni lecciones guardadas para este filtro. Abre cualquier lección en el Taller y pulsa «Guardar» o escribe en «Mis apuntes».</div>';
      return;
    }

    for (const entry of filtered) {
      const { item, note, starred, done } = entry;
      const card = document.createElement("div");
      card.className = "nb-card";

      const head = document.createElement("div");
      head.className = "nb-card-head";
      const left = document.createElement("div");
      left.className = "nb-card-left";
      left.innerHTML = `
        <span class="cmd-badge" style="background:${escapeHtml(item.badge_bg || item.color)};color:${escapeHtml(item.badge_fg || "#fff")}">${escapeHtml(item.lang_short)}</span>
        <strong>${item.index}. ${escapeHtml(item.title)}${starred ? ' <span class="star-mini">★</span>' : ""}</strong>
        ${done ? '<span class="status-pill status-pill-pass">Completada</span>' : ""}
      `;
      const goBtn = document.createElement("button");
      goBtn.type = "button";
      goBtn.className = "copy-code-btn";
      goBtn.textContent = "Abrir lección";
      goBtn.addEventListener("click", async () => {
        closeAllModals();
        if (item.lang_id !== state.activeLangId) await loadCourse(item.lang_id);
        selectLesson(item.id);
        setView("lesson");
      });
      head.append(left, goBtn);
      card.appendChild(head);

      if (note) {
        const p = document.createElement("p");
        p.className = "nb-note-text";
        p.textContent = note;
        card.appendChild(p);
      }
      el.nbBody.appendChild(card);
    }
  }

  function exportNotebookMarkdown() {
    const all = collectNotebookEntries();
    if (!all.length) {
      showToast("No hay apuntes ni guardadas para exportar");
      return;
    }
    const lines = [
      "# Mi cuaderno — Taller de Código",
      "",
      `Exportado el ${new Date().toLocaleDateString("es-ES", { dateStyle: "long" })}.`,
      "",
    ];
    let curLang = "";
    for (const e of all) {
      if (e.item.lang_name !== curLang) {
        curLang = e.item.lang_name;
        lines.push(`## ${curLang}`, "");
      }
      const marks = [e.starred ? "★ Guardada" : "", e.done ? "✓ Completada" : ""].filter(Boolean).join(", ");
      lines.push(`### ${e.item.index}. ${e.item.title}${marks ? ` (${marks})` : ""}`);
      lines.push(`*${e.item.module} — ${e.item.level}*`, "");
      if (e.note) lines.push(e.note, "");
    }
    downloadFile("mis-apuntes-taller-codigo.md", lines.join("\n"), "text/markdown;charset=utf-8");
    showToast("Cuaderno exportado en Markdown", "pass");
  }

  // --- Diploma / Resumen visual SVG imprimible ---
  function openCertificateModal() {
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    if (el.cmdPaletteModal) el.cmdPaletteModal.hidden = true;
    if (el.quickQuizModal) el.quickQuizModal.hidden = true;
    if (el.notebookModal) el.notebookModal.hidden = true;
    if (el.certNameInput) el.certNameInput.value = state.studentName || "";
    el.modalBackdrop.hidden = false;
    el.certificateModal.hidden = false;
    renderCertificateModal();
  }

  function buildCertificateSvg() {
    const esc = escapeHtml;
    const langs = state.languages.filter((l) => l.status === "available");
    const student = (state.studentName || "").trim() || "Estudiante de Taller de Código";
    const dateTxt = new Date().toLocaleDateString("es-ES", { day: "numeric", month: "long", year: "numeric" });
    let totalL = 0;
    let totalD = 0;
    let totalQ = 0;
    let completedCourses = 0;
    for (const l of langs) {
      const p = langProg(l.id);
      totalL += l.lesson_count || 0;
      totalD += p.completed.length;
      totalQ += Object.keys(p.quizzesDone || {}).length;
      if (l.lesson_count > 0 && p.completed.length >= l.lesson_count) completedCourses++;
    }
    const pct = totalL ? Math.round((totalD / totalL) * 100) : 0;
    const streak = computeStreakDays();
    const w = 860;
    const h = 500;
    const rowsSvg = langs
      .map((l, i) => {
        const col = i % 2 === 0 ? 58 : 448;
        const rowY = 264 + Math.floor(i / 2) * 52;
        const done = langProg(l.id).completed.length;
        const cnt = l.lesson_count || 1;
        const p = Math.round((done / cnt) * 100);
        const cHex = l.theme?.primary || "#2058EC";
        const barW = Math.round((352 * p) / 100);
        return `
          <text x="${col}" y="${rowY}" font-family="Segoe UI,system-ui,sans-serif" font-size="13" font-weight="700" fill="#0F172A">${esc(l.name)}</text>
          <text x="${col + 352}" y="${rowY}" text-anchor="end" font-family="Consolas,monospace" font-size="12" font-weight="700" fill="${esc(cHex)}">${done}/${cnt} (${p}%)</text>
          <rect x="${col}" y="${rowY + 9}" width="352" height="10" rx="5" fill="#E2E8F0"/>
          ${barW > 0 ? `<rect x="${col}" y="${rowY + 9}" width="${barW}" height="10" rx="5" fill="${esc(cHex)}"/>` : ""}
        `;
      })
      .join("");

    const heading =
      completedCourses > 0
        ? `Certificado de aprovechamiento (${completedCourses} curso${completedCourses === 1 ? "" : "s"} completado${completedCourses === 1 ? "" : "s"})`
        : "Informe de progreso en academia local";

    return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
      <defs>
        <linearGradient id="certTop" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#2058EC"/>
          <stop offset="22%" stop-color="#7C3AED"/>
          <stop offset="44%" stop-color="#0284C7"/>
          <stop offset="66%" stop-color="#E11D48"/>
          <stop offset="84%" stop-color="#059669"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="${w}" height="${h}" fill="#FFFFFF"/>
      <rect x="16" y="16" width="${w - 32}" height="${h - 32}" rx="16" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
      <rect x="16" y="16" width="${w - 32}" height="10" rx="5" fill="url(#certTop)"/>
      <text x="58" y="72" font-family="Segoe UI,system-ui,sans-serif" font-size="14" font-weight="700" fill="#0F172A">Taller de Código</text>
      <text x="${w - 58}" y="72" text-anchor="end" font-family="Segoe UI,system-ui,sans-serif" font-size="12.5" fill="#475569">${esc(dateTxt)}</text>
      <text x="58" y="114" font-family="Segoe UI,system-ui,sans-serif" font-size="13.5" font-weight="600" fill="#2058EC">${esc(heading)}</text>
      <text x="58" y="158" font-family="Segoe UI,system-ui,sans-serif" font-size="34" font-weight="700" fill="#0F172A">${esc(student)}</text>
      <line x1="58" y1="176" x2="${w - 58}" y2="176" stroke="#CBD5E1" stroke-width="1.2"/>
      <rect x="58" y="192" width="170" height="46" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="74" y="213" font-family="Consolas,monospace" font-size="18" font-weight="700" fill="#0F172A">${totalD} / ${totalL}</text>
      <text x="74" y="229" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#64748B">Lecciones superadas</text>
      <rect x="242" y="192" width="140" height="46" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="258" y="213" font-family="Consolas,monospace" font-size="18" font-weight="700" fill="#059669">${pct}%</text>
      <text x="258" y="229" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#64748B">Avance global</text>
      <rect x="396" y="192" width="150" height="46" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="412" y="213" font-family="Consolas,monospace" font-size="18" font-weight="700" fill="#7C3AED">${totalQ}</text>
      <text x="412" y="229" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#64748B">Quizzes respondidos</text>
      <rect x="560" y="192" width="140" height="46" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="576" y="213" font-family="Consolas,monospace" font-size="18" font-weight="700" fill="#B45309">${streak} ${streak === 1 ? "día" : "días"}</text>
      <text x="576" y="229" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#64748B">Racha activa</text>
      ${rowsSvg}
      <text x="58" y="${h - 36}" font-family="Segoe UI,system-ui,sans-serif" font-size="11" fill="#64748B">Verificación determinista local sin IA — Python, C#, WPF, Kotlin, Visual Basic y AL</text>
    </svg>`;
  }

  function renderCertificateModal() {
    if (!el.certCardHost) return;
    el.certCardHost.innerHTML = buildCertificateSvg();
  }

  // --- Sonido de victoria y confetti ligero ---
  function playVictorySound() {
    if (!state.soundEnabled) return;
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const notes = [523.25, 659.25, 783.99];
      notes.forEach((freq, i) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = "triangle";
        const t = ctx.currentTime + i * 0.08;
        osc.frequency.setValueAtTime(freq, t);
        gain.gain.setValueAtTime(0.06, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.34);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(t);
        osc.stop(t + 0.36);
      });
    } catch (_) {
      // Sin Web Audio
    }
  }

  function launchConfetti() {
    if (!el.confettiLayer) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const colors = ["#2058ec", "#7c3aed", "#0284c7", "#e11d48", "#059669", "#f59e0b"];
    const frag = document.createDocumentFragment();
    const pieces = [];
    for (let i = 0; i < 28; i++) {
      const p = document.createElement("span");
      p.className = "confetti-piece";
      p.style.left = `${8 + Math.random() * 84}%`;
      p.style.background = colors[i % colors.length];
      p.style.animationDelay = `${Math.random() * 0.25}s`;
      p.style.animationDuration = `${1.05 + Math.random() * 0.55}s`;
      frag.appendChild(p);
      pieces.push(p);
    }
    el.confettiLayer.appendChild(frag);
    setTimeout(() => pieces.forEach((p) => p.remove()), 1900);
  }

  // --- Barra Buscar / Reemplazar en editores ---
  function initFindBar({ barId, findId, repId, countId, nextId, repOneId, repAllId, closeId, textarea, getCtrl, onChange }) {
    const bar = document.getElementById(barId);
    const fIn = document.getElementById(findId);
    const rIn = document.getElementById(repId);
    const cnt = document.getElementById(countId);
    const bNext = document.getElementById(nextId);
    const bOne = document.getElementById(repOneId);
    const bAll = document.getElementById(repAllId);
    const bClose = document.getElementById(closeId);
    if (!bar || !fIn || !textarea) return { open: () => {}, close: () => {}, isOpen: () => false };

    function countMatches() {
      const q = fIn.value;
      if (!q) {
        cnt.textContent = "0";
        return 0;
      }
      const low = textarea.value.toLowerCase();
      const ql = q.toLowerCase();
      let c = 0;
      let i = 0;
      while ((i = low.indexOf(ql, i)) !== -1) {
        c++;
        i += ql.length;
      }
      cnt.textContent = String(c);
      return c;
    }

    function findNext() {
      const q = fIn.value;
      if (!q) return;
      const low = textarea.value.toLowerCase();
      const ql = q.toLowerCase();
      const from = textarea.selectionEnd || 0;
      let idx = low.indexOf(ql, from);
      if (idx === -1) idx = low.indexOf(ql, 0);
      if (idx === -1) {
        showToast("Sin coincidencias");
        return;
      }
      textarea.focus();
      textarea.selectionStart = idx;
      textarea.selectionEnd = idx + q.length;
      const lineBefore = textarea.value.slice(0, idx).split("\n").length;
      textarea.scrollTop = Math.max(0, (lineBefore - 4) * state.fontSize * EDITOR_LINE_HEIGHT);
      const ctrl = getCtrl();
      if (ctrl) ctrl.syncScroll();
    }

    function open() {
      bar.hidden = false;
      const sel = textarea.value.slice(textarea.selectionStart, textarea.selectionEnd);
      if (sel && !sel.includes("\n") && sel.length <= 40) fIn.value = sel;
      countMatches();
      setTimeout(() => {
        fIn.focus();
        fIn.select();
      }, 10);
    }

    function close() {
      bar.hidden = true;
      textarea.focus();
    }

    fIn.addEventListener("input", countMatches);
    fIn.addEventListener("keydown", (e) => {
      if (e.key === "Enter") { e.preventDefault(); findNext(); }
      else if (e.key === "Escape") { e.preventDefault(); close(); }
    });
    rIn.addEventListener("keydown", (e) => {
      if (e.key === "Escape") { e.preventDefault(); close(); }
    });
    bNext.addEventListener("click", findNext);
    bOne.addEventListener("click", () => {
      const q = fIn.value;
      if (!q) return;
      const s = textarea.selectionStart;
      const e = textarea.selectionEnd;
      if (textarea.value.slice(s, e).toLowerCase() === q.toLowerCase()) {
        const rep = rIn.value;
        textarea.value = textarea.value.slice(0, s) + rep + textarea.value.slice(e);
        textarea.selectionStart = textarea.selectionEnd = s + rep.length;
        const ctrl = getCtrl();
        if (ctrl) ctrl.render();
        if (onChange) onChange(textarea.value);
        countMatches();
      }
      findNext();
    });
    bAll.addEventListener("click", () => {
      const q = fIn.value;
      if (!q) return;
      const escQ = q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      const re = new RegExp(escQ, "gi");
      const matches = (textarea.value.match(re) || []).length;
      if (!matches) {
        showToast("Sin coincidencias");
        return;
      }
      textarea.value = textarea.value.replace(re, () => rIn.value);
      const ctrl = getCtrl();
      if (ctrl) ctrl.render();
      if (onChange) onChange(textarea.value);
      countMatches();
      showToast(`${matches} reemplazo${matches === 1 ? "" : "s"} aplicado${matches === 1 ? "" : "s"}`);
    });
    bClose.addEventListener("click", close);
    return { open, close, isOpen: () => !bar.hidden };
  }

  let lessonFindCtrl = null;
  let pgFindCtrl = null;

  // --- Comparador de sintaxis lado a lado ---
  function openCompareModal() {
    const ext = window.TALLER_EXTRAS;
    if (!ext || !el.compareModal) return;
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    closeAllModals();
    if (!el.cmpLeftSelect.options.length) {
      for (const l of ext.compareLangs) {
        el.cmpLeftSelect.add(new Option(l.name, l.id));
        el.cmpRightSelect.add(new Option(l.name, l.id));
      }
    }
    el.cmpLeftSelect.value = state.cmpLeft;
    el.cmpRightSelect.value = state.cmpRight;
    el.modalBackdrop.hidden = false;
    el.compareModal.hidden = false;
    renderCompareModal();
  }

  function renderCompareModal() {
    const ext = window.TALLER_EXTRAS;
    if (!ext) return;
    el.cmpTopicBar.innerHTML = "";
    for (const tp of ext.compareTopics) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `qq-scope-pill ${state.cmpTopic === tp.id ? "is-active" : ""}`;
      btn.textContent = tp.title;
      btn.addEventListener("click", () => {
        state.cmpTopic = tp.id;
        renderCompareModal();
      });
      el.cmpTopicBar.appendChild(btn);
    }

    const topic = ext.compareTopics.find((t) => t.id === state.cmpTopic) || ext.compareTopics[0];
    const leftLang = ext.compareLangs.find((l) => l.id === state.cmpLeft) || ext.compareLangs[0];
    const rightLang = ext.compareLangs.find((l) => l.id === state.cmpRight) || ext.compareLangs[1];

    const buildCol = (lang) => {
      const code = topic.code[lang.id] || "";
      const syn = lang.id === "wpf" && !code.trimStart().startsWith("<") ? "csharp" : lang.syntax;
      const col = document.createElement("div");
      col.className = "cmp-col";
      const head = document.createElement("div");
      head.className = "cmp-col-head";
      head.innerHTML = `<span class="cmp-col-title"><span class="gl-pill-dot" style="background:${escapeHtml(lang.color)}">${escapeHtml(lang.short)}</span>${escapeHtml(lang.name)}</span>`;
      const acts = document.createElement("div");
      acts.className = "cmp-col-actions";
      const copyB = document.createElement("button");
      copyB.type = "button";
      copyB.className = "copy-code-btn";
      copyB.textContent = "Copiar";
      copyB.addEventListener("click", () => copyText(code, `Copiado (${lang.name})`));
      const tryB = document.createElement("button");
      tryB.type = "button";
      tryB.className = "copy-code-btn";
      tryB.textContent = "Probar";
      tryB.addEventListener("click", async () => {
        closeAllModals();
        if (lang.id !== state.activeLangId) await loadCourse(lang.id);
        el.pgCodeEditor.value = code + "\n";
        langProg(lang.id).playgroundCode = el.pgCodeEditor.value;
        saveStorage();
        setView("playground");
        pgEditorCtrl.render();
        showToast(`Cargado en laboratorio de ${lang.name}`);
      });
      acts.append(tryB, copyB);
      head.appendChild(acts);
      const pre = document.createElement("pre");
      pre.className = "cmp-code";
      pre.innerHTML = highlightCode(code, syn);
      col.append(head, pre);
      return col;
    };

    el.cmpBody.innerHTML = "";
    const grid = document.createElement("div");
    grid.className = "cmp-grid";
    grid.append(buildCol(leftLang), buildCol(rightLang));
    const note = document.createElement("p");
    note.className = "cmp-note";
    note.innerHTML = `<strong>Clave para comparar:</strong> ${formatRichText(topic.note)}`;
    el.cmpBody.append(grid, note);
  }

  // --- Flashcards con repetición espaciada (3 cajas) ---
  async function openFlashcardsModal(scope = "all") {
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    closeAllModals();
    await ensureCatalogIndex();
    state.fcScope = scope;
    el.modalBackdrop.hidden = false;
    el.flashcardsModal.hidden = false;
    rebuildFlashcardQueue();
  }

  function rebuildFlashcardQueue() {
    const all = (state.catalogIndex || []).filter(
      (item) => item.quiz && (state.fcScope === "all" || item.lang_id === state.fcScope)
    );
    // Ordenar por caja más baja (0 = nueva, 1 = repasar, 2 = bien, 3 = dominada) con ligera mezcla
    const scored = all.map((item) => ({
      item,
      box: state.flashcards[item.id] || 0,
      rnd: Math.random(),
    }));
    const pending = scored.filter((x) => x.box < 3);
    const list = (pending.length ? pending : scored)
      .sort((a, b) => a.box - b.box || a.rnd - b.rnd)
      .map((x) => x.item);
    state.fcQueue = list;
    state.fcIdx = 0;
    state.fcFlipped = false;
    renderFlashcardsModal();
  }

  function renderFlashcardsModal() {
    if (!el.fcScopeBar || !el.fcBody) return;
    el.fcScopeBar.innerHTML = "";
    const scopes = [{ id: "all", label: "Todos" }, ...state.languages.map((l) => ({ id: l.id, label: l.short.toUpperCase() }))];
    for (const s of scopes) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = `qq-scope-pill ${state.fcScope === s.id ? "is-active" : ""}`;
      b.textContent = s.label;
      b.addEventListener("click", () => {
        state.fcScope = s.id;
        rebuildFlashcardQueue();
      });
      el.fcScopeBar.appendChild(b);
    }

    const totalScope = (state.catalogIndex || []).filter(
      (x) => x.quiz && (state.fcScope === "all" || x.lang_id === state.fcScope)
    );
    const mastered = totalScope.filter((x) => (state.flashcards[x.id] || 0) >= 3).length;
    const due = totalScope.length - mastered;
    if (el.fcSub) {
      el.fcSub.textContent = `${mastered} de ${totalScope.length} dominadas (${due} por repasar). Espacio gira, 1/2 puntúa.`;
    }

    el.fcBody.innerHTML = "";
    if (!state.fcQueue.length) {
      el.fcBody.innerHTML = '<div class="console-empty">No hay tarjetas disponibles para este filtro.</div>';
      return;
    }

    const item = state.fcQueue[state.fcIdx % state.fcQueue.length];
    const box = state.flashcards[item.id] || 0;
    const boxLabels = ["Nueva", "Caja 1 (repasar)", "Caja 2 (casi)", "Dominada"];

    const stats = document.createElement("div");
    stats.className = "fc-stats-row";
    stats.innerHTML = `
      <span><span class="gl-pill-dot" style="background:${escapeHtml(item.badge_bg || item.color)};color:${escapeHtml(item.badge_fg || "#fff")}">${escapeHtml(item.lang_short)}</span> <strong>${escapeHtml(item.lang_name)}</strong>, lección ${item.index}</span>
      <span>${boxLabels[Math.min(3, box)]} (${state.fcIdx + 1}/${state.fcQueue.length})</span>
    `;

    const bar = document.createElement("div");
    bar.className = "qq-bar-track";
    const pct = totalScope.length ? Math.round((mastered / totalScope.length) * 100) : 0;
    bar.innerHTML = `<div class="qq-bar-fill" style="width:${pct}%"></div>`;

    const stage = document.createElement("div");
    stage.className = "fc-stage";
    const card = document.createElement("button");
    card.type = "button";
    card.className = `fc-card ${state.fcFlipped ? "is-flipped" : ""}`;
    if (!state.fcFlipped) {
      card.innerHTML = `
        <span class="fc-side-tag">Pregunta: ${escapeHtml(item.module)}</span>
        <div class="fc-main-text">${formatRichText(item.quiz.question)}</div>
        <span class="fc-hint-foot">Pulsa aquí o la tecla Espacio para ver la respuesta</span>
      `;
    } else {
      const ans = item.quiz.options[item.quiz.answer] || "";
      card.innerHTML = `
        <span class="fc-side-tag">Respuesta correcta</span>
        <div class="fc-answer-text">${formatRichText(ans)}</div>
        <div class="fc-exp-text">${formatRichText(item.quiz.explanation || "")}</div>
        <span class="fc-hint-foot">¿Qué tal la recordabas? Elige abajo (teclas 1 o 2)</span>
      `;
    }
    card.addEventListener("click", () => {
      state.fcFlipped = !state.fcFlipped;
      renderFlashcardsModal();
    });
    stage.appendChild(card);

    el.fcBody.append(stats, bar, stage);

    if (state.fcFlipped) {
      const row = document.createElement("div");
      row.className = "fc-rate-row";
      const again = document.createElement("button");
      again.type = "button";
      again.className = "fc-btn-again";
      again.textContent = "Repasar pronto (1)";
      again.addEventListener("click", () => rateFlashcard(item, false));
      const good = document.createElement("button");
      good.type = "button";
      good.className = "fc-btn-good";
      good.textContent = box >= 2 ? "Dominada (2)" : "Lo sé bien (2)";
      good.addEventListener("click", () => rateFlashcard(item, true));
      row.append(again, good);
      el.fcBody.appendChild(row);
    } else {
      const foot = document.createElement("div");
      foot.className = "qq-footer-row";
      const goB = document.createElement("button");
      goB.type = "button";
      goB.className = "ghost-btn";
      goB.textContent = "Ir a la lección";
      goB.addEventListener("click", async () => {
        closeAllModals();
        if (item.lang_id !== state.activeLangId) await loadCourse(item.lang_id);
        selectLesson(item.id);
        setView("lesson");
      });
      const flipB = document.createElement("button");
      flipB.type = "button";
      flipB.className = "btn-grade";
      flipB.textContent = "Mostrar respuesta";
      flipB.addEventListener("click", () => {
        state.fcFlipped = true;
        renderFlashcardsModal();
      });
      foot.append(goB, flipB);
      el.fcBody.appendChild(foot);
    }
  }

  function rateFlashcard(item, known) {
    const cur = state.flashcards[item.id] || 0;
    state.flashcards[item.id] = known ? Math.min(3, cur + 1) : 1;
    state.flashcardsReviewed = (state.flashcardsReviewed || 0) + 1;
    recordActivityDay(1);
    saveStorage();
    state.fcFlipped = false;
    state.fcIdx++;
    if (state.fcIdx >= state.fcQueue.length) {
      rebuildFlashcardQueue();
      showToast("Tanda de flashcards completada", "pass");
    } else {
      renderFlashcardsModal();
    }
    if (state.view === "catalog") renderCatalogInsights(state.languages.filter((l) => l.status === "available"));
  }

  // --- Consola SQLite real y cliente HTTP REST local ---
  function switchApiSqlTab(tab) {
    state.asTab = tab;
    el.asTabSqlBtn.classList.toggle("is-active", tab === "sql");
    el.asTabRestBtn.classList.toggle("is-active", tab === "rest");
    el.asTabSqlBtn.setAttribute("aria-selected", String(tab === "sql"));
    el.asTabRestBtn.setAttribute("aria-selected", String(tab === "rest"));
    el.asSqlPane.hidden = tab !== "sql";
    el.asRestPane.hidden = tab !== "rest";
    if (tab === "rest" && el.restCopySnippetBtn) {
      el.restCopySnippetBtn.textContent = `Copiar código en ${state.activeLangMeta?.name || "Python"}`;
    }
  }

  async function openApiSqlModal(tab = "sql") {
    const ext = window.TALLER_EXTRAS;
    closeLangDropdown();
    closePomoPopover();
    closeCheatsheet();
    closeAllModals();
    el.modalBackdrop.hidden = false;
    el.apiSqlModal.hidden = false;
    switchApiSqlTab(tab);

    if (ext && !el.sqlPresetsRow.children.length) {
      el.sqlPresetsRow.innerHTML = '<span class="as-chip-label">Ejemplos:</span>';
      for (const pr of ext.sqlPresets) {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "as-chip";
        b.textContent = pr.label;
        b.addEventListener("click", () => {
          el.sqlInput.value = pr.sql;
          runSqlSandboxQuery(pr.sql);
        });
        el.sqlPresetsRow.appendChild(b);
      }
      el.sqlInput.value = ext.sqlPresets[0].sql;
    }

    if (ext && !el.restPresetsRow.children.length) {
      el.restPresetsRow.innerHTML = '<span class="as-chip-label">Endpoints:</span>';
      for (const rp of ext.restPresets) {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "as-chip";
        b.textContent = rp.label;
        b.addEventListener("click", () => {
          el.restMethodSelect.value = rp.method;
          el.restUrlInput.value = rp.url;
          el.restBodyInput.value = rp.body || "";
          el.restBodyWrap.hidden = rp.method !== "POST";
          if (rp.method === "GET") sendLocalRestRequest();
        });
        el.restPresetsRow.appendChild(b);
      }
    }

    if (tab === "sql" && !el.sqlSchemaRow.children.length) {
      await runSqlSandboxQuery(el.sqlInput.value || "SELECT * FROM libros;", false, true);
    }
  }

  function renderSqlTablesBar(tables) {
    if (!el.sqlSchemaRow) return;
    el.sqlSchemaRow.innerHTML = '<span class="as-chip-label">Tablas:</span>';
    for (const t of tables || []) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "as-chip as-chip-tbl";
      b.textContent = `${t.name} (${t.count})`;
      b.title = `Columnas: ${t.columns.join(", ")}`;
      b.addEventListener("click", () => {
        const quoted = /[^a-z0-9_]/i.test(t.name) || t.name !== t.name.toLowerCase() ? `"${t.name}"` : t.name;
        el.sqlInput.value = `SELECT * FROM ${quoted} LIMIT 25;`;
        runSqlSandboxQuery(el.sqlInput.value);
      });
      el.sqlSchemaRow.appendChild(b);
    }
  }

  async function runSqlSandboxQuery(sql, reset = false, silentCount = false) {
    el.sqlStatus.textContent = "Ejecutando...";
    try {
      const r = await fetch("/api/sql-sandbox", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ sql, reset }),
      });
      const data = await r.json();
      renderSqlTablesBar(data.tables);
      if (!data.ok) {
        el.sqlStatus.textContent = `Error (${data.duration_ms} ms)`;
        el.sqlResultHost.innerHTML = `<div class="error-box" style="margin:10px"><div class="error-head">Error SQL</div><p class="error-hint">${escapeHtml(data.error || "Consulta inválida")}</p></div>`;
        return;
      }
      el.sqlStatus.textContent = `${data.message} · ${data.duration_ms} ms`.replace(" · ", ", ");
      if (!silentCount && !reset && sql.trim()) {
        state.sqlQueriesRun = (state.sqlQueriesRun || 0) + 1;
        recordActivityDay(1);
        saveStorage();
        if (state.view === "catalog") renderCatalogInsights(state.languages.filter((l) => l.status === "available"));
      }
      if (data.columns && data.columns.length) {
        const tbl = document.createElement("table");
        tbl.className = "sql-table";
        const thead = document.createElement("thead");
        thead.innerHTML = `<tr>${data.columns.map((c) => `<th>${escapeHtml(c)}</th>`).join("")}</tr>`;
        const tbody = document.createElement("tbody");
        for (const row of data.rows) {
          const tr = document.createElement("tr");
          tr.innerHTML = row.map((v) => `<td>${v === null ? '<span style="opacity:.5">NULL</span>' : escapeHtml(String(v))}</td>`).join("");
          tbody.appendChild(tr);
        }
        tbl.append(thead, tbody);
        el.sqlResultHost.innerHTML = "";
        el.sqlResultHost.appendChild(tbl);
      } else {
        el.sqlResultHost.innerHTML = `<div class="console-empty">${escapeHtml(data.message)}</div>`;
      }
    } catch (err) {
      el.sqlStatus.textContent = "Sin conexión";
      el.sqlResultHost.innerHTML = `<div class="console-empty">No se pudo conectar: ${escapeHtml(err.message)}</div>`;
    }
  }

  async function sendLocalRestRequest() {
    const method = (el.restMethodSelect.value || "GET").toUpperCase();
    let url = (el.restUrlInput.value || "").trim();
    if (url.startsWith("http://127.0.0.1:8765")) url = url.slice("http://127.0.0.1:8765".length);
    if (!url.startsWith("/api/mock/")) {
      showToast("Solo se permiten rutas locales /api/mock/...");
      return;
    }
    const opts = { method, headers: {} };
    if (method === "POST") {
      opts.headers["Content-Type"] = "application/json";
      opts.body = el.restBodyInput.value || "{}";
    }
    const t0 = performance.now();
    el.restSendBtn.disabled = true;
    try {
      const resp = await fetch(url, opts);
      const ms = Math.round((performance.now() - t0) * 10) / 10;
      const raw = await resp.text();
      let formatted = raw;
      try {
        formatted = JSON.stringify(JSON.parse(raw), null, 2);
      } catch (_) {}
      el.restStatusBadge.hidden = false;
      el.restStatusBadge.textContent = `HTTP ${resp.status}`;
      el.restStatusBadge.className = `history-pill ${resp.ok ? "is-pass" : "is-fail"}`;
      el.restLatency.textContent = `${ms} ms`;
      el.restOutput.textContent = formatted;
    } catch (err) {
      el.restStatusBadge.hidden = false;
      el.restStatusBadge.textContent = "Error";
      el.restStatusBadge.className = "history-pill is-fail";
      el.restOutput.textContent = err.message;
    } finally {
      el.restSendBtn.disabled = false;
    }
  }

  // ==========================================================================
  // Enlace de eventos
  // ==========================================================================
  function bindEvents() {
    for (const tab of el.viewTabs) {
      tab.addEventListener("click", () => {
        closeLangDropdown();
        setView(tab.dataset.view);
      });
    }

    el.brandHomeBtn.addEventListener("click", () => {
      closeLangDropdown();
      setView("catalog");
    });

    el.langSwitcherBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleLangDropdown();
    });

    el.openCatalogFromMenuBtn.addEventListener("click", () => {
      closeLangDropdown();
      setView("catalog");
    });

    document.addEventListener("click", (e) => {
      if (!el.langDropdown.hidden && !el.langMenuWrap.contains(e.target)) {
        closeLangDropdown();
      }
      if (el.pomoPopover && !el.pomoPopover.hidden && !el.pomoWrap.contains(e.target)) {
        closePomoPopover();
      }
    });

    if (el.globalSearchBtn) {
      el.globalSearchBtn.addEventListener("click", openCmdPalette);
    }
    if (el.cmdSearchInput) {
      el.cmdSearchInput.addEventListener("input", () => {
        state.cmdSelected = 0;
        renderCmdResults(el.cmdSearchInput.value);
      });
      el.cmdSearchInput.addEventListener("keydown", (e) => {
        if (e.key === "ArrowDown") {
          e.preventDefault();
          if (state.cmdItems.length) {
            state.cmdSelected = (state.cmdSelected + 1) % state.cmdItems.length;
            updateCmdSelection();
          }
        } else if (e.key === "ArrowUp") {
          e.preventDefault();
          if (state.cmdItems.length) {
            state.cmdSelected = (state.cmdSelected - 1 + state.cmdItems.length) % state.cmdItems.length;
            updateCmdSelection();
          }
        } else if (e.key === "Enter") {
          e.preventDefault();
          const chosen = state.cmdItems[state.cmdSelected];
          if (chosen) chosen.run();
        }
      });
    }

    if (el.pomoBtn) {
      el.pomoBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        closeLangDropdown();
        const willOpen = el.pomoPopover.hidden;
        el.pomoPopover.hidden = !willOpen;
        el.pomoBtn.setAttribute("aria-expanded", String(willOpen));
        renderPomoUI();
      });
    }
    for (const preset of el.pomoPresets) {
      preset.addEventListener("click", () => {
        startPomoPreset(Number(preset.dataset.mins) || 25, preset.dataset.mode || "focus", false);
      });
    }
    if (el.pomoToggleBtn) el.pomoToggleBtn.addEventListener("click", togglePomoRunning);
    if (el.pomoResetBtn) {
      el.pomoResetBtn.addEventListener("click", () => {
        stopPomoInterval();
        pomo.leftSec = pomo.totalSec;
        renderPomoUI();
      });
    }

    el.catalogContinueBtn.addEventListener("click", () => setView("home"));
    if (el.catalogQuizBtn) el.catalogQuizBtn.addEventListener("click", () => openQuickQuiz("all"));
    el.catalogPlaygroundBtn.addEventListener("click", () => setView("playground"));
    if (el.openCompareBtn) el.openCompareBtn.addEventListener("click", openCompareModal);
    if (el.closeCmpModalBtn) el.closeCmpModalBtn.addEventListener("click", closeAllModals);
    if (el.cmpLeftSelect) {
      el.cmpLeftSelect.addEventListener("change", () => {
        state.cmpLeft = el.cmpLeftSelect.value;
        renderCompareModal();
      });
    }
    if (el.cmpRightSelect) {
      el.cmpRightSelect.addEventListener("change", () => {
        state.cmpRight = el.cmpRightSelect.value;
        renderCompareModal();
      });
    }
    if (el.cmpSwapBtn) {
      el.cmpSwapBtn.addEventListener("click", () => {
        const tmp = state.cmpLeft;
        state.cmpLeft = state.cmpRight;
        state.cmpRight = tmp;
        el.cmpLeftSelect.value = state.cmpLeft;
        el.cmpRightSelect.value = state.cmpRight;
        renderCompareModal();
      });
    }

    if (el.openFlashcardsBtn) el.openFlashcardsBtn.addEventListener("click", () => openFlashcardsModal("all"));
    if (el.closeFcModalBtn) el.closeFcModalBtn.addEventListener("click", closeAllModals);
    if (el.fcResetDeckBtn) {
      el.fcResetDeckBtn.addEventListener("click", () => {
        state.flashcards = {};
        saveStorage();
        rebuildFlashcardQueue();
        showToast("Mazo de flashcards reiniciado");
      });
    }

    if (el.openSqlApiBtn) el.openSqlApiBtn.addEventListener("click", () => openApiSqlModal("sql"));
    if (el.pgOpenSqlApiBtn) el.pgOpenSqlApiBtn.addEventListener("click", () => openApiSqlModal("sql"));
    if (el.closeAsModalBtn) el.closeAsModalBtn.addEventListener("click", closeAllModals);
    if (el.asTabSqlBtn) el.asTabSqlBtn.addEventListener("click", () => switchApiSqlTab("sql"));
    if (el.asTabRestBtn) el.asTabRestBtn.addEventListener("click", () => switchApiSqlTab("rest"));
    if (el.sqlRunBtn) el.sqlRunBtn.addEventListener("click", () => runSqlSandboxQuery(el.sqlInput.value));
    if (el.sqlResetBtn) el.sqlResetBtn.addEventListener("click", () => runSqlSandboxQuery("", true));
    if (el.sqlInput) {
      el.sqlInput.addEventListener("keydown", (e) => {
        // Shift + Alt + F : formatear código
      if (e.shiftKey && e.altKey && e.key.toLowerCase() === "f") {
        e.preventDefault();
        const syn = (getSyntax ? getSyntax() : null) || state.activeLangMeta?.syntax || "python";
        const formatted = formatCodeBySyntax(textarea.value, syn);
        if (formatted !== textarea.value) {
          textarea.value = formatted;
          closeAc();
          render();
          if (onChange) onChange(textarea.value);
          showToast("Código formateado");
        }
        return;
      }

      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
          e.preventDefault();
          runSqlSandboxQuery(el.sqlInput.value);
        }
      });
    }
    if (el.restMethodSelect) {
      el.restMethodSelect.addEventListener("change", () => {
        el.restBodyWrap.hidden = el.restMethodSelect.value !== "POST";
      });
    }
    if (el.restSendBtn) el.restSendBtn.addEventListener("click", sendLocalRestRequest);
    if (el.restResetNotasBtn) {
      el.restResetNotasBtn.addEventListener("click", async () => {
        await fetch("/api/mock/reset", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: "{}",
        });
        showToast("Notas mock restauradas");
        if (el.restUrlInput.value.includes("/notas")) sendLocalRestRequest();
      });
    }

    if (el.openHealthBtn) el.openHealthBtn.addEventListener("click", () => openHealthModal(false));
    if (el.healthRefreshBtn) el.healthRefreshBtn.addEventListener("click", () => openHealthModal(true));
    if (el.closeHealthModalBtn) el.closeHealthModalBtn.addEventListener("click", closeAllModals);

    if (el.accountBtn) el.accountBtn.addEventListener("click", openAccountModal);
    if (el.closeAccountModalBtn) el.closeAccountModalBtn.addEventListener("click", closeAllModals);
    if (el.accountTabLogin) el.accountTabLogin.addEventListener("click", () => setAccountTab("login"));
    if (el.accountTabRegister) el.accountTabRegister.addEventListener("click", () => setAccountTab("register"));
    if (el.accountLoginForm) el.accountLoginForm.addEventListener("submit", handleAccountLogin);
    if (el.accountRegisterForm) el.accountRegisterForm.addEventListener("submit", handleAccountRegister);
    if (el.accountProfileForm) el.accountProfileForm.addEventListener("submit", handleAccountProfileSave);
    if (el.accountLogoutBtn) el.accountLogoutBtn.addEventListener("click", handleAccountLogout);
    if (el.accountSyncNowBtn) el.accountSyncNowBtn.addEventListener("click", handleSyncNow);

    if (el.openExamBtn) el.openExamBtn.addEventListener("click", openExamModal);
    if (el.closeExamModalBtn) el.closeExamModalBtn.addEventListener("click", closeAllModals);
    if (el.examNextBtn) el.examNextBtn.addEventListener("click", goNextExamItem);
    if (el.examFinishBtn) el.examFinishBtn.addEventListener("click", () => finishExam(false));

    if (el.openCustomExBtn) el.openCustomExBtn.addEventListener("click", openCustomExModal);
    if (el.closeCustomExModalBtn) el.closeCustomExModalBtn.addEventListener("click", closeAllModals);
    if (el.customExNewBtn) el.customExNewBtn.addEventListener("click", () => selectCustomExercise(null));
    if (el.customExSaveBtn) el.customExSaveBtn.addEventListener("click", saveCurrentCustomExercise);
    if (el.customExRunBtn) el.customExRunBtn.addEventListener("click", runCurrentCustomExercise);
    if (el.customExDeleteBtn) el.customExDeleteBtn.addEventListener("click", deleteCurrentCustomExercise);

    if (el.topbarTutorBtn) el.topbarTutorBtn.addEventListener("click", toggleTutorDrawer);
    if (el.openTutorBtn) el.openTutorBtn.addEventListener("click", openTutorDrawer);
    if (el.closeTutorBtn) el.closeTutorBtn.addEventListener("click", closeTutorDrawer);
    if (el.tutorSettingsBtn) {
      el.tutorSettingsBtn.addEventListener("click", () => {
        el.tutorSettingsBox.hidden = !el.tutorSettingsBox.hidden;
        if (!el.tutorSettingsBox.hidden) refreshTutorStatus();
      });
    }
    if (el.tutorClearBtn) {
      el.tutorClearBtn.addEventListener("click", () => {
        const key = getTutorThreadKey();
        tutorState.threads[key] = [];
        renderTutorMessages();
      });
    }
    if (el.tutorSaveCfgBtn) el.tutorSaveCfgBtn.addEventListener("click", saveTutorSettings);
    if (el.tutorSendBtn) el.tutorSendBtn.addEventListener("click", () => sendTutorQuestion(el.tutorInput.value));
    if (el.tutorInput) {
      el.tutorInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
          e.preventDefault();
          sendTutorQuestion(el.tutorInput.value);
        }
      });
    }
    document.querySelectorAll(".tutor-chip").forEach((btn) => {
      btn.addEventListener("click", () => sendTutorQuestion(btn.dataset.q || btn.textContent));
    });

    if (el.shortcutsBtn) el.shortcutsBtn.addEventListener("click", openShortcutsModal);
    if (el.closeShortcutsModalBtn) el.closeShortcutsModalBtn.addEventListener("click", closeAllModals);
    if (el.openStatsBtn) el.openStatsBtn.addEventListener("click", openStatsModal);
    if (el.closeStatsModalBtn) el.closeStatsModalBtn.addEventListener("click", closeAllModals);

    if (el.zenModeBtn) {
      el.zenModeBtn.addEventListener("click", () => {
        const isZen = el.viewLesson.classList.toggle("is-zen");
        el.zenModeBtn.classList.toggle("is-active", isZen);
        el.zenModeBtn.textContent = isZen ? "Restaurar vista" : "Ampliar";
      });
    }
    if (el.formatCodeBtn) {
      el.formatCodeBtn.addEventListener("click", () => {
        const syn = currentLesson()?.syntax || state.activeLangMeta?.syntax || "python";
        el.codeEditor.value = formatCodeBySyntax(el.codeEditor.value, syn);
        lessonEditorCtrl.render();
        const lesson = currentLesson();
        if (lesson) {
          langProg().savedCode[lesson.id] = el.codeEditor.value;
          saveStorage();
          updateModifiedDot();
        }
        showToast("Código formateado");
      });
    }
    if (el.pgFormatBtn) {
      el.pgFormatBtn.addEventListener("click", () => {
        const syn = state.playgroundMeta?.syntax || state.activeLangMeta?.syntax || "python";
        el.pgCodeEditor.value = formatCodeBySyntax(el.pgCodeEditor.value, syn);
        pgEditorCtrl.render();
        langProg().playgroundCode = el.pgCodeEditor.value;
        saveStorage();
        showToast("Código formateado");
      });
    }
    if (el.restCopySnippetBtn) {
      el.restCopySnippetBtn.addEventListener("click", () => {
        const ext = window.TALLER_EXTRAS;
        if (!ext) return;
        const snippet = ext.buildRestSnippet(
          state.activeLangId,
          el.restMethodSelect.value,
          el.restUrlInput.value,
          el.restBodyInput.value
        );
        copyText(snippet, `Código ${state.activeLangMeta?.name || ""} copiado`);
      });
    }

    if (el.gStatGoalBtn) {
      el.gStatGoalBtn.addEventListener("click", () => {
        const steps = [1, 2, 3, 5];
        const next = steps[(steps.indexOf(state.dailyGoal) + 1) % steps.length];
        state.dailyGoal = next;
        saveStorage();
        renderCatalogInsights(state.languages.filter((l) => l.status === "available"));
        showToast(`Meta diaria ajustada a ${next} acción${next === 1 ? "" : "es"}`);
      });
    }

    if (el.dailyOpenBtn) {
      el.dailyOpenBtn.addEventListener("click", async () => {
        const pick = state.dailyItem;
        if (!pick) return;
        if (pick.lang_id !== state.activeLangId) await loadCourse(pick.lang_id);
        selectLesson(pick.id);
        setView("lesson");
      });
    }

    if (el.soundToggleBtn) {
      el.soundToggleBtn.addEventListener("click", () => {
        state.soundEnabled = !state.soundEnabled;
        applyPreferences();
        saveStorage();
        showToast(state.soundEnabled ? "Sonidos activados" : "Sonidos silenciados");
      });
    }

    if (el.toggleFindBtn) el.toggleFindBtn.addEventListener("click", () => lessonFindCtrl?.open());
    if (el.pgToggleFindBtn) el.pgToggleFindBtn.addEventListener("click", () => pgFindCtrl?.open());

    if (el.pgSaveSnippetBtn) {
      el.pgSaveSnippetBtn.addEventListener("click", () => {
        const code = el.pgCodeEditor.value;
        if (!code.trim()) {
          showToast("Escribe algo de código antes de guardar");
          return;
        }
        const raw = prompt("Nombre corto para tu snippet (máx. 24 caracteres):", "Mi prueba");
        if (!raw) return;
        const name = raw.trim().slice(0, 24);
        if (!name) return;
        const p = langProg();
        p.snippets = (p.snippets || []).filter((s) => s.name.toLowerCase() !== name.toLowerCase());
        p.snippets.unshift({ name, code });
        if (p.snippets.length > 12) p.snippets = p.snippets.slice(0, 12);
        saveStorage();
        renderPlaygroundTemplates();
        showToast(`Snippet «${name}» guardado`, "pass");
      });
    }

    if (el.randomChallengeBtn) el.randomChallengeBtn.addEventListener("click", () => launchRandomChallenge("all"));
    if (el.homeRandomBtn) el.homeRandomBtn.addEventListener("click", () => launchRandomChallenge(state.activeLangId));
    if (el.openNotebookBtn) el.openNotebookBtn.addEventListener("click", openNotebookModal);
    if (el.closeNbModalBtn) el.closeNbModalBtn.addEventListener("click", closeAllModals);
    if (el.nbExportMdBtn) el.nbExportMdBtn.addEventListener("click", exportNotebookMarkdown);
    if (el.openCertBtn) el.openCertBtn.addEventListener("click", openCertificateModal);
    if (el.closeCertModalBtn) el.closeCertModalBtn.addEventListener("click", closeAllModals);
    if (el.certNameInput) {
      el.certNameInput.addEventListener("input", () => {
        state.studentName = el.certNameInput.value;
        saveStorage();
        renderCertificateModal();
      });
    }
    if (el.certDownloadSvgBtn) {
      el.certDownloadSvgBtn.addEventListener("click", () => {
        downloadFile("diploma-taller-codigo.svg", buildCertificateSvg(), "image/svg+xml;charset=utf-8");
        showToast("Diploma SVG descargado", "pass");
      });
    }
    if (el.certPrintBtn) {
      el.certPrintBtn.addEventListener("click", () => window.print());
    }
    if (el.homeQuizBtn) el.homeQuizBtn.addEventListener("click", () => openQuickQuiz("active"));

    if (el.bookmarkLessonBtn) {
      el.bookmarkLessonBtn.addEventListener("click", () => {
        const lesson = currentLesson();
        if (!lesson) return;
        const saved = toggleLessonStar(lesson.id);
        saveStorage();
        updateBookmarkButton(lesson.id);
        renderSidebar();
        showToast(saved ? "Lección guardada para repasar" : "Quitada de guardadas");
      });
    }

    el.heroContinueBtn.addEventListener("click", () => {
      const next = nextRecommendedLesson();
      if (next) selectLesson(next.id);
      setView("lesson");
    });

    el.nextUpCard.addEventListener("click", () => {
      const next = nextRecommendedLesson();
      if (next) selectLesson(next.id);
      setView("lesson");
    });

    el.heroPlaygroundBtn.addEventListener("click", () => setView("playground"));
    el.heroCatalogBtn.addEventListener("click", () => setView("catalog"));
    el.heroRunDemoBtn.addEventListener("click", runHeroDemo);

    for (const pill of el.filterPills) {
      pill.addEventListener("click", () => {
        state.homeFilter = pill.dataset.filter;
        el.filterPills.forEach((p) => p.classList.toggle("is-active", p === pill));
        renderRoadmapGrid();
      });
    }

    el.homeSearchInput.addEventListener("input", () => {
      state.homeSearch = el.homeSearchInput.value;
      renderRoadmapGrid();
    });

    el.sidebarSearchInput.addEventListener("input", () => {
      state.sidebarSearch = el.sidebarSearchInput.value;
      renderSidebar();
    });

    el.themeToggleBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      if (!el.themePopover) {
        state.theme = state.theme === "light" ? "dark" : "light";
        applyPreferences();
        saveStorage();
        return;
      }
      const nextOpen = el.themePopover.hidden;
      el.themePopover.hidden = !nextOpen;
      el.themeToggleBtn.setAttribute("aria-expanded", String(nextOpen));
    });
    if (el.themePopover) {
      el.themePopover.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-skin-pick]");
        if (!btn) return;
        state.theme = btn.dataset.skinPick;
        applyPreferences();
        saveStorage();
        el.themePopover.hidden = true;
        el.themeToggleBtn.setAttribute("aria-expanded", "false");
      });
      document.addEventListener("click", (e) => {
        if (!el.themePopover.hidden && !e.target.closest(".theme-wrap")) {
          el.themePopover.hidden = true;
          el.themeToggleBtn.setAttribute("aria-expanded", "false");
        }
      });
    }

    el.cheatsheetBtn.addEventListener("click", openCheatsheet);
    el.closeCheatsheetBtn.addEventListener("click", closeCheatsheet);
    el.drawerBackdrop.addEventListener("click", closeCheatsheet);

    if (el.closeQqModalBtn) el.closeQqModalBtn.addEventListener("click", closeAllModals);
    el.modalBackdrop.addEventListener("click", closeAllModals);

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (el.cmdPaletteModal.hidden) openCmdPalette();
        else closeAllModals();
        return;
      }
      if (e.key === "Escape") {
        if (!el.langDropdown.hidden) closeLangDropdown();
        if (el.pomoPopover && !el.pomoPopover.hidden) closePomoPopover();
        if (!el.cheatsheetDrawer.hidden) closeCheatsheet();
        if (!el.modalBackdrop.hidden) closeAllModals();
        return;
      }
      if (el.flashcardsModal && !el.flashcardsModal.hidden && state.fcQueue.length) {
        if (e.key === " " || e.code === "Space") {
          e.preventDefault();
          state.fcFlipped = !state.fcFlipped;
          renderFlashcardsModal();
        } else if (state.fcFlipped && e.key === "1") {
          e.preventDefault();
          rateFlashcard(state.fcQueue[state.fcIdx % state.fcQueue.length], false);
        } else if (state.fcFlipped && e.key === "2") {
          e.preventDefault();
          rateFlashcard(state.fcQueue[state.fcIdx % state.fcQueue.length], true);
        }
        return;
      }
      if (el.quickQuizModal && !el.quickQuizModal.hidden && state.qq && !state.qq.done) {
        if (["1", "2", "3", "4"].includes(e.key) && state.qq.picked === null) {
          const optIdx = Number(e.key) - 1;
          const btns = el.qqBody.querySelectorAll(".quiz-option");
          if (btns[optIdx]) btns[optIdx].click();
        } else if (e.key === "Enter" && state.qq.picked !== null) {
          const nextBtn = el.qqBody.querySelector(".qq-footer-row .btn-grade");
          if (nextBtn) nextBtn.click();
        }
      }
    });

    el.focusModeBtn.addEventListener("click", () => {
      state.focusMode = !state.focusMode;
      applyPreferences();
      saveStorage();
    });

    el.fontDecBtn.addEventListener("click", () => {
      state.fontSize = Math.max(11.5, Math.round((state.fontSize - 1) * 10) / 10);
      applyPreferences();
      lessonEditorCtrl.updateActiveBar();
      pgEditorCtrl.updateActiveBar();
      saveStorage();
    });

    el.fontIncBtn.addEventListener("click", () => {
      state.fontSize = Math.min(18, Math.round((state.fontSize + 1) * 10) / 10);
      applyPreferences();
      lessonEditorCtrl.updateActiveBar();
      pgEditorCtrl.updateActiveBar();
      saveStorage();
    });

    if (el.copyCodeBtn) {
      el.copyCodeBtn.addEventListener("click", () => copyText(el.codeEditor.value, "Código copiado"));
    }

    el.downloadCodeBtn.addEventListener("click", () => {
      const lesson = currentLesson();
      const ext = state.activeLangMeta?.extension || ".py";
      const name = lesson?.filename || (lesson ? `${lesson.id}${ext}` : `codigo${ext}`);
      downloadFile(name, el.codeEditor.value);
      showToast(`Descargado ${name}`);
    });

    el.resetCodeBtn.addEventListener("click", () => {
      const lesson = currentLesson();
      if (!lesson) return;
      el.codeEditor.value = lesson.starter_code;
      delete langProg().savedCode[lesson.id];
      saveStorage();
      if (lesson.nocode_exercise) {
        renderNoCodeExercise(lesson, lesson.starter_code);
        updateModifiedDot();
        showToast("Selecciones restauradas");
        return;
      }
      lessonEditorCtrl.setErrorLine(null);
      lessonEditorCtrl.render();
      updateModifiedDot();
      showToast("Código restaurado");
    });

    el.runBtn.addEventListener("click", () => runLessonCode("run"));
    el.gradeBtn.addEventListener("click", () => runLessonCode("grade"));

    el.hint1Btn.addEventListener("click", () => toggleHelp("hint1"));
    el.hint2Btn.addEventListener("click", () => toggleHelp("hint2"));
    el.solutionBtn.addEventListener("click", () => toggleHelp("solution"));

    let noteTimer = null;
    el.lessonNotesInput.addEventListener("input", () => {
      const lesson = currentLesson();
      if (!lesson) return;
      langProg().notes[lesson.id] = el.lessonNotesInput.value;
      el.notesSavedState.textContent = "Guardando...";
      clearTimeout(noteTimer);
      noteTimer = setTimeout(() => {
        saveStorage();
        el.notesSavedState.textContent = el.lessonNotesInput.value.trim() ? "Guardado" : "";
      }, 300);
    });

    el.prevLessonBtn.addEventListener("click", () => {
      const idx = currentIndex();
      if (idx > 0) selectLesson(state.lessons[idx - 1].id);
    });

    el.nextLessonBtn.addEventListener("click", () => {
      const idx = currentIndex();
      if (idx >= 0 && idx < state.lessons.length - 1) selectLesson(state.lessons[idx + 1].id);
    });

    for (const btn of el.tabButtons) {
      btn.addEventListener("click", () => switchLessonTab(btn.dataset.tab));
    }

    for (const btn of el.pgTabButtons) {
      btn.addEventListener("click", () => switchPgTab(btn.dataset.pgTab));
    }

    el.pgRunBtn.addEventListener("click", runPlaygroundCode);
    if (el.pgCopyBtn) {
      el.pgCopyBtn.addEventListener("click", () => copyText(el.pgCodeEditor.value, "Código copiado"));
    }
    el.pgDownloadBtn.addEventListener("click", () => {
      const fname = state.activeLangMeta?.playground_filename || "laboratorio.py";
      downloadFile(fname, el.pgCodeEditor.value);
      showToast(`Descargado ${fname}`);
    });
    el.pgClearBtn.addEventListener("click", () => {
      el.pgCodeEditor.value = "";
      langProg().playgroundCode = "";
      saveStorage();
      pgEditorCtrl.setErrorLine(null);
      pgEditorCtrl.render();
    });

    el.exportProgressBtn.addEventListener("click", () => {
      const payload = {
        exportado: new Date().toISOString(),
        lenguaje_activo: state.activeLangId,
        activeDays: state.activeDays,
        activityLog: state.activityLog,
        quizBest: state.quizBest,
        progreso: state.byLang,
      };
      downloadFile(
        "taller-codigo-respaldo.json",
        JSON.stringify(payload, null, 2),
        "application/json;charset=utf-8"
      );
      showToast("Respaldo descargado");
    });

    if (el.importProgressBtn && el.importProgressInput) {
      el.importProgressBtn.addEventListener("click", () => {
        el.importProgressInput.value = "";
        el.importProgressInput.click();
      });
      el.importProgressInput.addEventListener("change", async () => {
        const file = el.importProgressInput.files?.[0];
        if (!file) return;
        try {
          const raw = await file.text();
          const data = JSON.parse(raw);
          const incoming = data.progreso || data.byLang;
          if (!incoming || typeof incoming !== "object") {
            throw new Error("El archivo no contiene un bloque `progreso` válido.");
          }
          for (const [lid, val] of Object.entries(incoming)) {
            if (!val || typeof val !== "object") continue;
            const cur = langProg(lid);
            if (Array.isArray(val.completed)) {
              cur.completed = Array.from(new Set([...cur.completed, ...val.completed]));
            }
            if (Array.isArray(val.bookmarks)) {
              cur.bookmarks = Array.from(new Set([...cur.bookmarks, ...val.bookmarks]));
            }
            if (val.quizzesDone && typeof val.quizzesDone === "object") {
              cur.quizzesDone = { ...cur.quizzesDone, ...val.quizzesDone };
            }
            if (val.savedCode && typeof val.savedCode === "object") {
              cur.savedCode = { ...cur.savedCode, ...val.savedCode };
            }
            if (val.notes && typeof val.notes === "object") {
              cur.notes = { ...cur.notes, ...val.notes };
            }
          }
          if (Array.isArray(data.activeDays)) {
            state.activeDays = Array.from(new Set([...state.activeDays, ...data.activeDays])).sort();
          }
          if (data.activityLog && typeof data.activityLog === "object") {
            for (const [k, v] of Object.entries(data.activityLog)) {
              if (typeof v === "number") state.activityLog[k] = Math.max(state.activityLog[k] || 0, v);
            }
          }
          if (data.quizBest && typeof data.quizBest === "object") {
            for (const [k, v] of Object.entries(data.quizBest)) {
              if (typeof v === "number") state.quizBest[k] = Math.max(state.quizBest[k] || 0, v);
            }
          }
          saveStorage();
          updateGlobalProgress();
          renderSidebar();
          const cur = currentLesson();
          if (cur) selectLesson(cur.id);
          if (state.view === "catalog") renderCatalogView();
          else if (state.view === "home") renderHome();
          showToast("Respaldo importado correctamente", "pass");
        } catch (err) {
          showToast(`No se pudo importar: ${err.message}`);
        }
      });
    }

    el.resetProgressBtn.addEventListener("click", () => {
      const name = state.activeLangMeta?.name || state.activeLangId;
      if (!confirm(`¿Seguro que quieres reiniciar tu progreso, apuntes y código de ${name}?`)) return;
      state.byLang[state.activeLangId] = createEmptyLangProgress();
      saveStorage();
      updateGlobalProgress();
      if (state.lessons[0]) selectLesson(state.lessons[0].id);
      renderHome();
      showToast(`Progreso de ${name} reiniciado`);
    });

    el.menuToggle.addEventListener("click", openMobileSidebar);
    el.closeSidebar.addEventListener("click", closeMobileSidebar);
    el.sidebarBackdrop.addEventListener("click", closeMobileSidebar);
  }

  // ==========================================================================
  // Diagnóstico del entorno (/api/health)
  // ==========================================================================
  async function openHealthModal(forceRefresh = false) {
    closeAllModals();
    el.modalBackdrop.hidden = false;
    el.healthModal.hidden = false;
    el.healthBody.innerHTML = '<div class="console-empty">Comprobando compiladores e intérpretes...</div>';
    try {
      const resp = await fetch(`/api/health${forceRefresh ? "?refresh=1" : ""}`);
      const data = await resp.json();
      const rows = (data.checks || [])
        .map(
          (c) => `
          <div class="health-row">
            <div class="health-row-info">
              <strong>${escapeHtml(c.name)}</strong>
              <span>${escapeHtml(c.detail || "")}</span>
            </div>
            <span class="health-pill ${c.ok ? "is-ok" : "is-fail"}">${c.ok ? "Listo" : "Revisar"}</span>
          </div>`
        )
        .join("");
      el.healthBody.innerHTML = `
        <div class="health-meta-strip">
          <span><strong>${data.courses || 0}</strong> cursos activos</span>
          <span><strong>${data.lessons || 0}</strong> lecciones</span>
          <span>Progreso en disco: <code>data/progreso.json</code> (${data.progress_saved ? "guardado" : "aún vacío"})</span>
          <span>Ejercicios propios: <strong>${data.custom_exercises || 0}</strong></span>
        </div>
        <div class="health-list">${rows}</div>
      `;
    } catch (err) {
      el.healthBody.innerHTML = `<div class="console-empty">No se pudo leer /api/health: ${escapeHtml(err.message)}</div>`;
    }
  }

  // ==========================================================================
  // Modo examen cronometrado
  // ==========================================================================
  const examState = {
    active: false,
    items: [], // [{ lang_id, lang_name, id, index, title, passed }]
    drafts: {}, // `${lang_id}:${id}` -> code
    currentIdx: 0,
    secondsLeft: 0,
    totalSeconds: 0,
    timerId: null,
    scope: "all",
    count: 3,
    minutes: 15,
  };

  function setExamHelpVisibility(locked) {
    if (el.viewLesson) el.viewLesson.classList.toggle("is-exam-mode", locked);
    document.body.classList.toggle("is-exam-active", locked);
    const helpBar = document.querySelector("#challengeBox .help-bar");
    if (helpBar) helpBar.hidden = locked;
    if (locked) {
      closeCheatsheet();
      closeTutorDrawer();
      if (el.hintPanel) {
        el.hintPanel.hidden = true;
        el.hintPanel.innerHTML = "";
      }
    }
  }

  function formatMmSs(sec) {
    const s = Math.max(0, sec | 0);
    const mm = String(Math.floor(s / 60)).padStart(2, "0");
    const ss = String(s % 60).padStart(2, "0");
    return `${mm}:${ss}`;
  }

  function renderExamBanner() {
    if (!el.examBanner) return;
    el.examBanner.hidden = !examState.active;
    if (!examState.active) return;

    const total = examState.items.length;
    el.examProgressText.textContent = `Ejercicio ${examState.currentIdx + 1} de ${total}`;
    el.examTimerLabel.textContent = formatMmSs(examState.secondsLeft);
    el.examTimerLabel.classList.toggle("is-urgent", examState.secondsLeft <= 120);

    el.examDots.innerHTML = "";
    examState.items.forEach((item, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `exam-dot${idx === examState.currentIdx ? " is-current" : ""}${item.passed ? " is-pass" : ""}`;
      btn.textContent = String(idx + 1);
      btn.title = `${item.lang_name}: ${item.title}`;
      btn.addEventListener("click", () => jumpExamItem(idx));
      el.examDots.appendChild(btn);
    });
  }

  async function jumpExamItem(idx) {
    if (!examState.active || idx < 0 || idx >= examState.items.length) return;
    // Guardar borrador del ejercicio actual del examen sin pisar savedCode normal
    const prev = examState.items[examState.currentIdx];
    if (prev && el.codeEditor && currentLesson()?.id === prev.id) {
      examState.drafts[`${prev.lang_id}:${prev.id}`] = el.codeEditor.value;
    }

    examState.currentIdx = idx;
    const item = examState.items[idx];
    if (state.activeLangId !== item.lang_id) {
      await loadCourse(item.lang_id);
    }
    selectLesson(item.id);
    const lesson = currentLesson();
    if (lesson && el.codeEditor) {
      const key = `${item.lang_id}:${item.id}`;
      el.codeEditor.value = examState.drafts[key] !== undefined ? examState.drafts[key] : lesson.starter_code;
      if (lesson.nocode_exercise) {
        renderNoCodeExercise(lesson, el.codeEditor.value);
      } else {
        lessonEditorCtrl.setErrorLine(null);
        lessonEditorCtrl.render();
      }
      el.codeEditor.scrollTop = 0;
      lessonEditorCtrl.syncScroll();
      updateModifiedDot();
    }
    setView("lesson");
    setExamHelpVisibility(true);
    renderExamBanner();
  }

  function goNextExamItem() {
    if (!examState.active) return;
    const nextIdx = (examState.currentIdx + 1) % examState.items.length;
    jumpExamItem(nextIdx);
  }

  function onExamLessonPassed(langId, lessonId) {
    if (!examState.active) return;
    const hit = examState.items.find((it) => it.lang_id === langId && it.id === lessonId);
    if (!hit) return;
    hit.passed = true;
    renderExamBanner();
    if (examState.items.every((it) => it.passed)) {
      finishExam(false);
    }
  }

  function finishExam(timedOut = false) {
    if (!examState.active) return;
    clearInterval(examState.timerId);
    examState.timerId = null;
    examState.active = false;
    examState.drafts = {};
    setExamHelpVisibility(false);
    renderExamBanner();
    const curL = currentLesson();
    if (curL) selectLesson(curL.id);

    const total = examState.items.length || 1;
    const passed = examState.items.filter((it) => it.passed).length;
    const score10 = Math.round((passed / total) * 100) / 10;
    const elapsed = Math.max(1, examState.totalSeconds - examState.secondsLeft);
    state.examBest = Math.max(state.examBest || 0, score10);
    saveStorage();

    if (passed === total) {
      playVictorySound();
      launchConfetti();
    }

    closeAllModals();
    el.modalBackdrop.hidden = false;
    el.examModal.hidden = false;
    el.examModalTitle.textContent = timedOut ? "Tiempo agotado" : "Resultado del examen";
    el.examModalSub.textContent = `Tiempo empleado: ${formatMmSs(elapsed)} · Mejor nota histórica: ${state.examBest}/10`;

    const rows = examState.items
      .map(
        (it, i) => `
        <div class="health-row">
          <div class="health-row-info">
            <strong>${i + 1}. ${escapeHtml(it.title)}</strong>
            <span>${escapeHtml(it.lang_name)} · Lección ${it.index}</span>
          </div>
          <span class="health-pill ${it.passed ? "is-ok" : "is-fail"}">${it.passed ? "Aprobado" : "Pendiente"}</span>
        </div>`
      )
      .join("");

    el.examModalBody.innerHTML = `
      <div class="exam-score-hero">
        <div>
          <strong>Calificación final</strong>
          <div style="font-size:13px;color:var(--ink-muted)">${passed} de ${total} ejercicios superados sin pistas</div>
        </div>
        <div class="exam-score-num">${score10.toFixed(1)} / 10</div>
      </div>
      <div class="health-list">${rows}</div>
      <div class="as-actions-row" style="margin-top:14px">
        <button id="examRestartBtn" class="btn-grade" type="button">Configurar otro examen</button>
        <button id="examCloseDoneBtn" class="secondary-btn" type="button">Volver al taller</button>
      </div>
    `;
    const rBtn = document.getElementById("examRestartBtn");
    const cBtn = document.getElementById("examCloseDoneBtn");
    if (rBtn) rBtn.addEventListener("click", openExamModal);
    if (cBtn) cBtn.addEventListener("click", closeAllModals);
  }

  async function startExam() {
    const items = (await ensureCatalogIndex()) || [];
    const pool = items.filter((item) =>
      examState.scope === "all" ? true : item.lang_id === examState.scope
    );
    if (!pool.length) {
      showToast("No hay ejercicios disponibles para ese alcance");
      return;
    }
    const shuffled = [...pool].sort(() => Math.random() - 0.5);
    const chosen = shuffled.slice(0, Math.min(examState.count, shuffled.length)).map((item) => ({
      lang_id: item.lang_id,
      lang_name: item.lang_name,
      id: item.id,
      index: item.index,
      title: item.title,
      passed: false,
    }));

    examState.items = chosen;
    examState.drafts = {};
    examState.currentIdx = 0;
    examState.count = 3;
    examState.totalSeconds = examState.minutes * 60;
    examState.secondsLeft = examState.totalSeconds;
    examState.active = true;

    clearInterval(examState.timerId);
    examState.timerId = setInterval(() => {
      examState.secondsLeft -= 1;
      if (examState.secondsLeft <= 0) {
        examState.secondsLeft = 0;
        finishExam(true);
      } else {
        renderExamBanner();
      }
    }, 1000);

    closeAllModals();
    closeTutorDrawer();
    await jumpExamItem(0);
    showToast(`Examen iniciado: ${chosen.length} ejercicios (${examState.minutes} min)`);
  }

  function openExamModal() {
    closeAllModals();
    el.modalBackdrop.hidden = false;
    el.examModal.hidden = false;
    el.examModalTitle.textContent = "Modo examen cronometrado";
    el.examModalSub.textContent = `3 ejercicios sin teoría, apuntes, pistas ni solución. Mejor marca: ${(state.examBest || 0).toFixed(1)}/10.`;

    const langBtns = [
      { id: "all", label: "Mix de todos", color: "#2058EC" },
      ...state.languages
        .filter((l) => l.status === "available")
        .map((l) => ({ id: l.id, label: l.name, color: l.theme?.primary || "#2058EC" })),
    ];

    el.examModalBody.innerHTML = `
      <div class="exam-setup-grid">
        <div class="exam-section">
          <div class="exam-section-label">1. Lenguaje del examen (3 ejercicios al azar)</div>
          <div id="examScopeChoices" class="exam-choice-row"></div>
        </div>
        <div class="exam-section">
          <div class="exam-section-label">2. Tiempo límite</div>
          <div id="examTimeChoices" class="exam-choice-row"></div>
        </div>
        <div class="exam-footer-actions">
          <button id="examStartNowBtn" class="btn-grade exam-start-cta" type="button">Comenzar examen (3 ejercicios)</button>
          ${examState.active ? '<button id="examResumeBtn" class="secondary-btn" type="button">Volver al examen en curso</button>' : ""}
        </div>
      </div>
    `;

    const scopeHost = document.getElementById("examScopeChoices");
    langBtns.forEach((b) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `exam-choice-btn${examState.scope === b.id ? " is-active" : ""}`;
      btn.innerHTML = `<span class="exam-choice-dot" style="background:${escapeHtml(b.color)}"></span><span>${escapeHtml(b.label)}</span>`;
      btn.addEventListener("click", () => {
        examState.scope = b.id;
        openExamModal();
      });
      scopeHost.appendChild(btn);
    });

    const timeHost = document.getElementById("examTimeChoices");
    [10, 15, 25, 30].forEach((m) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `exam-choice-btn${examState.minutes === m ? " is-active" : ""}`;
      btn.textContent = `${m} min`;
      btn.addEventListener("click", () => {
        examState.minutes = m;
        openExamModal();
      });
      timeHost.appendChild(btn);
    });

    document.getElementById("examStartNowBtn").addEventListener("click", startExam);
    const resBtn = document.getElementById("examResumeBtn");
    if (resBtn) resBtn.addEventListener("click", () => { closeAllModals(); setView("lesson"); });
  }

  // ==========================================================================
  // Creador de ejercicios propios (data/ejercicios_propios.json)
  // ==========================================================================
  const customExState = {
    list: [],
    selectedId: null,
  };

  function renderCustomExerciseList() {
    if (!el.customExList) return;
    el.customExList.innerHTML = "";
    if (!customExState.list.length) {
      el.customExList.innerHTML = '<div class="custom-ex-empty">Aún no tienes ejercicios propios. Crea el primero a la derecha.</div>';
      return;
    }
    for (const item of customExState.list) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `custom-ex-card${customExState.selectedId === item.id ? " is-active" : ""}`;
      btn.innerHTML = `<strong>${escapeHtml(item.title)}</strong><span>${escapeHtml((item.language || "python").toUpperCase())} · ${(item.checks || []).length} checks</span>`;
      btn.addEventListener("click", () => selectCustomExercise(item.id));
      el.customExList.appendChild(btn);
    }
  }

  function selectCustomExercise(id) {
    customExState.selectedId = id;
    const item = customExState.list.find((x) => x.id === id);
    el.customExOutputWrap.hidden = true;
    el.customExStatus.textContent = "";
    if (!item) {
      el.customExTitleInput.value = "";
      el.customExLangSelect.value = state.activeLangId === "wpf" ? "csharp" : state.activeLangId;
      el.customExTaskInput.value = "";
      el.customExCodeInput.value = "";
      el.customExChecksInput.value = "";
      el.customExDeleteBtn.hidden = true;
    } else {
      el.customExTitleInput.value = item.title || "";
      el.customExLangSelect.value = item.language || "python";
      el.customExTaskInput.value = item.task || "";
      el.customExCodeInput.value = item.starter_code || "";
      el.customExChecksInput.value = (item.checks || []).join("\n");
      el.customExDeleteBtn.hidden = false;
    }
    renderCustomExerciseList();
  }

  async function openCustomExModal() {
    closeAllModals();
    el.modalBackdrop.hidden = false;
    el.customExModal.hidden = false;
    el.customExStatus.textContent = "Cargando...";
    try {
      const resp = await fetch("/api/custom-exercises");
      const data = await resp.json();
      customExState.list = data.items || [];
      el.customExStatus.textContent = "";
      if (customExState.list.length) {
        selectCustomExercise(customExState.selectedId || customExState.list[0].id);
      } else {
        selectCustomExercise(null);
      }
    } catch (err) {
      el.customExStatus.textContent = `Error: ${err.message}`;
    }
  }

  async function saveCurrentCustomExercise() {
    const title = el.customExTitleInput.value.trim();
    if (!title) {
      el.customExStatus.textContent = "Escribe un título antes de guardar.";
      return;
    }
    const checks = el.customExChecksInput.value
      .split(/\r?\n/)
      .map((s) => s.trim())
      .filter(Boolean);
    const payload = {
      id: customExState.selectedId || undefined,
      title,
      language: el.customExLangSelect.value,
      task: el.customExTaskInput.value.trim(),
      starter_code: el.customExCodeInput.value,
      checks,
    };
    el.customExStatus.textContent = "Guardando...";
    try {
      const resp = await fetch("/api/custom-exercises", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await resp.json();
      if (!resp.ok || data.error) {
        el.customExStatus.textContent = data.error || "No se pudo guardar.";
        return;
      }
      customExState.list = data.items || [];
      selectCustomExercise(data.item.id);
      el.customExStatus.textContent = "Guardado en data/ejercicios_propios.json";
      showToast("Ejercicio propio guardado en disco", "pass");
    } catch (err) {
      el.customExStatus.textContent = `Error: ${err.message}`;
    }
  }

  async function runCurrentCustomExercise() {
    const checks = el.customExChecksInput.value
      .split(/\r?\n/)
      .map((s) => s.trim())
      .filter(Boolean);
    el.customExStatus.textContent = "Ejecutando...";
    el.customExOutputWrap.hidden = false;
    el.customExChecksOut.innerHTML = "";
    el.customExConsoleOut.textContent = "Ejecutando código en local...";
    try {
      const resp = await fetch("/api/custom-exercises/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          language: el.customExLangSelect.value,
          code: el.customExCodeInput.value,
          checks,
        }),
      });
      const data = await resp.json();
      const outText = data.error
        ? `${data.error.type}: ${data.error.message}\n${data.error.hint || ""}`.trim()
        : data.stdout || "(sin salida)";
      el.customExConsoleOut.textContent = outText;
      const tests = data.tests || [];
      el.customExChecksOut.innerHTML = tests
        .map(
          (t) =>
            `<span class="health-pill ${t.passed ? "is-ok" : "is-fail"}">${t.passed ? "OK" : "Falta"} · ${escapeHtml(t.name)}</span>`
        )
        .join("");
      el.customExStatus.textContent = data.all_passed
        ? `Correcto (${data.duration_ms || 0} ms)`
        : `Revisa las comprobaciones (${data.duration_ms || 0} ms)`;
    } catch (err) {
      el.customExConsoleOut.textContent = `Error de red: ${err.message}`;
      el.customExStatus.textContent = "Error";
    }
  }

  async function deleteCurrentCustomExercise() {
    if (!customExState.selectedId) return;
    try {
      const resp = await fetch(`/api/custom-exercises/${encodeURIComponent(customExState.selectedId)}`, {
        method: "DELETE",
      });
      const data = await resp.json();
      if (resp.ok) {
        customExState.list = data.items || [];
        selectCustomExercise(customExState.list[0]?.id || null);
        showToast("Ejercicio propio eliminado");
      }
    } catch (err) {
      el.customExStatus.textContent = `Error: ${err.message}`;
    }
  }

  // ==========================================================================
  // Tutor IA pedagógico (Atlas / Ollama + Socrático local + API opcional)
  // ==========================================================================
  const tutorState = {
    status: null,
    threads: {}, // key -> [{ role, content, engine?, fallback? }]
    attempts: {}, // lessonId -> count
    lastResults: {}, // lessonId -> { error, tests }
    busy: false,
  };

  function getTutorThreadKey() {
    const lesson = currentLesson();
    if (state.view === "lesson" && lesson) return `${state.activeLangId}:${lesson.id}`;
    return `${state.activeLangId}:__sandbox__`;
  }

  function updateTutorEffortBadge() {
    if (!el.tutorEffortText) return;
    const lesson = currentLesson();
    if (!lesson || state.view !== "lesson") {
      el.tutorEffortText.textContent = "Modo laboratorio libre";
      return;
    }
    const histCount = (langProg().history?.[lesson.id] || []).filter((h) => h.mode === "grade").length;
    const att = Math.max(tutorState.attempts[lesson.id] || 0, histCount);
    const curCode = (el.codeEditor?.value || "").trim();
    const startCode = (lesson.starter_code || "").trim();
    const changed = Boolean(curCode) && curCode !== startCode;
    if (!changed && att === 0) {
      el.tutorEffortText.textContent = "Nivel 0 · Sin intento aún (pistas conceptuales)";
    } else if (changed && att >= 3) {
      el.tutorEffortText.textContent = `Nivel 2 · ${att} intentos (guía paso a paso)`;
    } else {
      el.tutorEffortText.textContent = `Nivel 1 · En progreso (${att} intento${att === 1 ? "" : "s"})`;
    }
  }

  async function refreshTutorStatus() {
    try {
      const resp = await fetch("/api/tutor/status");
      if (!resp.ok) return;
      const st = await resp.json();
      tutorState.status = st;

      const browserKey = localStorage.getItem("taller_gemini_key") || "";
      const browserModel = localStorage.getItem("taller_gemini_model") || "";
      const effectiveModel = (st.public_mode && browserModel) || st.cloud_model || "gemini-3.5-flash-lite";
      const hasKey = st.public_mode ? Boolean(browserKey || st.has_api_key) : Boolean(st.has_api_key || browserKey);

      if (el.tutorCloudModelInput) el.tutorCloudModelInput.value = effectiveModel;
      if (el.tutorApiKeyInput) {
        el.tutorApiKeyInput.value = "";
        el.tutorApiKeyInput.placeholder = hasKey
          ? "API Key guardada (déjalo vacío para mantenerla)"
          : "Pega tu API Key de Google AI Studio...";
      }
      if (el.tutorEnginePill) {
        el.tutorEnginePill.textContent = hasKey ? effectiveModel : "Falta API Key";
      }
      if (!hasKey && el.tutorSettingsBox) {
        el.tutorSettingsBox.hidden = false;
      }
    } catch (_) {
      // Silencioso
    }
  }

  async function saveTutorSettings() {
    el.tutorCfgStatus.textContent = "Guardando...";
    const apiKeyRaw = (el.tutorApiKeyInput?.value || "").trim();
    const modelVal = el.tutorCloudModelInput?.value.trim() || "gemini-3.5-flash-lite";
    if (tutorState.status?.public_mode) {
      if (apiKeyRaw) localStorage.setItem("taller_gemini_key", apiKeyRaw);
      localStorage.setItem("taller_gemini_model", modelVal);
      await refreshTutorStatus();
      el.tutorCfgStatus.textContent = "Guardada solo en tu navegador";
      showToast("API Key de Gemini guardada en tu navegador", "pass");
      return;
    }
    const payload = {
      cloud_model: modelVal,
      api_key: apiKeyRaw ? apiKeyRaw : "__KEEP__",
    };
    try {
      const resp = await fetch("/api/tutor/config", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (resp.ok) {
        await refreshTutorStatus();
        el.tutorCfgStatus.textContent = "Guardado";
        showToast("Configuración de Gemini guardada", "pass");
      } else {
        el.tutorCfgStatus.textContent = "Error al guardar";
      }
    } catch (err) {
      el.tutorCfgStatus.textContent = `Error: ${err.message}`;
    }
  }

  function formatTutorReplyHtml(text) {
    const safe = formatRichText(text);
    return safe.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  }

  function renderTutorMessages() {
    if (!el.tutorMessages) return;
    const key = getTutorThreadKey();
    const list = tutorState.threads[key] || [];
    el.tutorMessages.innerHTML = "";
    if (!list.length) {
      const welcome = document.createElement("div");
      welcome.className = "tutor-msg tutor-msg-ai";
      welcome.innerHTML =
        "Hola, soy tu <strong>Tutor IA (Gemini)</strong>. Pregúntame dudas del ejercicio o del lenguaje.<br><br>" +
        "• Si aún no lo has intentado, te daré solo una pista para arrancar.<br>" +
        "• Si ya tienes código o un error, lo analizamos juntos.<br>" +
        "• Si te atascaste tras varios intentos, te guío paso a paso <strong>sin resolverlo por ti</strong>.";
      el.tutorMessages.appendChild(welcome);
      return;
    }
    for (const msg of list) {
      const box = document.createElement("div");
      box.className = `tutor-msg ${msg.role === "user" ? "tutor-msg-user" : "tutor-msg-ai"}`;
      if (msg.role === "user") {
        box.textContent = msg.content;
      } else {
        box.innerHTML = formatTutorReplyHtml(msg.content);
        if (msg.fallback) {
          const w = document.createElement("div");
          w.className = "tutor-msg-warn";
          w.textContent = msg.fallback;
          box.appendChild(w);
        }
        if (msg.engine) {
          const meta = document.createElement("span");
          meta.className = "tutor-msg-meta";
          meta.textContent = msg.engine;
          box.appendChild(meta);
        }
      }
      el.tutorMessages.appendChild(box);
    }
    el.tutorMessages.scrollTop = el.tutorMessages.scrollHeight;
  }

  function openTutorDrawer() {
    if (examState.active) {
      showToast("El Tutor IA está desactivado durante el Modo Examen");
      return;
    }
    closeCheatsheet();
    el.tutorDrawer.hidden = false;
    updateTutorEffortBadge();
    renderTutorMessages();
    refreshTutorStatus();
    if (el.tutorInput) el.tutorInput.focus();
  }

  function closeTutorDrawer() {
    if (el.tutorDrawer) el.tutorDrawer.hidden = true;
  }

  function toggleTutorDrawer() {
    if (el.tutorDrawer.hidden) openTutorDrawer();
    else closeTutorDrawer();
  }

  async function sendTutorQuestion(rawText) {
    const question = String(rawText || "").trim();
    if (!question || tutorState.busy) return;
    if (examState.active) {
      showToast("El Tutor IA está desactivado durante el Modo Examen");
      return;
    }

    const key = getTutorThreadKey();
    if (!tutorState.threads[key]) tutorState.threads[key] = [];
    const thread = tutorState.threads[key];
    const historyForApi = thread.slice(-6).map((m) => ({ role: m.role, content: m.content }));

    thread.push({ role: "user", content: question });
    el.tutorInput.value = "";
    renderTutorMessages();

    tutorState.busy = true;
    el.tutorSendBtn.disabled = true;
    el.tutorSendBtn.textContent = "...";

    const lesson = currentLesson();
    const isLesson = state.view === "lesson" && Boolean(lesson);
    const code = isLesson ? el.codeEditor.value : el.pgCodeEditor.value;
    const histCount = isLesson
      ? (langProg().history?.[lesson.id] || []).filter((h) => h.mode === "grade").length
      : 0;
    const attempts = isLesson ? Math.max(tutorState.attempts[lesson.id] || 0, histCount) : 1;

    try {
      const resp = await fetch("/api/tutor/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          language: state.activeLangId,
          lesson_id: isLesson ? lesson.id : "",
          question,
          code,
          attempts,
          last_result: isLesson ? tutorState.lastResults[lesson.id] || null : null,
          history: historyForApi,
          api_key: localStorage.getItem("taller_gemini_key") || "",
          cloud_model: localStorage.getItem("taller_gemini_model") || "",
        }),
      });
      const data = await resp.json();
      if (!resp.ok || !data.ok) {
        thread.push({ role: "assistant", content: data.error || "No pude responder ahora mismo." });
      } else {
        thread.push({
          role: "assistant",
          content: data.reply,
          engine: data.engine,
          fallback: data.fallback_note,
        });
        if (data.effort && el.tutorEffortText) {
          el.tutorEffortText.textContent = `Nivel ${data.effort.level} · ${data.effort.label}`;
        }
        if (data.engine && el.tutorEnginePill) {
          el.tutorEnginePill.textContent = data.engine;
        }
      }
    } catch (err) {
      thread.push({ role: "assistant", content: `Error de conexión con el servidor local: ${err.message}` });
    } finally {
      tutorState.busy = false;
      el.tutorSendBtn.disabled = false;
      el.tutorSendBtn.textContent = "Enviar";
      renderTutorMessages();
    }
  }

  // ==========================================================================
  // Formateador de código (Shift+Alt+F), Atajos y Estadísticas detalladas
  // ==========================================================================
  function formatCodeBySyntax(raw, syntax) {
    const clean = String(raw || "").replace(/\r\n/g, "\n").replace(/\t/g, "    ");
    const lines = clean.split("\n").map((l) => l.replace(/[ \t]+$/g, ""));

    if (syntax === "csharp" || syntax === "kotlin" || syntax === "al") {
      let level = 0;
      const out = [];
      for (const line of lines) {
        const t = line.trim();
        if (!t) {
          if (out.length && out[out.length - 1] !== "") out.push("");
          continue;
        }
        if (/^[}\])]/.test(t) || (syntax === "al" && /^end\b/i.test(t))) {
          level = Math.max(0, level - 1);
        }
        out.push("    ".repeat(level) + t);
        const opens = (t.match(/\{/g) || []).length;
        const closes = (t.match(/\}/g) || []).length;
        if (opens > closes) level += opens - closes;
        else if (syntax === "al" && /\bbegin\b/i.test(t) && !/\bend\b/i.test(t)) level += 1;
      }
      return out.join("\n").trimEnd() + "\n";
    }

    if (syntax === "xaml") {
      let level = 0;
      const out = [];
      for (const line of lines) {
        const t = line.trim();
        if (!t) continue;
        if (/^<\//.test(t)) level = Math.max(0, level - 1);
        out.push("  ".repeat(level) + t);
        if (/^<[A-Za-z]/.test(t) && !/\/>$/.test(t) && !/<\/[^>]+>$/.test(t)) level += 1;
      }
      return out.join("\n").trimEnd() + "\n";
    }

    if (syntax === "sql") {
      const kwUp = /\b(select|from|where|order by|group by|having|limit|offset|inner join|left join|right join|cross join|join|on|and|or|not|as|desc|asc|distinct|with|case|when|then|else|end|insert into|values|update|set|delete from|create table|primary key|foreign key|references|not null|default|check|union all|union|over|partition by)\b/gi;
      return lines
        .map((l) => {
          const trimmed = l.trim();
          if (!trimmed || trimmed.startsWith("--")) return l;
          return l.replace(kwUp, (m) => m.toUpperCase());
        })
        .join("\n")
        .replace(/\n{3,}/g, "\n\n")
        .trimEnd() + "\n";
    }

    // Python / VB: respetar sangría lógica, limpiar espacios finales y saltos múltiples
    return lines.join("\n").replace(/\n{3,}/g, "\n\n").trimEnd() + "\n";
  }

  function openShortcutsModal() {
    closeAllModals();
    el.modalBackdrop.hidden = false;
    if (el.shortcutsModal) el.shortcutsModal.hidden = false;
  }

  function openStatsModal() {
    closeAllModals();
    el.modalBackdrop.hidden = false;
    if (!el.statsModal || !el.statsBody) return;
    el.statsModal.hidden = false;

    const avail = state.languages.filter((l) => l.status === "available");
    let totalDone = 0;
    let totalLessons = 0;
    let totalQuizzes = 0;
    let totalNotes = 0;
    let weakest = null;

    const barsHtml = avail
      .map((lang) => {
        const prog = langProg(lang.id);
        const done = (prog.completed || []).length;
        const tot = lang.lesson_count || 1;
        const pct = Math.round((done / tot) * 100);
        totalDone += done;
        totalLessons += tot;
        totalQuizzes += (prog.quizzesDone || []).length;
        totalNotes += Object.values(prog.notes || {}).filter((v) => String(v || "").trim()).length;
        if (!weakest || pct < weakest.pct) weakest = { lang, pct, done, tot };
        const color = lang.theme?.primary || "#2058EC";
        return `
          <div class="stats-bar-row">
            <strong>${escapeHtml(lang.name)}</strong>
            <div class="stats-bar-track"><div class="stats-bar-fill" style="width:${pct}%;background:${escapeHtml(color)}"></div></div>
            <span style="text-align:right;font-family:var(--font-mono);font-size:12px">${done}/${tot} (${pct}%)</span>
          </div>`;
      })
      .join("");

    const fcMastered = Object.values(state.flashcards || {}).filter((box) => Number(box) >= 3).length;
    el.statsBody.innerHTML = `
      <div class="stats-kpi-grid">
        <div class="stats-kpi"><strong>${totalDone}/${totalLessons}</strong><span>Lecciones completadas</span></div>
        <div class="stats-kpi"><strong>${totalQuizzes}</strong><span>Preguntas acertadas</span></div>
        <div class="stats-kpi"><strong>${(state.examBest || 0).toFixed(1)}/10</strong><span>Mejor examen</span></div>
        <div class="stats-kpi"><strong>${state.quizBest || 0}/8</strong><span>Récord Quiz relámpago</span></div>
        <div class="stats-kpi"><strong>${state.sqlQueriesRun || 0}</strong><span>Consultas SQL</span></div>
        <div class="stats-kpi"><strong>${fcMastered}</strong><span>Flashcards dominadas</span></div>
        <div class="stats-kpi"><strong>${totalNotes}</strong><span>Apuntes escritos</span></div>
        <div class="stats-kpi"><strong>${(state.activeDays || []).length}</strong><span>Días activos</span></div>
      </div>
      <div class="stats-bars">${barsHtml}</div>
      ${
        weakest
          ? `<div class="stats-reco">
              <span><strong>Siguiente foco recomendado:</strong> ${escapeHtml(weakest.lang.name)} (${weakest.done}/${weakest.tot}, ${weakest.pct}%)</span>
              <button id="statsGoWeakestBtn" class="btn-grade mini-export-btn" type="button">Ir al curso</button>
            </div>`
          : ""
      }
    `;
    const goBtn = document.getElementById("statsGoWeakestBtn");
    if (goBtn && weakest) {
      goBtn.addEventListener("click", async () => {
        closeAllModals();
        await loadCourse(weakest.lang.id);
        setView("home");
      });
    }
  }

  // ==========================================================================
  // Cuentas de usuario y sincronización en la nube
  // ==========================================================================
  function clearAccountAlerts() {
    [el.accountErrorBox, el.accountOkBox, el.accountProfileError, el.accountProfileOk].forEach((box) => {
      if (!box) return;
      box.hidden = true;
      box.textContent = "";
    });
  }

  function showAccountAlert(box, msg) {
    if (!box) return;
    box.textContent = msg;
    box.hidden = !msg;
  }

  function renderAccountUI() {
    if (!el.accountBtn) return;
    const u = state.user;
    if (u) {
      const label = (u.display_name || u.username || "Cuenta").trim();
      const initial = label.charAt(0).toUpperCase() || "U";
      el.accountBtn.classList.add("is-signed-in");
      el.accountBtn.title = `Sesión iniciada como @${u.username} (pulsa para gestionar tu cuenta)`;
      if (el.accountAvatar) {
        el.accountAvatar.textContent = initial;
        el.accountAvatar.hidden = false;
      }
      if (el.accountIconGuest) el.accountIconGuest.hidden = true;
      if (el.accountBtnLabel) el.accountBtnLabel.textContent = label;
      if (el.accountCardAvatar) el.accountCardAvatar.textContent = initial;
      if (el.accountCardName) el.accountCardName.textContent = label;
      if (el.accountCardMeta) {
        el.accountCardMeta.textContent = u.email ? `@${u.username} · ${u.email}` : `@${u.username}`;
      }
      if (el.profDisplayName) el.profDisplayName.value = u.display_name || "";
      if (el.profEmail) el.profEmail.value = u.email || "";
      if (el.accountGuestView) el.accountGuestView.hidden = true;
      if (el.accountSignedInView) el.accountSignedInView.hidden = false;
      if (el.accountModalTitle) el.accountModalTitle.textContent = "Tu cuenta";
      if (el.accountModalSub) el.accountModalSub.textContent = "Tu progreso se sincroniza automáticamente en todos tus dispositivos.";
    } else {
      el.accountBtn.classList.remove("is-signed-in");
      el.accountBtn.title = "Inicia sesión o crea una cuenta para sincronizar tu progreso";
      if (el.accountAvatar) el.accountAvatar.hidden = true;
      if (el.accountIconGuest) el.accountIconGuest.hidden = false;
      if (el.accountBtnLabel) el.accountBtnLabel.textContent = "Entrar";
      if (el.accountGuestView) el.accountGuestView.hidden = false;
      if (el.accountSignedInView) el.accountSignedInView.hidden = true;
      if (el.accountModalTitle) el.accountModalTitle.textContent = "Guarda tu progreso en la nube";
      if (el.accountModalSub) el.accountModalSub.textContent = "Crea una cuenta o inicia sesión para continuar desde cualquier dispositivo.";
    }
    updateSyncIndicator();
  }

  function setAccountTab(tab) {
    clearAccountAlerts();
    const isReg = tab === "register";
    if (el.accountTabLogin) {
      el.accountTabLogin.classList.toggle("is-active", !isReg);
      el.accountTabLogin.setAttribute("aria-selected", String(!isReg));
    }
    if (el.accountTabRegister) {
      el.accountTabRegister.classList.toggle("is-active", isReg);
      el.accountTabRegister.setAttribute("aria-selected", String(isReg));
    }
    if (el.accountLoginForm) el.accountLoginForm.hidden = isReg;
    if (el.accountRegisterForm) el.accountRegisterForm.hidden = !isReg;
    setTimeout(() => {
      const target = isReg ? el.regUsername : el.loginIdentifier;
      if (target) target.focus();
    }, 30);
  }

  function openAccountModal() {
    closeAllModals();
    clearAccountAlerts();
    renderAccountUI();
    if (el.profCurPassword) el.profCurPassword.value = "";
    if (el.profNewPassword) el.profNewPassword.value = "";
    el.modalBackdrop.hidden = false;
    el.accountModal.hidden = false;
    if (!state.user) {
      setAccountTab("login");
    }
  }

  async function refreshAccountSession() {
    try {
      const resp = await fetch("/api/auth/me");
      if (!resp.ok) return;
      const data = await resp.json();
      state.user = data && data.authenticated ? data.user : null;
      if (state.user && !state.studentName && state.user.display_name) {
        state.studentName = state.user.display_name;
      }
      renderAccountUI();
    } catch (_) {
      // Sin sesión activa
    }
  }

  function refreshAllViewsAfterSync() {
    applyPreferences();
    updateGlobalProgress();
    renderCatalogView();
    renderHome();
    renderSidebar();
  }

  async function handleAccountLogin(ev) {
    ev.preventDefault();
    clearAccountAlerts();
    const identifier = (el.loginIdentifier?.value || "").trim();
    const password = el.loginPassword?.value || "";
    if (!identifier || !password) {
      showAccountAlert(el.accountErrorBox, "Introduce tu usuario (o correo) y contraseña.");
      return;
    }
    if (el.loginSubmitBtn) el.loginSubmitBtn.disabled = true;
    try {
      const resp = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ identifier, password }),
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) {
        showAccountAlert(el.accountErrorBox, data.error || "No se pudo iniciar sesión.");
        return;
      }
      state.user = data.user;
      if (data.updated_at) state.lastSyncedAt = data.updated_at;
      if (data.progress && typeof data.progress === "object") {
        mergeRemoteProgress(data.progress);
      }
      if (!state.studentName && state.user?.display_name) {
        state.studentName = state.user.display_name;
      }
      saveStorage();
      await pushProgressNow();
      renderAccountUI();
      refreshAllViewsAfterSync();
      if (el.loginPassword) el.loginPassword.value = "";
      closeAllModals();
      showToast(`Sesión iniciada como ${state.user.display_name || state.user.username}. Progreso sincronizado.`, "pass");
    } catch (_) {
      showAccountAlert(el.accountErrorBox, "No se pudo conectar con el servidor.");
    } finally {
      if (el.loginSubmitBtn) el.loginSubmitBtn.disabled = false;
    }
  }

  async function handleAccountRegister(ev) {
    ev.preventDefault();
    clearAccountAlerts();
    const username = (el.regUsername?.value || "").trim();
    const display_name = (el.regDisplayName?.value || "").trim();
    const email = (el.regEmail?.value || "").trim();
    const password = el.regPassword?.value || "";
    const password2 = el.regPassword2?.value || "";
    if (!username || !password) {
      showAccountAlert(el.accountErrorBox, "Completa al menos el nombre de usuario y la contraseña.");
      return;
    }
    if (password !== password2) {
      showAccountAlert(el.accountErrorBox, "Las contraseñas no coinciden.");
      return;
    }
    if (el.regSubmitBtn) el.regSubmitBtn.disabled = true;
    try {
      if (display_name && !state.studentName) {
        state.studentName = display_name;
      }
      const resp = await fetch("/api/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          username,
          display_name,
          email,
          password,
          local_progress: buildProgressSnapshot(),
        }),
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) {
        showAccountAlert(el.accountErrorBox, data.error || "No se pudo crear la cuenta.");
        return;
      }
      state.user = data.user;
      state.syncStatus = "synced";
      saveStorage();
      await pushProgressNow();
      renderAccountUI();
      refreshAllViewsAfterSync();
      if (el.regPassword) el.regPassword.value = "";
      if (el.regPassword2) el.regPassword2.value = "";
      closeAllModals();
      showToast(`Cuenta @${state.user.username} creada y progreso sincronizado.`, "pass");
    } catch (_) {
      showAccountAlert(el.accountErrorBox, "No se pudo conectar con el servidor.");
    } finally {
      if (el.regSubmitBtn) el.regSubmitBtn.disabled = false;
    }
  }

  async function handleAccountProfileSave(ev) {
    ev.preventDefault();
    clearAccountAlerts();
    const display_name = (el.profDisplayName?.value || "").trim();
    const email = (el.profEmail?.value || "").trim();
    const current_password = el.profCurPassword?.value || "";
    const new_password = el.profNewPassword?.value || "";
    if (el.profSaveBtn) el.profSaveBtn.disabled = true;
    try {
      const resp = await fetch("/api/auth/profile", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ display_name, email, current_password, new_password }),
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok) {
        showAccountAlert(el.accountProfileError, data.error || "No se pudo actualizar el perfil.");
        return;
      }
      state.user = data.user;
      if (state.user?.display_name) {
        state.studentName = state.user.display_name;
        saveStorage();
      }
      if (el.profCurPassword) el.profCurPassword.value = "";
      if (el.profNewPassword) el.profNewPassword.value = "";
      renderAccountUI();
      showAccountAlert(el.accountProfileOk, "Perfil actualizado correctamente.");
    } catch (_) {
      showAccountAlert(el.accountProfileError, "Error de conexión con el servidor.");
    } finally {
      if (el.profSaveBtn) el.profSaveBtn.disabled = false;
    }
  }

  async function handleSyncNow() {
    clearAccountAlerts();
    if (el.accountSyncNowBtn) el.accountSyncNowBtn.disabled = true;
    try {
      const resp = await fetch("/api/progress");
      if (resp.ok) {
        const payload = await resp.json();
        if (payload && payload.data) mergeRemoteProgress(payload.data);
      }
      saveStorage();
      const ok = await pushProgressNow();
      refreshAllViewsAfterSync();
      if (ok) {
        showAccountAlert(el.accountProfileOk, "Progreso sincronizado con la nube.");
      } else {
        showAccountAlert(el.accountProfileError, "No se pudo sincronizar ahora mismo.");
      }
    } finally {
      if (el.accountSyncNowBtn) el.accountSyncNowBtn.disabled = false;
    }
  }

  async function handleAccountLogout() {
    clearAccountAlerts();
    try {
      await fetch("/api/auth/logout", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: "{}",
      });
    } catch (_) {
      // Ignorar error de red al salir
    }
    state.user = null;
    state.syncStatus = "idle";
    state.lastSyncedAt = "";
    renderAccountUI();
    closeAllModals();
    showToast("Sesión cerrada. Tu progreso sigue guardado localmente en este navegador.");
  }

  // ==========================================================================
  // Arranque
  // ==========================================================================
  async function init() {
    loadStorage();
    applyPreferences();

    lessonEditorCtrl = createEditorController({
      textarea: el.codeEditor,
      highlight: el.codeHighlight,
      gutter: el.lineNumbers,
      activeBar: el.activeLineBar,
      cursorEl: el.editorCursorPos,
      getSyntax: () => currentLesson()?.syntax || state.activeLangMeta?.syntax,
      onChange: (val) => {
        const lesson = currentLesson();
        if (lesson) {
          if (examState.active) {
            examState.drafts[`${state.activeLangId}:${lesson.id}`] = val;
          } else {
            langProg().savedCode[lesson.id] = val;
            saveStorage();
          }
          updateModifiedDot();
        }
      },
      onRun: () => runLessonCode("run"),
      onGrade: () => runLessonCode("grade"),
      onFind: () => lessonFindCtrl?.open(),
    });

    pgEditorCtrl = createEditorController({
      textarea: el.pgCodeEditor,
      highlight: el.pgCodeHighlight,
      gutter: el.pgLineNumbers,
      activeBar: el.pgActiveLineBar,
      cursorEl: el.pgCursorPos,
      getSyntax: () => state.playgroundMeta?.syntax || state.activeLangMeta?.syntax,
      onChange: (val) => {
        langProg().playgroundCode = val;
        saveStorage();
      },
      onRun: runPlaygroundCode,
      onFind: () => pgFindCtrl?.open(),
    });

    lessonFindCtrl = initFindBar({
      barId: "lessonFindBar",
      findId: "lessonFindInput",
      repId: "lessonRepInput",
      countId: "lessonFindCount",
      nextId: "lessonFindNextBtn",
      repOneId: "lessonRepOneBtn",
      repAllId: "lessonRepAllBtn",
      closeId: "lessonFindCloseBtn",
      textarea: el.codeEditor,
      getCtrl: () => lessonEditorCtrl,
      onChange: (val) => {
        const lesson = currentLesson();
        if (lesson) {
          if (examState.active) {
            examState.drafts[`${state.activeLangId}:${lesson.id}`] = val;
          } else {
            langProg().savedCode[lesson.id] = val;
            saveStorage();
          }
          updateModifiedDot();
        }
      },
    });

    pgFindCtrl = initFindBar({
      barId: "pgFindBar",
      findId: "pgFindInput",
      repId: "pgRepInput",
      countId: "pgFindCount",
      nextId: "pgFindNextBtn",
      repOneId: "pgRepOneBtn",
      repAllId: "pgRepAllBtn",
      closeId: "pgFindCloseBtn",
      textarea: el.pgCodeEditor,
      getCtrl: () => pgEditorCtrl,
      onChange: (val) => {
        langProg().playgroundCode = val;
        saveStorage();
      },
    });

    bindEvents();
    renderPomoUI();
    initSplitResizer();

    try {
      const langResp = await fetch("/api/languages");
      const langData = await langResp.json();
      state.languages = langData.languages || [];

      const qp = new URLSearchParams(window.location.search);
      const requestedLang = (qp.get("lang") || "").trim().toLowerCase();
      if (requestedLang && state.languages.some((l) => l.id === requestedLang && l.status === "available")) {
        state.activeLangId = requestedLang;
      }

      const validActive = state.languages.some(
        (l) => l.id === state.activeLangId && l.status === "available"
      );
      if (!validActive) {
        state.activeLangId = state.languages.find((l) => l.status === "available")?.id || "python";
      }

      await refreshAccountSession();
      await loadDiskProgress();
      await loadCourse(state.activeLangId);

      const h = (window.location.hash || "").toLowerCase();
      if (h === "#lenguajes" || h === "#menu") setView("catalog", false);
      else if (h === "#taller") setView("lesson", false);
      else if (h === "#laboratorio") setView("playground", false);
      else setView("home", false);
    } catch (err) {
      el.modulesGrid.innerHTML = `<div class="empty-roadmap">No se pudo cargar el temario: ${escapeHtml(err.message)}</div>`;
    }
  }

  init();
})();
