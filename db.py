import sqlite3

def create_db():
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    sample_data = [
        ("Смартфон Samsung Galaxy A54", 29990, 12),
        ("Ноутбук Lenovo IdeaPad 3", 45990, 8),
        ("Наушники Sony WH-1000XM4", 19990, 15),
        ("Умные часы Apple Watch SE", 25990, 10),
        ("Планшет Xiaomi Pad 6", 32990, 7),
        ("Колонка JBL Charge 5", 13990, 20),
        ("Игровая мышь Logitech G102", 2490, 30),
        ("Клавиатура HyperX Alloy FPS", 7490, 18),
        ("Монитор Samsung 24'' 75Hz", 12990, 11),
        ("Флешка Kingston 128GB", 1190, 40),
        ("Пауэрбанк Xiaomi 20000mAh", 3490, 22),
        ("Коврик для мыши SteelSeries QcK", 1490, 25),
        ("Наушники AirPods Pro 2", 22990, 14),
        ("SSD Kingston NV2 1TB", 5390, 17),
        ("Жесткий диск Seagate 2TB", 4990, 9),
        ("Микрофон Maono AU-PM421", 5990, 13),
        ("Веб-камера Logitech C270", 2990, 16),
        ("Кулер DeepCool GAMMAXX 400", 2490, 21),
        ("Компьютерная гарнитура Razer Kraken X", 3990, 10),
        ("Маршрутизатор TP-Link Archer C6", 3290, 19),
    ]

    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
            sample_data
        )
        conn.commit()

    conn.close()


def get_products(limit=None):
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()

    if limit:
        cursor.execute("SELECT id, name, price, quantity FROM products LIMIT ?", (limit,))
    else:
        cursor.execute("SELECT id, name, price, quantity FROM products")

    products = cursor.fetchall()
    conn.close()
    return products


def get_total_products():
    conn = sqlite3.connect("shop.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    total = cursor.fetchone()[0]
    conn.close()
    return total
