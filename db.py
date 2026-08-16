   import sqlite3
   import logging

   DB_NAME = "inventory.db"
   logger = logging.getLogger(__name__)

   def init_db():
       """Инициализация базы данных и создание таблицы."""
       try:
           with sqlite3.connect(DB_NAME) as conn:
               cursor = conn.cursor()
               cursor.execute("""
                   CREATE TABLE IF NOT EXISTS computers (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       mac_address TEXT NOT NULL,
                       hostname TEXT NOT NULL,
                       added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                   )
               """)
               conn.commit()
       except Exception as e:
           logger.error(f"Ошибка при инициализации БД: {e}")

   def add_computer(mac: str, hostname: str):
       """Добавление новой записи в БД."""
       with sqlite3.connect(DB_NAME) as conn:
           cursor = conn.cursor()
           cursor.execute("INSERT INTO computers (mac_address, hostname) VALUES (?, ?)", (mac, hostname))
           conn.commit()

   def get_all_computers():
       """Получение всех записей."""
       with sqlite3.connect(DB_NAME) as conn:
           cursor = conn.cursor()
           cursor.execute("SELECT mac_address, hostname FROM computers")
           return cursor.fetchall()

   # Инициализируем БД при первом импорте модуля
   init_db()
# Fixed minor bug
