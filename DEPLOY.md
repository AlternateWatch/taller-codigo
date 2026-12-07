# Despliegue en Linux (PM2 + Cloudflare Tunnel) para `tallercodigo.basildo.me`

## 1. Subir el proyecto a GitHub (desde tu PC Windows)

> `.gitignore` ya excluye automáticamente `data/` (tu API Key de Gemini y tu progreso local) y las cachés de compilación.

```powershell
cd C:\Users\Basildo\cursillo-python
git init
git add .
git commit -m "Taller de Codigo listo para produccion"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/taller-codigo.git
git push -u origin main
```

---

## 2. Preparar un usuario Linux sin privilegios (seguridad recomendada)

Como la web es pública y ejecuta código de visitantes, **nunca la ejecutes como `root`**. Crea un usuario aislado sin `sudo`:

```bash
sudo adduser --disabled-password --gecos "" tallercodigo
sudo mkdir -p /opt/tallercodigo
sudo chown tallercodigo:tallercodigo /opt/tallercodigo
```

---

## 3. Instalar runtimes necesarios en el servidor Linux

- **Python 3 + SQLite + AL:** ya vienen con `python3`.
- **C# y Visual Basic (.NET 10 SDK):**
  ```bash
  curl -fsSL https://dot.net/v1/dotnet-install.sh | sudo bash -s -- --channel 10.0 --install-dir /usr/share/dotnet
  sudo ln -sf /usr/share/dotnet/dotnet /usr/bin/dotnet
  dotnet --version
  ```
- **Kotlin (OpenJDK 21 + kotlinc + coroutines):**
  ```bash
  sudo apt-get update && sudo apt-get install -y openjdk-21-jre-headless unzip curl
  curl -fsSL https://github.com/JetBrains/kotlin/releases/download/v2.2.10/kotlin-compiler-2.2.10.zip -o /tmp/kotlinc.zip
  sudo unzip -q /tmp/kotlinc.zip -d /opt && rm /tmp/kotlinc.zip
  sudo curl -fsSL https://repo1.maven.org/maven2/org/jetbrains/kotlinx/kotlinx-coroutines-core-jvm/1.9.0/kotlinx-coroutines-core-jvm-1.9.0.jar \
    -o /opt/kotlinc/lib/kotlinx-coroutines-core-jvm-1.9.0.jar
  ```
- *(Nota: **WPF** solo compila en Windows Desktop; en Linux la web muestra un aviso claro sin errores.)*

---

## 4. Clonar y arrancar con PM2

```bash
sudo -u tallercodigo git clone https://github.com/TU_USUARIO/taller-codigo.git /opt/tallercodigo
cd /opt/tallercodigo
sudo -u tallercodigo pm2 start ecosystem.config.js
sudo -u tallercodigo pm2 save
```

Comprueba que responde en local dentro del servidor:

```bash
curl http://127.0.0.1:8765/api/health
```

---

## 5. Conectar `tallercodigo.basildo.me` en Cloudflare Tunnel

En **Cloudflare Zero Trust -> Networks -> Tunnels -> tu túnel -> Public Hostname**:
- **Subdomain:** `tallercodigo`
- **Domain:** `basildo.me`
- **Service Type:** `HTTP`
- **URL:** `127.0.0.1:8765`

Guarda y entra en `https://tallercodigo.basildo.me`.

---

## 6. Qué protege `PUBLIC_MODE=1` automáticamente

- **CSRF estricto:** solo acepta peticiones desde `https://tallercodigo.basildo.me`.
- **Rate limit por IP:** máx. 25 ejecuciones/min y 15 consultas al Tutor IA/min + máximo 3 compilaciones simultáneas.
- **Filtro de sandbox:** bloquea `os`, `subprocess`, `socket`, `eval`, `exec`, `Process.Start`, rutas absolutas/`..`, etc.
- **Progreso individual:** cada visitante guarda su progreso en su propio navegador (`localStorage`) sin pisar el servidor.
- **API Key segura:** nadie puede escribir en `data/tutor_config.json`; cada visitante pone su propia API Key de Gemini en su navegador (o tú puedes definir `GEMINI_API_KEY` en `ecosystem.config.js`).

> **Máxima seguridad (opcional):** si algún día instalas Docker en ese Linux, tienes un `Dockerfile` listo para ejecutarlo con `--cap-drop=ALL --security-opt=no-new-privileges --memory=1g --cpus=1.5`.
