import sqlite3
import pandas as pd

print("--- SQL DATA ANALYSIS (SQL Veri Analizi) ---")

# 1. Veri tabanına bağlanıyoruz
conn = sqlite3.connect('ecommerce.db')

# 2. SQL Sorgumuzu yazıyoruz
# "Hangi kategoride kaç ürün var ve bu ürünlerin ortalama fiyatı nedir?" sorusunu cevaplıyoruz.
query = """
    SELECT 
        Category, 
        COUNT(ID) as Product_Count, 
        AVG(Price) as Average_Price 
    FROM 
        Products 
    GROUP BY 
        Category 
    ORDER BY 
        Average_Price DESC;
"""

print("Executing the query... (Sorgu çalıştırılıyor...)\n")

# 3. Pandas ile SQL sorgusunu çalıştırıp sonucu direkt DataFrame'e alıyoruz!
# Bu, veri bilimcilerin en sevdiği özelliktir. Tek satırda SQL'den Pandas'a geçiş!
df_result = pd.read_sql_query(query, conn)

# 4. Sonuçları ekrana yazdırıyoruz
print(df_result)

# 5. Bağlantıyı kapatıyoruz
conn.close()
