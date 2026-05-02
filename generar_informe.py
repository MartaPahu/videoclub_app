import sqlite3

def mostrar_linea(texto="", ancho=70, caracter="="):
    print(texto.center(ancho, caracter))

def mostrar_subtitulo(texto):
    print(f"\n{'─' * 70}")
    print(f"  {texto}")
    print(f"{'─' * 70}")

# Conectar a la base de datos
conn = sqlite3.connect('videoclub.db')
cursor = conn.cursor()

mostrar_linea(" BASE DE DATOS VIDEOCLUB - INFORME COMPLETO ", 70, "=")

# ═══════════════════════════════════════════════════════════════
# 1. ESTRUCTURA DE TABLAS
# ═══════════════════════════════════════════════════════════════
mostrar_subtitulo("1. ESTRUCTURA DE LA TABLA 'CATEGORIAS'")

cursor.execute("PRAGMA table_info(categorias)")
columnas = cursor.fetchall()
print(f"{'Columna':<20} {'Tipo':<15} {'¿Requerido?':<12}")
print("-" * 50)
for col in columnas:
    nombre = col[1]
    tipo = col[2]
    requerido = "Sí (PK)" if col[5] == 1 else "No"
    print(f"{nombre:<20} {tipo:<15} {requerido:<12}")

mostrar_subtitulo("2. ESTRUCTURA DE LA TABLA 'PELICULAS'")

cursor.execute("PRAGMA table_info(peliculas)")
columnas = cursor.fetchall()
print(f"{'Columna':<20} {'Tipo':<15} {'¿Requerido?':<12}")
print("-" * 50)
for col in columnas:
    nombre = col[1]
    tipo = col[2]
    requerido = "Sí (PK)" if col[5] == 1 else "No"
    if nombre == "categoria_id":
        requerido = "FK → categorias.id"
    print(f"{nombre:<20} {tipo:<15} {requerido:<12}")

# ═══════════════════════════════════════════════════════════════
# 2. DATOS DE CATEGORIAS
# ═══════════════════════════════════════════════════════════════
mostrar_subtitulo("3. CONTENIDO: TABLA CATEGORIAS")

cursor.execute("SELECT * FROM categorias")
filas = cursor.fetchall()

print(f"{'ID':<5} {'Nombre':<15} {'Descripción':<35} {'Color':<10}")
print("─" * 70)
for fila in filas:
    id_cat = fila[0]
    nombre = fila[1]
    desc = fila[2][:32] + "..." if len(fila[2]) > 35 else fila[2]
    color = fila[3]
    print(f"{id_cat:<5} {nombre:<15} {desc:<35} {color:<10}")

print(f"\nTotal de categorías: {len(filas)}")

# ═══════════════════════════════════════════════════════════════
# 3. DATOS DE PELICULAS
# ═══════════════════════════════════════════════════════════════
mostrar_subtitulo("4. CONTENIDO: TABLA PELICULAS (primeras 10)")

cursor.execute("""
    SELECT id, titulo, anio, director, genero, rating, categoria_id, es_espanola 
    FROM peliculas 
    LIMIT 10
""")
filas = cursor.fetchall()

print(f"{'ID':<4} {'Título':<28} {'Año':<5} {'Director':<18} {'Género':<10} {'Nota':<5} {'Cat':<4} {'ESP':<3}")
print("─" * 90)
for fila in filas:
    id_peli = fila[0]
    titulo = (fila[1][:25] + "...") if len(fila[1]) > 28 else fila[1]
    anio = fila[2]
    director = (fila[3][:15] + "...") if len(fila[3]) > 18 else fila[3]
    genero = fila[4]
    rating = fila[5]
    cat = fila[6]
    esp = "Sí" if fila[7] else "No"
    print(f"{id_peli:<4} {titulo:<28} {anio:<5} {director:<18} {genero:<10} {rating:<5} {cat:<4} {esp:<3}")

# Estadísticas de películas
cursor.execute("SELECT COUNT(*) FROM peliculas")
total = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM peliculas WHERE es_espanola = 1")
espanolas = cursor.fetchone()[0]

print(f"\nEstadísticas:")
print(f"  - Total películas en BD: {total}")
print(f"  - Películas españolas: {espanolas}")
print(f"  - Películas internacionales: {total - espanolas}")

# ═══════════════════════════════════════════════════════════════
# 4. CONSULTA JOIN (RELACIÓN ENTRE TABLAS)
# ═══════════════════════════════════════════════════════════════
mostrar_subtitulo("5. CONSULTA JOIN: Películas con su categoría")

cursor.execute("""
    SELECT p.titulo, p.anio, c.nombre as categoria, c.color_hex
    FROM peliculas p
    JOIN categorias c ON p.categoria_id = c.id
    LIMIT 8
""")
filas = cursor.fetchall()

print(f"{'Título':<30} {'Año':<6} {'Categoría':<15} {'Color':<10}")
print("─" * 70)
for fila in filas:
    titulo = (fila[0][:27] + "...") if len(fila[0]) > 30 else fila[0]
    anio = fila[1]
    cat = fila[2]
    color = fila[3]
    print(f"{titulo:<30} {anio:<6} {cat:<15} {color:<10}")

mostrar_linea(" FIN DEL INFORME ", 70, "=")

conn.close()