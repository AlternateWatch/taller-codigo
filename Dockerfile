FROM mcr.microsoft.com/dotnet/sdk:10.0

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-minimal python3-pymysql python3-cryptography openjdk-21-jre-headless curl unzip ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Instalar Kotlin compiler + kotlinx-coroutines en /opt/kotlinc
ENV KOTLIN_HOME=/opt/kotlinc
RUN curl -fsSL https://github.com/JetBrains/kotlin/releases/download/v2.2.10/kotlin-compiler-2.2.10.zip -o /tmp/kotlinc.zip \
    && unzip -q /tmp/kotlinc.zip -d /opt \
    && rm /tmp/kotlinc.zip \
    && curl -fsSL https://repo1.maven.org/maven2/org/jetbrains/kotlinx/kotlinx-coroutines-core-jvm/1.9.0/kotlinx-coroutines-core-jvm-1.9.0.jar \
       -o /opt/kotlinc/lib/kotlinx-coroutines-core-jvm-1.9.0.jar

RUN useradd -m -u 10001 taller
WORKDIR /app
COPY --chown=taller:taller . /app
RUN chown taller:taller /app && mkdir -p /app/.kotlin_cache && chown taller:taller /app/.kotlin_cache

USER taller
ENV HOST=0.0.0.0 PORT=8765 PUBLIC_MODE=1 ALLOWED_ORIGINS=tallercodigo.basildo.me
EXPOSE 8765

CMD ["python3", "server.py", "--no-browser"]
