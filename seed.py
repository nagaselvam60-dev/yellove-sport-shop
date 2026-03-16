import re
import sqlite3

def seed_db():
    conn = sqlite3.connect('shop.db')
    cursor = conn.cursor()
    
    # Initialize the tables just in case
    cursor.execute('''CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        brand TEXT NOT NULL,
        price INTEGER NOT NULL,
        description TEXT,
        image_url TEXT
    )''')
    
    # Check if we already have products
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] > 0:
        print("Database already seeded with products.")
        return

    with open('public/products.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Regex to extract product boxes
    pattern = re.compile(
        r'<img src=\"(.*?)\" class=\"card-img-top\".*?'
        r'<div class=\"product-category\">(.*?)\s*\|\s*(.*?)</div>\s*'
        r'<h5 class=\"product-title\">(.*?)</h5>\s*'
        r'<div class=\"product-price\">₹([0-9,]+)</div>\s*'
        r'<p class=\"small text-muted mb-3\">(.*?)</p>',
        re.DOTALL
    )

    matches = pattern.findall(html)
    inserted = 0
    for match in matches:
        img_url = match[0].strip()
        category = match[1].strip()
        brand = match[2].strip()
        name = match[3].strip()
        price_str = match[4].replace(',', '').strip()
        desc = match[5].strip()

        cursor.execute(
            "INSERT INTO products (name, category, brand, price, description, image_url) VALUES (?, ?, ?, ?, ?, ?)",
            (name, category, brand, int(price_str), desc, img_url)
        )
        inserted += 1

    conn.commit()
    conn.close()
    print(f"Successfully seeded {inserted} products into the database.")

if __name__ == '__main__':
    seed_db()
