![Juan Projects · 3D Rendering Factory. From a 3D model to a render or a printed part.](docs/media/factory.svg)

# Juan Projects · 3D Workshop

**[Get started →](GETTING_STARTED.md)　 ·　 [Print Z-6 ↓](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/Z6-Easy.3mf)　 ·　 [MCP & rendering](#mcp)　 ·　 [File names](#naming)　 ·　 [Full project tree](#tree)　 ·　 [Startup checks](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml)**

> [!WARNING]
> **This repository is public.** Anyone can download published files and browse the history. Keep experiments in `local/` and credentials outside the workshop.

## Z-6 V2 · Split collar for a plush display

[**Print the fit tests**](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/split-v2/Z6-Fit-V2.zip) · [Full print kit](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/split-v2/Z6-Split-V2.zip) · [Blender studio](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/split-v2/Z6-Studio-Ready.blend) · [Assembly and renders](assets/models/z6/split-v2/README.md)

The V2 body measures 76.2 × 63.5 mm without the removable top. The collar joins from both sides and attaches at four points. Check fit before printing the full kit. This prototype has been checked digitally and still needs a physical test.

![Z-6 V2 assembly](assets/models/z6/split-v2/Assembly.png)

## Print the Z-6 · 120 mm display versions

[**Download Easy 3MF**](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/Z6-Easy.3mf) · [Easy STL](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/z6/Z6-Easy.stl) · [Detailed files and print settings](assets/models/z6/README.md) · [Blender studio](assets/models/z6/Z6-Pair.blend)

![Olive and weathered Z-6 jetpacks](assets/models/z6/Z6-Pair.png)

On Windows, macOS or Linux, open one print file in a slicer that supports your printer. Choose your printer and filament, keep the flat back down and confirm the long side is 120 mm. Start with the Easy version. Both finishes share the same geometry.

**No custom setup is needed to print.** A slicer is enough. To edit the scene, install Blender and open the bundled studio. Python, MCP, API keys and the original workstation are optional. For offline use, [download the repository ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip), extract it and open `assets/models/z6/`.

## 01 · The idea

Imagine designing a desk lamp. You want to see it in brushed aluminum, print a test piece, and send the scene to a friend on a different computer. **One design gives you three ways to share your work.**

| Your goal | What you need | What you get |
| --- | --- | --- |
| 🎨 See the finish | A material, lighting and a camera | A product image |
| 🧊 Share an interactive model | The shape and its textures | A GLB file to explore in 3D |
| 🖨️ Print a test piece | A model at the right scale | An STL or 3MF for a slicer |

The workshop gives each design a home for its editable scene and finished files. A shared library will let you use the same aluminum finish, lights or camera setup on your next project.

**Ready today** · [Z-6 models and renders](assets/models/z6/README.md), the [original sample](assets/models/third-party/jetpack/README.md), a Blender comparison script and cross-platform checks.

**Planned** · Reusable material libraries, OpenAI helpers and batch rendering.

## 02 · Get a head start

### Pick your starting point

- **Just looking?** [Download the STL](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/assets/models/third-party/jetpack/Jetpack.STL) and open it in a 3D viewer or slicer.
- **Ready to experiment?** [Download the workshop ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing this README. Run the command below for your computer, or [set up by hand](GETTING_STARTED.md#setup).
- **Working with someone?** Start with the [team guide](GETTING_STARTED.md#team) to see what travels with a project and what stays on your computer.

| macOS & Linux | Windows |
| --- | --- |
| `python3 cli/start.py` | `py -3 cli/start.py` |

**Open `local/experiments/Jetpack.STL`** in Blender using **File → Import → STL**. Running the command again preserves your edits. Setup works offline with Python 3 and requires no extra packages, accounts or API keys.

### What makes it portable?

- **One copy per person.** Choose any folder on your computer. Everyone works on their own copy.
- **Relative paths.** Scenes look for textures inside the project, so the whole folder can move between computers.
- **Complete deliveries.** Keep an OBJ with its MTL and texture images. For a single file with the finish included, export a GLB and check it in another viewer.

> [!TIP]
> **Try the handoff yourself.** Copy the project to a second location. Close Blender and open the copy with the original folder temporarily unavailable. A missing texture tells you which file still needs to travel with the scene.

<a id="mcp"></a>

### MCP & rendering · Which tool should I use?

**Start with Blender.** You can model, color and render a piece there. If you want Codex to help, the Model Context Protocol (MCP) gives it a way to call tools and inspect the results.

| I want to… | Choose | Example with the desk lamp |
| --- | --- | --- |
| 🛠️ Edit an open scene | [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) | Ask Codex to give the shade a brushed metal finish and move the light to the left. |
| 👀 Check a design quickly | [Google Three-Live MCP](https://github.com/google/three-live) | Export a GLB, then ask for four views in one image to check the shade from several angles. |
| 💡 Study light and reflections | [Mitsuba 3](https://mitsuba-renderer.org/) | Render the same lamp under soft and hard lighting to compare reflections and shadows. |

#### What is Mitsuba 3?

Mitsuba 3 is a **rendering engine**. It simulates how light bounces around a scene to produce an image. Codex can use its [Python interface](https://mitsuba.readthedocs.io/en/stable/src/quickstart/mitsuba_quickstart.html) to set up the model, materials, lights and camera. This route needs no MCP server. If your scene already looks right in Blender, you can finish it there with Cycles.

**What we tested** · Three-Live returned a four-view PNG through MCP, and Mitsuba rendered a separate studio scene on Apple Silicon using [Metal](https://github.com/mitsuba-renderer/mitsuba3/releases/tag/v3.9.0). These were local trials. The workshop starter installs none of these tools. Blender Lab MCP is still planned.

> [!WARNING]
> **Before connecting Blender to an assistant**, read [Blender Lab’s safety guidance](https://www.blender.org/lab/mcp-server/). Its add-on can run generated Python with access to your files. Use an isolated environment without sensitive data. The workshop’s `local/` folder only excludes files from Git.

## 03 · Find your way around

### The map at a glance

| I want to… | Look in… | What belongs there |
| --- | --- | --- |
| 🧩 Print or edit the split collar | [Z-6 V2](assets/models/z6/split-v2/README.md) | Parts, gauges, fit tests, studio, downloads and renders |
| 📦 Open the sample | [`assets/models/third-party/jetpack/`](assets/models/third-party/jetpack/) | The original STL and credits |
| ✏️ Experiment | `local/` | Your personal copy, drafts and test renders |
| 🧱 Reuse a resource | `assets/` | Models, materials, textures and environments |
| 🛠️ Work on a design | `projects/` | Editable scenes and exports |
| 💡 Start from a saved setup | `templates/` and `presets/` | Starter scenes, lighting and cameras |
| ⚙️ Automate a task | `helpers/`, `integrations/` and `pipelines/` | Tools, connections and repeatable steps |
| 🖼️ Browse finished work | [V2 renders](assets/models/z6/split-v2/renders/) | Numbered shots and comparison grids |

<a id="naming"></a>

### Name it once, find it again

Use English names. Give each shared design a folder under `assets/models/`. Use lowercase words separated by hyphens for folders. A separate version folder such as `split-v2/` keeps incompatible parts together. Keep an existing download path stable when improving its contents.

| What you are saving | Pattern | Example |
| --- | --- | --- |
| Production part | Model code and part name | `Z6-Body.stl` and `Z6-Body.3mf` |
| Fit gauge or test piece | Purpose and part name | `Gauge-Left.stl`, `Test-Clip.3mf` |
| Editable studio | Model code and description | `Z6-Studio-Ready.blend` |
| Assembly overview | One per kit | `Assembly.png` |
| Individual view | Two-digit order, view and source in `renders/` | `01-Mounts-Studio.png` |
| Comparison grid | Model code, finish and source | `Z6-Olive-OpenAI.png` |
| Download | Model code and contents, with the kit version when applicable | `Z6-Split-V2.zip` |

Match the exact spelling of paired STL and 3MF files. Use a short model code such as `Z6` or `Lamp`, with capitalized words separated by hyphens. Keep dates, personal names and labels like `final-final` out of published filenames. Preserve third-party filenames and credits. For Python tools, use lowercase words separated by underscores, such as `render_pair.py`.

### Keep your working folder tidy

| Folder | What goes here | What to keep |
| --- | --- | --- |
| `local/experiments/<model>/` | Editable scene, source data and build scripts | Keep the current project and its dependencies |
| `local/prints/<model>/` | Slicer trials and fit checks | Keep the parts that fit together |
| `local/renders/<model>/` | Proofs and renders | Keep selected images and any source frames you still need |
| `local/temp/` and `local/cache/` | Run logs, scratch files and caches | Remove only known, reproducible files after the job closes |

The [ignore list](.gitignore) excludes the entire root `local/` folder. It also catches stray logs, process IDs, temporary files and Blender backups. Ignoring a file leaves it on disk. It cannot unpublish a tracked file. Keep your own backup of work you need. Review the [sharing checklist](GETTING_STARTED.md#team) before copying selected files into the public library.

<a id="tree"></a>

### Full project tree

**✓ Available now**　·　 **○ Created on your computer**　·　 **Unmarked = planned**

This is the workshop blueprint. Planned folders appear as we add content. You can start with just the sample and your local copy.

```text
Juandi-3D-proyects/
│
├── assets/                          ✓ Shared library
│   ├── models/                      ✓ 3D models
│   │   ├── z6/                      ✓ Ready to print
│   │   │   ├── split-v2/            ✓ Studio, renders, fit tests and print kit
│   │   │   ├── README.md            ✓ Print guide
│   │   │   ├── Z6-Easy.3mf          ✓ Flat relief
│   │   │   ├── Z6-Easy.stl
│   │   │   ├── Z6-Print.3mf         ✓ Detailed display model
│   │   │   ├── Z6-Print.stl
│   │   │   ├── Z6-Print-Comparison.png
│   │   │   ├── Z6-Pair.blend        ✓ Both finishes
│   │   │   └── Z6-Pair.png
│   │   ├── original/                  Our own designs
│   │   └── third-party/             ✓ Other creators’ work
│   │       └── jetpack/             ✓ Sample model
│   │           ├── Jetpack.STL      ✓ Unchanged original
│   │           ├── LICENSE
│   │           └── README.md        ✓ Credits, terms and size
│   ├── materials/                     Reusable finishes
│   │   ├── metals/
│   │   ├── plastics/
│   │   ├── glass/
│   │   ├── rubber/
│   │   ├── fabrics/
│   │   └── organic/
│   ├── textures/                      Surface images
│   ├── hdri/                          Environment lighting
│   ├── environments/                  Sets and backgrounds
│   ├── decals/                        Labels and details
│   └── fonts/                         Typefaces
│
├── projects/                          One folder per design
│   └── example-project/
│       ├── source/                    Original files
│       ├── blender/                   Editable scenes
│       ├── textures/                  Images used by this design
│       ├── exports/
│       │   ├── stl/                   Printable geometry
│       │   ├── obj/                   OBJ, MTL and images
│       │   ├── glb/                   Model with its finish
│       │   └── 3mf/                   Prints with materials
│       ├── renders/                   Finished images
│       ├── references/                References cleared for sharing
│       ├── project.yaml               Units and settings
│       └── README.md                  How to open and use it
│
├── helpers/                           Small reusable tools
│   ├── geometry/
│   │   ├── importers/
│   │   ├── exporters/
│   │   ├── converters/
│   │   ├── mesh-repair/
│   │   ├── measurements/
│   │   └── optimization/
│   ├── blender/
│   │   ├── modeling/
│   │   ├── modifiers/
│   │   ├── materials/
│   │   ├── uv-mapping/
│   │   ├── animation/
│   │   └── scenes/
│   ├── openai/
│   │   ├── vision/
│   │   ├── image-generation/
│   │   ├── texture-generation/
│   │   ├── model-analysis/
│   │   └── prompts/
│   ├── rendering/
│   │   ├── cameras/
│   │   ├── lighting/
│   │   ├── composition/
│   │   ├── turntable/                 Rotating product views
│   │   ├── batch/                     Multiple scenes in one run
│   │   └── post-processing/
│   └── printing/
│       ├── validation/
│       ├── scaling/
│       ├── orientation/
│       └── slicing/
│
├── integrations/                      External connections
│   ├── blender-mcp/                   Edit a live Blender scene
│   ├── three-live-mcp/                Preview a GLB from several angles
│   ├── mitsuba/                       Render a scene with Python
│   ├── openai/
│   └── slicers/
│
├── pipelines/                         Repeatable workflows
│   ├── import-model/
│   ├── repair-model/
│   ├── prepare-print/
│   ├── generate-textures/
│   ├── product-render/
│   ├── render-360/
│   └── export-all/
│
├── presets/                           Saved settings
│   ├── cameras/
│   ├── lighting/
│   ├── rendering/
│   ├── materials/
│   └── printing/
│
├── templates/                         Starter scenes
│   ├── new-project/
│   ├── studio.blend
│   ├── product.blend
│   └── turntable.blend
│
├── gallery/                           Public portfolio
│   ├── images/
│   ├── animations/
│   └── thumbnails/
│
├── cli/                             ✓ Workshop commands
│   ├── render_pair.py               ✓ Compare finishes
│   └── start.py                     ✓ Prepare your working copy
├── tests/                           ✓ Startup checks
│   ├── test_layout.py               ✓ Check names, guides and ignore rules
│   ├── test_z6.py                   ✓ Validate shared models
│   └── test_start.py                ✓ Test the first and next runs
├── docs/                            ✓ Documentation
│   ├── media/                       ✓ Workshop banner
│   │   └── factory.svg              ✓ Cover illustration
│   ├── architecture/
│   ├── workflows/
│   ├── standards/
│   └── licensing/
│
├── local/                           ○ Your own workspace
│   ├── experiments/                 ○ Working copies
│   │   └── Jetpack.STL             ○ Open this one
│   ├── prints/                      ○ Created when needed for print trials
│   ├── private-models/              ○ Personal models
│   ├── cache/                       ○ Reusable temporary data
│   ├── temp/                        ○ Intermediate files
│   └── renders/                     ○ Test images
│
├── .env.example                       Settings without keys
├── pyproject.toml                     Python project settings
├── LICENSE                            Code license
├── LICENSE-ASSETS.md                  Asset licensing guide
├── AGENTS.md                        ✓ Instructions for assistants
├── GETTING_STARTED.md               ✓ First steps
└── README.md                        ✓ You are here
```

## 04 · From first model to finished work

### A desk lamp in four steps

1. **Prepare the part.** Save the original, make a working copy and note how tall the lamp should be.
2. **Choose a finish.** Try brushed aluminum, add a side light and frame the lamp.
3. **Choose a format.** Save an image for a presentation, a GLB for a viewer or a 3MF for your slicer.
4. **Check the handoff.** Open the export elsewhere, check scale and textures, and include credits for each resource.

<details>
<summary><strong>🎨 Where do the colors and surface details live?</strong></summary>

A material describes how a surface responds to light. Texture images tell it where color, gloss or relief should change. A shader combines those details to draw the surface.

#### A reusable finish

```text
assets/materials/metals/brushed-aluminum/
├── basecolor.png       Surface color
├── normal.png          Apparent surface detail
├── roughness.png       How sharp the reflections look
├── metallic.png        Which areas behave like metal
├── ao.png              Contact shading
├── displacement.png    Physical surface relief
├── material.blend      Blender material
├── preview.png         Finish sample
├── material.yaml       Scale and settings
└── LICENSE             Terms of use
```

Use only the maps a finish needs. Keep a material’s maps together. Save standalone images that work across many designs in `assets/textures/`.

| Format | What travels with it |
| --- | --- |
| `.blend` | Editable scene. Check for linked files before sharing. |
| `.stl` | Shape. Confirm physical size in your slicer. |
| `.obj` + `.mtl` | OBJ stores geometry. MTL defines materials and points to texture images. |
| `.glb` / `.gltf` | GLB can bundle geometry and images. A glTF may reference separate files. |
| `.3mf` | Units, colors and materials for printing. Check your slicer’s support. |
| `.hdr` / `.exr` | Images that can provide environment lighting and reflections. |
| `.png` / `.jpg` | Texture maps and presentation images. |

Learn about [OBJ and MTL](https://loc.gov/preservation/digital/formats/fdd/fdd000507.shtml), [GLB in Blender](https://docs.blender.org/manual/en/4.4/addons/import_export/scene_gltf2.html) and [3MF for printing](https://3mf.io/resources/faq/).

</details>

<details>
<summary><strong>⚙️ How will automation work?</strong></summary>

#### One model, several outputs

```mermaid
flowchart TD
    A[Import a copy] --> B[Check size and geometry]
    B --> C[Set up the Blender scene]
    D[Materials, textures and lights] --> C
    E[Codex via Blender Lab MCP] --> C
    C --> F[Render with Cycles or EEVEE]
    B --> L[Set up a Mitsuba scene in Python]
    L --> M[Studio image]
    C --> G[Export for a viewer]
    B --> H[Prepare for printing]
    F --> I[Image or animation]
    G --> J[GLB or OBJ]
    G --> N[Preview a GLB with Three-Live MCP]
    N --> O[Four-view image]
    H --> K[STL or 3MF]
```

A **helper** performs one task, like measuring the lamp. A **preset** remembers a choice, like a camera angle. A **pipeline** combines steps and settings so you can repeat the same process with another model.

#### Proposed commands

These examples illustrate the plan. The only startup command available today is [`cli/start.py`](cli/start.py).

```text
factory import lamp.stl
factory analyze lamp
factory repair lamp
factory material lamp brushed-aluminum
factory render lamp --preset studio
factory render lamp --360
factory export lamp --format glb
factory print lamp --scale 2
```

#### Tools under consideration

| Job | Options |
| --- | --- |
| Organize tools and commands | Python, uv and Typer |
| Inspect and transform geometry | Trimesh, NumPy and Open3D |
| Control scenes | Blender, bpy and Blender Lab MCP |
| Preview exported models | Google Three-Live MCP |
| Assist with images and analysis | OpenAI SDK |
| Render still images | Cycles, EEVEE and Mitsuba 3 |
| Produce animation | Cycles, EEVEE and FFmpeg |

Startup uses only the Python standard library. We’ll evaluate the other tools as each feature takes shape.

</details>

<details>
<summary><strong>🧪 What does GitHub Actions check?</strong></summary>

The [startup workflow](.github/workflows/checks.yml) prepares a fresh copy on Linux, Windows and macOS for pushes to `main`, pull requests and manual runs.

- Checks the original Jetpack and creates a working copy.
- Simulates a local edit and runs setup again to check that it survives.
- Checks that the personal workspace and selected settings stay out of the public files.

The tests also check naming, repeated guide sections, local exclusions, the published Z-6 files and mesh connectivity. They do not run Blender, call OpenAI or publish scenes. [View the latest runs](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml).

</details>

### Compare two finishes in Blender

Place two models side by side in separate top-level collections in a saved studio scene. Turn them about 30° in opposite directions, frame both with the active camera and light them together. From the repository root, replace the example names with your own.

```sh
blender -b local/experiments/studio.blend --python-exit-code 1 --python cli/render_pair.py -- "Left" "Right" local/renders/comparison.png
```

The [comparison script](cli/render_pair.py) keeps your camera, lighting and resolution, hides unrelated meshes and renders a new PNG with 40 Cycles samples and denoising. Add `--clean "Paint"` to preview a named material using its viewport color and a satin finish without texture layers. Omit that option to preserve intentional wear. The command leaves the saved scene unchanged.

### Credits and permissions

The [miniature Jetpack](assets/models/third-party/jetpack/Jetpack.STL) comes from [Jetpack & Helmet](https://www.thingiverse.com/thing:4391841) by **Richard Harrison (Animal_Designs)**. It is shared unchanged under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). Credit the creator, use it only for noncommercial purposes and keep adaptations in your personal workspace.

The proposed licenses for original contributions are [MIT](https://opensource.org/license/mit) for code and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for creative assets. **These proposals have not been adopted.** Third-party resources retain their own terms.

---

**[Get started →](GETTING_STARTED.md)** · [Jetpack details](assets/models/third-party/jetpack/README.md) · [Agent instructions](AGENTS.md)
