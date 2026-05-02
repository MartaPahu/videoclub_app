# 📼 VIDEOCLUB

Aplicación web de recomendación cinematográfica basada en estado de ánimo, centrada en el cine dirigido por mujeres.

¿Qué es Videoclub?
Videoclub recupera la experiencia de los videoclubs físicos de los años noventa: responde 5 preguntas sobre cómo te sientes hoy y el sistema te recomienda una película dirigida por una mujer, seleccionada especialmente para ti.
El catálogo está formado por 20 películas de directoras españolas — Icíar Bollaín, Isabel Coixet, Carla Simón, Pilar Palomero, Pilar Miró, Estibaliz Urresola y otras — clasificadas en 4 perfiles emocionales: Melancólico, Energético, Reflexivo y Nostálgico.

Tecnologías
CapaTecnologíaBackendPython + FlaskBase de datosMySQLFrontendHTML5 + CSS3 + JavaScriptAPIs externasTMDb (carátulas) + YouTube (trailers)

# Estructura del proyecto
```
videoclub_app/
├── app.py               # Servidor Flask + endpoints API REST
├── videoclub.sql        # Script SQL completo
├── requirements.txt     # Dependencias Python
├── static/
│   ├── css/style.css    # Estilos retro neón
│   ├── js/app.js        # Lógica del test y llamadas a la API
│   └── img/tv.png       # Imagen pantalla de carga
└── templates/
    └── index.html       # Plantilla principal
```

# Instalación local
## 1. Clonar el repositorio
```bash
git clone https://github.com/MartaPahu/videoclub_app
cd videoclub_app
```

## 2. Crear y activar entorno virtual
### Windows
```bash
python -m venv venv
venv\Scripts\activate 
```    
### Linuz/macOS
```bash
source venv/bin/activate
```  

## 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## 4. Crear la base de datos
Abrir MySQL Workbench, abrir videoclub.sql y ejecutar

# Ejecutar la aplicación
```bash
python app.py
```
Abrir en el navegador: http://localhost:5000

# Funcionalidades

Test de personalidad cinematográfica de 5 preguntas
Recomendación aleatoria de la categoría emocional ganadora
Carátula oficial de cada película vía API TMDb
Acceso directo al trailer en YouTube
Pantalla de carga retro con efecto glitch
Diseño responsive con estética neón de videoclub de los 90
Sin registro ni almacenamiento de datos del usuario


# API REST
MétodoEndpointDescripciónGET/api/categorias: devuelve los 4 perfiles 
emocionalesGET/api/peliculas: devuelve el catálogo completo
POST/api/recomendar: recibe puntuaciones y devuelve película