DROP DATABASE IF EXISTS uninotes;
CREATE DATABASE uninotes CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE uninotes;

CREATE TABLE usuarios (
    id                    INT AUTO_INCREMENT PRIMARY KEY,
    cedula                VARCHAR(15)  NOT NULL UNIQUE,
    nombre                VARCHAR(100) NOT NULL,
    correo                VARCHAR(120) NULL,
    password_hash         VARCHAR(100) NOT NULL,
    rol                   ENUM('ADMIN', 'DOCENTE', 'ESTUDIANTE') NOT NULL,
    programa              VARCHAR(100) NULL,
    semestre              INT          NULL,
    debe_cambiar_password BOOLEAN      NOT NULL DEFAULT TRUE,
    activo                BOOLEAN      NOT NULL DEFAULT TRUE,
    creado_en             DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE = InnoDB;

CREATE TABLE materias (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    codigo      VARCHAR(20)  NOT NULL UNIQUE,
    nombre      VARCHAR(100) NOT NULL,
    creditos    INT          NOT NULL,
    nota_minima DECIMAL(3,2) NOT NULL DEFAULT 3.00,
    color       VARCHAR(7)   NOT NULL DEFAULT '#1E3A8A',
    docente_id  INT          NULL,
    programa    VARCHAR(100) NULL,  -- carrera; NULL = materia transversal
    semestre    INT          NULL,
    CONSTRAINT fk_materia_docente FOREIGN KEY (docente_id) REFERENCES usuarios (id) ON DELETE SET NULL
) ENGINE = InnoDB;

CREATE TABLE matriculas (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_id INT      NOT NULL,
    materia_id    INT      NOT NULL,
    fecha         DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_matricula UNIQUE (estudiante_id, materia_id),
    CONSTRAINT fk_matricula_estudiante FOREIGN KEY (estudiante_id) REFERENCES usuarios (id) ON DELETE CASCADE,
    CONSTRAINT fk_matricula_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE horarios (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    materia_id  INT         NOT NULL,
    dia         INT         NOT NULL,
    hora_inicio TIME        NOT NULL,
    hora_fin    TIME        NOT NULL,
    salon       VARCHAR(30) NOT NULL,
    CONSTRAINT fk_horario_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE evaluaciones (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    materia_id INT          NOT NULL,
    nombre     VARCHAR(60)  NOT NULL,
    porcentaje DECIMAL(5,2) NOT NULL,
    fecha      DATE         NULL,
    CONSTRAINT fk_evaluacion_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE notas (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    evaluacion_id  INT          NOT NULL,
    estudiante_id  INT          NOT NULL,
    valor          DECIMAL(3,2) NOT NULL,
    actualizado_en DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_nota UNIQUE (evaluacion_id, estudiante_id),
    CONSTRAINT fk_nota_evaluacion FOREIGN KEY (evaluacion_id) REFERENCES evaluaciones (id) ON DELETE CASCADE,
    CONSTRAINT fk_nota_estudiante FOREIGN KEY (estudiante_id) REFERENCES usuarios (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE metas (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_id INT          NOT NULL,
    materia_id    INT          NOT NULL,
    valor         DECIMAL(3,2) NOT NULL,
    CONSTRAINT uq_meta UNIQUE (estudiante_id, materia_id),
    CONSTRAINT fk_meta_estudiante FOREIGN KEY (estudiante_id) REFERENCES usuarios (id) ON DELETE CASCADE,
    CONSTRAINT fk_meta_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE actividades (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    materia_id   INT          NOT NULL,
    titulo       VARCHAR(100) NOT NULL,
    descripcion  TEXT         NOT NULL,
    tipo         ENUM('TAREA', 'ENTREGA', 'EXAMEN') NOT NULL,
    fecha_limite DATETIME     NOT NULL,
    creado_en    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_actividad_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE actividades_completadas (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    actividad_id  INT      NOT NULL,
    estudiante_id INT      NOT NULL,
    completada_en DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_actividad_completada UNIQUE (actividad_id, estudiante_id),
    CONSTRAINT fk_completada_actividad FOREIGN KEY (actividad_id) REFERENCES actividades (id) ON DELETE CASCADE,
    CONSTRAINT fk_completada_estudiante FOREIGN KEY (estudiante_id) REFERENCES usuarios (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE apuntes (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    estudiante_id  INT          NOT NULL,
    materia_id     INT          NOT NULL,
    titulo         VARCHAR(100) NOT NULL,
    contenido      TEXT         NOT NULL,
    creado_en      DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    actualizado_en DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_apunte_estudiante FOREIGN KEY (estudiante_id) REFERENCES usuarios (id) ON DELETE CASCADE,
    CONSTRAINT fk_apunte_materia FOREIGN KEY (materia_id) REFERENCES materias (id) ON DELETE CASCADE
) ENGINE = InnoDB;

CREATE TABLE apunte_fotos (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    apunte_id INT          NOT NULL,
    ruta      VARCHAR(255) NOT NULL,
    creado_en DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_foto_apunte FOREIGN KEY (apunte_id) REFERENCES apuntes (id) ON DELETE CASCADE
) ENGINE = InnoDB;
