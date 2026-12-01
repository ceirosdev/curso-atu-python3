Tienes razón. Había interpretado que querías terminar primero todas las comprobaciones, pero lo que necesitas es **un conjunto de ejercicios SQL con sus respectivos bloques de código para completar la actividad**.

Voy a incluir también las tareas de programación en PostgreSQL: variables, condicionales, bucles, funciones, procedimientos, vistas y triggers. Los bloques estarán preparados para incorporarlos a `curso_python`, dentro del esquema `tecnosoluciones`, y no a la base de ejercicios independiente.

# Ejercicios SQL avanzados — TecnoSoluciones S.L.

## 1. Consultas básicas: SELECT, WHERE, ORDER BY y LIMIT

```
SELECT *
FROM tecnosoluciones.clientes;

SELECT
    id_producto,
    nombre,
    codigo_referencia
FROM tecnosoluciones.productos
ORDER BY nombre ASC;

SELECT *
FROM tecnosoluciones.pedidos
WHERE estado = 'entregado'
ORDER BY fecha_pedido DESC;

SELECT *
FROM tecnosoluciones.productos
ORDER BY nombre
LIMIT 5;

SELECT DISTINCT estado
FROM tecnosoluciones.pedidos;
```

## 2. Consultas con operadores y filtros

```
SELECT *
FROM tecnosoluciones.detalles_pedido
WHERE cantidad >= 3
  AND precio_unitario_venta > 50;

SELECT *
FROM tecnosoluciones.pedidos
WHERE estado IN ('confirmado', 'enviado');

SELECT *
FROM tecnosoluciones.servicios
WHERE coste BETWEEN 100 AND 400;

SELECT *
FROM tecnosoluciones.clientes
WHERE razon_social ILIKE '%digital%';

SELECT *
FROM tecnosoluciones.productos
WHERE nombre ILIKE '%ordenador%'
   OR nombre ILIKE '%portátil%';
```

## 3. Consultas multitabla: JOIN

```
-- Pedidos y clientes
SELECT
    p.id_pedido,
    p.fecha_pedido,
    p.estado,
    c.razon_social AS cliente
FROM tecnosoluciones.pedidos p
INNER JOIN tecnosoluciones.clientes c
    ON p.id_cliente = c.id_cliente
ORDER BY p.fecha_pedido;

-- Líneas de pedido y productos
SELECT
    dp.id_pedido,
    dp.numero_linea,
    pr.nombre AS producto,
    dp.cantidad,
    dp.precio_unitario_venta,
    dp.cantidad * dp.precio_unitario_venta AS subtotal
FROM tecnosoluciones.detalles_pedido dp
INNER JOIN tecnosoluciones.productos pr
    ON dp.id_producto = pr.id_producto
ORDER BY dp.id_pedido, dp.numero_linea;

-- Compras y proveedores
SELECT
    co.id_compra,
    co.fecha_compra,
    co.estado,
    pr.razon_social AS proveedor
FROM tecnosoluciones.compras co
INNER JOIN tecnosoluciones.proveedores pr
    ON co.id_proveedor = pr.id_proveedor
ORDER BY co.fecha_compra;

-- Servicios y clientes
SELECT
    s.id_servicio,
    s.descripcion,
    s.estado,
    s.coste,
    c.razon_social AS cliente
FROM tecnosoluciones.servicios s
INNER JOIN tecnosoluciones.clientes c
    ON s.id_cliente = c.id_cliente
ORDER BY s.id_servicio;

-- Servicios y empleados asignados
SELECT
    s.id_servicio,
    s.descripcion,
    e.nombre,
    e.apellidos,
    se.funcion
FROM tecnosoluciones.servicios s
INNER JOIN tecnosoluciones.servicios_empleados se
    ON s.id_servicio = se.id_servicio
INNER JOIN tecnosoluciones.empleados e
    ON se.id_empleado = e.id_empleado
ORDER BY s.id_servicio, e.apellidos;
```

## 4. Funciones de agregación y agrupaciones

```
-- Número de pedidos
SELECT COUNT(*) AS total_pedidos
FROM tecnosoluciones.pedidos;

-- Valor total de cada pedido
SELECT
    id_pedido,
    SUM(cantidad * precio_unitario_venta) AS total_pedido
FROM tecnosoluciones.detalles_pedido
GROUP BY id_pedido
ORDER BY id_pedido;

-- Pedidos por estado
SELECT
    estado,
    COUNT(*) AS cantidad_pedidos
FROM tecnosoluciones.pedidos
GROUP BY estado
ORDER BY cantidad_pedidos DESC;

-- Clientes cuyo importe acumulado de pedidos supera 2000
SELECT
    c.id_cliente,
    c.razon_social,
    SUM(dp.cantidad * dp.precio_unitario_venta) AS importe_total
FROM tecnosoluciones.clientes c
INNER JOIN tecnosoluciones.pedidos p
    ON c.id_cliente = p.id_cliente
INNER JOIN tecnosoluciones.detalles_pedido dp
    ON p.id_pedido = dp.id_pedido
GROUP BY c.id_cliente, c.razon_social
HAVING SUM(dp.cantidad * dp.precio_unitario_venta) > 2000;
```

## 5. Subconsultas

```
-- Productos cuyo precio de venta supera la media
SELECT *
FROM tecnosoluciones.productos
WHERE precio_venta > (
    SELECT AVG(precio_venta)
    FROM tecnosoluciones.productos
);

-- Clientes que tienen pedidos
SELECT *
FROM tecnosoluciones.clientes c
WHERE EXISTS (
    SELECT 1
    FROM tecnosoluciones.pedidos p
    WHERE p.id_cliente = c.id_cliente
);

-- Clientes que todavía no tienen pedidos
SELECT *
FROM tecnosoluciones.clientes c
WHERE NOT EXISTS (
    SELECT 1
    FROM tecnosoluciones.pedidos p
    WHERE p.id_cliente = c.id_cliente
);
```

## 6. CTE: consultas con WITH

```
WITH totales_pedidos AS (
    SELECT
        id_pedido,
        SUM(cantidad * precio_unitario_venta) AS total
    FROM tecnosoluciones.detalles_pedido
    GROUP BY id_pedido
)
SELECT
    p.id_pedido,
    c.razon_social AS cliente,
    p.estado,
    COALESCE(tp.total, 0) AS importe_total
FROM tecnosoluciones.pedidos p
INNER JOIN tecnosoluciones.clientes c
    ON p.id_cliente = c.id_cliente
LEFT JOIN totales_pedidos tp
    ON p.id_pedido = tp.id_pedido
ORDER BY importe_total DESC;
```

## 7. Funciones de ventana

```
-- Clasificar pedidos por importe
SELECT
    id_pedido,
    total,
    RANK() OVER (ORDER BY total DESC) AS posicion
FROM (
    SELECT
        id_pedido,
        SUM(cantidad * precio_unitario_venta) AS total
    FROM tecnosoluciones.detalles_pedido
    GROUP BY id_pedido
) AS resumen;

-- Numerar los pedidos de cada cliente
SELECT
    id_cliente,
    id_pedido,
    fecha_pedido,
    ROW_NUMBER() OVER (
        PARTITION BY id_cliente
        ORDER BY fecha_pedido
    ) AS numero_pedido
FROM tecnosoluciones.pedidos;
```

## 8. Variables y bloques anónimos DO

```
DO $$
DECLARE
    v_total_clientes INTEGER;
    v_total_pedidos INTEGER;
    v_importe_total NUMERIC(12,2);
BEGIN
    SELECT COUNT(*)
    INTO v_total_clientes
    FROM tecnosoluciones.clientes;

    SELECT COUNT(*)
    INTO v_total_pedidos
    FROM tecnosoluciones.pedidos;

    SELECT COALESCE(
        SUM(cantidad * precio_unitario_venta),
        0
    )
    INTO v_importe_total
    FROM tecnosoluciones.detalles_pedido;

    RAISE NOTICE 'Total de clientes: %', v_total_clientes;
    RAISE NOTICE 'Total de pedidos: %', v_total_pedidos;
    RAISE NOTICE 'Importe de pedidos: %', v_importe_total;
END;
$$ LANGUAGE plpgsql;
```

## 9. Condicionales IF y CASE

```
DO $$
DECLARE
    v_total NUMERIC(12,2);
    v_clasificacion TEXT;
BEGIN
    SELECT COALESCE(
        SUM(cantidad * precio_unitario_venta),
        0
    )
    INTO v_total
    FROM tecnosoluciones.detalles_pedido
    WHERE id_pedido = 1;

    IF v_total >= 2000 THEN
        v_clasificacion := 'Pedido de importe alto';
    ELSIF v_total >= 1000 THEN
        v_clasificacion := 'Pedido de importe medio';
    ELSE
        v_clasificacion := 'Pedido de importe bajo';
    END IF;

    RAISE NOTICE 'Total: %', v_total;
    RAISE NOTICE 'Clasificación: %', v_clasificacion;
END;
$$ LANGUAGE plpgsql;

-- Uso de CASE en una consulta
SELECT
    id_pedido,
    estado,
    CASE
        WHEN estado = 'entregado' THEN 'Completado'
        WHEN estado = 'enviado' THEN 'En tránsito'
        WHEN estado = 'confirmado' THEN 'Pendiente de envío'
        ELSE 'Revisar estado'
    END AS situacion
FROM tecnosoluciones.pedidos;
```

## 10. Bucles LOOP, WHILE y FOR

```
-- Bucle FOR para recorrer los pedidos
DO $$
DECLARE
    registro RECORD;
BEGIN
    FOR registro IN
        SELECT id_pedido, estado
        FROM tecnosoluciones.pedidos
        ORDER BY id_pedido
    LOOP
        RAISE NOTICE
            'Pedido: %, Estado: %',
            registro.id_pedido,
            registro.estado;
    END LOOP;
END;
$$ LANGUAGE plpgsql;

-- Bucle WHILE
DO $$
DECLARE
    contador INTEGER := 1;
BEGIN
    WHILE contador <= 5 LOOP
        RAISE NOTICE 'Iteración: %', contador;
        contador := contador + 1;
    END LOOP;
END;
$$ LANGUAGE plpgsql;

-- Bucle LOOP con salida
DO $$
DECLARE
    contador INTEGER := 1;
BEGIN
    LOOP
        RAISE NOTICE 'Número: %', contador;
        contador := contador + 1;

        EXIT WHEN contador > 5;
    END LOOP;
END;
$$ LANGUAGE plpgsql;
```

## 11. Funciones SQL

```
CREATE OR REPLACE FUNCTION tecnosoluciones.fn_total_pedido(
    p_id_pedido INTEGER
)
RETURNS NUMERIC(12,2)
LANGUAGE SQL
AS $$
    SELECT COALESCE(
        SUM(cantidad * precio_unitario_venta),
        0
    )
    FROM tecnosoluciones.detalles_pedido
    WHERE id_pedido = p_id_pedido;
$$;
```

```
CREATE OR REPLACE FUNCTION tecnosoluciones.fn_cantidad_pedidos_cliente(
    p_id_cliente INTEGER
)
RETURNS INTEGER
LANGUAGE SQL
AS $$
    SELECT COUNT(*)::INTEGER
    FROM tecnosoluciones.pedidos
    WHERE id_cliente = p_id_cliente;
$$;
```

## 12. Funciones PL/pgSQL y excepciones

```
CREATE OR REPLACE FUNCTION tecnosoluciones.fn_clasificar_pedido(
    p_id_pedido INTEGER
)
RETURNS TEXT
LANGUAGE plpgsql
AS $$
DECLARE
    v_total NUMERIC(12,2);
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM tecnosoluciones.pedidos
        WHERE id_pedido = p_id_pedido
    ) THEN
        RAISE EXCEPTION
            'No existe el pedido con identificador %',
            p_id_pedido;
    END IF;

    v_total := tecnosoluciones.fn_total_pedido(p_id_pedido);

    IF v_total >= 2000 THEN
        RETURN 'Alto';
    ELSIF v_total >= 1000 THEN
        RETURN 'Medio';
    ELSE
        RETURN 'Bajo';
    END IF;
END;
$$;
```

## 13. Procedimientos almacenados

```
CREATE OR REPLACE PROCEDURE tecnosoluciones.sp_cambiar_estado_pedido(
    p_id_pedido INTEGER,
    p_nuevo_estado TEXT
)
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_nuevo_estado NOT IN (
        'pendiente',
        'confirmado',
        'enviado',
        'entregado',
        'cancelado'
    ) THEN
        RAISE EXCEPTION
            'Estado de pedido no válido: %',
            p_nuevo_estado;
    END IF;

    UPDATE tecnosoluciones.pedidos
    SET estado = p_nuevo_estado
    WHERE id_pedido = p_id_pedido;

    IF NOT FOUND THEN
        RAISE EXCEPTION
            'No existe el pedido %',
            p_id_pedido;
    END IF;

    RAISE NOTICE
        'Estado del pedido % actualizado a %',
        p_id_pedido,
        p_nuevo_estado;
END;
$$;
```

## 14. Vistas

```
CREATE OR REPLACE VIEW tecnosoluciones.v_detalle_pedidos AS
SELECT
    p.id_pedido,
    p.fecha_pedido,
    p.estado,
    c.razon_social AS cliente,
    pr.nombre AS producto,
    dp.numero_linea,
    dp.cantidad,
    dp.precio_unitario_venta,
    dp.cantidad * dp.precio_unitario_venta AS subtotal
FROM tecnosoluciones.pedidos p
INNER JOIN tecnosoluciones.clientes c
    ON p.id_cliente = c.id_cliente
INNER JOIN tecnosoluciones.detalles_pedido dp
    ON p.id_pedido = dp.id_pedido
INNER JOIN tecnosoluciones.productos pr
    ON dp.id_producto = pr.id_producto;
```

```
CREATE OR REPLACE VIEW tecnosoluciones.v_resumen_pedidos AS
SELECT
    p.id_pedido,
    p.fecha_pedido,
    p.estado,
    c.razon_social AS cliente,
    COUNT(dp.id_detalle_pedido) AS numero_lineas,
    COALESCE(SUM(dp.cantidad), 0) AS unidades,
    COALESCE(
        SUM(dp.cantidad * dp.precio_unitario_venta),
        0
    ) AS importe_total
FROM tecnosoluciones.pedidos p
INNER JOIN tecnosoluciones.clientes c
    ON p.id_cliente = c.id_cliente
LEFT JOIN tecnosoluciones.detalles_pedido dp
    ON p.id_pedido = dp.id_pedido
GROUP BY
    p.id_pedido,
    p.fecha_pedido,
    p.estado,
    c.razon_social;
```

```
-- Consultar las vistas
SELECT *
FROM tecnosoluciones.v_detalle_pedidos
ORDER BY id_pedido, numero_linea;

SELECT *
FROM tecnosoluciones.v_resumen_pedidos
ORDER BY importe_total DESC;
```

## 15. Vistas materializadas

```
CREATE MATERIALIZED VIEW tecnosoluciones.mv_resumen_ventas_clientes AS
SELECT
    c.id_cliente,
    c.razon_social AS cliente,
    COUNT(DISTINCT p.id_pedido) AS total_pedidos,
    COALESCE(
        SUM(dp.cantidad * dp.precio_unitario_venta),
        0
    ) AS importe_acumulado
FROM tecnosoluciones.clientes c
LEFT JOIN tecnosoluciones.pedidos p
    ON c.id_cliente = p.id_cliente
LEFT JOIN tecnosoluciones.detalles_pedido dp
    ON p.id_pedido = dp.id_pedido
GROUP BY c.id_cliente, c.razon_social;

-- Consultar la vista materializada
SELECT *
FROM tecnosoluciones.mv_resumen_ventas_clientes;

-- Actualizar sus datos
REFRESH MATERIALIZED VIEW
tecnosoluciones.mv_resumen_ventas_clientes;
```

## 16. Triggers y funciones asociadas

```
CREATE OR REPLACE FUNCTION tecnosoluciones.fn_fecha_finalizacion_servicio()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.estado = 'finalizado'
       AND NEW.fecha_finalizacion IS NULL THEN
        NEW.fecha_finalizacion := CURRENT_DATE;
    END IF;

    RETURN NEW;
END;
$$;
```

```
CREATE TRIGGER trg_fecha_finalizacion_servicio
BEFORE INSERT OR UPDATE OF estado
ON tecnosoluciones.servicios
FOR EACH ROW
EXECUTE FUNCTION tecnosoluciones.fn_fecha_finalizacion_servicio();
```

## 17. Trigger de auditoría de cambios de estado

```
CREATE TABLE IF NOT EXISTS tecnosoluciones.historial_estados_pedidos (
    id_historial BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_pedido INTEGER NOT NULL,
    estado_anterior TEXT,
    estado_nuevo TEXT NOT NULL,
    fecha_cambio TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

```
CREATE OR REPLACE FUNCTION tecnosoluciones.fn_auditar_estado_pedido()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    IF OLD.estado IS DISTINCT FROM NEW.estado THEN
        INSERT INTO tecnosoluciones.historial_estados_pedidos (
            id_pedido,
            estado_anterior,
            estado_nuevo
        )
        VALUES (
            NEW.id_pedido,
            OLD.estado,
            NEW.estado
        );
    END IF;

    RETURN NEW;
END;
$$;
```

```
CREATE TRIGGER trg_auditar_estado_pedido
AFTER UPDATE OF estado
ON tecnosoluciones.pedidos
FOR EACH ROW
EXECUTE FUNCTION tecnosoluciones.fn_auditar_estado_pedido();
```

## 18. Transacciones

```
BEGIN;

UPDATE tecnosoluciones.pedidos
SET estado = 'enviado'
WHERE id_pedido = 3;

SELECT *
FROM tecnosoluciones.pedidos
WHERE id_pedido = 3;

COMMIT;
```

```
BEGIN;

UPDATE tecnosoluciones.pedidos
SET estado = 'cancelado'
WHERE id_pedido = 3;

SELECT *
FROM tecnosoluciones.pedidos
WHERE id_pedido = 3;

ROLLBACK;
```

## 19. Uso de RETURNING

```
UPDATE tecnosoluciones.pedidos
SET estado = 'enviado'
WHERE id_pedido = 3
RETURNING
    id_pedido,
    fecha_pedido,
    estado,
    id_cliente;
```

## 20. Gestión de errores y excepciones

```
DO $$
DECLARE
    v_id_pedido INTEGER := 9999;
    v_total NUMERIC(12,2);
BEGIN
    SELECT tecnosoluciones.fn_total_pedido(v_id_pedido)
    INTO v_total;

    RAISE NOTICE 'Total del pedido: %', v_total;

EXCEPTION
    WHEN OTHERS THEN
        RAISE NOTICE 'Se produjo un error: %', SQLERRM;
END;
$$ LANGUAGE plpgsql;
```

Añade las tareas concretas solicitadasConvierte cada apartado en bloques ejecutables