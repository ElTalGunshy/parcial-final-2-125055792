import os
import time
import pymysql

# init_db.py - Crea la base de datos y la tabla contacts si no existen.
# Usa las mismas variables de entorno que la app (MYSQL_HOST, MYSQL_PORT,
# MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB). Replica sql/db.sql del proyecto.
# Reintenta unos segundos por si MySQL todavia esta arrancando.

host = os.environ["MYSQL_HOST"]
port = int(os.environ.get("MYSQL_PORT", 3306))
user = os.environ["MYSQL_USER"]
password = os.environ["MYSQL_PASSWORD"]
db = os.environ.get("MYSQL_DB", "flaskcrud")

for intento in range(12):
    try:
        conn = pymysql.connect(host=host, port=port, user=user, password=password)
        break
    except Exception as e:
        print(f"MySQL aun no responde (intento {intento + 1}/12): {e}")
        time.sleep(5)
else:
    raise SystemExit("No se pudo conectar a MySQL")

try:
    with conn.cursor() as cur:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db}`")
        cur.execute(f"USE `{db}`")
        cur.execute("""CREATE TABLE IF NOT EXISTS contacts(
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            fullname VARCHAR(255),
            phone VARCHAR(255),
            email VARCHAR(255) NOT NULL UNIQUE
        )""")
    conn.commit()
finally:
    conn.close()
print("Base de datos lista:", db)
