# 🚀 SmartStock AI Platform

[![Java](https://img.shields.io/badge/Java-17%2B-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](https://www.java.com/)
[![Spring Boot](https://img.shields.io/badge/Spring_Boot-3.0%2B-6DB33F?style=for-the-badge&logo=spring-boot&logoColor=white)](https://spring.io/projects/spring-boot)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-18.0%2B-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://www.mongodb.com/)

**SmartStock AI Platform**, işletmelerin geçmiş satış verilerini analiz ederek gelecekteki stok ihtiyaçlarını Yapay Zeka (AI) ve Makine Öğrenimi (Machine Learning) algoritmalarıyla tahmin eden tam kapsamlı (Full-Stack) bir akıllı-stok yönetim asistanıdır.

## 📸 Ekran Görüntüleri (Screenshots)

### 1. Ana Yüz (Dashboard)
![Ana Sayfa](assets/anasayfa.png)

### 2. Yapay Zeka (AI) İşlem Süreci
![İşlem Yürütme](assets/ıslem.png)

### 3. Akıllı Satış Dağılımı (Chart)
![Grafik Analiz](assets/grafık.png)

## ✨ Özellikler (Features)

- 🧠 **Gelişmiş Makine Öğrenimi Tahminleri:** Scikit-Learn (Linear Regression) tabanlı Python motoru ile geçmiş 15 günlük veri üzerinden gelecek 7 günün Satış/Talep haritasını çıkartabilme özelliği.

- ⚙️ **Hibrit İşlem Mimarisi (Hybrid Architecture):** Core (Çekirdek) iş mantığı Java (Spring Boot) üzerinde güvence altına alınmış olup, analiz ve modelleme yükü Kernel (İşletim Sistemi) üzerinden Python betiklerine (ProcessBuilder) devredilmiştir.

- 🎨 **Futuristik Karar Destek Arayüzü (AI Dashboard):** Neon "Electric Blue" vurgularına sahip interaktif ve dinamik Chart.js tabanlı React Yönetim Paneli.

- 👻 **Skeleton (Hayalet) Ekran Yükleyici:** Yapay zeka veri işlerken veya sunucu uyanırken oluşabilecek gecikmeleri maskeleyen, Premium SaaS sistemlerine özgü Pulse (nefes alan) yer tutucu arayüz animasyonları.

- ⏰ **7/24 Kesintisiz Çalışma (Anti-Sleep):** Render platformunun sunucuyu uyutmasını (Cold Start) engellemek adına, **Cron-job.org** ile entegre çalışarak her 10 dakikada bir otomatik sağlık (`/`) PING'i atan özel HealthCheck mekanizması.

- 🔒 **Sıfır-Güven (Zero-Trust) Güvenlik Stratejisi:** Bütün veritabanı uçları, API Key'ler ve dış kökenli origin (CORS) kuralları statik kodlardan tamamen arındırılıp `.env` gizliliğine bağlanmıştır. Kötü amaçlı NoSQL / CommandLine tetiklemelerine (Inject) karşı yapısal duvarlar çekilmiştir.

- 🐳 **Docker Hazırlığı:** Uygulama Render, AWS, Heroku veya kurumsal ağlar gibi bulut sistemlerine (PaaS/IaaS) saniyeler içinde göç ettirilebilecek tek parçalık (Java + Python + Ubuntu) bütünleşik bir Docker imajına sahiptir.

## 🏗️ Kullanılan Teknolojiler (Tech Stack)

### Backend (Sistem & API Sunucusu)
- **Java 17 & Spring Boot (Web, Data MongoDB)**
- **Spring Global Exception Handling** (@ControllerAdvice ile kalkanlama)
- **Maven & Docker**
- **Çoklu İşletim Sistemi (OS) Duyarlılığı:** Windows ve Unix sistemler arası otomatik Sanal Ortam (Python Venv) çözünürlüğü.

### AI Service (Makine Öğrenimi Veri Bilimi)
- **Python 3.9+**
- **Pandas** (Satış Serileri işleme)
- **Scikit-Learn** (Lineer Regresyon ve Tahminleme Modeli)
- **PyMongo** (Veritabanı Tetiklemeleri)

### Frontend (Kullanıcı Arayüzü Ekranı)
- **React.js & Vite**
- **Chart.js & React-Chartjs-2**
- **Vanilla CSS3** (Kurumsal "SaaS" UI & Neon Dokunuşlar)

## 🏗️ Proje Geliştirme Aşamaları (Development Milestones)

Bu proje sıfırdan son ürüne kadar şu dev mühendislik adımlarıyla inşa edildi:

1. **Sentetik Veri Üretimi ve MongoDB Bağlantısı (Data Seeding):** 
Uygulamayı eğitmek için yapay zekaya uygun, gerçeğe çok yakın rastgele geçmiş satış verileri üreten Python betikleri (`seed_products.py`, `fix_database.py`) kodlandı ve MongoDB Atlas'a bağlandı.

2. **Makine Öğrenimi Motoru (AI Engine):** 
Geçmiş verileri alıp, doğrusal regresyon (Linear Regression) yöntemiyle analiz edip gelecekteki 7 günlük tahmini satış adetlerini çıkartan, `scikit-learn` ve `pandas` destekli saf bir Python zekası yaratıldı.

3. **Hibrit Backend Mimarisi (Spring Boot & Python İletişimi):** 
Web dünyasında güvenliği ve sağlamlığı tartışılmaz olan Java 17 kullanılarak ana sunucu (Backend) kodlandı. Daha da ötesi, Java'nın kendi içindeki **ProcessBuilder** modülü kullanılarak, dışarıdaki izole Python yapay zekasını tetikleyip ondan dönen sonucu okuyabilen devasa bir *Cross-Platform* köprüsü inşa edildi.

4. **Kullanıcı Arayüzü ve UX (Frontend Dashboard):** 
Sıradan, sıkıcı arayüzler yerine; Chart.js entegresiyle gelecek tahminini dinamik çizen, Vercel ortamına uyumlu, cam hissi (Glassmorphism) ve Kurumsal Indigo renkleriyle harmanlanmış Premium SaaS seviyesinde bir React paneli kodlandı.

5. **Güvenlik Çemberi ve Ortam Değişkenleri (Zero-Trust Security):** 
Kod içerisindeki tüm hassas şifreler, MongoDB URI'leri ve CORS izinleri kökünden kazınıp `.env` gizlilik protokolüne alındı. Uygulama sadece sahibine özel hale getirildi.

6. **Konteynerizasyon ve Bulut Dağıtımı (Docker & DevOps):** 
Java ve Python'un aynı anda çalışması gerektiği için, sıfırdan özel bir Ubuntu base üzerinde hem JDK 17 hem de Python ortamını (`venv`) birleştiren, Render platformunda "Tek Tuşla" canlıya çıkmayı sağlayan Full-Stack bir `Dockerfile` tasarlandı.

## 🧩 Sistem Nasıl Çalışıyor? (Workflow)

1. Kullanıcı, arayüzden analiz etmek istediği ürünü (Örn: `Laptop`) seçip **'AI Analizini Başlat'** butonuna basar.
2. React arayüzü, Spring Boot sistemine (Java) asenkron bir `GET` isteği atar.
3. Spring Boot, Kernel seviyesinde yeni bir alt işlem (`ProcessBuilder`) yaratarak izole `predict_sales.py` motorunu uyandırır; argüman olarak "Ürün ID" değişkenini aktarır.
4. Python Motoru, MongoDB veritabanından geçmiş verileri silip, o güne ait Sentetik/Gerçek harmanlanmış 15 günlük bir periyot çeker (`fix_database.py`), Pandas & Scikit-Learn algoritmalarıyla geleceğe dair bir matematik fonksiyonu uydurur.
5. Hazırladığı 7 günlük yeni tahmini tekrar sisteme (MongoDB) yazar ve işlemi kapatır.
6. Java, güncel veritabanını tarar, tahmin verisini JSON olarak saniyeler içerisinde React'a ateşler ve grafik çizerilir.

## 🛠️ Kurulum (Kurulum ve Çalıştırma)

*(Not: Sunucu ayarları .env ortam değişkenleri üzerinden yönetilmektedir. Lütfen proje kök dizinine bir adet `.env` dosyası açıp `# Ortam Değişkenleri Şablonu` altındaki anahtarları doldurun.)*

### 1. Veritabanı ve Python Hazırlığı
MongoDB bağlantınızı `.env` dosyasına girdikten sonra (eğer veritabanınız boşsa), aşağıdaki dosyaları çalıştırıp örnek ürün ve geçmiş data yaratabilirsiniz:

```bash
cd ai_service
# Sanal Ortam (Virtual Env) Kurun
python -m venv venv

# Windows İçin Ortamı Aktifleştirme:
venv\Scripts\activate
# Mac/Linux İçin Ortamı Aktifleştirme:
source venv/bin/activate

# Gerekli kütüphaneleri yükleyin
pip install pandas scikit-learn pymongo python-dotenv

# Tohum Verileri Yükleyin
python seed_products.py
```

### 2. Backend'in Başlatılması (Java)
```bash
cd backend
# Linux / Mac:
./mvnw clean compile spring-boot:run
# Windows:
mvnw clean compile spring-boot:run
```
Java 8081 portundan tetiklenecektir.

### 3. Frontend'in Başlatılması (React)
```bash
cd frontend
npm install
npm run dev
```

## 🚀 Canlıya Alma (Deployment)
**Full-Stack Deployment Architecture:**
- **Backend (Render):** Kök dizinde (Root) bulunan `Dockerfile` aracılığıyla hibrit sistem aynı anda paketlenip ayağa kalkar.
- **Frontend (Vercel):** Frontend içindeki Vite ayarları doğrudan Github üzerinden çekilir.

1. **Render (Backend) Ortam Ayarları:** `MONGO_URI` değişkeni Render paneline direkt eklenecektir. `ALLOWED_ORIGINS` kısmına Vercel Domain adresleriniz birleşik halde yazılacaktır.
2. **Vercel (Frontend) Ortam Ayarları:** Vercel paneline `VITE_API_URL` (Örn: https://your-render-app.onrender.com) eklenmelidir.

## 🔮 Gelecek Geliştirmeler (Roadmap)

### 🤖 1. Tahminleme Motorunun (AI) Güçlendirilmesi
Şu anki tahmin modelimiz basit bir doğrusal regresyon mantığıyla çalışıyor. Bunu daha gelişmiş algoritmalarla (Örn: LSTM, ARIMA) profesyonelleştirelim:
- **Mevsimsellik Analizi:** Modelin, *"Dondurma yazın daha çok satar, şemsiye kışın"* gibi döngüleri anlamasını sağlamak.
- **Hata Payı (Margin of Error):** Tahmin verirken *"50 adet satacak ama %5 sapma olabilir"* gibi güven aralıkları (Confidence Intervals) eklemek.
- **Dış Veri Entegrasyonu (İleri Seviye):** Hava durumu verilerini veya resmi tatilleri harici API ile çekip tahmin modeline dahil etmek.

### 📊 2. Veri Görselleştirme (Dashboard İleri Seviye)
Mevcut interaktif Chart.js grafiğimizi ve Zirve (Peak) Kartı sistemimizi bir adım öteye taşıyarak:
- **Kıyaslamalı (Comparison) Satış Grafikleri:** Mevcut çizgi grafiğimize (Line Chart), tahminin yanı sıra *geçmiş haftanın aynı günlerindeki gerçek satışları* da farklı bir renkte bindirerek yöneticilere kıyaslama imkanı sunmak.
- **Canlı Stok Entegrasyonu:** Şu an tespit ettiğimiz "En Yoğun Gün" uyarısına ek olarak, harici bir depo veritabanından mevcut stokları anlık çekerek, eğer AI talebi stoktan fazlaysa arayüzde kırmızı "Kritik Stok Tükenmesi" alarmı çıkarmak.

### 📱 3. Mobil Uygulama ve PWA (Progressive Web App)
Arayüzümüz şu anda cep telefonu ekranlarında (Responsive) kusursuz çalışıyor olsa da, depo sorumlularının sahada daha rahat kullanımı için:
- **PWA Dönüşümü:** İnternet sitesini tarayıcıdan koparıp, doğrudan iOS ve Android cihazlara uygulama olarak kurulabilen (Offline destekli) bir PWA yapısına geçirmek.
- **Barkod ve QR Okuma:** Yönetici PWA platformunun (Telefon Kamerasının) gücünü kullanarak ürün barkodunu saniyeler içinde okutup anında AI tahminini ekrana getirmek.

### ⚙️ 4. Mimari İyileştirmeler (Yüksek Performans)
Şu anki Render platformu altyapı ihtiyaçlarımızı kusursuz karşılıyor, ancak yüzlerce aktif şirket kullanıcısına evrildiğimizde:
- **Caching (Önbellekleme):** Çok sık sorgulanan popüler ürünlerin sonuçlarını Redis gibi bir bellek (In-Memory) yapısında tutarak yapay zekayı (Python betiklerini) yormadan veri çekiş hızını milisaniyelere indirmek.
- **Serverless / Mikroservis Geçişi:** Sunucu uykularını (Cold Start) önlemek adına AI Motoru ve Database katmanlarını AWS Lambda veya tamamen ayrıştırılmış Koyeb/Railway gibi mimarilere taşımak.

## 🛡️ Güvenlik Taahhüdü (Security Overview)
- Proje açık kaynak (Open Source) kodlarıyla yayınlanmaya uygun olup *Credentials* ihtiva etmez.
- Spring `WebConfig` üzerinden dışarıya kapalı katı CORS filtreleri uygulanmaktadır.
- Stack-Trace korumalı Global `ExceptionHandler` izolatörleri aktif edilmiştir.

---
*Geliştirilmiş ve Tasarlanmıştır: [Ali Yıldız]*
