import os
from decimal import Decimal

import mysql.connector
import requests
from bs4 import BeautifulSoup
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# ==========================================
# BASE DE DATOS (MySQL en Railway)
# ==========================================

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('MYSQLHOST', 'localhost'),
        user=os.environ.get('MYSQLUSER', 'root'),
        password=os.environ.get('MYSQLPASSWORD', ''),
        database=os.environ.get('MYSQLDATABASE', 'videoclub'),
        port=int(os.environ.get('MYSQLPORT', 3306))
    )


def limpiar(fila):
    """Convierte los Decimal de MySQL a float para que el JSON salga bien."""
    if fila is None:
        return None
    return {k: (float(v) if isinstance(v, Decimal) else v) for k, v in fila.items()}


def consultar(sql, params=(), uno=False):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(sql, params)
    filas = cursor.fetchone() if uno else cursor.fetchall()
    cursor.close()
    conn.close()
    return filas


# ==========================================
# SCRAPING DE FILMAFFINITY
# ==========================================

FA_BASE = 'https://www.filmaffinity.com'
FA_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/120.0 Safari/537.36',
    'Accept-Language': 'es-ES,es;q=0.9'
}
_fa_cache = {}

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
    categorias = consultar('SELECT * FROM categorias')
    return jsonify([limpiar(c) for c in categorias])


@app.route('/api/peliculas')
def api_peliculas():
    categoria = request.args.get('categoria')

    if categoria:
        peliculas = consultar('''
            SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
            FROM peliculas p
            JOIN categorias c ON p.categoria_id = c.id
            WHERE c.nombre = %s
        ''', (categoria,))
    else:
        peliculas = consultar('''
            SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
            FROM peliculas p
            JOIN categorias c ON p.categoria_id = c.id
        ''')

    return jsonify([limpiar(p) for p in peliculas])


@app.route('/api/recomendar', methods=['POST'])
def api_recomendar():
    datos = request.get_json()

    puntuaciones = {
        'Melancólico': datos.get('melancolico', 0),
        'Energético': datos.get('energetico', 0),
        'Reflexivo': datos.get('reflexivo', 0),
        'Nostálgico': datos.get('nostalgico', 0)
    }

    categoria_ganadora = max(puntuaciones, key=puntuaciones.get)

    pelicula = consultar('''
        SELECT p.*, c.nombre AS categoria_nombre, c.color_hex
        FROM peliculas p
        JOIN categorias c ON p.categoria_id = c.id
        WHERE c.nombre = %s
        ORDER BY RAND() LIMIT 1
    ''', (categoria_ganadora,), uno=True)

    return jsonify({
        'categoria_ganadora': categoria_ganadora,
        'puntuaciones': puntuaciones,
        'pelicula': limpiar(pelicula)
    })


@app.route('/api/fa-rating')
def fa_rating():
    titulo = request.args.get('titulo', '').strip()
    anio = request.args.get('anio', '').strip()
    vacio = {'rating': None, 'url': None}

    if not titulo:
        return jsonify(vacio)

    clave = (titulo.lower(), anio)
    if clave in _fa_cache:
        return jsonify(_fa_cache[clave])

    try:
        res = requests.get(
            f'{FA_BASE}/es/search.php',
            params={'stype': 'title', 'stext': titulo},
            headers=FA_HEADERS,
            timeout=6
        )
        res.raise_for_status()
    except requests.RequestException as e:
        print(f'FA scraping falló: {e}')
        return jsonify(vacio)

    soup = BeautifulSoup(res.text, 'html.parser')
    resultado = dict(vacio)

    # Caso 1: FA redirige directo a la ficha (un solo resultado)
    nota_ficha = soup.select_one('#movie-rat-avg')
    if nota_ficha:
        resultado = {
            'rating': nota_ficha.get_text(strip=True).replace(',', '.'),
            'url': res.url
        }
    else:
        # Caso 2: lista de resultados -> elegimos la del año correcto
        tarjetas = soup.select('.se-it') or soup.select('.movie-card')
        elegida = None
        for t in tarjetas:
            if anio and anio in t.get_text():
                elegida = t
                break
        if elegida is None and tarjetas:
            elegida = tarjetas[0]

        if elegida:
            nota = elegida.select_one('.avgrat-box')
            enlace = elegida.select_one('.mc-title a') or elegida.select_one('a')
            href = enlace['href'] if enlace and enlace.has_attr('href') else None
            if href and href.startswith('/'):
                href = FA_BASE + href
            resultado = {
                'rating': nota.get_text(strip=True).replace(',', '.') if nota else None,
                'url': href
            }

    if resultado['rating']:
        _fa_cache[clave] = resultado
    return jsonify(resultado)


# ==========================================
# INICIAR
# ==========================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)