
import os
import redis
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

# Configuración de conexión con KeyDB
cliente = redis.Redis(
    host=os.getenv("KEYDB_HOST", "localhost"),
    port=int(os.getenv("KEYDB_PORT", 6379)),
    db=int(os.getenv("KEYDB_DB", 0)),
    decode_responses=True
)

# Verificar conexión
try:
    cliente.ping()
    print("Conexión con KeyDB establecida correctamente.")

except redis.exceptions.ConnectionError as e:
    print("No se pudo conectar con KeyDB:", e)
