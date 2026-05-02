-- ============================================================
-- VIDEOCLUB - Script completo limpio
-- ============================================================

DROP DATABASE IF EXISTS videoclub;
CREATE DATABASE videoclub CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE videoclub;

-- ============================================================
-- TABLAS
-- ============================================================

CREATE TABLE categorias (
    id          INT PRIMARY KEY AUTO_INCREMENT,
    nombre      VARCHAR(50)  NOT NULL UNIQUE,
    descripcion VARCHAR(255),
    color_hex   VARCHAR(7)
);

CREATE TABLE peliculas (
    id          INT PRIMARY KEY AUTO_INCREMENT,
    titulo      VARCHAR(200) NOT NULL,
    anio        INT,
    director    VARCHAR(100),
    genero      VARCHAR(50),
    duracion    INT,
    rating      DECIMAL(3,1),
    sinopsis    TEXT,
    trailer_url VARCHAR(255),
    es_espanola BOOLEAN DEFAULT 1,
    categoria_id INT,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);

-- ============================================================
-- CATEGORÍAS (primero, porque las películas las referencian)
-- ============================================================

INSERT INTO categorias (id, nombre, descripcion, color_hex) VALUES
(1, 'Melancólico',  'Para reflexionar y sentir',       '#3498db'),
(2, 'Energético',   'Adrenalina y ritmo trepidante',   '#e74c3c'),
(3, 'Reflexivo',    'Complejas, profundas, filosóficas','#9b59b6'),
(4, 'Nostálgico',   'Cálidas, retro, familiares',      '#f39c12');

-- ============================================================
-- PELÍCULAS (ordenadas por categoría para que sea visual)
-- ============================================================

INSERT INTO peliculas (titulo, anio, director, genero, duracion, rating, sinopsis, trailer_url, es_espanola, categoria_id) VALUES

-- MELANCÓLICO
('Mar adentro',       2004, 'Alejandro Amenábar',      'Drama',  125, 8.0, 'La historia de Ramón Sampedro y su lucha por la dignidad. Visualmente poética.',          'https://www.youtube.com/embed/2aV66O3cX8U', 1, 1),
('Los lunes al sol',  2002, 'Fernando León de Aranoa', 'Drama',  113, 7.5, 'Amigos desempleados que sobreviven con humor y tristeza. Crónica social conmovedora.',    'https://www.youtube.com/embed/placeholder',  1, 1),
('Tristana',          1970, 'Luis Buñuel',             'Drama',   99, 7.6, 'Una joven huérfana bajo la tutela de un aristócrata. Clásico del cine español.',          'https://www.youtube.com/embed/placeholder',  1, 1),
('Dolor y gloria',    2019, 'Pedro Almodóvar',         'Drama',  113, 7.5, 'Un director en declive que revisita su pasado. Autoficción de Almodóvar en estado puro.', 'https://www.youtube.com/embed/placeholder',  1, 1),

-- ENERGÉTICO
('Celda 211',           1995, 'Daniel Monzón',              'Thriller',     113, 7.6, 'Un funcionario queda atrapado en un motín carcelario. Thriller trepidante sin respiro.',    'https://www.youtube.com/embed/placeholder', 1, 2),
('REC',                 2007, 'Jaume Balagueró, Paco Plaza','Terror',        78, 7.4, 'Periodistas atrapados en un edificio cuarentenado. Found footage de terror intenso.',       'https://www.youtube.com/embed/placeholder', 1, 2),
('El día de la bestia', 1995, 'Álex de la Iglesia',         'Comedia negra', 103, 7.3,'Un cura intenta evitar el nacimiento del Anticristo. Caos y humor negro por Madrid.',      'https://www.youtube.com/embed/placeholder', 1, 2),
('Tesis',               1996, 'Alejandro Amenábar',         'Thriller',     125, 7.4, 'Una estudiante descubre una snuff movie en la facultad. No podrás dejar de mirar.',         'https://www.youtube.com/embed/placeholder', 1, 2),
('Abre los ojos',       1997, 'Alejandro Amenábar',         'Sci-Fi',       117, 7.7, 'Un hombre desfigurado que no distingue sueño de realidad. Sci-fi filosófico español.',     'https://www.youtube.com/embed/placeholder', 1, 2),

-- REFLEXIVO
('El laberinto del fauno', 2006, 'Guillermo del Toro', 'Fantasía', 118, 8.2, 'Una niña escapa a un mundo mágico en la posguerra. Alegoría política visualmente única.',  'https://www.youtube.com/embed/placeholder', 1, 3),
('La piel que habito',     2011, 'Pedro Almodóvar',    'Thriller', 120, 7.6, 'Un cirujano obsesionado con crear la piel perfecta. Perturbadora y difícil de olvidar.',  'https://www.youtube.com/embed/placeholder', 1, 3),
('El secreto de sus ojos', 2009, 'Juan José Campanella','Drama',   129, 7.9, 'Un escritor que vuelve a un caso de asesinato sin resolver. Thriller argentino de altura.','https://www.youtube.com/embed/placeholder', 0, 3),
('La isla mínima',         2014, 'Alberto Rodríguez',  'Thriller', 105, 7.2, 'Dos detectives muy distintos investigan en el delta del Guadalquivir. España en los 80.',  'https://www.youtube.com/embed/placeholder', 1, 3),

-- NOSTÁLGICO
('La vaquilla',              1985, 'Luis García Berlanga',    'Comedia', 122, 7.5, 'Soldados de ambos bandos compiten por robar una vaquilla. Berlanga en estado puro.',     'https://www.youtube.com/embed/placeholder', 1, 4),
('Bienvenido Mister Marshall', 1953, 'Luis García Berlanga', 'Comedia',  78, 7.9, 'Un pueblo español se disfraza de andaluz esperando ayuda americana. Sátira brillante.',  'https://www.youtube.com/embed/placeholder', 1, 4),
('Ocho apellidos vascos',    2014, 'Emilio Martínez-Lázaro', 'Comedia',  98, 6.1, 'Un sevillano se enamora de una vasca. La comedia española más taquillera de su época.',  'https://www.youtube.com/embed/placeholder', 1, 4),
('Campeones',                2018, 'Javier Fesser',          'Comedia', 124, 7.0, 'Un entrenador con discapacitados intelectuales que le cambian la vida. Cálida y real.',  'https://www.youtube.com/embed/placeholder', 1, 4),
('El orfanato',              2007, 'J.A. Bayona',            'Terror',  105, 6.9, 'Una madre que busca a su hijo en el orfanato donde creció. Terror con mucho corazón.',   'https://www.youtube.com/embed/placeholder', 1, 4);

-- ============================================================
-- VERIFICACIÓN FINAL
-- ============================================================

SELECT p.id, p.titulo, p.anio, p.rating, c.nombre AS categoria
FROM peliculas p
JOIN categorias c ON p.categoria_id = c.id
ORDER BY c.id, p.anio;