# Entorno de desarrollo Python + PostgreSQL con Docker en Windows 11

> **Guía reproducible del entorno que configuramos y comprobamos.**\
> Plataforma: Windows 11, Docker Desktop, VSCodium, Python 3.14.10,
> PostgreSQL 18 y pgAdmin 4.
>
> **Importante:** esta guía no contiene contraseñas reales. Cuando
> aparezca `REEMPLAZAR_POR_TU_CONTRASEÑA`, introduce localmente tu
> propia contraseña. No la publiques ni la compartas en capturas o
> repositorios.

## 1. Objetivo y arquitectura

El objetivo es mantener aisladas las dependencias de cada proyecto
Python y ejecutar PostgreSQL sin instalar el servidor directamente en
Windows.

La arquitectura elegida es:

-   **Windows 11:** sistema anfitrión.
-   **Docker Desktop:** administra el motor Docker y los contenedores
    Linux.
-   **PostgreSQL 18:** servidor de base de datos dentro de un
    contenedor.
-   **Volumen Docker `postgres18_data`:** conserva los datos de
    PostgreSQL fuera del ciclo de vida del contenedor.
-   **pgAdmin 4:** interfaz web de administración, también dentro de un
    contenedor.
-   **Volumen Docker `pgadmin_data`:** conserva la configuración de
    pgAdmin.
-   **VSCodium + Python 3.14.10:** el editor y Python se ejecutan
    directamente en Windows.
-   **`.venv`:** entorno virtual independiente dentro de cada proyecto.
-   **Psycopg:** controlador Python para PostgreSQL.
-   **python-dotenv:** carga variables de configuración desde `.env`.

### ¿Por qué elegimos esta arquitectura?

No instalamos PostgreSQL directamente en Windows porque queremos que el
servidor y sus archivos estén administrados por Docker. Tampoco metemos
Python dentro de un contenedor: para comenzar, ejecutar Python en
Windows y usar un `.venv` por proyecto resulta más sencillo y evita
depender de la integración Dev Containers de VSCodium.

Docker no es una copia de seguridad por sí solo. El volumen permite
conservar los datos al eliminar el contenedor, pero conviene realizar
copias de seguridad independientes.

## 2. Instalar Docker Desktop en Windows 11

### 2.1. Descargar Docker Desktop

1.  Abre la documentación oficial:
    <https://docs.docker.com/desktop/setup/install/windows-install/>.
2.  Comprueba los requisitos del sistema y descarga el instalador
    adecuado para la arquitectura del equipo. En un PC Windows Intel/AMD
    habitual corresponde **Windows x86_64**.
3.  Ejecuta `Docker Desktop Installer.exe`.
4.  Para un uso personal normal, la instalación por usuario es la opción
    recomendada por Docker cuando está disponible.
5.  Selecciona el motor basado en **WSL 2** si el instalador ofrece esa
    elección.
6.  Completa el asistente y reinicia Windows si lo solicita.
7.  Abre Docker Desktop desde el menú Inicio y acepta sus condiciones
    para iniciar el servicio.

La documentación oficial puede cambiar con las versiones. Si el
instalador solicita habilitar o actualizar WSL 2, sigue sus indicaciones
y consulta <https://docs.docker.com/desktop/features/wsl/>.

### 2.2. Comprobar Docker

Espera a que Docker Desktop indique que el motor está iniciado. Abre
PowerShell y ejecuta:

``` powershell
docker version
```

Deben aparecer las secciones de cliente y servidor. Después ejecuta:

``` powershell
docker run hello-world
```

Docker descargará una imagen de prueba si no está disponible localmente
y ejecutará un contenedor que muestra un mensaje de confirmación.

**Conceptos básicos:**

-   **Imagen:** plantilla desde la que se crea un contenedor.
-   **Contenedor:** instancia ejecutable de una imagen.
-   **Volumen:** almacenamiento administrado por Docker, independiente
    del contenedor.
-   **Puerto publicado:** permite acceder desde Windows a un servicio
    que escucha dentro del contenedor.

No confundas eliminar un contenedor con eliminar un volumen. El volumen
es lo que conserva los datos de PostgreSQL.

## 3. Crear PostgreSQL 18

### 3.1. Descargar la imagen

En Docker Desktop:

1.  Abre la sección **Images**.
2.  Busca `postgres:18`.
3.  Descarga la imagen oficial.

También puede descargarse desde PowerShell:

``` powershell
docker pull postgres:18
```

Se eligió `postgres:18` para trabajar con la versión mayor 18. En la
sesión de configuración, el servidor informó PostgreSQL **18.7**. El tag
`18` puede recibir futuras actualizaciones de la rama 18; si se necesita
reproducibilidad binaria estricta, registra también el digest de la
imagen utilizada.

Imagen oficial: <https://hub.docker.com/_/postgres>

### 3.2. Crear el volumen de datos

En Docker Desktop, abre **Volumes** y crea un volumen llamado:

``` text
postgres18_data
```

Este volumen debe conservarse. PostgreSQL 18 utiliza una estructura de
almacenamiento distinta de versiones anteriores: para esta imagen, el
volumen se monta en `/var/lib/postgresql`, no en
`/var/lib/postgresql/data`.

La imagen oficial explica el cambio de `PGDATA` en PostgreSQL 18:
<https://hub.docker.com/_/postgres>.

### 3.3. Crear el contenedor

En Docker Desktop, desde **Images**, localiza `postgres:18` y selecciona
la opción para ejecutar/crear un contenedor. Configura estos valores:

  Campo                          Valor
  ------------------------------ -----------------------
  Nombre del contenedor          `postgres18`
  Imagen                         `postgres:18`
  Puerto del host                `5432`
  Puerto del contenedor          `5432`
  Protocolo                      TCP
  Variable `POSTGRES_USER`       `admin`
  Variable `POSTGRES_PASSWORD`   tu contraseña segura
  Variable `POSTGRES_DB`         `curso_python`
  Volumen                        `postgres18_data`
  Ruta de destino del volumen    `/var/lib/postgresql`

Si la interfaz presenta los puertos como `Host port` y `Container port`,
introduce `5432` en ambos. Publicar el puerto permite que las
aplicaciones de Windows accedan al servidor mediante `localhost:5432`.

Las tres variables de entorno inicializan el usuario, la contraseña y la
base de datos cuando se crea por primera vez el directorio de datos
vacío. **Cambiar esas variables al recrear un contenedor no cambia
automáticamente las credenciales de una base de datos que ya existe en
el volumen.**

Inicia el contenedor.

### 3.4. Comprobar que PostgreSQL está listo

En Docker Desktop:

1.  Abre **Containers**.
2.  Selecciona `postgres18`.
3.  Revisa **Logs**.
4.  Busca un mensaje equivalente a
    `database system is ready to accept connections`.

También puedes comprobarlo desde PowerShell:

``` powershell
docker ps
```

El contenedor debe aparecer en ejecución y el puerto publicado debe
corresponder a `5432`.

### 3.5. Verificar el volumen

En Docker Desktop, abre el contenedor `postgres18` y revisa la sección
de almacenamiento/volúmenes. La configuración correcta es:

  Propiedad           Valor esperado
  ------------------- -----------------------
  Tipo                `volume`
  Nombre              `postgres18_data`
  Destino             `/var/lib/postgresql`
  Lectura/escritura   `true`

**Regla de seguridad:** no elimines `postgres18_data` si quieres
conservar tus bases de datos. Puedes eliminar y volver a crear el
contenedor usando el mismo volumen, pero no debes borrar el volumen.

## 4. Crear pgAdmin 4

pgAdmin proporciona una interfaz gráfica para administrar PostgreSQL. En
esta configuración se ejecuta en otro contenedor.

### 4.1. Descargar la imagen

La imagen utilizada fue:

``` text
dpage/pgadmin4:9.19.0
```

En Docker Desktop, busca esa imagen en **Images** y descárgala. También
puedes usar:

``` powershell
docker pull dpage/pgadmin4:9.19.0
```

Documentación oficial:
<https://www.pgadmin.org/docs/pgadmin4/latest/container_deployment.html>.

### 4.2. Crear el volumen de pgAdmin

En **Volumes**, crea:

``` text
pgadmin_data
```

Este volumen guarda los datos de configuración de pgAdmin, como sus
preferencias y servidores registrados.

### 4.3. Crear el contenedor

Desde la imagen `dpage/pgadmin4:9.19.0`, crea un contenedor con esta
configuración:

  Campo                                 Valor
  ------------------------------------- -----------------------------
  Nombre                                `pgadmin4`
  Imagen                                `dpage/pgadmin4:9.19.0`
  Puerto del host                       `5050`
  Puerto del contenedor                 `80`
  Protocolo                             TCP
  Segundo puerto del host               `0` / asignación automática
  Segundo puerto del contenedor         `443`
  Protocolo                             TCP
  Variable `PGADMIN_DEFAULT_EMAIL`      `admin@local.dev`
  Variable `PGADMIN_DEFAULT_PASSWORD`   otra contraseña segura
  Volumen                               `pgadmin_data`
  Destino                               `/var/lib/pgadmin`

El puerto principal `5050:80` permite abrir pgAdmin desde Windows en
`http://localhost:5050`. El puerto del host `0` para el puerto interno
`443` solicita a Docker una asignación automática; no es necesario para
el acceso HTTP local que estamos usando.

Inicia el contenedor y comprueba sus logs si no arranca.

### 4.4. Entrar en pgAdmin

Abre el navegador en:

<http://localhost:5050>

Inicia sesión con:

-   Correo: `admin@local.dev`
-   Contraseña: la que estableciste en `PGADMIN_DEFAULT_PASSWORD`.

Esta contraseña es la de acceso a pgAdmin; no tiene por qué ser la misma
que la contraseña del usuario PostgreSQL `admin`.

## 5. Registrar PostgreSQL dentro de pgAdmin

pgAdmin y PostgreSQL están en contenedores diferentes. Para que pgAdmin
alcance el servidor PostgreSQL a través del host Docker Desktop,
utilizamos `host.docker.internal`.

En pgAdmin:

1.  Haz clic derecho en **Servers**.
2.  Selecciona **Register \> Server**.
3.  En **General**, introduce `PostgreSQL 18 - Docker`.
4.  En **Connection**, introduce:

  Campo                  Valor
  ---------------------- -----------------------------------
  Host name/address      `host.docker.internal`
  Port                   `5432`
  Maintenance database   `curso_python`
  Username               `admin`
  Password               contraseña del usuario PostgreSQL
  Save password          opcional

5.  Guarda la configuración.

**¿Por qué no usamos `localhost` aquí?** Dentro del contenedor de
pgAdmin, `localhost` se refiere al propio contenedor de pgAdmin, no al
contenedor PostgreSQL ni al Windows anfitrión. `host.docker.internal`
permite llegar al host desde el contenedor; desde el host, las
aplicaciones usarán `localhost`.

### 5.1. Comprobar la conexión con SQL

Selecciona la base de datos `curso_python`, abre **Query Tool** y
ejecuta:

``` sql
SELECT
    current_user,
    current_database(),
    version();
```

La consulta debe mostrar el usuario `admin`, la base de datos
`curso_python` y la versión del servidor PostgreSQL 18.x. En la
configuración comprobada, el servidor informó PostgreSQL 18.7.

## 6. Preparar Python en Windows y VSCodium

Python no se instala dentro del contenedor PostgreSQL. Se ejecuta
directamente en Windows.

### 6.1. Python utilizado

La instalación comprobada fue Python **3.14.10 de 64 bits**, ubicado en
una ruta similar a:

``` text
%LOCALAPPDATA%\Programs\Python\Python314\python.exe
```

La ruta real usada por el proyecto fue:

``` text
~\AppData\Local\Programs\Python\Python314\python.exe
```

Si necesitas instalar Python desde cero, utiliza el sitio oficial:
<https://www.python.org/downloads/windows/>. Comprueba que la
arquitectura y la versión sean compatibles con tus proyectos.

### 6.2. Extensiones de VSCodium

En VSCodium se utilizaron estas extensiones:

-   **Python** (Microsoft).
-   **Python Debugger** (Microsoft).

La extensión Python permite seleccionar el intérprete del proyecto,
ejecutar archivos y trabajar con entornos virtuales.

### 6.3. Crear la carpeta del proyecto

La carpeta utilizada fue:

``` text
C:\Users\tadok\Almacen\CENEC\atu\python-postgres-lab
```

En VSCodium, abre esa carpeta mediante **File \> Open Folder**.

### 6.4. Crear el entorno virtual `.venv`

Con la carpeta del proyecto abierta:

1.  Abre la paleta de comandos con `Ctrl + Shift + P`.
2.  Busca **Python: Create Environment**.
3.  Selecciona **Venv**.
4.  Elige el Python 3.14.10 instalado en Windows.
5.  Espera a que VSCodium cree el directorio `.venv`.

El entorno virtual debe quedar dentro del proyecto:

``` text
python-postgres-lab/
└── .venv/
```

Un entorno virtual aísla los paquetes Python de ese proyecto de los
paquetes de otros proyectos y de la instalación global de Python. No
contiene una copia completa e independiente del sistema operativo.

### 6.5. Seleccionar el intérprete correcto

En VSCodium:

1.  Abre la paleta `Ctrl + Shift + P`.
2.  Ejecuta **Python: Select Interpreter**.
3.  Selecciona el intérprete del proyecto:

``` text
C:\Users\tadok\Almacen\CENEC\atu\python-postgres-lab\.venv\Scripts\python.exe
```

La selección del intérprete y la activación de la terminal son dos cosas
relacionadas, pero distintas. VSCodium puede tener seleccionado el
intérprete correcto aunque una terminal ya abierta no muestre el prefijo
`(.venv)`.

### 6.6. Activar `.venv` en PowerShell

Si la terminal no activa automáticamente el entorno, abre una terminal
PowerShell en la carpeta del proyecto y ejecuta:

``` powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea el script por la política de ejecución, permite la
ejecución únicamente en esa sesión:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Y vuelve a ejecutar:

``` powershell
.\.venv\Scripts\Activate.ps1
```

El prefijo `(.venv)` al principio de la línea indica que el entorno está
activo.

Para salir del entorno:

``` powershell
deactivate
```

La activación no es imprescindible si ejecutas directamente el
intérprete de `.venv`, pero facilita el uso de `python` y `pip` desde la
terminal.

### 6.7. Verificar Python y pip

Con `.venv` activo:

``` powershell
python --version
python -m pip --version
```

Comprueba que `pip` se encuentra dentro del directorio `.venv`, no en la
instalación global.

## 7. Instalar las dependencias Python

Con el entorno virtual activo, instala Psycopg y python-dotenv:

``` powershell
python -m pip install "psycopg[binary]" python-dotenv
```

### ¿Para qué sirve cada paquete?

-   `psycopg[binary]`: controlador Psycopg 3 para conectar Python con
    PostgreSQL. El extra `binary` instala el paquete binario
    correspondiente y simplifica la instalación en Windows.
-   `python-dotenv`: permite leer variables de configuración almacenadas
    en un archivo `.env`.

Se comprobó Psycopg **3.3.9** y python-dotenv **1.2.4**.

Verifica la instalación:

``` powershell
python -c "import psycopg; print('Psycopg:', psycopg.__version__)"
python -c "from dotenv import load_dotenv; print('python-dotenv: correcto')"
```

## 8. Configurar las credenciales mediante `.env`

En la raíz del proyecto, crea un archivo llamado exactamente `.env`.

Su contenido debe seguir esta estructura:

``` dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=curso_python
DB_USER=admin
DB_PASSWORD=REEMPLAZAR_POR_TU_CONTRASEÑA
```

Sustituye el marcador por la contraseña que corresponde al usuario
PostgreSQL `admin`.

**No incluyas comillas innecesarias ni espacios alrededor del signo
`=`.** No compartas el contenido real del archivo.

### ¿Por qué `localhost` y no `host.docker.internal`?

El programa Python se ejecuta en Windows, fuera de los contenedores.
Docker publica el puerto `5432` del contenedor en el puerto `5432` del
host. Por eso Python se conecta a `localhost:5432`.

En cambio, pgAdmin se ejecuta dentro de otro contenedor y por eso
utiliza `host.docker.internal` en la configuración que registramos.

## 9. Proteger el proyecto con `.gitignore`

Crea en la raíz del proyecto un archivo llamado `.gitignore`:

``` gitignore
.venv/
.env
__pycache__/
*.py[cod]
```

Esto evita incluir en Git:

-   El entorno virtual, que puede regenerarse.
-   El archivo `.env`, que contiene credenciales.
-   Cachés y archivos compilados de Python.

El archivo `.gitignore` no cifra ni protege `.env` en el disco;
simplemente indica a Git que no debe incorporarlo al repositorio.

## 10. Crear el programa de prueba `main.py`

En la raíz del proyecto, crea `main.py` con este contenido:

``` python
import os

import psycopg
from dotenv import load_dotenv


# Cargar las variables del archivo .env
load_dotenv()

# Obtener los parámetros de conexión
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}


def comprobar_conexion():
    try:
        with psycopg.connect(**DB_CONFIG) as conexion:
            with conexion.cursor() as cursor:
                cursor.execute("""
                    SELECT
                        version(),
                        current_database(),
                        current_user,
                        current_timestamp;
                """)

                resultado = cursor.fetchone()

                print("¡Conexión establecida correctamente!")
                print(f"\nServidor: {resultado[0]}")
                print(f"Base de datos: {resultado[1]}")
                print(f"Usuario: {resultado[2]}")
                print(f"Fecha y hora: {resultado[3]}")

    except psycopg.Error as error:
        print("No se pudo conectar con PostgreSQL.")
        print(f"Detalles: {error}")


if __name__ == "__main__":
    comprobar_conexion()
```

### 10.1. Ejecutar el programa

Con el entorno `.venv` activo y la carpeta del proyecto abierta:

``` powershell
python main.py
```

También puedes ejecutar el archivo desde VSCodium. Comprueba que el
intérprete seleccionado sea el de `.venv`.

El resultado esperado debe incluir:

-   `¡Conexión establecida correctamente!`
-   La versión del servidor PostgreSQL 18.x.
-   `Base de datos: curso_python`.
-   `Usuario: admin`.
-   Una fecha y hora devuelta por PostgreSQL.

Esta prueba confirma que Python puede cargar la configuración, importar
Psycopg, alcanzar el servidor y ejecutar una consulta SQL.

## 11. Registrar las dependencias en `requirements.txt`

Para que el proyecto pueda reconstruir su entorno en el futuro, crea
`requirements.txt` en la raíz.

Puedes generarlo con:

``` powershell
python -m pip freeze > requirements.txt
```

El archivo registrará las versiones instaladas en ese entorno. Para
reproducirlas en otro entorno virtual:

``` powershell
python -m pip install -r requirements.txt
```

Conviene revisar el contenido de `requirements.txt` antes de
compartirlo. No debe contener contraseñas ni credenciales.

## 12. Estructura resultante del proyecto

La estructura mínima alcanzada es:

``` text
python-postgres-lab/
│
├── .venv/
│
├── .env
├── .gitignore
├── main.py
└── requirements.txt
```

-   `.venv/`: paquetes e intérprete del entorno virtual.
-   `.env`: configuración privada de conexión.
-   `.gitignore`: exclusiones de Git.
-   `main.py`: programa de comprobación.
-   `requirements.txt`: dependencias Python instalables.

No subas `.venv/` ni `.env` a GitHub.

## 13. Direcciones y puertos de esta instalación

  Servicio     Dirección desde Windows   Dirección usada desde pgAdmin
  ------------ ------------------------- -------------------------------
  pgAdmin      `http://localhost:5050`   ---
  PostgreSQL   `localhost:5432`          `host.docker.internal:5432`

La base de datos creada fue `curso_python` y el usuario de PostgreSQL
fue `admin`.

## 14. Diagnóstico de problemas habituales

### 14.1. Docker Desktop no está iniciado

**Síntoma:** comandos Docker que indican que no pueden conectarse al
daemon.

**Comprobaciones:**

1.  Abre Docker Desktop.
2.  Espera a que indique que el motor está iniciado.
3.  Ejecuta `docker version`.
4.  Comprueba que aparece la información del servidor.

### 14.2. PostgreSQL no está listo

**Síntoma:** Python o pgAdmin no pueden conectar.

**Comprobaciones:**

1.  En Docker Desktop, confirma que `postgres18` está en ejecución.
2.  Revisa los logs.
3.  Espera a que aparezca
    `database system is ready to accept connections`.
4.  Confirma que el puerto publicado es `5432:5432`.

### 14.3. `password authentication failed for user "admin"`

Este error significa que el servidor rechazó la contraseña para ese
usuario.

En nuestro proceso ocurrió porque la contraseña escrita en `.env` no
coincidía con la contraseña real del rol `admin` en PostgreSQL.

**Cómo resolverlo:**

1.  Comprueba que estás usando la contraseña del usuario PostgreSQL, no
    la de inicio de sesión de pgAdmin.
2.  En pgAdmin, abre **Login/Group Roles**.
3.  Selecciona el rol `admin` y abre **Properties**.
4.  En **Definition**, establece una contraseña nueva.
5.  Guarda el cambio.
6.  Actualiza `DB_PASSWORD` en `.env` con esa misma contraseña.
7.  Vuelve a ejecutar `python main.py`.

Cambiar la contraseña del rol no elimina las bases de datos ni el
contenido del volumen.

**Importante:** modificar `POSTGRES_PASSWORD` en la configuración de un
contenedor ya inicializado no cambia automáticamente la contraseña del
rol existente. La contraseña debe cambiarse dentro de PostgreSQL.

### 14.4. pgAdmin no puede conectar con `localhost`

Dentro del contenedor pgAdmin, `localhost` apunta al propio contenedor.
Para la configuración que usamos, el host correcto es
`host.docker.internal`.

Desde Python, que se ejecuta en Windows, el host correcto es
`localhost`.

### 14.5. VSCodium ejecuta Python global en vez del entorno virtual

Comprueba:

1.  `Ctrl + Shift + P`.
2.  **Python: Select Interpreter**.
3.  Selecciona `.venv\Scripts\python.exe`.
4.  Abre una terminal nueva.
5.  Si hace falta, activa el entorno con `.\.venv\Scripts\Activate.ps1`.

Comprueba la ruta de Python:

``` powershell
python -c "import sys; print(sys.executable)"
```

Debe mostrar una ruta que termine en `.venv\Scripts\python.exe`.

### 14.6. El puerto 5432 ya está ocupado

Si Docker no puede publicar el puerto `5432`, puede existir otro
servicio escuchando en ese puerto.

Puedes cambiar el puerto del host, por ejemplo a `5433`, manteniendo el
puerto interno del contenedor en `5432`. En ese caso, actualiza
`DB_PORT=5433` en `.env` y registra pgAdmin con el puerto del host
correspondiente. No cambies el puerto interno de PostgreSQL sin una
razón concreta.

## 15. Persistencia: qué se puede eliminar y qué no

  -----------------------------------------------------------------------
  Recurso                 ¿Se puede eliminar?     Consecuencia
  ----------------------- ----------------------- -----------------------
  Contenedor `postgres18` Sí, con cuidado         Se elimina el
                                                  contenedor, pero los
                                                  datos permanecen si
                                                  conservas
                                                  `postgres18_data`

  Volumen                 **No, si quieres        Elimina los datos
  `postgres18_data`       conservar la base de    persistentes de
                          datos**                 PostgreSQL

  Contenedor `pgadmin4`   Sí                      Se elimina el
                                                  contenedor; su
                                                  configuración permanece
                                                  si conservas
                                                  `pgadmin_data`

  Volumen `pgadmin_data`  Sí, si aceptas perder   Se pierden preferencias
                          la configuración de     y servidores
                          pgAdmin                 registrados

  Imagen `postgres:18`    Sí, si ya no la         Tendrás que volver a
                          necesitas               descargarla para crear
                                                  otro contenedor

  Carpeta `.venv`         Sí                      Se puede recrear e
                                                  instalar dependencias
                                                  desde
                                                  `requirements.txt`

  Archivo `.env`          No lo pierdas           Contiene los parámetros
                                                  necesarios para
                                                  conectar; conserva una
                                                  copia segura
  -----------------------------------------------------------------------

Antes de eliminar cualquier volumen, asegúrate de tener una copia de
seguridad de la base de datos si contiene información importante.

## 16. Lista de comprobación para reconstruir el entorno

-   [ ] Docker Desktop instalado y motor iniciado.
-   [ ] `docker version` muestra cliente y servidor.
-   [ ] Imagen `postgres:18` descargada.
-   [ ] Volumen `postgres18_data` creado.
-   [ ] Contenedor `postgres18` configurado con puerto `5432:5432`.
-   [ ] Variables `POSTGRES_USER`, `POSTGRES_PASSWORD` y `POSTGRES_DB`
    configuradas.
-   [ ] Logs de PostgreSQL indican que acepta conexiones.
-   [ ] Volumen montado en `/var/lib/postgresql`.
-   [ ] Imagen `dpage/pgadmin4:9.19.0` descargada.
-   [ ] Volumen `pgadmin_data` creado.
-   [ ] Contenedor `pgadmin4` configurado con puerto `5050:80`.
-   [ ] pgAdmin accesible en `http://localhost:5050`.
-   [ ] Servidor registrado con `host.docker.internal:5432`.
-   [ ] Consulta SQL de prueba ejecutada correctamente.
-   [ ] Python instalado y disponible en Windows.
-   [ ] Proyecto abierto en VSCodium.
-   [ ] `.venv` creado y seleccionado como intérprete.
-   [ ] `psycopg[binary]` y `python-dotenv` instalados.
-   [ ] `.env` configurado sin publicar sus credenciales.
-   [ ] `.gitignore` excluye `.venv` y `.env`.
-   [ ] `main.py` conecta y ejecuta la consulta de prueba.
-   [ ] `requirements.txt` creado.
-   [ ] Volúmenes Docker conservados.

## 17. Referencias oficiales

-   Docker Desktop para Windows:
    <https://docs.docker.com/desktop/setup/install/windows-install/>
-   Docker Desktop y WSL 2:
    <https://docs.docker.com/desktop/features/wsl/>
-   Imagen oficial PostgreSQL: <https://hub.docker.com/_/postgres>
-   Despliegue de pgAdmin en contenedores:
    <https://www.pgadmin.org/docs/pgadmin4/latest/container_deployment.html>
-   Python para Windows: <https://www.python.org/downloads/windows/>
-   Psycopg 3: <https://www.psycopg.org/psycopg3/docs/>
-   python-dotenv: <https://pypi.org/project/python-dotenv/>

## 18. Notas de mantenimiento

1.  **No uses `latest` para las imágenes de este entorno.** Mantener
    tags explícitos hace más predecible la reconstrucción. En esta guía
    se documentan `postgres:18` y `dpage/pgadmin4:9.19.0`.
2.  **No actualices PostgreSQL de una versión mayor a otra reemplazando
    simplemente el tag.** Las actualizaciones mayores requieren un
    procedimiento de migración o `pg_upgrade` y una copia de seguridad.
3.  **Conserva los volúmenes.** El contenedor es reemplazable; los datos
    persistentes son valiosos.
4.  **Haz copias de seguridad.** Un volumen no sustituye a un backup
    externo.
5.  **No compartas `.env`.** Si alguna vez se publica una contraseña,
    cámbiala.
6.  **Mantén `requirements.txt` actualizado** cuando añadas o cambies
    dependencias.

**Estado final comprobado en la configuración original:** pgAdmin pudo
consultar PostgreSQL 18.7 y el programa Python ejecutado desde el
entorno `.venv` logró conectarse a `curso_python` como `admin` y
recuperar la versión, la base de datos, el usuario y la fecha/hora del
servidor.
