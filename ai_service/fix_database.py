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

def fix_database():
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]

    print("====================================")
    print("1. Mevcut 'sales' tablosu sıfırlanıyor (Eski kalitesiz veriler siliniyor)...")
    db.sales.delete_many({})
    
    print("2. Ürün isimleri ve kategorileri standartlaştırılıyor...")
    products = list(db.products.find({}))

    category_mapping = {
        "Teknoloji": ["Telefon", "Bilgisayar", "Tablet", "Kulaklık", "Saat", "Televizyon", "Klavye", "Mouse", "Kamera", "Şarj", "Elektronik"],
        "Moda": ["Gömlek", "Tişört", "Pantolon", "Ceket", "Ayakkabı", "Kazak", "Elbise", "Etek", "Mont", "Şapka", "Kravat", "Giyim"],
        "Kozmetik": ["Parfüm", "Krem", "Şampuan", "Makyaj", "Losyon", "Güneş"],
        "Gıda": ["Ekmek", "Süt", "Peynir", "Zeytin", "Çay", "Kahve", "Su", "Bisküvi", "Makarna", "Pirinç", "Tuz", "Şeker", "Bakkal"],
        "Ev & Yaşam": ["Koltuk", "Masa", "Sandalye", "Halı", "Lamba", "Tencere", "Tabak", "Bardak", "Yastık", "Yorgan"],
        "Kırtasiye": ["Kalem", "Defter", "Silgi", "Dosya", "Kitap", "Bant", "Makas"]
    }

    adjectives = {
        "Teknoloji": ["Pro Max", "Ultra", "Lite", "Gamer Edition", "Kablosuz", "Premium", "4K", "Akıllı", "Yüksek Hızlı"],
        "Moda": ["Slim Fit", "Pamuklu", "Keten", "Oversize", "Vintage", "Deri", "Kışlık", "Yazlık", "Klasik", "Spor"],
        "Kozmetik": ["Doğal Özlü", "Anti-Aging", "Nemlendirici", "Vegan", "Hassas", "Güneş Korumalı", "Organik"],
        "Gıda": ["Taze", "Organik", "Glutensiz", "Doğal", "Tam Buğday", "Ev Yapımı", "Köy", "Premium Serisi", "Filtre", "Günlük"],
        "Ev & Yaşam": ["Modern Yapı", "Ahşap", "Metal", "Ergonomik Tasarım", "Ortopedik", "Şık", "Vintage Serisi", "Dekoratif"],
        "Kırtasiye": ["Profesyonel", "Spiralli Tasarım", "Renkli", "Tükenmez", "Lüks Seri", "A4 Form", "Kareli Serisi", "Çizgili"]
    }

    for product in products:
        old_name = str(product.get("name", ""))
        
        # Determine base category
        new_cat = "Gıda" # Fallback
        clean_name_base = old_name.split()[-1] if len(old_name.split()) > 0 else "Ürün"
        
        for cat, items in category_mapping.items():
            if any(item.lower() in old_name.lower() for item in items):
                new_cat = cat
                # Extract the matched keyword
                for keyword in items:
                    if keyword.lower() in old_name.lower():
                        clean_name_base = keyword.capitalize()
                        break
                break

        # Generate new Professional Name
        prefix = random.choice(adjectives.get(new_cat, ["Kaliteli"]))
        new_name = f"{prefix} {clean_name_base}"
        
        # Update product back to DB
        db.products.update_one(
            {"_id": product["_id"]},
            {"$set": {"name": new_name, "category": new_cat}}
        )

    print(f"-> {len(products)} ürün başarıyla güncellendi ve profesyonel standartlara oturtuldu!")

    print("3. Her ürün için son 15 güne ait GERÇEKÇİ GARANTİ satış verileri sıfırdan oluşturuluyor...")
    now = datetime.now()
    sales_to_insert = []
    
    # Reload products from db with updated names/categories
    updated_products = list(db.products.find({}))

    for product in updated_products:
        product_id = str(product["_id"])
        
        # Ensure unitPrice is float safely
        raw_price = product.get("price", random.uniform(20.0, 500.0))
        try:
            unit_price = float(str(raw_price))
        except:
            unit_price = round(random.uniform(20.0, 500.0), 2)
            
        base_qty = random.randint(3, 15)
        
        # 15 gün boyunca her güne 1 adet satış ekle ki SciKit Learn AI eğitimi çökmesin
        for i in range(15, 0, -1):
            sale_date = now - timedelta(days=i, hours=random.randint(1, 10))
            trend_modifier = int(i % 7 < 2) * random.randint(2, 5) 
            quantity = max(1, base_qty + random.randint(-2, 3) + trend_modifier)
            
            sales_to_insert.append({
                "productId": product_id,
                "quantity": quantity,
                "unitPrice": unit_price,
                "totalPrice": round(quantity * unit_price, 2),
                "saleDate": sale_date
            })

    db.sales.insert_many(sales_to_insert)
    print(f"-> Toplam {len(sales_to_insert)} adet taze ve Python'u yormayacak satış kaydı 'sales' tablosuna eklendi.")
    print("Her ürünün EKSİKSİZ 15 Satırlık verisi var! AI Model Training hatası (yetersiz veri hatası) imkansız hale getirildi.")
    client.close()

if __name__ == "__main__":
    fix_database()
