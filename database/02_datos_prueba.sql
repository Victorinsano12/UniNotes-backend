USE uninotes;

INSERT INTO usuarios (id, cedula, nombre, correo, password_hash, rol, programa, semestre, debe_cambiar_password) VALUES
(1, '1000000001', 'Administrador UniNotes', 'admin@uninotes.edu.co',
    '$2b$12$pfM9BDb6nGEBemHoXpWuzuRS6s7IhEmwCvo7mdwNdtAlk03NuMQ0C', 'ADMIN', NULL, NULL, FALSE),
(2, '2000000001', 'Laura Gómez', 'laura.gomez@uninotes.edu.co',
    '$2b$12$dZ2Pgl90I3GezI84BAWOBuOu8RjdTGr22Xx58nBLUX1pcj3eSCrti', 'DOCENTE', NULL, NULL, FALSE),
(3, '2000000002', 'Carlos Pérez', 'carlos.perez@uninotes.edu.co',
    '$2b$12$4n6Xb2nXxU3pA1Y59a1Bu.D2uTw6XsF2ke1bEbauUwYUg5/GbRueq', 'DOCENTE', NULL, NULL, TRUE),
(4, '1100000001', 'Ana Torres', 'ana.torres@uninotes.edu.co',
    '$2b$12$cKY.O3F89uDPDU9t8qY7Fuoi9DvPPJ0u2WVnxh//24fPYqOAWvemi', 'ESTUDIANTE', 'Ingeniería Telemática', 5, FALSE),
(5, '1100000002', 'Juan Herrera', NULL,
    '$2b$12$t03tpCgH2C.tC65G9luRO.uqIwjvjaZYfXptiD/d.0GKn3xMQtYH2', 'ESTUDIANTE', 'Ingeniería de Software', 3, TRUE),
(6, '1100000003', 'María López', NULL,
    '$2b$12$ZtNpCa5r4Q/n7duWrMuv8.n4hKy3y41k7BbP/qed0odutaRYaQc3.', 'ESTUDIANTE', 'Ingeniería Telemática', 5, TRUE),
(7, '1046700748', 'Victor Amaranto', NULL,
    '$2b$12$GKSaRvjKmSyQ5xABfBEhHuBfkXiXFj6kcVvNgMUwXTouP/QJFfdKO', 'ADMIN', NULL, NULL, TRUE),
(8, '2000000003', 'Andrea Rojas', 'andrea.rojas@uninotes.edu.co',
    '$2b$12$mQcHmBxVbT5lGuA7yswPAuKdyz4tcaFd7hJruA/YUiAMbxCv3Tylm', 'DOCENTE', NULL, NULL, TRUE),
(9, '2000000004', 'Miguel Castro', 'miguel.castro@uninotes.edu.co',
    '$2b$12$RvW4z4lAH6Od.u/DR4eksODR4aI1B2mtJkLrUMskWkEotTPDQXE7S', 'DOCENTE', NULL, NULL, TRUE),
(10, '2000000005', 'Paola Vargas', 'paola.vargas@uninotes.edu.co',
    '$2b$12$2AosS690gZ6y8ooGNYZtO.CQ/GKxty5Lq0zm8812alTD/eHjVBYcG', 'DOCENTE', NULL, NULL, TRUE),
(11, '2000000006', 'Jorge Mendoza', 'jorge.mendoza@uninotes.edu.co',
    '$2b$12$z28Y8YuntRU6DbxDocB8tuRgJDkP9ordRezlNHz9ANtALT700HvCO', 'DOCENTE', NULL, NULL, TRUE);

INSERT INTO materias (id, codigo, nombre, creditos, nota_minima, color, docente_id, programa, semestre) VALUES
(1, 'MOV501', 'Desarrollo de Aplicaciones Móviles', 3, 3.00, '#1E3A8A', 2, 'Ingeniería Telemática', 5),
(2, 'BD301',  'Bases de Datos',                     3, 3.00, '#0F766E', 2, 'Ingeniería Telemática', 3),
(3, 'RED401', 'Redes de Datos',                     4, 3.00, '#B45309', 3, 'Ingeniería Telemática', 4),
(4, 'CAL201', 'Cálculo Integral',                   4, 3.00, '#7C3AED', 3, 'Ingeniería Telemática', 2),
(5, 'ING301', 'Inglés III',                         2, 3.00, '#BE123C', NULL, NULL, NULL),
(6, 'ETI101', 'Ética Profesional',                  2, 3.00, '#475569', NULL, NULL, NULL);

INSERT INTO materias (codigo, nombre, creditos, color, programa, semestre) VALUES
('ING101', 'Inglés I',                              2, '#BE123C', NULL, NULL),
('ING201', 'Inglés II',                             2, '#BE123C', NULL, NULL),
('CIU101', 'Competencias Ciudadanas',               2, '#475569', NULL, NULL),
('MET101', 'Metodología de la Investigación',       2, '#475569', NULL, NULL),
('TEL101', 'Introducción a la Telemática',          3, '#1E3A8A', 'Ingeniería Telemática', 1),
('TEL102', 'Algoritmia y Programación',             3, '#1E3A8A', 'Ingeniería Telemática', 1),
('TEL103', 'Cálculo Diferencial',                   4, '#1E3A8A', 'Ingeniería Telemática', 1),
('TEL201', 'Programación Orientada a Objetos',      3, '#1E3A8A', 'Ingeniería Telemática', 2),
('TEL301', 'Sistemas Operativos',                   3, '#1E3A8A', 'Ingeniería Telemática', 3),
('TEL402', 'Comunicaciones Digitales',              3, '#1E3A8A', 'Ingeniería Telemática', 4),
('TEL601', 'Seguridad Informática',                 3, '#1E3A8A', 'Ingeniería Telemática', 6),
('TEL701', 'Computación en la Nube',                3, '#1E3A8A', 'Ingeniería Telemática', 7),
('SOF101', 'Fundamentos de Programación',           3, '#0369A1', 'Ingeniería de Software', 1),
('SOF102', 'Lógica Matemática',                     3, '#0369A1', 'Ingeniería de Software', 1),
('SOF201', 'Estructuras de Datos',                  3, '#0369A1', 'Ingeniería de Software', 2),
('SOF301', 'Ingeniería de Requisitos',              3, '#0369A1', 'Ingeniería de Software', 3),
('SOF401', 'Desarrollo Web',                        3, '#0369A1', 'Ingeniería de Software', 4),
('SOF501', 'Arquitectura de Software',              3, '#0369A1', 'Ingeniería de Software', 5),
('SOF601', 'Pruebas de Software',                   3, '#0369A1', 'Ingeniería de Software', 6),
('SOF701', 'Gestión de Proyectos de Software',      3, '#0369A1', 'Ingeniería de Software', 7),
('IND101', 'Introducción a la Ingeniería Industrial', 3, '#B45309', 'Ingeniería Industrial', 1),
('IND201', 'Dibujo Técnico',                        2, '#B45309', 'Ingeniería Industrial', 2),
('IND301', 'Estadística Inferencial',               3, '#B45309', 'Ingeniería Industrial', 3),
('IND401', 'Investigación de Operaciones',          4, '#B45309', 'Ingeniería Industrial', 4),
('IND501', 'Gestión de la Calidad',                 3, '#B45309', 'Ingeniería Industrial', 5),
('IND601', 'Logística y Cadena de Suministro',      3, '#B45309', 'Ingeniería Industrial', 6),
('MEC101', 'Introducción a la Mecatrónica',         3, '#7C3AED', 'Ingeniería Mecatrónica', 1),
('MEC201', 'Física Mecánica',                       4, '#7C3AED', 'Ingeniería Mecatrónica', 2),
('MEC301', 'Electrónica Análoga',                   3, '#7C3AED', 'Ingeniería Mecatrónica', 3),
('MEC401', 'Microcontroladores',                    3, '#7C3AED', 'Ingeniería Mecatrónica', 4),
('MEC501', 'Robótica',                              3, '#7C3AED', 'Ingeniería Mecatrónica', 5),
('MEC601', 'Sistemas de Control',                   4, '#7C3AED', 'Ingeniería Mecatrónica', 6),
('ELE101', 'Circuitos Eléctricos I',                4, '#CA8A04', 'Ingeniería Eléctrica', 2),
('ELE201', 'Circuitos Eléctricos II',               4, '#CA8A04', 'Ingeniería Eléctrica', 3),
('ELE301', 'Máquinas Eléctricas',                   3, '#CA8A04', 'Ingeniería Eléctrica', 4),
('ELE401', 'Instalaciones Eléctricas',              3, '#CA8A04', 'Ingeniería Eléctrica', 5),
('ELE501', 'Sistemas de Potencia',                  4, '#CA8A04', 'Ingeniería Eléctrica', 6),
('ELE601', 'Energías Renovables',                   3, '#CA8A04', 'Ingeniería Eléctrica', 7),
('SST101', 'Fundamentos de Seguridad y Salud en el Trabajo', 3, '#15803D', 'Ingeniería en Seguridad y Salud en el Trabajo', 1),
('SST201', 'Legislación Laboral',                   2, '#15803D', 'Ingeniería en Seguridad y Salud en el Trabajo', 2),
('SST301', 'Higiene Industrial',                    3, '#15803D', 'Ingeniería en Seguridad y Salud en el Trabajo', 3),
('SST401', 'Ergonomía',                             3, '#15803D', 'Ingeniería en Seguridad y Salud en el Trabajo', 4),
('SST501', 'Gestión del Riesgo',                    3, '#15803D', 'Ingeniería en Seguridad y Salud en el Trabajo', 5),
('ANI101', 'Fundamentos de Administración',         3, '#9D174D', 'Administración de Negocios Internacionales', 1),
('ANI201', 'Microeconomía',                         3, '#9D174D', 'Administración de Negocios Internacionales', 2),
('ANI301', 'Comercio Exterior',                     3, '#9D174D', 'Administración de Negocios Internacionales', 3),
('ANI401', 'Logística Internacional',               3, '#9D174D', 'Administración de Negocios Internacionales', 4),
('ANI501', 'Mercadeo Internacional',                3, '#9D174D', 'Administración de Negocios Internacionales', 5),
('INB101', 'Fundamentos de Inteligencia de Negocios', 3, '#0F766E', 'Inteligencia de Negocios', 1),
('INB201', 'Estadística Descriptiva',               3, '#0F766E', 'Inteligencia de Negocios', 2),
('INB301', 'Bodegas de Datos',                      3, '#0F766E', 'Inteligencia de Negocios', 3),
('INB401', 'Visualización de Datos',                3, '#0F766E', 'Inteligencia de Negocios', 4),
('INB501', 'Analítica Predictiva',                  3, '#0F766E', 'Inteligencia de Negocios', 5),
('DGR101', 'Fundamentos del Diseño',                3, '#DB2777', 'Diseño Gráfico', 1),
('DGR201', 'Teoría del Color',                      2, '#DB2777', 'Diseño Gráfico', 2),
('DGR301', 'Tipografía',                            3, '#DB2777', 'Diseño Gráfico', 3),
('DGR401', 'Diseño Editorial',                      3, '#DB2777', 'Diseño Gráfico', 4),
('DGR501', 'Diseño de Interfaces (UI/UX)',          3, '#DB2777', 'Diseño Gráfico', 5),
('LIC101', 'Pedagogía General',                     3, '#4338CA', 'Licenciatura en Educación Básica Primaria', 1),
('LIC201', 'Psicología del Desarrollo',             3, '#4338CA', 'Licenciatura en Educación Básica Primaria', 2),
('LIC301', 'Didáctica de las Matemáticas',          3, '#4338CA', 'Licenciatura en Educación Básica Primaria', 3),
('LIC401', 'Didáctica del Lenguaje',                3, '#4338CA', 'Licenciatura en Educación Básica Primaria', 4),
('LIC501', 'Práctica Pedagógica',                   4, '#4338CA', 'Licenciatura en Educación Básica Primaria', 5);

INSERT INTO horarios (materia_id, dia, hora_inicio, hora_fin, salon) VALUES
(1, 1, '07:00', '09:00', 'A-301'),
(1, 3, '07:00', '09:00', 'A-301'),
(2, 2, '09:00', '11:00', 'Lab 2'),
(2, 4, '09:00', '11:00', 'Lab 2'),
(3, 1, '09:00', '11:00', 'B-204'),
(3, 5, '07:00', '10:00', 'B-204'),
(4, 2, '07:00', '09:00', 'C-105'),
(4, 4, '07:00', '09:00', 'C-105'),
(5, 3, '14:00', '16:00', 'D-110'),
(6, 1, '08:00', '10:00', 'E-201');  -- se cruza con Móviles: sirve para probar la regla de cruce

INSERT INTO matriculas (estudiante_id, materia_id) VALUES
(4, 1), (4, 2), (4, 3),
(5, 1), (5, 4),
(6, 1), (6, 2);

INSERT INTO evaluaciones (id, materia_id, nombre, porcentaje) VALUES
(1,  1, 'Primer corte', 30), (2,  1, 'Segundo corte', 30), (3,  1, 'Tercer corte', 40),
(4,  2, 'Primer corte', 30), (5,  2, 'Segundo corte', 30), (6,  2, 'Tercer corte', 40),
(7,  3, 'Primer corte', 30), (8,  3, 'Segundo corte', 30), (9,  3, 'Tercer corte', 40),
(10, 4, 'Primer corte', 30), (11, 4, 'Segundo corte', 30), (12, 4, 'Tercer corte', 40),
(13, 5, 'Primer corte', 30), (14, 5, 'Segundo corte', 30), (15, 5, 'Tercer corte', 40),
(16, 6, 'Primer corte', 30), (17, 6, 'Segundo corte', 30), (18, 6, 'Tercer corte', 40);

INSERT INTO notas (evaluacion_id, estudiante_id, valor) VALUES
(1, 4, 3.5), (1, 5, 2.8), (1, 6, 4.2),
(2, 4, 4.0), (2, 5, 3.0), (2, 6, 4.5),
(4, 4, 2.0), (4, 6, 3.8),
(10, 5, 3.2);

INSERT INTO metas (estudiante_id, materia_id, valor) VALUES (4, 1, 4.0);

INSERT INTO actividades (materia_id, titulo, descripcion, tipo, fecha_limite) VALUES
(1, 'Avance del proyecto final', 'Subir el repositorio con los módulos de autenticación y materias.', 'ENTREGA', DATE_ADD(NOW(), INTERVAL 3 DAY)),
(1, 'Parcial 2', 'Temas: Retrofit, Hilt y navegación.', 'EXAMEN', DATE_ADD(NOW(), INTERVAL 10 DAY)),
(1, 'Taller de Retrofit', 'Consumir un API REST y mostrar la lista en pantalla.', 'TAREA', DATE_SUB(NOW(), INTERVAL 2 DAY)),
(2, 'Modelo entidad-relación', 'Diseñar el modelo E-R del caso de la biblioteca.', 'TAREA', DATE_ADD(NOW(), INTERVAL 5 DAY));

INSERT INTO apuntes (estudiante_id, materia_id, titulo, contenido) VALUES
(4, 1, 'Clase 1: Jetpack Compose', 'Un Composable es una función que describe la interfaz. El estado se maneja con remember y StateFlow.');
