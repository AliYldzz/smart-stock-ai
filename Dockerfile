# ==========================================
# SMART STOCK AI - RENDER DOCKERFILE
# ==========================================
# Java (Spring Boot) ve Python (Yapay Zeka) ayni bilgisayarda (container) calistigi icin 
# ozel (Custom) Ubuntu-Java tabanli bir Docker Container insa ediyoruz.

FROM eclipse-temurin:17-jdk-jammy

# Calisma dizini
WORKDIR /app

# Gerekli Linux bagimliliklarini (Python 3, pip, venv ve dos2unix) kur
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    dos2unix \
    && rm -rf /var/lib/apt/lists/*

# Repodaki projeleri Container'in /app altina kopyala
COPY backend/ /app/backend/
COPY ai_service/ /app/ai_service/

# Saniyoruz ki gelistirme Windows'ta yapildi (Satir sonu CrLf hatasini silmek icin dos2unix)
RUN dos2unix /app/backend/mvnw || true
RUN chmod +x /app/backend/mvnw

# Python sanal ortamini (venv) Linux sistemine uygun iceride yarat (\bin\python)
RUN python3 -m venv /app/ai_service/venv
RUN /app/ai_service/venv/bin/pip install --no-cache-dir pandas scikit-learn pymongo python-dotenv

# Java (Spring Boot) projesini derle (Testleri atlayarak .jar dosyasi uret)
RUN cd /app/backend && ./mvnw clean package -DskipTests

# Ortam Degiskenleri (Kullanici bunlari Render arayuzunden .env kismindan degistirebilir)
# "PORT" degiskeni Render tarafindan dinamik uretilir
ENV SERVER_PORT=${PORT:-8080}
ENV PYTHON_CMD="/app/ai_service/venv/bin/python"

# Spring Boot'u asil "base" dizinden baslat (Boylece Java User-Dir = /app olur, Python yolunu bulur)
CMD java -Dserver.port=${PORT:-8080} -jar backend/target/backend-0.0.1-SNAPSHOT.jar
