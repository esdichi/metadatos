import os
from pypdf import PdfReader

# 1. Pon aquí el nombre o la ruta de tu archivo PDF
ruta_pdf = "prueba.pdf"

# 2. Cargamos el PDF
reader = PdfReader(ruta_pdf)

# 3. Extraemos los metadatos
metadatos = reader.metadata

# 4. Los mostramos todos en la pantalla
print(f"--- Metadatos de: {os.path.basename(ruta_pdf)} ---")
for clave, valor in metadatos.items():
    print(f"{clave}: {valor}")

# Extra: También te muestra el número de páginas
print(f"Páginas totales: {len(reader.pages)}")





