import requests
import pandas as pd
import sqlite3

# ETL sürecinin başladığını ekrana yazdırıyoruz
print("--- ETL PIPELINE STARTED ---")

# ==========================================
# 1. EXTRACT (Veriyi Çekme Aşaması)
# ==========================================

# İnternetteki açık bir API'den e-ticaret ürün verilerini çekiyoruz
url = "https://fakestoreapi.com/products"
response = requests.get(url)

# API'den gelen ham veriyi JSON formatından Python yapısına çeviriyoruz
data = response.json() 

# ==========================================
# 2. TRANSFORM (Veriyi Dönüştürme ve Temizleme Aşaması)
# ==========================================

# Gelen veriyi üzerinde işlem yapabilmek için Pandas DataFrame (tablo) formatına dönüştürüyoruz
df = pd.DataFrame(data)

# Tüm veriyi çöplüğe çevirmemek için sadece analizde işimize yarayacak sütunları filtreliyoruz
df_cleaned = df[['id', 'title', 'price', 'category']]

# SQL tablomuzun şık durması için İngilizce sütun isimlerinin baş harflerini büyütüyoruz
df_cleaned.columns = ['ID', 'Title', 'Price', 'Category']

# Dönüştürme işleminin doğruluğunu kontrol etmek için ilk 3 satırı ekrana yazdırıyoruz
print("Sample Data:")
print(df_cleaned.head(3))

# ==========================================
# 3. LOAD (Veriyi Veri Tabanına Yükleme Aşaması)
# ==========================================

# 'ecommerce.db' adında bir SQLite veri tabanına bağlanıyoruz (dosya yoksa otomatik yaratılır)
conn = sqlite3.connect('ecommerce.db')

# Pandas'ın to_sql yeteneği ile temizlenmiş tablomuzu doğrudan SQL'e 'Products' tablosu olarak yazıyoruz
# if_exists='replace' parametresi, tablo zaten varsa eskiyi silip üzerine yenisini yazar
df_cleaned.to_sql('Products', conn, if_exists='replace', index=False)

# İşlem bitince veri tabanı bağlantısını güvenli bir şekilde kapatıyoruz
conn.close()

# İşlemin başarıyla tamamlandığını konsola yazdırıyoruz
print("\nSUCCESS! The data has been successfully loaded into 'ecommerce.db'.")
