from flask import Flask, render_template, jsonify, request
import mysql.connector
import os

app = Flask(__name__)

# ==========================================
# CONEXIÓN A BASE DE DATOS
# ==========================================

def get_db_connection():
    conn = mysql.connector.connect(
        host=os.environ.get('MYSQLHOST', 'localhost'),
        user=os.environ.get('MYSQLUSER', 'root'),
        password=os.environ.get('MYSQLPASSWORD', 'Segovia123'),
        database=os.environ.get('MYSQLDATABASE', 'videoclub'),
        port=int(os.environ.get('MYSQLPORT', 3306))
    )
    return conn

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
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM categorias')
    categorias = cursor.fetchall()
    conn.close()
    return jsonify(categorias)

@app.route('/api/peliculas')
def api_peliculas():
    categoria = request.args.get('categoria')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if categoria:
        cursor.execute('''
            SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
            FROM peliculas p
            JOIN categorias c ON p.categoria_id = c.id
            WHERE c.nombre = %s
        ''', (categoria,))
    else:
        cursor.execute('''
            SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
            FROM peliculas p
            JOIN categorias c ON p.categoria_id = c.id
        ''')

    peliculas = cursor.fetchall()
    conn.close()
    return jsonify(peliculas)

@app.route('/api/recomendar', methods=['POST'])
def api_recomendar():
    datos = request.get_json()

    puntuaciones = {
        'Melancólico': datos.get('melancolico', 0),
        'Energético':  datos.get('energetico', 0),
        'Reflexivo':   datos.get('reflexivo', 0),
        'Nostálgico':  datos.get('nostalgico', 0)
    }

    categoria_ganadora = max(puntuaciones, key=puntuaciones.get)

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
        FROM peliculas p
        JOIN categorias c ON p.categoria_id = c.id
        WHERE c.nombre = %s
        ORDER BY RAND()
        LIMIT 1
    ''', (categoria_ganadora,))

    pelicula = cursor.fetchone()
    conn.close()

    return jsonify({
        'categoria_ganadora': categoria_ganadora,
        'puntuaciones': puntuaciones,
        'pelicula': pelicula
    })

# ==========================================
# INICIAR
# ==========================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)