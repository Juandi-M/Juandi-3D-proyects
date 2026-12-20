"""Prepare a per-checkout workspace without installing software or using the network."""

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JETPACK = Path("assets/models/third-party/jetpack/Jetpack.STL")
SHA256 = "b3079e885b0185f2d2769f67530d524c9bcb839051ae7e5364472ff126418d56"


def prepare(root):
    original = (root / JETPACK).read_bytes()
    if hashlib.sha256(original).hexdigest() != SHA256:
        raise ValueError("The original STL has changed. Verify its source before proceeding.")

    workspace = root / "local"
    if workspace.resolve() != workspace:
        raise ValueError("Use your own local/ folder without links to other locations.")
    for name in ("experiments", "private-models", "cache", "temp", "renders"):
        folder = workspace / name
        if folder.resolve() != folder:
            raise ValueError(f"Check the link at local/{name} before continuing.")
        folder.mkdir(parents=True, exist_ok=True)

    target = workspace / "experiments" / "Jetpack.STL"
    try:
        with target.open("xb") as copy:
            copy.write(original)
    except FileExistsError:
        if target.is_symlink() or not target.is_file():
            raise ValueError("The working copy must be a regular file.")
        print("Kept your existing working copy.")
    else:
        print("Created a working copy of the original.")
    return target


if __name__ == "__main__":
    print("WARNING: Public repository. Keep Jetpack adaptations in local/.")
    try:
        model = prepare(ROOT)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not prepare your workspace: {error}") from None
    print(f"Open {model.relative_to(ROOT)} in Blender or your slicer.")
