from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Define tu URL de conexión
# Formato: postgresql://usuario:password@host:puerto/nombre_db
SQLALCHEMY_DATABASE_URL = "postgresql://narrative_user:Password01@localhost:5432/rpg_narrative_db"

# 2. Crea el Engine
# El engine es el conducto real a la base de datos
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # pool_size ayuda a manejar múltiples conexiones (útil para el RPG)
    pool_size=5,
    max_overflow=10
)

# 3. Crea la fábrica de sesiones (SessionLocal)
# autocommit=False: Crucial para que tú controles cuándo se guardan los datos
# autoflush=False: Evita que se envíen cambios antes de que tú lo decidas
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Clase Base para los modelos
Base = declarative_base()

# Función para obtener la sesión (Dependency Injection)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()