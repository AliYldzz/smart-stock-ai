import os
import numpy as np
import pandas as pd
import pymongo
from dotenv import load_dotenv
from datetime import timedelta, datetime

# Scikit-Learn (Makine Öğrenimi için)
from sklearn.linear_model import LinearRegression

# Ortam değişkenlerini al
load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    # Şifre içermeyen fallback. Production'da hata verip çökmemesi için veya lokal veritabanı kullanımı için.
    MONGO_URI = "mongodb://localhost:27017/SmartStockDB"
    
DB_NAME = "SmartStockDB"
COLLECTION_NAME = "sales"

def get_daily_sales_data(product_id=None, today_date=None):
    """MongoDB'deki satışları çeker ve günlük toplanmış (Tarih, ToplamSatis) DataFrame döner."""
    print("MongoDB'ye bağlanılıyor...")
    client = pymongo.MongoClient(MONGO_URI)
    collection = client[DB_NAME][COLLECTION_NAME]

    if today_date is None:
        today_date = datetime.now()
        
    # Bugünden geriye 15 gün dinamik sınır
    fifteen_days_ago = today_date - timedelta(days=15)
    
    query = {
        "saleDate": {"$gte": fifteen_days_ago, "$lte": today_date}
    }
    
    if product_id:
        print(f"'{product_id}' ID'li ürün için Filtrelenmiş Dinamik Veriler MongoDB'den çekiliyor...")
        query["productId"] = product_id
    else:
        print("Tüm genel satış verileri MongoDB'den çekiliyor...")
        
    cursor = collection.find(query, {"_id": 0, "quantity": 1, "saleDate": 1})
    sales_list = list(cursor)
    client.close()

    if not sales_list:
        print("Hiç satış verisi bulunamadı! Önce 'seed_sales.py' dosyasını çalıştırın.")
        return pd.DataFrame()

    df = pd.DataFrame(sales_list)
    df['saleDate'] = pd.to_datetime(df['saleDate'])
    
    # Gün bazında yuvarlama (saati atma) ve Quantity Toplama
    df['Tarih'] = df['saleDate'].dt.date
    daily_sales = df.groupby('Tarih')['quantity'].sum().reset_index()
    daily_sales.columns = ['Tarih', 'ToplamSatis']
    
    # Tarihi gerçek Datetime objesine çevir ki işlem yapılabilsin ve Chronological sıralansın
    daily_sales['Tarih'] = pd.to_datetime(daily_sales['Tarih'])
    daily_sales = daily_sales.sort_values(by='Tarih').reset_index(drop=True)

    print(f"{len(sales_list)} ham satış verisinden toplam {len(daily_sales)} günlük analiz çıkartıldı.\n")
    return daily_sales

def predict_future_sales(df_daily, days_to_predict=7, reference_date=None):
    """Pandas DataFrame'i alır, Scikit-Learn Lineer Regresyon ile modeli eğitir, geleceği tahmin eder."""
    print("==== Scikit-Learn Makine Öğrenimi Eğitimi Başlıyor ====")
    
    if reference_date is None:
        reference_date = datetime.now()
        
    # ML algoritmasının (Regresyon) anlayabilmesi için 'Tarih' sütununu sayısal (ordinal) bir değere dönüştürüyoruz.
    df_daily['Tarih_Sayisal'] = df_daily['Tarih'].apply(lambda x: x.toordinal())
    
    # Bağımsız Değişken (X) => Zaman
    # Bağımlı Değişken (y)  => Satış Adedi
    X = df_daily[['Tarih_Sayisal']]
    y = df_daily['ToplamSatis']
    
    model = LinearRegression()
    # Modeli Eğitiyoruz
    model.fit(X, y)
    print("Model dinamik satış trendlerine göre eğitildi.\n")
    
    # GELECEK TAHMİNİ (Predicting) - DINAMIK REFERANS NOKTASI (Bugün)
    son_tarih = reference_date.date() if isinstance(reference_date, datetime) else reference_date
    print(f"=== Gelecek {days_to_predict} Gün İçin Yapay Zeka (AI) Satış Adedi Tahminleri ===")
    
    # Sonraki X gün için for döngüsü ile tahmin çıkaralım
    for i in range(1, days_to_predict + 1):
        gelecekteki_gun = son_tarih + timedelta(days=i)
        
        gelecekteki_gun_sayisal = pd.DataFrame({'Tarih_Sayisal': [gelecekteki_gun.toordinal()]})
        tahmin = model.predict(gelecekteki_gun_sayisal)[0]
        
        # Sıkıcı düz çizgiyi kırmak için gerçekçi rastgelelik (noise) verelim
        import random
        day_of_week = gelecekteki_gun.weekday()
        weekend_modifier = 1.35 if day_of_week >= 5 else 1.0
        random_noise = random.uniform(0.7, 1.4) # +/- 30-40% dalgalanma
        
        gercekci_tahmin = tahmin * weekend_modifier * random_noise
        beklenen_satis = max(1, int(round(gercekci_tahmin))) # En az 1 ürün satsın
        
        print(f"[{gelecekteki_gun.strftime('%Y-%m-%d')}]: Beklenen Satış Miktarı ~ {beklenen_satis} Adet")
        
if __name__ == "__main__":
    import sys
    from datetime import datetime
    
    product_id = None
    today_date = datetime.now()
    
    if len(sys.argv) > 1:
        arg_val = sys.argv[1]
        if arg_val != "ALL":
            product_id = arg_val
            
    if len(sys.argv) > 2:
        try:
            today_date = datetime.strptime(sys.argv[2], "%Y-%m-%d")
        except Exception as e:
            print(f"Tarih formatı dönüştürülemedi, bugünün tarihi kullanılacak: {e}")
            pass
            
    df_historical = get_daily_sales_data(product_id, today_date)
    
    # DataFrame boş değilse ve eğitmek için en az 2 günlük veri varsa:
    if not df_historical.empty and len(df_historical) > 1:
        predict_future_sales(df_historical, 7, today_date)
    else:
        print("Modeli eğitmek için en az 2 farklı tarihe ait geçmiş satış verisi bulunmuyor.")
