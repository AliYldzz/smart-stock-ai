import os
import random
from datetime import datetime, timedelta
import pymongo
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    MONGO_URI = "mongodb://localhost:27017/SmartStockDB"
    
DB_NAME = "SmartStockDB"
PRODUCTS_COLLECTION = "products"
SALES_COLLECTION = "sales"

def seed_sales_data():
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]
    
    print(f"'{PRODUCTS_COLLECTION}' koleksiyonundan ürün bilgileri çekiliyor...")
    products = list(db[PRODUCTS_COLLECTION].find({}, {"_id": 1, "price": 1}))
    
    if not products:
        print("Mevcut ürün bulunamadı. Lütfen ilk olarak seed_products.py dosyasını çalıştırın!")
        client.close()
        return
        
    print(f"Başarıyla {len(products)} adet ürün çekildi.")
    print("Son 6 aya ait (180 gün) 500 adet rastgele, gerçekçi satış (Sale) verisi üretiliyor...")
    
    now = datetime.now()
    sales_to_insert = []
    
    for _ in range(500):
        # 1. 100 Ürün arasından rastgele bir ürün seç ve Relational Integrity için productId eşleştir
        chosen_product = random.choice(products)
        product_id = str(chosen_product["_id"])
        
        # 2. Ürünün kendi orijinal fiyatı (unitPrice algısı)
        # Çoğu zaman veritabanında double olarak durur
        unit_price = float(str(chosen_product.get("price", 0.0)))
        
        # 3. Satılan Adet (1-5 arası)
        quantity = random.randint(1, 5)
        
        # 4. Toplam Fiyat Hesaplanması (quantity * unitPrice)
        total_price = quantity * unit_price
        
        # 5. Satış Tarihi: Geçmiş 180 gün içerisinde rastgele bir gün/saat
        random_days_ago = random.randint(0, 180)
        random_time = timedelta(
            days=random_days_ago, 
            hours=random.randint(0, 23), 
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59)
        )
        sale_date = now - random_time
        
        # Satış Belgesini (Document) Oluştur
        sale_doc = {
            "productId": product_id,
            "quantity": quantity,
            "unitPrice": unit_price,
            "totalPrice": round(total_price, 2),
            "saleDate": sale_date
        }
        
        sales_to_insert.append(sale_doc)
        
    # Eski satış kayıtlarını temizle
    print("Mevcut 'sales' verisi sıfırlanıyor...")
    db[SALES_COLLECTION].delete_many({})
    
    # 500 adet kaydı veritabanına aktar
    print("Veritabanına aktarılıyor...")
    db[SALES_COLLECTION].insert_many(sales_to_insert)
    
    print("İşlem başarıyla tamamlandı! 500 adet satış verisi Atlas'a yazıldı.")
    client.close()

if __name__ == "__main__":
    seed_sales_data()
