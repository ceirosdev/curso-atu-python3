import json
import urllib.error
import urllib.request

URL = "http://localhost:8080/retornararticulos.php"

try:
    with urllib.request.urlopen(URL, timeout=10) as respuesta:
        # json.load lee directamente del stream y devuelve
        # una lista de diccionarios (equivalente a json.loads)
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