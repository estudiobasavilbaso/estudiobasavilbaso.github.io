"""Compila los capítulos de canon/ en un solo libro de lore: libro/libro-de-urdamar.md.
Uso: python3 herramientas/compilar_libro.py (desde la carpeta juego/)."""
from pathlib import Path
ORDEN = ["00-urdamar", "panteon", "religion", "mapa", "historia", "naciones", "culturas",
         "facciones", "especies", "subclases", "glosario"]
base = Path(__file__).resolve().parent.parent
canon = base / "canon"
partes = ["# Libro de Urdamar\n\nCompilado automáticamente desde `canon/`. No editar este archivo: editar los capítulos.\n"]
for nombre in ORDEN:
    f = canon / f"{nombre}.md"
    if f.exists():
        texto = f.read_text(encoding="utf-8")
        # baja un nivel los títulos para que cada capítulo quede bajo el título del libro
        texto = "\n".join("#" + l if l.startswith("#") else l for l in texto.splitlines())
        partes.append(texto)
salida = base / "libro" / "libro-de-urdamar.md"
salida.write_text("\n\n".join(partes) + "\n", encoding="utf-8")
print(f"{salida.relative_to(base)}: {sum(len(p.split()) for p in partes)} palabras")
