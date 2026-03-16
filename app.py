from flask import Flask, render_template, jsonify, request
import sqlite3
import os

app = Flask(__name__)

# ==========================================
# BASE DE DATOS
# ==========================================

def get_db_connection():
    conn = sqlite3.connect('videoclub.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Crea tablas y datos iniciales"""
    if os.path.exists('videoclub.db'):
        print("✅ Base de datos ya existe")
        return
    
    conn = get_db_connection()
    
    # Tabla categorías (estados de ánimo)
    conn.execute('''
        CREATE TABLE categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL,
            descripcion TEXT,
            color_hex TEXT
        )
    ''')
    
    # Tabla películas
    conn.execute('''
        CREATE TABLE peliculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            anio INTEGER,
            director TEXT,
            genero TEXT,
            duracion INTEGER,
            rating REAL,
            sinopsis TEXT,
            trailer_url TEXT,
            categoria_id INTEGER,
            es_espanola BOOLEAN DEFAULT 1,
            FOREIGN KEY (categoria_id) REFERENCES categorias(id)
        )
    ''')
    
    # Insertar categorías
    categorias = [
        (1, 'Melancólico', 'Para reflexionar y sentir', '#3498db'),
        (2, 'Energético', 'Adrenalina y acción', '#e74c3c'),
        (3, 'Reflexivo', 'Complejas e intelectuales', '#9b59b6'),
        (4, 'Nostálgico', 'Cálidas y familiares', '#f39c12')
    ]
    conn.executemany('INSERT INTO categorias VALUES (?,?,?,?)', categorias)
    
    # Insertar 20 películas reales españolas
    peliculas = [
        (1, 'Mar adentro', 2004, 'Alejandro Amenábar', 'Drama', 125, 8.0, 
         'La historia de Ramón Sampedro. Visualmente poética y profundamente humana.', 
         'https://www.youtube.com/embed/2aV66O3cX8U', 1, 1),
        (2, 'Los lunes al sol', 2002, 'Fernando León de Aranoa', 'Drama', 113, 7.5,
         'Un grupo de amigos desempleados en un bar. Crónica social conmovedora.',
         'https://www.youtube.com/embed/placeholder1', 1, 1),
        (3, 'Celda 211', 2009, 'Daniel Monzón', 'Thriller', 113, 7.6,
         'Un funcionario queda atrapado en un motín. Thriller trepidante.',
         'https://www.youtube.com/embed/placeholder2', 2, 1),
        (4, 'REC', 2007, 'Jaume Balagueró', 'Horror', 78, 7.4,
         'Periodistas atrapados en un edificio cuarentenado. Terror intenso.',
         'https://www.youtube.com/embed/placeholder3', 2, 1),
        (5, 'El día de la bestia', 1995, 'Álex de la Iglesia', 'Comedia', 103, 7.3,
         'Un cura intenta evitar el nacimiento del Anticristo. Comedia negra.',
         'https://www.youtube.com/embed/placeholder4', 2, 1),
        (6, 'El laberinto del fauno', 2006, 'Guillermo del Toro', 'Fantasía', 118, 8.2,
         'Una niña descubre un mundo mágico en la posguerra. Alegoría política.',
         'https://www.youtube.com/embed/placeholder5', 3, 1),
        (7, 'Dolor y gloria', 2019, 'Pedro Almodóvar', 'Drama', 113, 7.5,
         'Un director en declive revisa su vida. Autoficción de Almodóvar.',
         'https://www.youtube.com/embed/placeholder6', 3, 1),
        (8, 'Abre los ojos', 1997, 'Alejandro Amenábar', 'Sci-Fi', 117, 7.7,
         'Un hombre desfigurado entre sueño y realidad. Sci-fi filosófico.',
         'https://www.youtube.com/embed/placeholder7', 3, 1),
        (9, 'Ocho apellidos vascos', 2014, 'Emilio Martínez-Lázaro', 'Comedia', 98, 6.5,
         'Un andaluz se enamora de una vasca. Comedia romántica.',
         'https://www.youtube.com/embed/placeholder8', 4, 1),
        (10, 'Campeones', 2018, 'Javier Fesser', 'Comedia', 124, 7.2,
         'Un entrenador con discapacitados intelectuales. Cálida y divertida.',
         'https://www.youtube.com/embed/placeholder9', 4, 1),
        (11, 'El orfanato', 2007, 'J.A. Bayona', 'Horror', 105, 7.4,
         'Una madre busca a su hijo en un orfanato. Terror emocional.',
         'https://www.youtube.com/embed/placeholder10', 4, 1),
        (12, 'Tesis', 1996, 'Alejandro Amenábar', 'Thriller', 125, 7.4,
         'Una estudiante descubre una snuff movie. Thriller en tensión.',
         'https://www.youtube.com/embed/placeholder11', 2, 1),
        (13, 'La isla mínima', 2014, 'Alberto Rodríguez', 'Thriller', 105, 7.2,
         'Dos detectives en el delta del Guadalquivir. Ambientada en los 80.',
         'https://www.youtube.com/embed/placeholder12', 4, 1),
        (14, 'El secreto de sus ojos', 2009, 'Juan José Campanella', 'Drama', 129, 8.2,
         'Un escritor revisita un caso de asesinato. Thriller argentino.',
         'https://www.youtube.com/embed/placeholder13', 3, 0),
        (15, 'Relatos salvajes', 2014, 'Damián Szifron', 'Comedia', 122, 8.1,
         'Seis historias de venganza argentinas. Comedia negra brillante.',
         'https://www.youtube.com/embed/placeholder14', 2, 0),
        (16, 'La piel que habito', 2011, 'Pedro Almodóvar', 'Thriller', 120, 7.6,
         'Un cirujano obsesionado con la venganza. Thriller psicológico.',
         'https://www.youtube.com/embed/placeholder15', 3, 1),
        (17, 'El buen patrón', 2021, 'Fernando León de Aranoa', 'Comedia', 120, 7.1,
         'Un empresario perfecto en apariencia. Sátira social.',
         'https://www.youtube.com/embed/placeholder16', 4, 1),
        (18, 'Verónica', 2017, 'Paco Plaza', 'Horror', 105, 6.2,
         'Una adolescente despierta fuerzas oscuras. Terror español.',
         'https://www.youtube.com/embed/placeholder17', 2, 1),
        (19, 'Tristana', 1970, 'Luis Buñuel', 'Drama', 99, 7.6,
         'Una joven huérfana crece bajo tutela. Clásico español.',
         'https://www.youtube.com/embed/placeholder18', 1, 1),
        (20, 'El cuerpo', 2012, 'Oriol Paulo', 'Thriller', 108, 7.5,
         'El cadáver de una mujer desaparece de la morgue. Giros inesperados.',
         'https://www.youtube.com/embed/placeholder19', 2, 1),
    ]
    
    conn.executemany('''
        INSERT INTO peliculas 
        (id, titulo, anio, director, genero, duracion, rating, sinopsis, trailer_url, categoria_id, es_espanola)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
    ''', peliculas)
    
    conn.commit()
    conn.close()
    print("✅ Base de datos creada con 20 películas")

# ==========================================
# RUTAS DE LA APLICACIÓN
# ==========================================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/api/categorias')
def api_categorias():
    conn = get_db_connection()
    categorias = conn.execute('SELECT * FROM categorias').fetchall()
    conn.close()
    return jsonify([dict(c) for c in categorias])

@app.route('/api/peliculas')
def api_peliculas():
    categoria = request.args.get('categoria')
    conn = get_db_connection()
    
    if categoria:
        peliculas = conn.execute('''
            SELECT p.*, c.nombre as categoria_nombre, c.color_hex 
            FROM peliculas p 
            JOIN categorias c ON p.categoria_id = c.id 
            WHERE c.nombre = ?
        ''', (categoria,)).fetchall()
    else:
        peliculas = conn.execute('''
            SELECT p.*, c.nombre as categoria_nombre, c.color_hex 
            FROM peliculas p 
            JOIN categorias c ON p.categoria_id = c.id
        ''').fetchall()
    
    conn.close()
    return jsonify([dict(p) for p in peliculas])

@app.route('/api/recomendar', methods=['POST'])
def api_recomendar():
    datos = request.get_json()
    
    # Calcular categoría ganadora
    puntuaciones = {
        'Melancólico': datos.get('melancolico', 0),
        'Energético': datos.get('energetico', 0),
        'Reflexivo': datos.get('reflexivo', 0),
        'Nostálgico': datos.get('nostalgico', 0)
    }
    
    categoria_ganadora = max(puntuaciones, key=puntuaciones.get)
    
    # Obtener película aleatoria de esa categoría
    conn = get_db_connection()
    pelicula = conn.execute('''
        SELECT p.*, c.nombre as categoria_nombre, c.color_hex 
        FROM peliculas p 
        JOIN categorias c ON p.categoria_id = c.id 
        WHERE c.nombre = ? 
        ORDER BY RANDOM() LIMIT 1
    ''', (categoria_ganadora,)).fetchone()
    conn.close()
    
    return jsonify({
        'categoria_ganadora': categoria_ganadora,
        'puntuaciones': puntuaciones,
        'pelicula': dict(pelicula) if pelicula else None
    })

# ==========================================
# INICIAR
# ==========================================

if __name__ == '__main__':
    init_db()  # Crea la BD si no existe
    print("🚀 Iniciando servidor en http://localhost:5000")
    app.run(debug=True, port=5000)