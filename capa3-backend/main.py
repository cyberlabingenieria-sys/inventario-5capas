import os, psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI(title="API Inventario - Capa 3", root_path="/api")
class EquipoIn(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    categoria: str = Field(..., min_length=2, max_length=50)
    serie: str = Field(..., min_length=2, max_length=50)
    cantidad: int = Field(..., ge=0)
def get_db():
    try:
        return psycopg2.connect(
            host=os.getenv("DB_HOST", "capa4-db"),
            database=os.getenv("DB_NAME", "inventario_db"),
            user=os.getenv("DB_USER", "admin_fis"),
            password=os.getenv("DB_PASS", "ClaveSegura2026"),
            connect_timeout=3
        )
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Capa 4 (BD) no disponible: {str(e)}")
@app.get("/health")
def health():
    return {"capa": "3-Backend", "estado": "Operativo"}
@app.get("/equipos")
def listar_equipos():
    conn = get_db()
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute("SELECT * FROM equipos ORDER BY id DESC;")
        datos = cur.fetchall()
    conn.close()
    return datos
@app.post("/equipos", status_code=201)
def crear_equipo(eq: EquipoIn):
    conn = get_db()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                "INSERT INTO equipos (nombre, categoria, serie, cantidad) VALUES (%s, %s, %s, %s) RETURNING *;",
                (eq.nombre, eq.categoria, eq.serie, eq.cantidad)
            )
            nuevo = cur.fetchone()
            conn.commit()
            return nuevo
    except psycopg2.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=400, detail="El número de serie ya existe.")
    finally:
        conn.close()
@app.delete("/equipos/{equipo_id}")
def eliminar_equipo(equipo_id: int):
    conn = get_db()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM equipos WHERE id = %s RETURNING id;", (equipo_id,))
        borrado = cur.fetchone()
        conn.commit()
    conn.close()
    if not borrado:
        raise HTTPException(status_code=404, detail="Equipo no encontrado.")
    return {"mensaje": "Equipo eliminado"}
