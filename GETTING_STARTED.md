[← Workshop overview](README.md)　 ·　 [Download ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip)　 ·　 [Jetpack details](assets/models/third-party/jetpack/README.md)

# Getting Started · Your first model

> [!WARNING]
> **This repository is public.** Work on a copy. Keep experiments in `local/` and credentials outside the workshop. Published files can remain in the history even after deletion.

## 1 · Choose a starting point

| I want to… | What I need | Where to start |
| --- | --- | --- |
| View the Jetpack | A 3D viewer or slicer | [Download just the STL](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/third-party/jetpack/Jetpack.STL) |
| Edit a copy | Blender and a working file | [Prepare my folder](#setup) |
| Explore AI-assisted editing and rendering | A goal for the scene or image | [Compare Blender Lab MCP, Google Three-Live MCP and Mitsuba 3](README.md#mcp) |
| Contribute a design | My own checkout and permission to share the assets | [Work with others](#team) |

You can begin without a GitHub account, OpenAI key or Blender MCP connection. If you downloaded only the STL, duplicate it before experimenting and [skip to step 3](#open).

<a id="setup"></a>

## 2 · Prepare your folder

[Download the workshop ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip) and **extract it** to a personal folder where you can save files. If you already have your own clone, use that folder. Find the level containing `README.md`, `cli/` and `assets/`.

### Without a terminal

1. Create a folder named `local` next to `README.md`. Inside it, create `experiments`.
2. Copy [`Jetpack.STL`](assets/models/third-party/jetpack/Jetpack.STL) from `assets/models/third-party/jetpack/` into `local/experiments/`. Leave the original in place.
3. If you already have an edited copy, keep it and give your new copy a different name.

### With Python 3

To prepare all five folders in one step, open a terminal in the workshop root. Run **one command** for your system.

| System | Command |
| --- | --- |
| Windows · PowerShell | `py -3 cli/start.py` |
| macOS · Terminal | `python3 cli/start.py` |
| Linux · Terminal | `python3 cli/start.py` |

If Windows uses `python` instead of `py`, check that `python --version` shows Python 3 and run `python cli/start.py`. If Python is unavailable, use the manual steps above.

The [startup script](cli/start.py) verifies the original file, creates five folders under `local/` and copies the Jetpack only if the destination is empty. You can run it again without losing edits. It works offline and installs nothing.

```text
local/
├── experiments/
│   └── Jetpack.STL      ← Open this copy
├── private-models/        Personal models
├── cache/                 Data you can regenerate
├── temp/                  Intermediate files
└── renders/               Test images
```

<a id="open"></a>

## 3 · Open and inspect the Jetpack

1. In [Blender](https://www.blender.org/download/), start with an empty scene or remove the default cube from a new scene.
2. Choose **File → Import → STL** and select `local/experiments/Jetpack.STL`. Use **Frame Selected** if the part is out of view.
3. Check the dimensions. The original spans roughly **15.24 × 18.80 × 15.34 units**. An STL leaves the units unspecified. Confirm the intended physical size in your slicer before printing.
4. Save the scene as `local/experiments/jetpack-test.blend`. Close it and open it again to check that you can pick up where you left off.

**You’re ready** when you can reopen your scene and the [original file](assets/models/third-party/jetpack/Jetpack.STL) remains unchanged.

> [!IMPORTANT]
> Richard Harrison (Animal_Designs) released the Jetpack under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). You can experiment privately for noncommercial purposes. The license does not allow you to distribute adaptations. Use your own design to practice a public handoff.

<a id="team"></a>

## 4 · Work with others

### One person, one copy

Each contributor gets their own folder, even on a shared computer. Use separate operating system accounts if you need privacy. The workshop has no account system or live scene synchronization. If two people plan to edit the same `.blend` file, agree on who edits it first or split the parts into separate scenes.

**To move a design to another computer**, collect everything the recipient needs. Here’s an example for an original desk lamp.

```text
lamp/
├── README.md             Creator, permissions, size and Blender version
├── blender/
│   └── Lamp-Studio.blend        Editable scene
├── textures/
│   └── aluminum.png      Image used by the scene
└── exports/
    └── Lamp-Preview.glb          Portable preview
```

Save the scene first. In Blender, choose **File → External Data → Make All Paths Relative**. The texture in this example would be `//../textures/aluminum.png` relative to the scene. Test the delivery from another location with the original files unavailable. Match file names exactly, including capitalization, across computers.

### What to share and what stays local

Follow the [file naming and cleanup guide](README.md#naming) when preparing a model folder. Keep the part name identical across print formats.

| Share after review | Leave out of the delivery |
| --- | --- |
| Original models, credits, license and scale | Adaptations without permission or private references |
| Cleared textures and relative paths | Personal folders, network locations and client data |
| Clean scenes, exports and final images | Autosaves, experiments, caches and temporary files |
| Instructions someone else can follow | Keys, emails, editor preferences and personal MCP settings |

**Automatically ignored in a clone.** The [exclusion list](.gitignore) covers the root `local/` folder, `.env` and its variants, `.mcp.json`, numbered Blender backups, `.eml` and `.mbox` mail files, `.venv/` and selected editor settings.

**Still your responsibility.** A scene, STL or image outside `local/` can be published. [Ignore rules do not hide already tracked files](https://docs.github.com/en/get-started/git-basics/ignoring-files). They also do not protect cloud-synced folders or ZIPs you create manually. When sending a ZIP, select only the files intended for delivery.

### Before sharing

- [ ] I checked the creator and terms for each model, texture, font and reference.
- [ ] I verified dimensions, orientation and appearance outside the working folder.
- [ ] I inspected hidden objects, packed images, metadata and personal paths in the scene.
- [ ] I reviewed scripts in third-party scenes before allowing them to run in Blender.
- [ ] I kept credentials out of the project and checked what any external service would receive and cost.
- [ ] I reviewed the exact files that will become public.

<details>
<summary><strong>Contribute from a clone and enable publication warnings</strong></summary>

Use a fork or a clone with write access to propose changes. Work on a branch and open a pull request so another person can review the handoff. A downloaded ZIP works for exploring the workshop but omits version history.

```sh
git clone https://github.com/Juandi-M/Juandi-3D-proyects.git
cd Juandi-3D-proyects
```

For a fork, replace the URL with your own. Review the [two warning scripts](.githooks/) and enable them in each clone for reminders before committing and pushing.

```sh
git config --local core.hooksPath .githooks
git check-ignore -v local/experiments/Jetpack.STL
git status --short
git diff --cached --name-status
```

The warnings are informational. They cannot block publication or inspect scenes. If your working copy appears among files to publish, stop and check that it lives inside `local/` at the workshop root.

[GitHub Actions](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml) tests startup on three systems. Contributors still need to inspect their work and verify permission to share it.

</details>

### Quick fixes

| What you see | What to try |
| --- | --- |
| `cli/start.py` cannot be found | Extract the ZIP and open a terminal in the folder containing `README.md`. |
| The original file has changed | Save your edits separately and recover the original from a fresh download. |
| Setup keeps an older copy | Rename your existing copy to start a fresh one. |
| The part looks huge or tiny | Frame the selection and check units before scaling. |
| A surface turns pink | Check for missing images, mismatched file names and broken relative paths. |

[Back to the workshop map ↑](README.md#tree)
