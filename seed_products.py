import pymongo
import random

# Eğer pymongo yüklü değilse şu komutla yükleyebilirsiniz:
# pip install pymongo

# application.properties dosyanızdaki gerçek bağlantı adresi
import os
from dotenv import load_dotenv

load_dotenv()
DEFAULT_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/SmartStockDB")
DB_NAME = "SmartStockDB"
COLLECTION_NAME = "products"

categories = ["Elektronik", "Giyim", "Gıda", "Ev Eşyası", "Kozmetik", "Kırtasiye"]
adjectives = ["Akıllı", "Süper", "Mega", "Ultra", "Pratik", "Yeni Nesil", "Ekonomik", "Premium"]
nouns = ["Telefon", "Kulaklık", "Saat", "Ayakkabı", "Gömlek", "Çanta", "Kahve", "Çikolata", "Şampuan", "Kitap"]

def generate_product():
    category = random.choice(categories)
    name = f"{random.choice(adjectives)} {random.choice(nouns)}"
    
    # 1-100 arası stok
    current_stock = random.randint(1, 100)
    
    # Kritik seviye genelde stoğun belli bir yüzdesi veya sabit bir düşük rakam olur (5-20 arası)
    min_threshold = random.randint(5, 20)
    
    # Fiyat: 50.0 ile 5000.0 arası (örneğin kuruşlu)
    price = round(random.uniform(50.0, 5000.0), 2)
    
    # Son 30 günlük satış hızı (0.5 ile 15.0 arası)
    daily_sales_average = round(random.uniform(0.5, 15.0), 2)

    return {
        "name": name,
        "category": category,
        "currentStock": current_stock,
        "minThreshold": min_threshold,
        "price": price,
        "dailySalesAverage": daily_sales_average
    }

def seed_database(uri):
    print("MongoDB'ye bağlanılıyor...")
    client = pymongo.MongoClient(uri)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    
    # İsteğe bağlı: Eski verileri temizlemek için
    # collection.delete_many({})
    
    print("100 adet rastgele ürün oluşturuluyor...")
    products = [generate_product() for _ in range(100)]
    
    print("Veritabanına kaydediliyor...")
    result = collection.insert_many(products)
    
    print(f"MongoDB Atlas'a {len(result.inserted_ids)} adet ürün başarıyla eklendi!")
    print("\nÖrnek eklenen belge:")
    print(products[0])
    
    client.close()

if __name__ == "__main__":
    print(f"Lütfen MongoDB bağlantı URI'nizi girin (application.properties'de verdiğiniz):")
    print(f"Dikkat: 'spring.data.mongodb.uri=' kısmını almadan sadece 'mongodb+srv://...' ile başlayan kısmı yapıştırın.")
    user_uri = input("> ").strip()
    
    if not user_uri:
        print(f"Boş geçildi. Dosya içindeki DEFAULT_URI kullanılacak.")
        user_uri = DEFAULT_URI
        
    try:
        seed_database(user_uri)
    except Exception as e:
        print(f"\nHata oluştu: {e}")
        print("Not: Lütfen 'pip install pymongo' ile bağımlılığın kurulu olduğundan emin olun.")
