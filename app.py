import requests
from bs4 import BeautifulSoup
from flask import request, jsonify

FA_BASE = 'https://www.filmaffinity.com'
FA_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/120.0 Safari/537.36',
    'Accept-Language': 'es-ES,es;q=0.9'
}
_fa_cache = {}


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