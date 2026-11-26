# Ejercicio: Procesar JSON desde PHP + PostgreSQL con Docker

> Documentación del proceso de diseño, implementación y verificación
> del ejercicio de consumo de JSON del curso, adaptado del artículo
> original (MySQL) a PostgreSQL 18, y ejecutado íntegramente con Docker
> Compose en Windows 11.

---

## 1. Contexto y origen

Este ejercicio integra tres fuentes del curso:

- **Artículo** *"Procesar archivos con formato JSON en Python (módulo json)"*:
  describe la deserialización de JSON con `json.loads()` y propone un
  ejercicio con un servicio PHP que devuelve datos de una base de datos
  en formato JSON.
- **README del curso**: define la estructura del proyecto
  (`src/ejercicios_con_docker/`) y los módulos disponibles.
- **Guía** *"Entorno de desarrollo Python + PostgreSQL con Docker en
  Windows 11"*: documenta la configuración previa del entorno (Docker
  Desktop, PostgreSQL 18, pgAdmin 4, Python + VSCodium).

El artículo original usaba **MySQL** y un servidor web ya instalado en
el host. En este proyecto se ha adaptado a **PostgreSQL 18**, reutilizando
la arquitectura y las buenas prácticas ya documentadas en la guía.

---

## 2. Objetivo

Reproducir con Docker el flujo completo del artículo:

1. **Base de datos** con una tabla de artículos (esquema + datos iniciales).
2. **Servicio web** en PHP que consulta la base de datos y devuelve JSON.
3. **Cliente** en Python que consume ese JSON y lo transforma en
   estructuras Python.
4. **Variantes con interfaz gráfica** (`tkinter`) de los ejercicios del
   curso (navegación de artículos y serialización/deserialización).
5. Todo orquestado con `docker compose`, con credenciales en `.env`,
   volumen persistente y healthcheck.

---

## 3. Arquitectura

```
┌──────────────────────────────────────────────┐
│  Windows 11 (host)                           │
│                                              │
│  localhost:8080  ──────────────┐             │
│                                ▼             │
│  ┌────────────────────────────────────────┐  │
│  │ Red interna de Docker Compose          │  │
│  │                                        │  │
│  │  ┌───────────────┐    ┌─────────────┐  │  │
│  │  │ json_web      │    │ json_db     │  │  │
│  │  │ PHP+Apache    │───▶│ PostgreSQL  │  │  │
│  │  │ :80           │    │ :5432       │  │  │
│  │  └───────────────┘    └──────┬──────┘  │  │
│  │        ▲                     │         │  │
│  │        │ DB_HOST=db          ▼         │  │
│  │        │              volumen json_data│  │
│  └────────┼─────────────────────────────  │  │
│           │                                  │
│       (PHP lee getenv)                      │
└──────────────────────────────────────────────┘
```

**Decisiones de diseño:**

- **PostgreSQL en lugar de MySQL**: se reutiliza la imagen `postgres:18`
  ya utilizada en la guía y el driver `pdo_pgsql`.
- **Red interna aislada**: el puerto 5432 **no se publica al host**; solo
  el servicio `web` (puerto 8080) es accesible desde Windows.
- **Credenciales en `.env`**: nunca hardcodeadas en el código ni en el YAML.
- **Healthcheck + `depends_on`**: `web` no arranca hasta que `db` esté
  realmente listo (no solo "creado").
- **Volumen nombrado** para PostgreSQL: los datos persisten entre
  reinicios y recreaciones del contenedor.

---

## 4. Estructura del proyecto

```
src/ejercicios_con_docker/python-json-docker/
├── Dockerfile
├── docker-compose.yml
├── .env                    (no versionado)
├── .gitignore
├── consumir_json.py        (versión consola)
├── ejercicio342_ui.py      (versión UI: navegar artículos)
├── ejercicio345_ui.py      (versión UI: serialización)
├── db/
│   └── init.sql
└── web/
    └── retornararticulos.php
```

---

## 5. Requisitos previos

- **Docker Desktop** iniciado (motor WSL 2).
- **Python 3.x** en Windows (solo biblioteca estándar).
- **Puerto 8080** libre en el host (si está ocupado, cambiar el mapeo).
- (Opcional) **VSCodium** con la extensión Python.
- (Opcional) `curl.exe` para pruebas desde PowerShell.

---

## 6. Construcción paso a paso

### Paso 1 — `Dockerfile`

```dockerfile
FROM php:8.3-apache

RUN apt-get update && apt-get install -y libpq-dev \
    && docker-php-ext-install pdo_pgsql pgsql \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

RUN a2enmod rewrite
```

**Por qué:** `libpq-dev` aporta las cabeceras necesarias para compilar
la extensión `pdo_pgsql` contra el cliente de PostgreSQL. Sin él, la
conexión PHP→PostgreSQL falla.

**Validación:**

```powershell
docker build -t json-web-test .
docker run --rm json-web-test php -m | Select-String "pdo_pgsql","pgsql"
```

---

### Paso 2 — `docker-compose.yml`

```yaml
services:
  db:
    image: postgres:18
    container_name: json_db
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ${DB_NAME}
    volumes:
      - json_data:/var/lib/postgresql
      - ./db/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER} -d ${DB_NAME}"]
      interval: 5s
      timeout: 5s
      retries: 5

  web:
    build: .
    container_name: json_web
    ports:
      - "8080:80"
    volumes:
      - ./web:/var/www/html
    depends_on:
      db:
        condition: service_healthy
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: ${DB_NAME}
      DB_USER: ${DB_USER}
      DB_PASSWORD: ${DB_PASSWORD}

volumes:
  json_data:
```

**Detalle crítico (PostgreSQL 18):** el volumen se monta en
`/var/lib/postgresql`, **no** en `/var/lib/postgresql/data` como en
versiones anteriores.

---

### Paso 3 — `.env` y `.gitignore`

`.env` (no versionado):

```dotenv
DB_NAME=curso_python
DB_USER=admin
DB_PASSWORD=REEMPLAZAR_POR_TU_CONTRASEÑA
```

`.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.py[cod]
```

**Validación conjunta:**

```powershell
docker compose config
```

Comprueba que todas las `${VARIABLES}` se resuelven y que los bind mounts
apuntan a rutas reales.

---

### Paso 4 — `db/init.sql`

```sql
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
```

**Equivalencias con el artículo original (MySQL → PostgreSQL):**

| Artículo original | Este proyecto |
|---|---|
| `INT AUTO_INCREMENT PRIMARY KEY` | `SERIAL PRIMARY KEY` |
| `FLOAT` | `NUMERIC(10,2)` (más preciso para dinero) |

**Cuándo se ejecuta:** solo la **primera vez** que se crea el volumen
`json_data`. Para re-ejecutarlo, hay que borrar el volumen
(`docker compose down -v`).

---

### Paso 5 — `web/retornararticulos.php`

```php
<?php
header('Content-Type: application/json; charset=utf-8');

$host     = getenv('DB_HOST');
$port     = getenv('DB_PORT');
$dbname   = getenv('DB_NAME');
$user     = getenv('DB_USER');
$password = getenv('DB_PASSWORD');

try {
    $dsn = "pgsql:host=$host;port=$port;dbname=$dbname";

    $conexion = new PDO($dsn, $user, $password, [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);

    $stmt = $conexion->query(
        'SELECT codigo, descripcion, precio FROM articulos ORDER BY codigo'
    );
    $resultado = $stmt->fetchAll();

    echo json_encode($resultado, JSON_UNESCAPED_UNICODE);

} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode([
        'error'   => 'Error al conectar o consultar la base de datos',
        'detalle' => $e->getMessage(),
    ], JSON_UNESCAPED_UNICODE);
}
```

**Diferencias con el artículo original:**

- `mysqli_connect` / `mysqli_fetch_all` → **PDO** con `pgsql:` DSN.
- Credenciales hardcodeadas → `getenv()` desde el `.env` de Compose.
- Manejo de errores: `try/catch` + HTTP 500 + JSON de error.

**Validación de sintaxis:**

```powershell
docker run --rm -v "${PWD}/web:/app:ro" php:8.3-apache php -l /app/retornararticulos.php
```

---

### Paso 6 — `consumir_json.py` (versión consola)

```python
import json
import urllib.error
import urllib.request

URL = "http://localhost:8080/retornararticulos.php"

try:
    with urllib.request.urlopen(URL, timeout=10) as respuesta:
        datos = json.load(respuesta)

    print(f"Artículos recibidos: {len(datos)}\n")
    for articulo in datos:
        print(
            f"Código: {articulo['codigo']:>2} | "
            f"Descripción: {articulo['descripcion']:<12} | "
            f"Precio: {articulo['precio']}"
        )

except urllib.error.HTTPError as error:
    print(f"El servidor respondió con un error HTTP {error.code}")
    print(f"Detalle: {error.read().decode('utf-8', errors='replace')}")

except urllib.error.URLError as error:
    print(f"No se pudo conectar al servicio PHP: {error.reason}")
    print("¿Está el contenedor 'web' en ejecución? (docker compose up -d)")
```

**Relación con el artículo:**

| Artículo original | Este script |
|---|---|
| Cadena JSON hardcodeada | JSON obtenido por HTTP |
| `json.loads(cadena)` | `json.load(respuesta)` |
| Resultado: lista de diccionarios | Idéntico |

---

### Paso 7 — Levantar y verificar

```powershell
# Construir y arrancar en segundo plano
docker compose up -d --build

# Comprobar estado
docker compose ps
# Esperado: json_db (healthy) + json_web (up, 0.0.0.0:8080->80/tcp)

# Revisar inicialización de PostgreSQL
docker compose logs db
# Esperado: "running /docker-entrypoint-initdb.d/init.sql" + "INSERT 0 7"

# Verificar datos
docker compose exec db psql -U admin -d curso_python -c "SELECT * FROM articulos;"
# Esperado: 7 filas (papas, manzanas, peras, naranjas, pomelos, frutillas, anana)

# Probar endpoint
curl.exe -s http://localhost:8080/retornararticulos.php
# Esperado: JSON con los 7 artículos

# Ejecutar cliente Python
python consumir_json.py
# Esperado: listado formateado de los 7 artículos
```

---

## 7. Variantes con UI (`tkinter`)

### `ejercicio342_ui.py` — Navegar los artículos

Adaptación del `ejercicio342.py` del curso. Consume el endpoint del
contenedor (`http://localhost:8080/retornararticulos.php`) y muestra los
artículos uno a uno con botones **Anterior** / **Siguiente**.

**Mejoras respecto al original:**

- Manejo de errores con `messagebox` si el contenedor no está levantado.
- Indicador "Artículo X de N".
- Botones deshabilitados en los extremos de la lista.
- Navegación por teclado (flechas ← →).
- Título de ventana descriptivo.

**Requiere** los contenedores en ejecución.

---

### `ejercicio345_ui.py` — Serialización/deserialización

Adaptación del `ejercicio345.py`. Demuestra visualmente el ciclo
`str → list → str` con tres paneles:

1. **Cadena JSON original** (`str`).
2. **Lista Python** (`list` de `dict`), tras `json.loads()`.
3. **Cadena JSON serializada** (`str`), tras `json.dumps()`.

**Es autocontenido:** no necesita Docker; trabaja con una cadena JSON
embebida, igual que el original.

**Mejoras respecto al original:**

- Cada paso en su propio panel con el tipo de dato visible.
- Botón **Serializar** deshabilitado hasta que se deserialice.
- Botón **Reiniciar** para volver al estado inicial.
- Manejo de errores de `json.JSONDecodeError`.

---

## 8. Verificación completa

| Verificación | Comando | Resultado esperado |
|---|---|---|
| Contenedores activos | `docker compose ps` | `json_db` healthy, `json_web` up |
| Inicialización SQL | `docker compose logs db` | `INSERT 0 7` |
| Datos en la BD | `docker compose exec db psql ...` | 7 filas |
| Endpoint PHP | `curl.exe http://localhost:8080/...` | JSON válido |
| Cliente consola | `python consumir_json.py` | 7 artículos formateados |
| UI navegación | `python ejercicio342_ui.py` | Ventana con navegación funcional |
| UI serialización | `python ejercicio345_ui.py` | Ventana con los 3 pasos |

---

## 9. Problemas habituales

| Síntoma | Causa probable | Solución |
|---|---|---|
| `port 8080 already allocated` | Puerto 8080 ocupado | Cambiar `"8080:80"` por `"8081:80"` y ajustar la URL en Python |
| `password authentication failed` | Contraseña incorrecta en `.env` | Revisar `DB_PASSWORD`; si el volumen ya existe, cambiar la contraseña dentro de PostgreSQL |
| `relation "articulos" does not exist` | `init.sql` no se ejecutó | `docker compose down -v` + `docker compose up -d` |
| `500` en el endpoint con `error: Error al conectar...` | `db` no listo o credenciales mal | Revisar `docker compose logs web` y `docker compose logs db` |
| `404 Not Found` | Archivo PHP ausente o nombre erróneo | Verificar `web/retornararticulos.php` |
| Página en blanco en el navegador | Error PHP no capturado | Revisar `docker compose logs web` |
| UI no conecta al endpoint | Contenedor `web` caído | `docker compose up -d` |

---

## 10. Limpieza

```powershell
# Detener y eliminar contenedores + red (conserva el volumen con datos)
docker compose down

# Detener y eliminar TODO, incluido el volumen (pierdes los datos)
docker compose down -v

# Eliminar también la imagen construida (opcional)
docker image rm python-json-docker-web
```

**Regla de oro** (ya documentada en la guía general): el contenedor es
reemplazable, el volumen es lo valioso. Un volumen **no** sustituye a un
backup externo (`pg_dump`).

---

## 11. Conceptos aplicados

### Del módulo `json` de Python
- `json.loads()`: deserializar un `str` a `list`/`dict`.
- `json.load()`: deserializar directamente desde un stream.
- `json.dumps()`: serializar un `list`/`dict` a `str`.

### Del módulo `urllib`
- `urllib.request.urlopen()`: petición HTTP GET.
- `urllib.error.HTTPError` / `URLError`: manejo de fallos.

### De Docker
- Imagen, contenedor, volumen, red interna.
- `docker compose up/down`, `ps`, `logs`, `exec`.
- `depends_on` con `condition: service_healthy`.
- Bind mounts (`:ro`) vs. volúmenes nombrados.
- Variables de entorno vía `.env`.

### De PHP + PostgreSQL
- `PDO` como capa de abstracción de base de datos.
- DSN `pgsql:host=...;port=...;dbname=...`.
- `fetchAll(PDO::FETCH_ASSOC)`.
- `json_encode()` para serializar el resultado.
- `getenv()` para leer configuración del entorno.

### De `tkinter`
- `Tk`, `ttk.Label`, `ttk.Button`, `ttk.LabelFrame`, `tk.Text`.
- `grid()` para maquetación.
- `state(["disabled"])` / `state(["!disabled"])` para habilitar/deshabilitar.
- `messagebox` para diálogos de error.

---

## 12. Referencias

- Artículo original del curso: *"Procesar archivos con formato JSON en
  Python (módulo json)"*.
- *"Serialización y deserialización en Python (módulo json)"* (curso).
- Guía interna: *"Entorno de desarrollo Python + PostgreSQL con Docker
  en Windows 11"*.
- Documentación oficial Docker: <https://docs.docker.com/>
- Imagen oficial PostgreSQL: <https://hub.docker.com/_/postgres>
- Psycopg 3 (para otros ejercicios del curso): <https://www.psycopg.org/psycopg3/docs/>
- Documentación PHP PDO: <https://www.php.net/manual/es/book.pdo.php>
- Documentación Python `json`: <https://docs.python.org/3/library/json.html>
- Documentación Python `urllib`: <https://docs.python.org/3/library/urllib.html>
- Documentación Python `tkinter`: <https://docs.python.org/3/library/tkinter.html>