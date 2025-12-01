import os
import shutil
from pathlib import Path

# 🔧 1) RUTA DEL ESCRITORIO
# Opción A (Windows en español, como "Escritorio"):
DESKTOP_PATH = Path(r"C:\Users\gedia\OneDrive\Desktop")

# Opción B (por si usas "Desktop" normal):
# DESKTOP_PATH = Path.home() / "Desktop"

# 👉 Elige la correcta y borra la otra.


# 🔧 2) TIPOS DE ARCHIVOS Y CARPETAS DESTINO
TIPOS = {
    "Word": [".doc", ".docx"],
    "PDF": [".pdf"],
    "Excel": [".xls", ".xlsx", ".xlsm"],
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    # Podés agregar más, por ejemplo:
    # "PowerPoint": [".ppt", ".pptx"],
}


def obtener_carpeta_para_extension(extension: str) -> str | None:
    extension = extension.lower()
    for carpeta, extensiones in TIPOS.items():
        if extension in extensiones:
            return carpeta
    return None  # Si no pertenece a ningún tipo definido


def mover_archivo(origen: Path, carpeta_destino: Path):
    carpeta_destino.mkdir(exist_ok=True)

    destino = carpeta_destino / origen.name

    # Si ya existe un archivo con ese nombre, agregar un sufijo (1), (2), etc.
    if destino.exists():
        stem = destino.stem
        suffix = destino.suffix
        contador = 1
        while True:
            nuevo_nombre = f"{stem} ({contador}){suffix}"
            nuevo_destino = carpeta_destino / nuevo_nombre
            if not nuevo_destino.exists():
                destino = nuevo_destino
                break
            contador += 1

    shutil.move(str(origen), str(destino))
    print(f"Movido: {origen.name}  ->  {destino}")


def organizar_escritorio():
    print(f"Organizando archivos en: {DESKTOP_PATH}\n")

    for item in DESKTOP_PATH.iterdir():
        # Saltar carpetas (solo queremos archivos)
        if item.is_dir():
            continue

        # Obtener la extensión del archivo (ej: ".pdf")
        extension = item.suffix
        if not extension:
            continue  # Sin extensión, lo dejamos como está

        nombre_carpeta = obtener_carpeta_para_extension(extension)
        if not nombre_carpeta:
            continue  # Extensión que no nos interesa organizar

        carpeta_destino = DESKTOP_PATH / nombre_carpeta
        mover_archivo(item, carpeta_destino)

    print("\nListo. Escritorio organizado ✅")


if __name__ == "__main__":
    organizar_escritorio()
