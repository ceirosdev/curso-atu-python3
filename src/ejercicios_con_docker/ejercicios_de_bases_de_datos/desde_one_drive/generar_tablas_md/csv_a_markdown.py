
import csv
from pathlib import Path


def escapar_markdown(valor):
    """Escapa caracteres que pueden alterar una tabla Markdown."""
    valor = str(valor)
    valor = valor.replace("|", r"\|")
    valor = valor.replace("\n", "<br>")
    valor = valor.replace("\r", "")
    return valor


def leer_csv(ruta):
    """Lee un CSV intentando detectar automáticamente su separador."""
    with ruta.open("r", encoding="utf-8-sig", newline="") as archivo:
        muestra = archivo.read(8192)
        archivo.seek(0)

        try:
            dialecto = csv.Sniffer().sniff(
                muestra,
                delimiters=",;\t"
            )
        except csv.Error:
            dialecto = csv.excel

        lector = csv.reader(archivo, dialecto)
        return list(lector)


def convertir_a_markdown(filas):
    """Convierte las filas de un CSV en una tabla Markdown."""
    if not filas:
        return "_El archivo CSV está vacío._"

    encabezados = filas[0]
    datos = filas[1:]

    # Encabezados
    tabla = [
        "| " + " | ".join(
            escapar_markdown(columna)
            for columna in encabezados
        ) + " |"
    ]

    # Separador Markdown
    tabla.append(
        "| " + " | ".join("---" for _ in encabezados) + " |"
    )

    # Filas de datos
    for fila in datos:
        # Completar filas incompletas
        fila = fila + [""] * (len(encabezados) - len(fila))

        tabla.append(
            "| " + " | ".join(
                escapar_markdown(valor)
                for valor in fila[:len(encabezados)]
            ) + " |"
        )

    return "\n".join(tabla)


def main():
    directorio = Path.cwd()
    archivo_salida = directorio / "tablas_csv.md"

    archivos_csv = sorted(
        ruta for ruta in directorio.glob("*.csv")
        if ruta.is_file()
    )

    if not archivos_csv:
        print("No se encontraron archivos CSV en el directorio actual.")
        return

    contenido = [
        "# Resultados de consultas SQL",
        ""
    ]

    for archivo_csv in archivos_csv:
        print(f"Procesando: {archivo_csv.name}")

        try:
            filas = leer_csv(archivo_csv)
            tabla = convertir_a_markdown(filas)

            contenido.extend([
                f"## {archivo_csv.stem}",
                "",
                tabla,
                ""
            ])

        except (OSError, UnicodeError, csv.Error) as error:
            print(f"Error al procesar {archivo_csv.name}: {error}")

    archivo_salida.write_text(
        "\n".join(contenido),
        encoding="utf-8"
    )

    print()
    print(f"Proceso finalizado.")
    print(f"Archivos CSV encontrados: {len(archivos_csv)}")
    print(f"Archivo Markdown generado: {archivo_salida}")


if __name__ == "__main__":
    main()
