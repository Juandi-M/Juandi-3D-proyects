"""Prepare a per-checkout workspace without installing software or using the network."""

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JETPACK = Path("modelos/jetpack/Jetpack.STL")
SHA256 = "b3079e885b0185f2d2769f67530d524c9bcb839051ae7e5364472ff126418d56"


def prepare(root):
    original = (root / JETPACK).read_bytes()
    if hashlib.sha256(original).hexdigest() != SHA256:
        raise ValueError("El STL original cambió. Verificá su origen antes de usarlo.")

    workspace = root / "local"
    if workspace.resolve() != workspace:
        raise ValueError("Usá una carpeta local/ propia, sin enlaces a otras rutas.")
    for name in ("experiments", "private-models", "cache", "temp", "renders"):
        folder = workspace / name
        if folder.resolve() != folder:
            raise ValueError(f"Revisá el enlace en local/{name} antes de continuar.")
        folder.mkdir(parents=True, exist_ok=True)

    target = workspace / "experiments" / "Jetpack.STL"
    try:
        with target.open("xb") as copy:
            copy.write(original)
    except FileExistsError:
        if target.is_symlink() or not target.is_file():
            raise ValueError("La ruta de la copia debe ser un archivo normal.")
        print("Conservé tu copia existente.")
    else:
        print("Creé una copia del original.")
    return target


if __name__ == "__main__":
    print("AVISO: repositorio público. Mantené las adaptaciones en local/.")
    try:
        model = prepare(ROOT)
    except (OSError, ValueError) as error:
        raise SystemExit(f"No se pudo preparar el espacio de trabajo: {error}") from None
    print(f"Abrí {model.relative_to(ROOT)} en Blender o en tu laminador.")
