# TecnoSoluciones S.L.
## Documentación del proyecto de bases de datos relacional con PostgreSQL 18

> **Estado del documento:** modelo lógico y físico implementado; 15 tablas creadas; restricciones e índices principales configurados; primera tanda de datos de prueba insertada y verificada. Las compras, los pedidos, sus detalles y los servicios técnicos todavía están pendientes de poblar.

---

## Índice

1. [Presentación de la empresa](#1-presentación-de-la-empresa)
2. [Objetivos del proyecto](#2-objetivos-del-proyecto)
3. [Entorno técnico](#3-entorno-técnico)
4. [Requisitos y reglas de negocio](#4-requisitos-y-reglas-de-negocio)
5. [Modelo conceptual y relaciones](#5-modelo-conceptual-y-relaciones)
6. [Normalización](#6-normalización)
7. [Modelo lógico: las 15 tablas](#7-modelo-lógico-las-15-tablas)
8. [Modelo físico en PostgreSQL](#8-modelo-físico-en-postgresql)
9. [Restricciones e índices](#9-restricciones-e-índices)
10. [Diagrama entidad-relación](#10-diagrama-entidad-relación)
11. [Carga inicial de datos de prueba](#11-carga-inicial-de-datos-de-prueba)
12. [Consultas de verificación y aprendizaje](#12-consultas-de-verificación-y-aprendizaje)
13. [Estado actual y próximos pasos](#13-estado-actual-y-próximos-pasos)
14. [Buenas prácticas y advertencias](#14-buenas-prácticas-y-advertencias)

---

# 1. Presentación de la empresa

**TecnoSoluciones S.L.** es una empresa ficticia creada como caso práctico para aprender diseño y administración de bases de datos relacionales con PostgreSQL.

La empresa desarrolla dos actividades complementarias:

1. **Venta de productos informáticos:** ordenadores, portátiles, monitores, periféricos, componentes, almacenamiento y equipamiento de redes.
2. **Servicios técnicos:** reparación, mantenimiento, instalación, configuración y asistencia informática para clientes particulares y empresas.

La empresa tiene una única sede y una estructura organizativa sencilla. Cuenta con departamentos, empleados, clientes, proveedores y un catálogo de productos. Compra mercancía a proveedores, vende productos mediante pedidos y presta servicios técnicos a sus clientes.

El caso se ha diseñado para que una persona que estudie el proyecto pueda comprender tanto la actividad empresarial como las decisiones de modelado que dan lugar a las tablas y relaciones.

## 1.1. Escenario de ejemplo

Una academia puede comprar ordenadores y monitores, y solicitar además el mantenimiento de sus equipos. La academia puede tener varias personas de contacto: una directora y un responsable informático. Una persona podría trabajar o actuar como contacto para más de un cliente.

La empresa compra productos a distintos proveedores. El precio de adquisición puede cambiar con el tiempo, por lo que es importante conservar el precio que se pagó en cada compra. Del mismo modo, el precio de venta aplicado a un producto en un pedido debe conservarse aunque posteriormente cambie el precio comercial.

Un servicio técnico puede requerir la participación de varios empleados, y un empleado puede participar en distintos servicios.

Estas situaciones justifican las relaciones 1:N y N:M del modelo.

# 2. Objetivos del proyecto

El proyecto persigue los siguientes objetivos didácticos y prácticos:

- Analizar los requisitos de una empresa y convertirlos en un modelo de datos.
- Identificar entidades, atributos y relaciones.
- Diferenciar relaciones 1:1, 1:N y N:M.
- Aplicar las formas normales 1FN, 2FN y 3FN.
- Diseñar claves primarias simples y compuestas.
- Implementar claves foráneas para mantener la integridad referencial.
- Utilizar restricciones `NOT NULL`, `UNIQUE` y `CHECK`.
- Comprender los valores predeterminados (`DEFAULT`).
- Elegir tipos de datos apropiados para identificadores, fechas, importes y cantidades.
- Crear índices y comprender su utilidad.
- Insertar datos respetando las dependencias entre tablas.
- Consultar información de varias tablas mediante `JOIN`.

# 3. Entorno técnico

El proyecto se ha desarrollado en el siguiente entorno:

| Componente | Configuración |
|---|---|
| Sistema anfitrión | Windows 11 |
| Contenedores | Docker Desktop |
| Motor de base de datos | PostgreSQL 18 |
| Contenedor PostgreSQL | `postgres18` |
| Imagen | `postgres:18` |
| Puerto publicado | `5432:5432` |
| Volumen persistente | `postgres18_data` |
| Base de datos | `curso_python` |
| Usuario PostgreSQL | `admin` |
| Cliente gráfico SQL | DBeaver Community |
| Administración web | pgAdmin 4 |
| Contenedor pgAdmin | `pgadmin4` |
| Puerto pgAdmin | `5050:80` |
| URL local de pgAdmin | `http://localhost:5050` |
| Python | 3.14.10 |
| Editor | VSCodium |
| Controlador Python | `psycopg[binary]` |
| Configuración Python | `python-dotenv` |

**No se ha creado un segundo servidor PostgreSQL para TecnoSoluciones.** Se ha reutilizado la instalación existente y se ha creado un esquema independiente dentro de la base `curso_python`.

## 3.1. Arquitectura de conexión

- DBeaver, ejecutado en Windows, se conecta a PostgreSQL mediante `localhost:5432`.
- pgAdmin, al ejecutarse dentro de otro contenedor, se conecta al servidor PostgreSQL mediante `host.docker.internal:5432`.
- PostgreSQL conserva los datos en el volumen Docker `postgres18_data`.

El volumen permite que los datos sobrevivan a la eliminación y recreación del contenedor. No sustituye a una copia de seguridad independiente.

## 3.2. Separación mediante esquemas

La base de datos utilizada es `curso_python`, pero el proyecto se ha aislado en el esquema:

```sql
tecnosoluciones
```

Un esquema es un espacio de nombres dentro de una base de datos. Permite agrupar objetos —tablas, vistas, funciones, etc.— y evitar mezclar las prácticas de distintos proyectos.

La creación realizada fue:

```sql
CREATE SCHEMA IF NOT EXISTS tecnosoluciones;
```

Verificación:

```sql
SELECT schema_name
FROM information_schema.schemata
WHERE schema_name = 'tecnosoluciones';
```

En los scripts se utiliza el nombre cualificado `tecnosoluciones.nombre_tabla`. De este modo no dependemos del `search_path` de la conexión.

# 4. Requisitos y reglas de negocio

El diseño parte de estas reglas:

| Código | Regla de negocio |
|---|---|
| RN-01 | La empresa tiene departamentos y empleados. |
| RN-02 | Cada empleado pertenece a un único departamento. |
| RN-03 | Un departamento puede tener varios empleados. |
| RN-04 | La empresa registra clientes, que pueden ser sociedades o profesionales. |
| RN-05 | El CIF/NIF identifica de forma única a cada cliente. |
| RN-06 | Una persona de contacto puede estar asociada a varios clientes. |
| RN-07 | Un cliente puede tener varios contactos. |
| RN-08 | Un cliente puede tener como máximo un contacto principal. |
| RN-09 | La empresa registra proveedores y sus datos fiscales. |
| RN-10 | Un proveedor puede suministrar muchas compras; cada compra corresponde a un proveedor. |
| RN-11 | Una compra contiene líneas de productos y conserva cantidad y precio de adquisición. |
| RN-12 | Un producto puede pertenecer a varias categorías y una categoría puede clasificar varios productos. |
| RN-13 | Un cliente puede realizar varios pedidos; cada pedido pertenece a un cliente. |
| RN-14 | Un pedido contiene líneas de productos y conserva cantidad y precio de venta aplicado. |
| RN-15 | El mismo producto puede aparecer en varias líneas de un mismo pedido. |
| RN-16 | Un cliente puede solicitar varios servicios técnicos. |
| RN-17 | Un servicio puede tener varios empleados asignados y un empleado puede participar en varios servicios. |
| RN-18 | Los estados, cantidades, precios y fechas deben respetar condiciones de integridad. |

## 4.1. Decisiones de diseño confirmadas

Se acordaron expresamente cuatro decisiones que afectan a la estructura:

1. **Repetición de productos en un pedido:** un producto sí puede aparecer en varias líneas del mismo pedido. Por ello, `detalles_pedido` identifica las líneas mediante `numero_linea`, y no mediante una combinación única de pedido y producto.
2. **Varios empleados por servicio:** la relación se implementa con `servicios_empleados`.
3. **Varias categorías por producto:** la relación se implementa con `productos_categorias`.
4. **Contactos compartidos entre clientes:** la relación se implementa con `clientes_contactos`; el cargo se guarda en la asociación, porque puede variar según el cliente.

Además, se decidió que cada cliente puede tener **como máximo un contacto principal**. Esto se aplica con un índice único parcial.

# 5. Modelo conceptual y relaciones

El modelo contiene entidades principales y entidades asociativas o de detalle.

## 5.1. Relaciones 1:N

| Entidad del lado 1 | Entidad del lado N | Interpretación |
|---|---|---|
| `departamentos` | `empleados` | Un departamento agrupa empleados; cada empleado pertenece a uno. |
| `proveedores` | `compras` | Un proveedor puede suministrar muchas compras. |
| `clientes` | `pedidos` | Un cliente puede realizar muchos pedidos. |
| `clientes` | `servicios` | Un cliente puede solicitar muchos servicios. |

En una relación 1:N, la clave foránea suele colocarse en la tabla del lado N. Por ejemplo, `empleados.id_departamento` referencia a `departamentos.id_departamento`.

## 5.2. Relaciones N:M

| Entidad A | Entidad B | Tabla que resuelve la relación |
|---|---|---|
| Clientes | Contactos | `clientes_contactos` |
| Productos | Categorías | `productos_categorias` |
| Compras | Productos | `detalles_compra` |
| Pedidos | Productos | `detalles_pedido` |
| Servicios | Empleados | `servicios_empleados` |

Una base de datos relacional no representa directamente una relación N:M mediante una única clave foránea. Se crea una tabla asociativa que contiene las claves de las dos entidades relacionadas.

En las tablas de detalle de compras y pedidos, además, se guardan atributos propios de cada línea: cantidad y precio aplicado.

# 6. Normalización

La normalización organiza los datos para reducir redundancias y evitar anomalías al insertar, actualizar o eliminar información.

## 6.1. Primera forma normal (1FN)

Una tabla cumple la idea básica de 1FN cuando cada campo contiene un valor atómico y no se guardan listas o grupos repetidos dentro de una celda.

Ejemplo incorrecto:

| id_pedido | productos |
|---:|---|
| 1 | Ordenador, monitor, teclado |

La columna `productos` contiene varios valores. En el modelo correcto, cada producto se representa en una fila de `detalles_pedido`.

## 6.2. Segunda forma normal (2FN)

La 2FN se refiere a la eliminación de dependencias parciales respecto de claves candidatas compuestas.

Por ejemplo, en una tabla asociativa `clientes_contactos`, el cargo de la persona en una empresa depende de la asociación concreta entre cliente y contacto. Por eso `cargo` se almacena en `clientes_contactos`, no en `contactos`.

En `detalles_pedido`, el nombre del producto no se repite: se obtiene desde `productos` mediante `id_producto`.

## 6.3. Tercera forma normal (3FN)

La 3FN busca evitar dependencias transitivas de atributos no clave respecto de claves candidatas.

Por ejemplo, el nombre del departamento no se almacena en cada empleado. Se guarda una sola vez en `departamentos` y el empleado conserva únicamente `id_departamento`.

De forma semejante, los nombres de categorías se almacenan en `categorias`, y los datos de proveedores se mantienen en `proveedores`.

## 6.4. Precios históricos

Guardar `precio_unitario_compra` en `detalles_compra` y `precio_unitario_venta` en `detalles_pedido` no es una duplicación accidental. Es información histórica del hecho comercial concreto.

El precio actual del catálogo —si en el futuro se añade— no debe cambiar retrospectivamente el precio de una compra o pedido ya realizado.

# 7. Modelo lógico: las 15 tablas

Las tablas se describen según su función y dependencia. La clasificación «principal» o «dependiente» es didáctica: las tablas asociativas y de detalle dependen de otras entidades mediante claves foráneas.

## 7.1. Tablas principales o maestras

### 1. `departamentos`

Catálogo de áreas organizativas de TecnoSoluciones.

| Columna | Función |
|---|---|
| `id_departamento` | PK; identificador del departamento. |
| `nombre` | Nombre obligatorio y único. |
| `descripcion` | Descripción opcional. |

Ejemplos: Administración, Comercial, Informática y Servicio técnico.

### 2. `clientes`

Registra las personas o entidades que compran productos o solicitan servicios.

| Columna | Función |
|---|---|
| `id_cliente` | PK. |
| `razon_social` | Nombre o razón social. |
| `cif_nif` | Identificador fiscal único y obligatorio. |
| `email` | Correo electrónico opcional. |
| `telefono` | Teléfono opcional. |
| `fecha_alta` | Fecha de alta; por defecto, fecha actual. |

Se utiliza una sola tabla para sociedades y profesionales. El proyecto no ha incorporado todavía un atributo que clasifique formalmente el tipo de cliente.

### 3. `contactos`

Almacena personas de contacto, independientemente de los clientes con los que estén relacionadas.

| Columna | Función |
|---|---|
| `id_contacto` | PK. |
| `nombre` | Nombre obligatorio. |
| `apellidos` | Apellidos obligatorios. |
| `email` | Correo opcional. |
| `telefono` | Teléfono opcional. |

No contiene `id_cliente`, porque la relación con clientes es N:M y se resuelve en `clientes_contactos`.

### 4. `proveedores`

Registra las empresas o profesionales que suministran productos.

| Columna | Función |
|---|---|
| `id_proveedor` | PK. |
| `razon_social` | Nombre o razón social obligatoria. |
| `cif` | Identificador fiscal único y obligatorio. |
| `email` | Correo opcional. |
| `telefono` | Teléfono opcional. |
| `direccion` | Dirección opcional. |

### 5. `categorias`

Catálogo de categorías de productos.

| Columna | Función |
|---|---|
| `id_categoria` | PK. |
| `nombre` | Nombre obligatorio y único. |
| `descripcion` | Descripción opcional. |

### 6. `productos`

Catálogo de productos comercializados.

| Columna | Función |
|---|---|
| `id_producto` | PK. |
| `nombre` | Nombre obligatorio. |
| `descripcion` | Descripción opcional. |
| `codigo_referencia` | Código de referencia único y obligatorio. |

No incluye `id_categoria`, porque un producto puede pertenecer a varias categorías.

## 7.2. Tablas dependientes con relación 1:N

### 7. `empleados`

Registra al personal de la empresa.

| Columna | Función |
|---|---|
| `id_empleado` | PK. |
| `nombre` | Nombre obligatorio. |
| `apellidos` | Apellidos obligatorios. |
| `email` | Correo opcional y único cuando tiene valor. |
| `telefono` | Teléfono opcional. |
| `fecha_contratacion` | Fecha de contratación obligatoria. |
| `id_departamento` | FK a `departamentos`; obligatorio. |

Cada empleado pertenece a un departamento.

### 8. `compras`

Cabecera de las compras realizadas a proveedores.

| Columna | Función |
|---|---|
| `id_compra` | PK. |
| `fecha_compra` | Fecha; por defecto, fecha actual. |
| `estado` | Estado de la compra. |
| `id_proveedor` | FK a `proveedores`; obligatorio. |

Los productos y sus cantidades no se almacenan directamente en la cabecera: se registran en `detalles_compra`.

### 9. `pedidos`

Cabecera de los pedidos realizados por clientes.

| Columna | Función |
|---|---|
| `id_pedido` | PK. |
| `fecha_pedido` | Fecha y hora con zona horaria; por defecto, instante actual. |
| `estado` | Estado del pedido. |
| `id_cliente` | FK a `clientes`; obligatorio. |

Las líneas del pedido se registran en `detalles_pedido`.

### 10. `servicios`

Registra los trabajos técnicos solicitados por clientes.

| Columna | Función |
|---|---|
| `id_servicio` | PK. |
| `descripcion` | Descripción obligatoria del trabajo. |
| `fecha_solicitud` | Fecha y hora de solicitud; valor predeterminado actual. |
| `fecha_finalizacion` | Fecha y hora de finalización; puede ser NULL. |
| `estado` | Estado del servicio. |
| `coste` | Coste no negativo; valor inicial 0. |
| `id_cliente` | FK a `clientes`; obligatorio. |

No contiene `id_empleado`: la asignación de varios empleados se realiza en `servicios_empleados`.

## 7.3. Tablas asociativas y de detalle

### 11. `clientes_contactos`

Resuelve la relación N:M entre clientes y contactos.

| Columna | Función |
|---|---|
| `id_cliente` | PK compuesta y FK a `clientes`. |
| `id_contacto` | PK compuesta y FK a `contactos`. |
| `cargo` | Cargo del contacto en ese cliente. |
| `es_principal` | Booleano que indica si es el contacto principal. |

La PK es `(id_cliente, id_contacto)`. El cargo depende de la asociación concreta, no únicamente de la persona.

### 12. `productos_categorias`

Resuelve la relación N:M entre productos y categorías.

| Columna | Función |
|---|---|
| `id_producto` | PK compuesta y FK a `productos`. |
| `id_categoria` | PK compuesta y FK a `categorias`. |

La PK es `(id_producto, id_categoria)`.

### 13. `detalles_compra`

Contiene las líneas de cada compra.

| Columna | Función |
|---|---|
| `id_detalle_compra` | PK artificial autogenerada. |
| `id_compra` | FK a `compras`. |
| `id_producto` | FK a `productos`. |
| `cantidad` | Unidades compradas; debe ser mayor que cero. |
| `precio_unitario_compra` | Precio histórico unitario; no negativo. |

Se aplica `UNIQUE (id_compra, id_producto)`: un producto solo puede aparecer una vez en cada compra. La clave artificial identifica la línea y la restricción única impone la regla de negocio.

### 14. `detalles_pedido`

Contiene las líneas de cada pedido.

| Columna | Función |
|---|---|
| `id_detalle_pedido` | PK artificial autogenerada. |
| `id_pedido` | FK a `pedidos`. |
| `id_producto` | FK a `productos`. |
| `numero_linea` | Número de línea dentro del pedido. |
| `cantidad` | Unidades; debe ser mayor que cero. |
| `precio_unitario_venta` | Precio histórico unitario; no negativo. |

Se aplica `UNIQUE (id_pedido, numero_linea)`, no `UNIQUE (id_pedido, id_producto)`. Así el mismo producto puede aparecer varias veces en un pedido, siempre que tenga números de línea distintos.

### 15. `servicios_empleados`

Resuelve la relación N:M entre servicios y empleados.

| Columna | Función |
|---|---|
| `id_servicio` | PK compuesta y FK a `servicios`. |
| `id_empleado` | PK compuesta y FK a `empleados`. |
| `funcion` | Función desempeñada por el empleado en ese servicio. |

La PK es `(id_servicio, id_empleado)`.

# 8. Modelo físico en PostgreSQL

Este apartado contiene el código fuente SQL que construye las 15 tablas. Está organizado en el orden de dependencias: primero las tablas principales, después las dependientes y finalmente las asociativas y de detalle.

> Ejecutar en la base `curso_python`. El script utiliza `CREATE TABLE` sin `IF NOT EXISTS` para que un error de nombres o una ejecución duplicada no pase inadvertido. Si las tablas ya existen, no hay que volver a ejecutar este bloque.

## 8.1. Crear el esquema

```sql
CREATE SCHEMA IF NOT EXISTS tecnosoluciones;
```

## 8.2. Tablas principales

```sql
CREATE TABLE tecnosoluciones.departamentos (
    id_departamento INTEGER GENERATED ALWAYS AS IDENTITY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,

    CONSTRAINT pk_departamentos
        PRIMARY KEY (id_departamento),

    CONSTRAINT uq_departamentos_nombre
        UNIQUE (nombre)
);

CREATE TABLE tecnosoluciones.clientes (
    id_cliente INTEGER GENERATED ALWAYS AS IDENTITY,
    razon_social VARCHAR(150) NOT NULL,
    cif_nif VARCHAR(20) NOT NULL,
    email VARCHAR(254),
    telefono VARCHAR(30),
    fecha_alta DATE NOT NULL DEFAULT CURRENT_DATE,

    CONSTRAINT pk_clientes
        PRIMARY KEY (id_cliente),

    CONSTRAINT uq_clientes_cif_nif
        UNIQUE (cif_nif)
);

CREATE TABLE tecnosoluciones.contactos (
    id_contacto INTEGER GENERATED ALWAYS AS IDENTITY,
    nombre VARCHAR(100) NOT NULL,
    apellidos VARCHAR(150) NOT NULL,
    email VARCHAR(254),
    telefono VARCHAR(30),

    CONSTRAINT pk_contactos
        PRIMARY KEY (id_contacto)
);

CREATE TABLE tecnosoluciones.proveedores (
    id_proveedor INTEGER GENERATED ALWAYS AS IDENTITY,
    razon_social VARCHAR(150) NOT NULL,
    cif VARCHAR(20) NOT NULL,
    email VARCHAR(254),
    telefono VARCHAR(30),
    direccion TEXT,

    CONSTRAINT pk_proveedores
        PRIMARY KEY (id_proveedor),

    CONSTRAINT uq_proveedores_cif
        UNIQUE (cif)
);

CREATE TABLE tecnosoluciones.categorias (
    id_categoria INTEGER GENERATED ALWAYS AS IDENTITY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,

    CONSTRAINT pk_categorias
        PRIMARY KEY (id_categoria),

    CONSTRAINT uq_categorias_nombre
        UNIQUE (nombre)
);

CREATE TABLE tecnosoluciones.productos (
    id_producto INTEGER GENERATED ALWAYS AS IDENTITY,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT,
    codigo_referencia VARCHAR(50) NOT NULL,

    CONSTRAINT pk_productos
        PRIMARY KEY (id_producto),

    CONSTRAINT uq_productos_codigo_referencia
        UNIQUE (codigo_referencia)
);
```

## 8.3. Tablas dependientes

```sql
CREATE TABLE tecnosoluciones.empleados (
    id_empleado INTEGER GENERATED ALWAYS AS IDENTITY,
    nombre VARCHAR(100) NOT NULL,
    apellidos VARCHAR(150) NOT NULL,
    email VARCHAR(254),
    telefono VARCHAR(30),
    fecha_contratacion DATE NOT NULL,
    id_departamento INTEGER NOT NULL,

    CONSTRAINT pk_empleados
        PRIMARY KEY (id_empleado),

    CONSTRAINT uq_empleados_email
        UNIQUE (email),

    CONSTRAINT fk_empleados_departamentos
        FOREIGN KEY (id_departamento)
        REFERENCES tecnosoluciones.departamentos (id_departamento)
);

CREATE TABLE tecnosoluciones.compras (
    id_compra INTEGER GENERATED ALWAYS AS IDENTITY,
    fecha_compra DATE NOT NULL DEFAULT CURRENT_DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    id_proveedor INTEGER NOT NULL,

    CONSTRAINT pk_compras
        PRIMARY KEY (id_compra),

    CONSTRAINT fk_compras_proveedores
        FOREIGN KEY (id_proveedor)
        REFERENCES tecnosoluciones.proveedores (id_proveedor),

    CONSTRAINT ck_compras_estado
        CHECK (estado IN ('pendiente', 'recibida', 'cancelada'))
);

CREATE TABLE tecnosoluciones.pedidos (
    id_pedido INTEGER GENERATED ALWAYS AS IDENTITY,
    fecha_pedido TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    id_cliente INTEGER NOT NULL,

    CONSTRAINT pk_pedidos
        PRIMARY KEY (id_pedido),

    CONSTRAINT fk_pedidos_clientes
        FOREIGN KEY (id_cliente)
        REFERENCES tecnosoluciones.clientes (id_cliente),

    CONSTRAINT ck_pedidos_estado
        CHECK (
            estado IN (
                'pendiente',
                'confirmado',
                'enviado',
                'entregado',
                'cancelado'
            )
        )
);

CREATE TABLE tecnosoluciones.servicios (
    id_servicio INTEGER GENERATED ALWAYS AS IDENTITY,
    descripcion TEXT NOT NULL,
    fecha_solicitud TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_finalizacion TIMESTAMPTZ,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    coste NUMERIC(12,2) NOT NULL DEFAULT 0,
    id_cliente INTEGER NOT NULL,

    CONSTRAINT pk_servicios
        PRIMARY KEY (id_servicio),

    CONSTRAINT fk_servicios_clientes
        FOREIGN KEY (id_cliente)
        REFERENCES tecnosoluciones.clientes (id_cliente),

    CONSTRAINT ck_servicios_estado
        CHECK (
            estado IN (
                'pendiente',
                'en_curso',
                'finalizado',
                'cancelado'
            )
        ),

    CONSTRAINT ck_servicios_coste
        CHECK (coste >= 0),

    CONSTRAINT ck_servicios_fechas
        CHECK (
            fecha_finalizacion IS NULL
            OR fecha_finalizacion >= fecha_solicitud
        )
);
```

## 8.4. Tablas asociativas y de detalle

```sql
CREATE TABLE tecnosoluciones.clientes_contactos (
    id_cliente INTEGER NOT NULL,
    id_contacto INTEGER NOT NULL,
    cargo VARCHAR(100),
    es_principal BOOLEAN NOT NULL DEFAULT FALSE,

    CONSTRAINT pk_clientes_contactos
        PRIMARY KEY (id_cliente, id_contacto),

    CONSTRAINT fk_clientes_contactos_clientes
        FOREIGN KEY (id_cliente)
        REFERENCES tecnosoluciones.clientes (id_cliente)
        ON DELETE CASCADE,

    CONSTRAINT fk_clientes_contactos_contactos
        FOREIGN KEY (id_contacto)
        REFERENCES tecnosoluciones.contactos (id_contacto)
        ON DELETE CASCADE
);

CREATE TABLE tecnosoluciones.productos_categorias (
    id_producto INTEGER NOT NULL,
    id_categoria INTEGER NOT NULL,

    CONSTRAINT pk_productos_categorias
        PRIMARY KEY (id_producto, id_categoria),

    CONSTRAINT fk_productos_categorias_productos
        FOREIGN KEY (id_producto)
        REFERENCES tecnosoluciones.productos (id_producto)
        ON DELETE CASCADE,

    CONSTRAINT fk_productos_categorias_categorias
        FOREIGN KEY (id_categoria)
        REFERENCES tecnosoluciones.categorias (id_categoria)
        ON DELETE CASCADE
);

CREATE TABLE tecnosoluciones.detalles_compra (
    id_detalle_compra INTEGER GENERATED ALWAYS AS IDENTITY,
    id_compra INTEGER NOT NULL,
    id_producto INTEGER NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario_compra NUMERIC(12,2) NOT NULL,

    CONSTRAINT pk_detalles_compra
        PRIMARY KEY (id_detalle_compra),

    CONSTRAINT fk_detalles_compra_compras
        FOREIGN KEY (id_compra)
        REFERENCES tecnosoluciones.compras (id_compra),

    CONSTRAINT fk_detalles_compra_productos
        FOREIGN KEY (id_producto)
        REFERENCES tecnosoluciones.productos (id_producto),

    CONSTRAINT uq_detalles_compra_producto
        UNIQUE (id_compra, id_producto),

    CONSTRAINT ck_detalles_compra_cantidad
        CHECK (cantidad > 0),

    CONSTRAINT ck_detalles_compra_precio
        CHECK (precio_unitario_compra >= 0)
);

CREATE TABLE tecnosoluciones.detalles_pedido (
    id_detalle_pedido INTEGER GENERATED ALWAYS AS IDENTITY,
    id_pedido INTEGER NOT NULL,
    id_producto INTEGER NOT NULL,
    numero_linea INTEGER NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario_venta NUMERIC(12,2) NOT NULL,

    CONSTRAINT pk_detalles_pedido
        PRIMARY KEY (id_detalle_pedido),

    CONSTRAINT fk_detalles_pedido_pedidos
        FOREIGN KEY (id_pedido)
        REFERENCES tecnosoluciones.pedidos (id_pedido),

    CONSTRAINT fk_detalles_pedido_productos
        FOREIGN KEY (id_producto)
        REFERENCES tecnosoluciones.productos (id_producto),

    CONSTRAINT uq_detalles_pedido_numero_linea
        UNIQUE (id_pedido, numero_linea),

    CONSTRAINT ck_detalles_pedido_numero_linea
        CHECK (numero_linea > 0),

    CONSTRAINT ck_detalles_pedido_cantidad
        CHECK (cantidad > 0),

    CONSTRAINT ck_detalles_pedido_precio
        CHECK (precio_unitario_venta >= 0)
);

CREATE TABLE tecnosoluciones.servicios_empleados (
    id_servicio INTEGER NOT NULL,
    id_empleado INTEGER NOT NULL,
    funcion VARCHAR(100),

    CONSTRAINT pk_servicios_empleados
        PRIMARY KEY (id_servicio, id_empleado),

    CONSTRAINT fk_servicios_empleados_servicios
        FOREIGN KEY (id_servicio)
        REFERENCES tecnosoluciones.servicios (id_servicio)
        ON DELETE CASCADE,

    CONSTRAINT fk_servicios_empleados_empleados
        FOREIGN KEY (id_empleado)
        REFERENCES tecnosoluciones.empleados (id_empleado)
        ON DELETE CASCADE
);
```

# 9. Restricciones e índices

## 9.1. Tipos de restricciones utilizados

| Restricción | Finalidad | Ejemplo en el proyecto |
|---|---|---|
| `PRIMARY KEY` | Identifica de forma única una fila. | `pk_clientes`. |
| `FOREIGN KEY` | Exige que el registro relacionado exista. | `fk_pedidos_clientes`. |
| `NOT NULL` | Obliga a proporcionar un valor. | `clientes.razon_social`. |
| `UNIQUE` | Impide valores duplicados. | `clientes.cif_nif`. |
| `CHECK` | Valida una condición. | `cantidad > 0`. |
| `DEFAULT` | Asigna un valor si no se proporciona otro. | `fecha_alta DEFAULT CURRENT_DATE`. |

## 9.2. Índices para claves foráneas

PostgreSQL crea índices automáticamente para claves primarias y restricciones `UNIQUE`, pero no crea automáticamente un índice para cada clave foránea.

Se añadieron nueve índices:

```sql
CREATE INDEX idx_empleados_departamento
    ON tecnosoluciones.empleados (id_departamento);

CREATE INDEX idx_compras_proveedor
    ON tecnosoluciones.compras (id_proveedor);

CREATE INDEX idx_pedidos_cliente
    ON tecnosoluciones.pedidos (id_cliente);

CREATE INDEX idx_servicios_cliente
    ON tecnosoluciones.servicios (id_cliente);

CREATE INDEX idx_clientes_contactos_contacto
    ON tecnosoluciones.clientes_contactos (id_contacto);

CREATE INDEX idx_productos_categorias_categoria
    ON tecnosoluciones.productos_categorias (id_categoria);

CREATE INDEX idx_detalles_compra_producto
    ON tecnosoluciones.detalles_compra (id_producto);

CREATE INDEX idx_detalles_pedido_producto
    ON tecnosoluciones.detalles_pedido (id_producto);

CREATE INDEX idx_servicios_empleados_empleado
    ON tecnosoluciones.servicios_empleados (id_empleado);
```

En las tablas puente con clave primaria `(A, B)`, el índice compuesto suele ser útil para búsquedas que empiezan por `A`, pero no necesariamente para búsquedas que filtran solo por `B`. Por eso se indexaron las columnas inversas.

Los índices aceleran determinadas búsquedas, uniones y comprobaciones de referencias, pero consumen espacio y añaden trabajo a las operaciones de escritura. Deben justificarse por las consultas y el volumen de datos esperados.

## 9.3. Un solo contacto principal por cliente

Se creó este índice único parcial:

```sql
CREATE UNIQUE INDEX uq_cliente_contacto_principal
ON tecnosoluciones.clientes_contactos (id_cliente)
WHERE es_principal = TRUE;
```

Un índice parcial contiene únicamente las filas que cumplen su condición. En este caso, solo considera las asociaciones marcadas como principales.

Consecuencias:

- Un cliente puede tener muchos contactos.
- Un cliente puede tener como máximo uno con `es_principal = TRUE`.
- La misma persona puede ser contacto principal de varios clientes.
- Un cliente puede no tener todavía un contacto principal.

Esta regla no exige que todos los clientes tengan obligatoriamente un contacto principal; únicamente impide que tengan más de uno.

## 9.4. Acciones `ON DELETE`

Se utilizó `ON DELETE CASCADE` en las tablas que representan asociaciones:

- `clientes_contactos`
- `productos_categorias`
- `servicios_empleados`

Al eliminar una entidad principal, se eliminan sus asociaciones dependientes. No se elimina la entidad del otro extremo de la relación.

En `detalles_compra` y `detalles_pedido` no se configuró cascada. Así, PostgreSQL impide eliminar una compra o pedido que tenga líneas asociadas, evitando borrar accidentalmente su detalle histórico.

# 10. Diagrama entidad-relación

El siguiente código Mermaid representa las relaciones del modelo:

```mermaid
erDiagram
    DEPARTAMENTOS ||--o{ EMPLEADOS : contiene

    CLIENTES ||--o{ CLIENTES_CONTACTOS : relaciona
    CONTACTOS ||--o{ CLIENTES_CONTACTOS : participa

    CATEGORIAS ||--o{ PRODUCTOS_CATEGORIAS : clasifica
    PRODUCTOS ||--o{ PRODUCTOS_CATEGORIAS : pertenece

    PROVEEDORES ||--o{ COMPRAS : suministra
    COMPRAS ||--|{ DETALLES_COMPRA : contiene
    PRODUCTOS ||--o{ DETALLES_COMPRA : aparece

    CLIENTES ||--o{ PEDIDOS : realiza
    PEDIDOS ||--|{ DETALLES_PEDIDO : contiene
    PRODUCTOS ||--o{ DETALLES_PEDIDO : aparece

    CLIENTES ||--o{ SERVICIOS : solicita
    SERVICIOS ||--|{ SERVICIOS_EMPLEADOS : asigna
    EMPLEADOS ||--o{ SERVICIOS_EMPLEADOS : participa
```

El diagrama se puede visualizar en DBeaver a partir de las tablas existentes:

1. Abrir la conexión de `curso_python`.
2. Desplegar `Schemas` → `tecnosoluciones` → `Tables`.
3. Seleccionar las tablas.
4. Abrir la opción contextual **View Diagram** o **ER Diagram** (el nombre puede variar según la versión).

DBeaver obtiene las relaciones de las claves foráneas implementadas en PostgreSQL.

# 11. Carga inicial de datos de prueba

Se insertó una primera tanda de datos ficticios en nueve tablas. Se hizo respetando el orden de dependencias: primero las entidades principales y después las asociaciones.

> **Advertencia:** este bloque de inserción se ejecutó sobre tablas vacías. No debe repetirse sin limpiar o reconstruir los datos, porque existen restricciones de unicidad y claves compuestas.

## 11.1. Departamentos

```sql
INSERT INTO tecnosoluciones.departamentos
    (nombre, descripcion)
VALUES
    ('Administración', 'Gestión administrativa y financiera'),
    ('Comercial', 'Ventas y atención comercial'),
    ('Informática', 'Gestión de sistemas y tecnología'),
    ('Servicio técnico', 'Reparación y mantenimiento de equipos');
```

## 11.2. Clientes

```sql
INSERT INTO tecnosoluciones.clientes
    (razon_social, cif_nif, email, telefono)
VALUES
    ('Academia Horizonte S.L.', 'B12345671',
     'contacto@horizonte.example', '952100101'),

    ('Diseño Creativo Málaga S.L.', 'B23456782',
     'administracion@disenocreativo.example', '952100102'),

    ('Consultoría Digital Sur S.L.', 'B34567893',
     'info@digitalsur.example', '952100103'),

    ('Carlos Fernández Ruiz', '12345678Z',
     'carlos.fernandez@example', '600100104'),

    ('Clínica Salud Integral S.L.', 'B45678904',
     'contacto@saludintegral.example', '952100105');
```

## 11.3. Contactos

```sql
INSERT INTO tecnosoluciones.contactos
    (nombre, apellidos, email, telefono)
VALUES
    ('Ana', 'Martínez López',
     'ana.martinez@example', '600200101'),

    ('Javier', 'Gómez Pérez',
     'javier.gomez@example', '600200102'),

    ('Lucía', 'Romero Díaz',
     'lucia.romero@example', '600200103'),

    ('Marcos', 'Sánchez Ruiz',
     'marcos.sanchez@example', '600200104'),

    ('Elena', 'Torres García',
     'elena.torres@example', '600200105'),

    ('Pablo', 'Moreno Castro',
     'pablo.moreno@example', '600200106');
```

## 11.4. Proveedores

```sql
INSERT INTO tecnosoluciones.proveedores
    (razon_social, cif, email, telefono, direccion)
VALUES
    ('Distribuciones Informáticas del Sur S.L.', 'B56789015',
     'ventas@distribuciones.example', '952300101',
     'Málaga, España'),

    ('Hardware Global S.A.', 'A67890126',
     'pedidos@hardwareglobal.example', '952300102',
     'Málaga, España'),

    ('Periféricos y Redes S.L.', 'B78901237',
     'comercial@perifericos.example', '952300103',
     'Marbella, Málaga, España'),

    ('Componentes Tecnológicos S.L.', 'B89012348',
     'ventas@componentes.example', '952300104',
     'Fuengirola, Málaga, España');
```

## 11.5. Categorías

```sql
INSERT INTO tecnosoluciones.categorias
    (nombre, descripcion)
VALUES
    ('Ordenadores', 'Equipos informáticos completos'),
    ('Componentes', 'Componentes internos de equipos'),
    ('Periféricos', 'Dispositivos externos'),
    ('Almacenamiento', 'Discos y unidades de almacenamiento'),
    ('Redes', 'Equipamiento de conectividad y redes');
```

## 11.6. Productos

```sql
INSERT INTO tecnosoluciones.productos
    (nombre, descripcion, codigo_referencia)
VALUES
    ('Ordenador sobremesa Pro',
     'Equipo de sobremesa para uso profesional',
     'ORD-001'),

    ('Portátil Business 15',
     'Portátil de 15 pulgadas para empresas',
     'POR-001'),

    ('Monitor LED 27',
     'Monitor de 27 pulgadas',
     'MON-001'),

    ('Teclado mecánico',
     'Teclado mecánico USB',
     'TEC-001'),

    ('Ratón inalámbrico',
     'Ratón óptico inalámbrico',
     'RAT-001'),

    ('SSD NVMe 1 TB',
     'Unidad de almacenamiento SSD NVMe',
     'SSD-001'),

    ('Router empresarial',
     'Router para pequeñas redes empresariales',
     'ROU-001'),

    ('Memoria RAM 16 GB',
     'Módulo de memoria RAM de 16 GB',
     'RAM-001');
```

## 11.7. Empleados

Los departamentos se insertaron primero. En esta carga inicial, sus identificadores generados fueron del 1 al 4.

```sql
INSERT INTO tecnosoluciones.empleados
    (nombre, apellidos, email, telefono,
     fecha_contratacion, id_departamento)
VALUES
    ('Laura', 'Jiménez Ortega',
     'laura.jimenez@tecnosoluciones.example',
     '600400101', '2023-02-15', 1),

    ('David', 'Pérez Molina',
     'david.perez@tecnosoluciones.example',
     '600400102', '2022-06-10', 2),

    ('Marta', 'Ruiz Navarro',
     'marta.ruiz@tecnosoluciones.example',
     '600400103', '2024-01-08', 3),

    ('Sergio', 'López Martín',
     'sergio.lopez@tecnosoluciones.example',
     '600400104', '2021-09-20', 4),

    ('Paula', 'Castro Díaz',
     'paula.castro@tecnosoluciones.example',
     '600400105', '2023-11-06', 4),

    ('Álvaro', 'Moreno Gil',
     'alvaro.moreno@tecnosoluciones.example',
     '600400106', '2025-03-17', 3),

    ('Nuria', 'Sánchez León',
     'nuria.sanchez@tecnosoluciones.example',
     '600400107', '2024-05-13', 2);
```

## 11.8. Asociaciones de clientes y contactos

En la carga inicial, los clientes recibieron identificadores del 1 al 5 y los contactos del 1 al 6.

```sql
INSERT INTO tecnosoluciones.clientes_contactos
    (id_cliente, id_contacto, cargo, es_principal)
VALUES
    (1, 1, 'Directora de la academia', TRUE),
    (1, 2, 'Responsable de informática', FALSE),
    (2, 1, 'Directora general', TRUE),
    (2, 3, 'Responsable de diseño', FALSE),
    (3, 4, 'Director de operaciones', TRUE),
    (4, 5, 'Cliente particular', TRUE),
    (5, 6, 'Responsable de administración', TRUE);
```

Ana Martínez (contacto 1) está asociada a dos clientes y es la persona de contacto principal de ambos. Esto demuestra que un contacto puede ser principal para más de un cliente, sin incumplir la regla de un único contacto principal por cliente.

## 11.9. Asociaciones de productos y categorías

En la carga inicial, los productos recibieron identificadores del 1 al 8 y las categorías del 1 al 5.

```sql
INSERT INTO tecnosoluciones.productos_categorias
    (id_producto, id_categoria)
VALUES
    (1, 1),
    (1, 2),
    (2, 1),
    (2, 2),
    (3, 3),
    (4, 3),
    (5, 3),
    (6, 2),
    (6, 4),
    (7, 5),
    (8, 2);
```

El producto 1 pertenece a dos categorías, y el SSD NVMe también pertenece a dos. La relación N:M está representada mediante filas independientes.

## 11.10. Recuento de los datos insertados

El resultado verificado fue:

| Tabla | Registros |
|---|---:|
| `departamentos` | 4 |
| `clientes` | 5 |
| `contactos` | 6 |
| `proveedores` | 4 |
| `categorias` | 5 |
| `productos` | 8 |
| `empleados` | 7 |
| `clientes_contactos` | 7 |
| `productos_categorias` | 11 |
| **Total** | **57** |

Las otras seis tablas (`compras`, `detalles_compra`, `pedidos`, `detalles_pedido`, `servicios` y `servicios_empleados`) están creadas, pero todavía no se han poblado.

# 12. Consultas de verificación y aprendizaje

## 12.1. Listar las 15 tablas del esquema

```sql
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'tecnosoluciones'
  AND table_type = 'BASE TABLE'
ORDER BY table_name;
```

## 12.2. Contar las tablas

```sql
SELECT COUNT(*) AS total_tablas
FROM information_schema.tables
WHERE table_schema = 'tecnosoluciones'
  AND table_type = 'BASE TABLE';
```

Resultado esperado: `15`.

## 12.3. Revisar claves primarias y foráneas

```sql
SELECT
    tc.table_name AS tabla,
    tc.constraint_name AS restriccion,
    tc.constraint_type AS tipo
FROM information_schema.table_constraints AS tc
WHERE tc.constraint_schema = 'tecnosoluciones'
  AND tc.constraint_type IN ('PRIMARY KEY', 'FOREIGN KEY')
ORDER BY tc.table_name, tc.constraint_type, tc.constraint_name;
```

En la auditoría se comprobaron 15 claves primarias y 14 claves foráneas.

## 12.4. Consultar las relaciones de claves foráneas

```sql
SELECT
    tc.table_name,
    kcu.column_name,
    ccu.table_name AS tabla_referenciada,
    ccu.column_name AS columna_referenciada,
    tc.constraint_name
FROM information_schema.table_constraints AS tc
JOIN information_schema.key_column_usage AS kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.constraint_schema = kcu.constraint_schema
JOIN information_schema.constraint_column_usage AS ccu
    ON ccu.constraint_name = tc.constraint_name
    AND ccu.constraint_schema = tc.constraint_schema
WHERE tc.constraint_type = 'FOREIGN KEY'
  AND tc.constraint_schema = 'tecnosoluciones'
ORDER BY tc.table_name;
```

## 12.5. Revisar restricciones `UNIQUE` y `CHECK`

```sql
SELECT
    tc.table_name AS tabla,
    tc.constraint_name AS restriccion,
    tc.constraint_type AS tipo
FROM information_schema.table_constraints AS tc
WHERE tc.constraint_schema = 'tecnosoluciones'
  AND tc.constraint_type IN ('UNIQUE', 'CHECK')
ORDER BY tc.table_name, tc.constraint_type, tc.constraint_name;
```

El índice único parcial de contacto principal se consulta en el catálogo de índices, no como una restricción `UNIQUE` convencional de `information_schema`.

## 12.6. Revisar los nueve índices adicionales

```sql
SELECT
    tablename AS tabla,
    indexname AS indice,
    indexdef AS definicion
FROM pg_indexes
WHERE schemaname = 'tecnosoluciones'
  AND indexname LIKE 'idx_%'
ORDER BY tablename, indexname;
```

## 12.7. Consultar el contenido de cada tabla

Ejemplos:

```sql
SELECT * FROM tecnosoluciones.clientes;
SELECT * FROM tecnosoluciones.contactos;
SELECT * FROM tecnosoluciones.productos;
SELECT * FROM tecnosoluciones.empleados;
```

## 12.8. JOIN: clientes y contactos

```sql
SELECT
    cl.razon_social AS cliente,
    co.nombre || ' ' || co.apellidos AS contacto,
    cc.cargo,
    cc.es_principal
FROM tecnosoluciones.clientes AS cl
INNER JOIN tecnosoluciones.clientes_contactos AS cc
    ON cl.id_cliente = cc.id_cliente
INNER JOIN tecnosoluciones.contactos AS co
    ON cc.id_contacto = co.id_contacto
ORDER BY cl.id_cliente, cc.es_principal DESC;
```

Esta consulta combina tres tablas:

1. `clientes`: aporta los datos del cliente.
2. `clientes_contactos`: contiene la asociación y el cargo.
3. `contactos`: aporta el nombre y apellidos de la persona.

`INNER JOIN` devuelve las filas que tienen correspondencia en las tablas relacionadas.

## 12.9. JOIN: productos y categorías

```sql
SELECT
    p.codigo_referencia,
    p.nombre AS producto,
    c.nombre AS categoria
FROM tecnosoluciones.productos AS p
INNER JOIN tecnosoluciones.productos_categorias AS pc
    ON p.id_producto = pc.id_producto
INNER JOIN tecnosoluciones.categorias AS c
    ON pc.id_categoria = c.id_categoria
ORDER BY p.id_producto, c.id_categoria;
```

Esta consulta demuestra cómo recuperar una relación N:M mediante dos `JOIN`.

# 13. Estado actual y próximos pasos

## 13.1. Completado

- [x] Entorno PostgreSQL 18 en Docker Desktop preparado y probado.
- [x] Base `curso_python` reutilizada.
- [x] Esquema `tecnosoluciones` creado.
- [x] Modelo conceptual y reglas de negocio definidos.
- [x] Decisiones sobre las cuatro relaciones N:M confirmadas.
- [x] Normalización analizada.
- [x] Las 15 tablas creadas.
- [x] 15 claves primarias comprobadas.
- [x] 14 claves foráneas comprobadas.
- [x] Restricciones `UNIQUE` y `CHECK` incorporadas.
- [x] Nueve índices adicionales creados y comprobados.
- [x] Índice único parcial para un contacto principal como máximo por cliente.
- [x] Diagrama ER generado en DBeaver.
- [x] Primera tanda de 57 registros insertada y verificada.
- [x] Consultas `JOIN` de clientes-contactos y productos-categorías ejecutadas.

## 13.2. Pendiente

La siguiente etapa natural es poblar las seis tablas que aún no contienen datos:

1. `compras`
2. `detalles_compra`
3. `pedidos`
4. `detalles_pedido`
5. `servicios`
6. `servicios_empleados`

Después se pueden desarrollar ejercicios y consultas para:

- Obtener el historial de compras de cada proveedor.
- Calcular el importe de cada compra.
- Consultar los pedidos de cada cliente.
- Calcular el importe de cada pedido.
- Identificar productos más vendidos.
- Consultar el historial de servicios de un cliente.
- Ver qué empleados participaron en cada servicio.
- Calcular ventas por periodo.
- Comparar compras y ventas.
- Practicar `GROUP BY`, `HAVING`, subconsultas, vistas y funciones agregadas.
- Conectar el proyecto con Python mediante Psycopg.

## 13.3. Mejoras futuras posibles

El diseño actual es un modelo didáctico funcional, no un ERP completo. Algunas mejoras que podrían estudiarse más adelante:

- Añadir direcciones de facturación y envío de clientes.
- Separar datos fiscales y datos de contacto si los requisitos crecen.
- Añadir precios de catálogo o listas de precios con vigencia.
- Registrar pagos, facturas y devoluciones.
- Añadir movimientos de inventario y existencias.
- Añadir garantías y números de serie.
- Definir un catálogo de tipos de servicio.
- Añadir historial de cambios de estado.
- Añadir usuarios, roles y permisos.
- Incorporar auditoría y copias de seguridad.
- Estudiar si los estados deben gestionarse mediante tablas catálogo o tipos enumerados.

# 14. Buenas prácticas y advertencias

1. **No publicar credenciales.** Las contraseñas de PostgreSQL, pgAdmin y cualquier archivo `.env` son privadas. No deben incluirse en este documento ni subirse a GitHub.
2. **No eliminar el volumen de PostgreSQL por error.** El volumen `postgres18_data` conserva los datos del servidor.
3. **Hacer copias de seguridad.** Un volumen Docker no equivale a una copia de seguridad.
4. **Ejecutar scripts en la base correcta.** Las instrucciones de este proyecto están pensadas para `curso_python`, esquema `tecnosoluciones`.
5. **No repetir la carga inicial sin planificarlo.** Los identificadores y restricciones únicas pueden provocar errores si se ejecutan los `INSERT` otra vez.
6. **No asumir que los ID siempre serán consecutivos.** Las columnas `IDENTITY` generan identificadores, pero las secuencias pueden dejar huecos después de errores o eliminaciones. Los ID del 1 al 8 utilizados en la primera carga corresponden al estado inicial verificado, no a una garantía general.
7. **Usar transacciones para operaciones relacionadas.** Cuando se creen compras con sus líneas o pedidos con sus detalles, conviene agrupar las operaciones en una transacción para evitar cabeceras sin detalles si ocurre un error.
8. **Revisar el borrado en producción.** Las reglas `CASCADE` se han utilizado solo en ciertas tablas asociativas. Las decisiones de borrado deben revisarse según las necesidades legales y de conservación de históricos.

---

## Resumen ejecutivo

TecnoSoluciones S.L. es un caso práctico de una empresa que combina venta de productos informáticos y prestación de servicios técnicos. Su base de datos se implementa en PostgreSQL 18, dentro del esquema `tecnosoluciones` de la base `curso_python`.

El modelo consta de **15 tablas**: seis tablas maestras, cuatro tablas dependientes de cabeceras o relaciones 1:N y cinco tablas asociativas o de detalle. Implementa relaciones 1:N y N:M, claves primarias simples y compuestas, claves foráneas, restricciones de integridad e índices.

La estructura está creada y verificada. Se han cargado **57 registros de prueba en nueve tablas**. Las tablas de compras, pedidos y servicios están preparadas para la siguiente etapa de prácticas.

El proyecto sirve como base para aprender SQL relacional con un escenario empresarial coherente y, posteriormente, conectar PostgreSQL con Python.
