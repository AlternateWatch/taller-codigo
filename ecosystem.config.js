module.exports = {
  apps: [
    {
      name: "tallercodigo",
      script: "server.py",
      args: "--no-browser",
      interpreter: "python3",
      cwd: __dirname,
      instances: 1,
      autorestart: true,
      watch: false,
      max_memory_restart: "512M",
      env: {
        HOST: "127.0.0.1",
        PORT: "8765",
        PUBLIC_MODE: "1",
        ALLOWED_ORIGINS: "tallercodigo.basildo.me",
        GEMINI_MODEL: "gemini-3.5-flash-lite",
        // Opcional: si quieres compartir tu clave de Gemini en público, ponla aquí
        // (si la dejas vacía, cada visitante puede poner su propia API Key en su navegador)
        GEMINI_API_KEY: "",
      },
    },
  ],
};
