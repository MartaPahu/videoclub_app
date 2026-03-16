// VARIABLES GLOBALES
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
            { texto: "Una ventana lluviosa", puntos: { melancolico: 3, reflexivo: 1 } },
            { texto: "Una ciudad de noche", puntos: { energetico: 3, nostalgico: 1 } },
            { texto: "Un libro abierto", puntos: { reflexivo: 3, melancolico: 1 } },
            { texto: "Una foto antigua", puntos: { nostalgico: 3, melancolico: 1 } }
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
    
    // Sumar puntos
    for (let [key, value] of Object.entries(opcion.puntos)) {
        puntuaciones[key] += value;
    }
    
    // Siguiente pregunta o resultado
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
    document.getElementById('resultado-container').classList.remove('hidden');
    
    // Llamar al backend
    try {
        const response = await fetch('/api/recomendar', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(puntuaciones)
        });
        
        const data = await response.json();
        mostrarPelicula(data);
        
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('resultado-container').innerHTML = 
            '<p style="color: red;">Error al obtener recomendación</p>';
    }
}

// MOSTRAR PELÍCULA EN PANTALLA
function mostrarPelicula(data) {
    const pelicula = data.pelicula;
    const container = document.getElementById('resultado-container');
    
    const html = `
        <div class="result-card">
            <h2>🎬 TU RECOMENDACIÓN</h2>
            <p style="color: ${pelicula.color_hex}; font-size: 1.1rem; margin-bottom: 15px;">
                Perfil: ${data.categoria_ganadora}
            </p>
            <div class="pelicula-titulo">${pelicula.titulo}</div>
            <div class="pelicula-meta">
                ${pelicula.anio} • ${pelicula.director} • ⭐ ${pelicula.rating}
            </div>
            <div class="pelicula-sinopsis">${pelicula.sinopsis}</div>
            <div style="margin-top: 20px;">
                <span style="background: ${pelicula.color_hex}; color: black; padding: 5px 15px; border-radius: 20px;">
                    ${pelicula.genero}
                </span>
                ${pelicula.es_espanola ? '<span style="background: #ff6b6b; color: white; padding: 5px 15px; border-radius: 20px; margin-left: 10px;">🇪🇸 Española</span>' : ''}
            </div>
            <br>
            <a href="#" class="btn" onclick="location.reload()">🔄 Hacer otro test</a>
        </div>
    `;
    
    container.innerHTML = html;
}