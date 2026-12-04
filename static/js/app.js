// VARIABLES GLOBALES
const TMDB_API_KEY = 'e7c0bf44a6a9b21bac753169a0b447cd';

let puntuaciones = {
    melancolico: 0,
    energetico: 0,
    reflexivo: 0,
    nostalgico: 0
};

let preguntaActual = 0;

const preguntas = [
    {
        texto: "¿Qué imagen te representa hoy?",
        opciones: [
            { texto: "Ver la lluvia desde la ventana", puntos: { melancolico: 3, reflexivo: 1 } },
            { texto: "Una fiesta hasta tarde", puntos: { energetico: 3, nostalgico: 1 } },
            { texto: "Mirar a la nada pensando en todo", puntos: { reflexivo: 3, melancolico: 1 } },
            { texto: "Revisar fotos antiguas", puntos: { nostalgico: 3, melancolico: 1 } }
    ]
    },
    {
        texto: "Elige una banda sonora para tu día:",
        opciones: [
            { texto: "Jazz melancólico", puntos: { melancolico: 3, reflexivo: 1 } },
            { texto: "Rock enérgico", puntos: { energetico: 3, nostalgico: 1 } },
            { texto: "Música clásica", puntos: { reflexivo: 3, melancolico: 1 } },
            { texto: "Hits de los 80", puntos: { nostalgico: 3, energetico: 1 } }
        ]
    },
    {
        texto: "¿Qué tipo de historia prefieres?",
        opciones: [
            { texto: "Dramas profundos", puntos: { melancolico: 3, reflexivo: 1 } },
            { texto: "Thrillers trepidantes", puntos: { energetico: 3, reflexivo: 1 } },
            { texto: "Misterios complejos", puntos: { reflexivo: 3, energetico: 1 } },
            { texto: "Comedias cálidas", puntos: { nostalgico: 3, melancolico: 1 } }
        ]
    },
    {
        texto: "¿Dónde te gustaría estar ahora?",
        opciones: [
            { texto: "Un café solitario", puntos: { melancolico: 3, reflexivo: 2 } },
            { texto: "Un concierto", puntos: { energetico: 3, nostalgico: 1 } },
            { texto: "Una biblioteca", puntos: { reflexivo: 3, melancolico: 1 } },
            { texto: "Casa de tu infancia", puntos: { nostalgico: 3, melancolico: 2 } }
        ]
    },
    {
        texto: "Elige un color:",
        opciones: [
            { texto: "Azul grisáceo", puntos: { melancolico: 3, reflexivo: 1 } },
            { texto: "Rojo intenso", puntos: { energetico: 3, nostalgico: 1 } },
            { texto: "Púrpura oscuro", puntos: { reflexivo: 3, melancolico: 1 } },
            { texto: "Amarillo vintage", puntos: { nostalgico: 3, energetico: 1 } }
        ]
    }
];

// INICIAR TEST
function iniciarTest() {
    document.getElementById('bienvenida').classList.add('hidden');
    document.getElementById('test-container').classList.remove('hidden');
    mostrarPregunta();
}

// MOSTRAR PREGUNTA ACTUAL
function mostrarPregunta() {
    const pregunta = preguntas[preguntaActual];
    const container = document.getElementById('pregunta-container');

    let html = `
        <div class="question-box">
            <h3>Pregunta ${preguntaActual + 1} de ${preguntas.length}</h3>
            <p style="font-size: 1.2rem; margin-bottom: 20px;">${pregunta.texto}</p>
            <div class="options">
    `;

    pregunta.opciones.forEach((opcion, index) => {
        html += `
            <div class="option" onclick="seleccionarOpcion(${index})">
                ${opcion.texto}
            </div>
        `;
    });

    html += '</div></div>';
    container.innerHTML = html;
}

// SELECCIONAR OPCIÓN
function seleccionarOpcion(index) {
    const opcion = preguntas[preguntaActual].opciones[index];
    for (let [key, value] of Object.entries(opcion.puntos)) {
        puntuaciones[key] += value;
    }
    preguntaActual++;
    if (preguntaActual < preguntas.length) {
        mostrarPregunta();
    } else {
        mostrarResultado();
    }
}

// MOSTRAR RESULTADO
async function mostrarResultado() {
    document.getElementById('test-container').classList.add('hidden');

    // Mostrar pantalla de carga
    const loadingHtml = `
        <div class="result-card" id="loading-screen">
            <div class="tv-screen">
                <div class="scanlines"></div>
                <div class="tv-content">
                    <div class="tv-wrapper">
                        <img class="tv-img" src="/static/img/tv.png" alt="TV">
                        <img class="tv-img tv-glitch" src="/static/img/tv.png" alt="">
                    </div>
                    <div class="loading-text">BUSCANDO TU PELÍCULA</div>
                    <div class="container-loader">
                    <div class="loader"></div>
                    </div>
                    <div class="loading-sub">rebobinando el catálogo</div>
                </div>
            </div>
        </div>
    `;

    const container = document.getElementById('resultado-container');
    container.classList.remove('hidden');
    container.innerHTML = loadingHtml;

    try {
        const [response] = await Promise.all([
            fetch('/api/recomendar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(puntuaciones)
            }),
            new Promise(resolve => setTimeout(resolve, 4000))
        ]);

        const data = await response.json();
        mostrarPelicula(data);

    } catch (error) {
        console.error('Error:', error);
        container.innerHTML = '<p style="color: red;">Error al obtener recomendación</p>';
    }
}

// MOSTRAR PELÍCULA EN PANTALLA
async function mostrarPelicula(data) {
    const pelicula = data.pelicula;
    const container = document.getElementById('resultado-container');

    // Buscar poster en TMDb
    let posterUrl = '';
    try {
        const tmdbRes = await fetch(
            `https://api.themoviedb.org/3/search/movie?api_key=${TMDB_API_KEY}&query=${encodeURIComponent(pelicula.titulo)}&language=es-ES`
        );
        const tmdbData = await tmdbRes.json();
        if (tmdbData.results && tmdbData.results.length > 0 && tmdbData.results[0].poster_path) {
            posterUrl = `https://image.tmdb.org/t/p/w300${tmdbData.results[0].poster_path}`;
        }
    } catch (e) {
        console.log('No se pudo cargar el poster');
    }

    const posterHtml = posterUrl ? `
        <img src="${posterUrl}" alt="Caratula de ${pelicula.titulo}"
             style="width: 180px; border-radius: 8px; border: 2px solid ${pelicula.color_hex};
                    box-shadow: 0 0 20px ${pelicula.color_hex}; margin-bottom: 20px;">
    ` : '';

    // Genera siempre una búsqueda en YouTube con título + director
    const trailerUrl = `https://www.youtube.com/results?search_query=${encodeURIComponent(pelicula.titulo + ' ' + pelicula.director + ' trailer')}`;

    const trailerBtn = `
        <a href="${trailerUrl}" target="_blank" rel="noopener" class="trailer-btn">
            <svg viewBox="0 0 24 24" width="20" height="20" fill="#FF0000">
                <path d="M23.5 6.2s-.3-2-1.2-2.8c-1.1-1.2-2.4-1.2-3-1.3C16.6 2 12 2 12 2s-4.6 0-7.3.1c-.6.1-1.9.1-3 1.3C.8 4.2.5 6.2.5 6.2S.2 8.5.2 10.8v2.1c0 2.3.3 4.6.3 4.6s.3 2 1.2 2.8c1.1 1.2 2.6 1.1 3.3 1.2C7 21.7 12 21.8 12 21.8s4.6 0 7.3-.2c.6-.1 1.9-.1 3-1.3.9-.8 1.2-2.8 1.2-2.8s.3-2.3.3-4.6v-2.1c0-2.3-.3-4.6-.3-4.6zM9.7 15.5V8.4l8.1 3.6-8.1 3.5z"/>
            </svg>
            VER TRAILER
        </a>
    `;

    // Enlace a FilmAffinity con badge naranja en lugar del favicon roto
    const filmaffinityUrl = `https://www.filmaffinity.com/es/search.php?stype=title&stext=${encodeURIComponent(pelicula.titulo)}`;

    const html = `
        <div class="result-card">
            <h2>TU RECOMENDACIÓN</h2>
            <p style="color: ${pelicula.color_hex}; font-size: 1.1rem; margin-bottom: 15px;">
                Perfil: ${data.categoria_ganadora}
            </p>
            ${posterHtml}
            <div class="pelicula-titulo">${pelicula.titulo}</div>
            <div class="pelicula-meta">
                ${pelicula.anio} &bull; ${pelicula.director} &bull;
                                <a href="${filmaffinityUrl}" target="_blank" rel="noopener"
                   style="text-decoration:none; vertical-align:middle; display:inline-flex; align-items:center; gap:4px;">
                    <svg width="14" height="14" viewBox="0 0 14 14" style="vertical-align:middle;">
                      <rect width="14" height="14" rx="2" fill="#ff6600"/>
                      <rect x="1.5" y="1.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="1.5" y="5.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="1.5" y="9.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="10.5" y="1.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="10.5" y="5.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="10.5" y="9.5" width="2" height="2" rx="0.3" fill="white"/>
                      <rect x="4.5" y="1.5" width="5" height="11" rx="0.5" fill="white"/>
                    </svg>
                    <span style="color:#ff6600; font-size:0.8rem; font-weight:bold; font-family:sans-serif; letter-spacing:-0.3px;">filmaffinity</span>
                    <span style="color:inherit;">${pelicula.rating}</span>
                </a>
            </div>
            <div class="pelicula-sinopsis">${pelicula.sinopsis}</div>
            <div style="margin-top: 20px;">
                <span style="background: ${pelicula.color_hex}; color: black; padding: 5px 15px; border-radius: 20px; display: inline-flex; align-items: center; justify-content: center;">
                ${pelicula.genero}
                </span>
                ${pelicula.es_espanola ? '<span style="background: #ff6b6b; color: white; padding: 5px 15px; border-radius: 20px; margin-left: 10px;">Española</span>' : ''}
            </div>
            <div style="margin-top: 25px; display: flex; gap: 15px; justify-content: center; flex-wrap: wrap;">
                ${trailerBtn}
                <a href="#" class="btn" onclick="location.reload()">HACER OTRO TEST</a>
            </div>
        </div>
    `;

    container.innerHTML = html;
}