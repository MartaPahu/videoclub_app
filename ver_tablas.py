import sqlite3
import pandas as pd

# Conectar a la base de datos
conn = sqlite3.connect('videoclub.db')

print("=" * 60)
print("TABLA: CATEGORÍAS")
print("=" * 60)
df_categorias = pd.read_sql_query("SELECT * FROM categorias", conn)
print(df_categorias.to_string(index=False))
print(f"\nTotal registros: {len(df_categorias)}")

print("\n" + "=" * 60)
print("TABLA: PELÍCULAS (primeras 10)")
print("=" * 60)
df_peliculas = pd.read_sql_query("SELECT id, titulo, anio, director, genero, categoria_id, es_espanola FROM peliculas LIMIT 10", conn)
print(df_peliculas.to_string(index=False))

print("\n" + "=" * 60)
print("RELACIÓN: Películas con su categoría")
print("=" * 60)
df_join = pd.read_sql_query("""
    SELECT p.titulo, p.anio, c.nombre as categoria, c.color_hex
    FROM peliculas p
    JOIN categorias c ON p.categoria_id = c.id
    LIMIT 10
""", conn)
print(df_join.to_string(index=False))

conn.close()