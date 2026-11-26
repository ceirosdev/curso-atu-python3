-- =========================================================
-- Esquema y datos iniciales para el ejercicio de JSON
-- Se ejecuta automáticamente la PRIMERA vez que se crea
-- el volumen json_data.
-- =========================================================

CREATE TABLE IF NOT EXISTS articulos (
    codigo      SERIAL PRIMARY KEY,
    descripcion VARCHAR(50),
    precio      NUMERIC(10,2)
);

INSERT INTO articulos (descripcion, precio) VALUES
    ('papas',     15.00),
    ('manzanas',  24.00),
    ('peras',     45.30),
    ('naranjas',  22.00),
    ('pomelos',   29.00),
    ('frutillas', 130.00),
    ('anana',     75.00);