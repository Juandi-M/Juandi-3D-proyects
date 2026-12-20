![Juan Projects · 3D Rendering Factory. Del modelo a la imagen o a la pieza impresa.](docs/media/factory.svg)

# Juan Projects · Taller 3D

**[Empezar →](GETTING_STARTED.md)　 ·　 [Descargar el Jetpack ↓](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/modelos/jetpack/Jetpack.STL)　 ·　 [Ver el árbol completo](#arbol)　 ·　 [Ver las pruebas](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml)**

> [!WARNING]
> **Este repositorio es público.** Cualquiera puede descargar los archivos publicados y consultar el historial. Guardá tus pruebas en `local/` y las claves fuera del proyecto.

## 01 · La idea

Imaginá que diseñás una lámpara. Querés ver cómo queda en aluminio, imprimir una prueba y pasarle la escena a alguien que usa otra computadora. **El diseño es uno solo. Lo que cambia es cómo lo vas a usar.**

| Para… | Preparás… | Y obtenés… |
| --- | --- | --- |
| 🎨 Ver el acabado | Un material, luces y una cámara | Una imagen del producto |
| 🧊 Compartir el modelo | La pieza con sus texturas | Un archivo GLB para explorar en 3D |
| 🖨️ Imprimir una prueba | La geometría a escala | Un STL o 3MF para el laminador |

La idea del taller es poder reutilizar el aluminio, las luces o la cámara en el próximo diseño. Cada proyecto conserva su propia escena y sus entregas.

**Disponible hoy** · El [Jetpack original](modelos/jetpack/README.md), una copia de trabajo por persona y pruebas de arranque en tres sistemas.

**En el plan** · Biblioteca de acabados, escenas de estudio, Blender MCP, asistentes de OpenAI y renderizado por lotes. Por ahora el trabajo de diseño se hace a mano en Blender.

## 02 · Arranque rápido

### Elegí hasta dónde querés llegar

- **Solo quiero ver la pieza.** [Descargá el STL](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/modelos/jetpack/Jetpack.STL) y abrilo en tu visor 3D o laminador. Listo.
- **Quiero experimentar.** [Descargá el taller en ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip), extraelo y abrí una terminal en la carpeta que contiene este README. Con Python 3 alcanza para preparar tu copia.
- **Quiero colaborar.** Seguí la [guía para trabajar en equipo](GETTING_STARTED.md#equipo). Incluye qué compartir, qué dejar fuera y cómo revisar una entrega.

| macOS y Linux | Windows |
| --- | --- |
| `python3 cli/start.py` | `py -3 cli/start.py` |

**Tu primera pieza queda en `local/experiments/Jetpack.STL`.** En Blender, elegí **Archivo → Importar → STL**. Si volvés a ejecutar el arranque, tu copia se conserva. El comando funciona sin conexión, sin instalar paquetes y sin cuentas de OpenAI o Blender MCP.

### Qué hace que el taller sea portable

- **Una copia por persona.** Cada quien elige dónde guardar el taller. Las pruebas de una persona quedan en su propia carpeta.
- **Rutas relativas.** Una escena busca sus texturas dentro del proyecto. Otra persona puede mover la carpeta completa a su equipo.
- **Recursos juntos.** Si compartís un OBJ, incluí su MTL y sus imágenes. Si querés entregar un solo archivo con el acabado, exportá un GLB y comprobalo en otro visor.

> [!TIP]
> **Probá la portabilidad antes de entregar.** Copiá la carpeta del proyecto a otra ubicación, cerrá Blender y abrí la copia con la carpeta original temporalmente fuera de alcance. Si falta una textura, todavía hay una dependencia externa.

## 03 · Cómo leer el árbol

### Buscá lo que querés hacer

| Si estás buscando… | Andá a… | Qué vas a encontrar |
| --- | --- | --- |
| 📦 La pieza de ejemplo | [`modelos/jetpack/`](modelos/jetpack/) | El STL original y su ficha |
| ✏️ Un lugar para probar | `local/` | Tu copia, borradores y renders de prueba |
| 🧱 Algo para reutilizar | `assets/` | Modelos, materiales, texturas y entornos |
| 🛠️ Un diseño en curso | `projects/` | La escena editable y sus exportaciones |
| 💡 Una forma de empezar | `templates/` y `presets/` | Escenas base y ajustes de cámara o luz |
| ⚙️ Automatizar una tarea | `helpers/`, `integrations/` y `pipelines/` | Herramientas, conexiones y secuencias de pasos |
| 🖼️ Trabajos terminados | `gallery/` | Imágenes y animaciones elegidas para publicar |

<a id="arbol"></a>

### Árbol completo del taller

Este es el **plano de crecimiento**. Las líneas con **✓** existen hoy y **○** indica carpetas que crea el arranque en tu equipo. El resto son ejemplos y destinos previstos. Crearemos cada carpeta cuando tenga contenido.

```text
Juandi-3D-proyects/
│
├── modelos/                         ✓ Catálogo actual
│   └── jetpack/                     ✓ Ejemplo disponible
│       ├── Jetpack.STL              ✓ Original sin cambios
│       └── README.md                ✓ Autor, licencia y medidas
│
├── assets/                            Biblioteca compartida
│   ├── models/
│   │   ├── original/                  Diseños propios
│   │   └── third-party/               Diseños de terceros
│   │       └── jetpack/               Ubicación futura del ejemplo
│   │           ├── Jetpack.STL
│   │           ├── LICENSE
│   │           └── README.md
│   ├── materials/                     Acabados reutilizables
│   │   ├── metals/
│   │   ├── plastics/
│   │   ├── glass/
│   │   ├── rubber/
│   │   ├── fabrics/
│   │   └── organic/
│   ├── textures/                      Imágenes para superficies
│   ├── hdri/                          Luz y reflejos del entorno
│   ├── environments/                  Escenarios
│   ├── decals/                        Etiquetas y detalles
│   └── fonts/                         Tipografías
│
├── projects/                          Una carpeta por diseño
│   └── example-project/
│       ├── source/                    Originales
│       ├── blender/                   Escenas editables
│       ├── textures/                  Imágenes de esta pieza
│       ├── exports/
│       │   ├── stl/                   Geometría para imprimir
│       │   ├── obj/                   OBJ, MTL e imágenes
│       │   ├── glb/                   Modelo con acabado
│       │   └── 3mf/                   Impresión con materiales
│       ├── renders/                   Imágenes finales
│       ├── references/                Referencias compartibles
│       ├── project.yaml               Unidades y ajustes
│       └── README.md                  Cómo abrirlo y usarlo
│
├── helpers/                           Herramientas pequeñas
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
│   │   ├── turntable/                 Vista giratoria
│   │   ├── batch/                     Varias escenas en serie
│   │   └── post-processing/
│   └── printing/
│       ├── validation/
│       ├── scaling/
│       ├── orientation/
│       └── slicing/
│
├── integrations/                      Conexiones externas
│   ├── blender-mcp/
│   ├── openai/
│   └── slicers/
│
├── pipelines/                         Tareas de principio a fin
│   ├── import-model/
│   ├── repair-model/
│   ├── prepare-print/
│   ├── generate-textures/
│   ├── product-render/
│   ├── render-360/
│   └── export-all/
│
├── presets/                           Ajustes reutilizables
│   ├── cameras/
│   ├── lighting/
│   ├── rendering/
│   ├── materials/
│   └── printing/
│
├── templates/                         Puntos de partida
│   ├── new-project/
│   ├── studio.blend
│   ├── product.blend
│   └── turntable.blend
│
├── gallery/                           Portafolio público
│   ├── images/
│   ├── animations/
│   └── thumbnails/
│
├── cli/                             ✓ Comandos del taller
│   └── start.py                     ✓ Prepara tu copia
├── tests/                           ✓ Pruebas de arranque
│   └── test_start.py                ✓ Comprueba la copia
├── docs/                            ✓ Documentación visual
│   ├── media/                       ✓ Portada del taller
│   ├── architecture/
│   ├── workflows/
│   ├── standards/
│   └── licensing/
│
├── local/                           ○ Solo en tu equipo
│   ├── experiments/                 ○ Copia de trabajo
│   ├── private-models/              ○ Modelos de uso personal
│   ├── cache/                       ○ Datos reutilizables
│   ├── temp/                        ○ Archivos temporales
│   └── renders/                     ○ Imágenes de prueba
│
├── .env.example                       Ejemplo sin claves
├── pyproject.toml                     Herramientas de Python
├── LICENSE                            Licencia del código
├── LICENSE-ASSETS.md                  Licencias de los recursos
├── AGENTS.md                        ✓ Reglas para asistentes
├── GETTING_STARTED.md               ✓ Guía de inicio
└── README.md                        ✓ Este mapa
```

## 04 · Del primer modelo a la entrega

### Un ejemplo con la lámpara

1. **Prepará la pieza.** Conservá el archivo original, hacé una copia y anotá cuánto debería medir.
2. **Dale un acabado.** Elegí aluminio cepillado, ubicá una luz lateral y probá el encuadre.
3. **Elegí la salida.** Guardá una imagen para mostrarla, un GLB para explorarla o un 3MF para preparar la impresión.
4. **Probá la entrega.** Abrila en otro lugar, comprobá escala y texturas, y agregá el crédito de cada recurso.

<details>
<summary><strong>🎨 ¿Dónde se guardan los colores y el relieve?</strong></summary>

El material describe cómo responde una superficie a la luz. Las texturas son imágenes que indican dónde cambia el color, el brillo o el relieve. Un shader combina esa información para dibujar la superficie.

#### Ejemplo de un acabado reutilizable

```text
assets/materials/metals/brushed-aluminum/
├── basecolor.png       Color de la superficie
├── normal.png          Relieve aparente
├── roughness.png       Difusión de los reflejos
├── metallic.png        Zonas metálicas
├── ao.png              Sombras de contacto
├── displacement.png    Relieve geométrico
├── material.blend      Material listo para Blender
├── preview.png         Muestra del acabado
├── material.yaml       Escala y ajustes
└── LICENSE             Permisos de uso
```

Usá solo los mapas que necesite el acabado. En la biblioteca, guardá juntos los que forman un material. Reservá `assets/textures/` para imágenes reutilizables por separado.

| Archivo | Qué conviene saber |
| --- | --- |
| `.blend` | Conserva la escena editable. Revisá sus archivos externos. |
| `.stl` | Lleva la forma. Confirmá unidades y escala en el laminador. |
| `.obj` + `.mtl` | El OBJ describe la forma y el MTL define los materiales y referencia las imágenes. |
| `.glb` / `.gltf` | GLB puede reunir geometría y texturas en un archivo. Un glTF puede depender de otros archivos. |
| `.3mf` | Permite guardar unidades, colores y materiales para impresión. Revisá la compatibilidad del laminador. |
| `.hdr` / `.exr` | Pueden aportar iluminación de entorno y reflejos. |
| `.png` / `.jpg` | Imágenes para texturas y presentaciones. |

Más sobre [OBJ y MTL](https://loc.gov/preservation/digital/formats/fdd/fdd000507.shtml), [GLB en Blender](https://docs.blender.org/manual/en/4.4/addons/import_export/scene_gltf2.html) y [3MF para impresión](https://3mf.io/resources/faq/).

</details>

<details>
<summary><strong>⚙️ ¿Cómo funcionará la automatización?</strong></summary>

#### Un proceso, varias salidas

```mermaid
flowchart TD
    A[Importar una copia] --> B[Revisar medidas y geometría]
    B --> C[Preparar la escena en Blender]
    D[Materiales, texturas y luces] --> C
    E[Asistencia opcional de OpenAI y Blender MCP] --> C
    C --> F[Renderizar]
    C --> G[Exportar para un visor]
    B --> H[Preparar la impresión]
    F --> I[Imagen o animación]
    G --> J[GLB u OBJ]
    H --> K[STL o 3MF]
```

Un **helper** resuelve un paso, como medir una pieza. Un **preset** guarda una elección, como la posición de cámara. Un **pipeline** junta pasos y ajustes para repetir el resultado con otro modelo.

#### Comandos que nos gustaría ofrecer

Estos ejemplos describen el diseño futuro. Hoy el único comando de inicio es [`cli/start.py`](cli/start.py).

```text
factory import lampara.stl
factory analyze lampara
factory repair lampara
factory material lampara brushed-aluminum
factory render lampara --preset studio
factory render lampara --360
factory export lampara --format glb
factory print lampara --scale 2
```

#### Herramientas que evaluaremos

| Para qué | Opciones previstas |
| --- | --- |
| Organizar las herramientas | Python, uv y Typer |
| Revisar y transformar geometría | Trimesh, NumPy y Open3D |
| Controlar escenas | Blender, bpy y Blender MCP |
| Asistir con imágenes y análisis | SDK de OpenAI |
| Producir imágenes y animaciones | Cycles, EEVEE y FFmpeg |

El arranque usa solo la biblioteca estándar de Python. Las demás herramientas se evaluarán cuando haga falta cada función.

</details>

<details>
<summary><strong>🧪 ¿Qué comprueba GitHub Actions?</strong></summary>

El [flujo de arranque](.github/workflows/checks.yml) prepara una copia limpia en Linux, Windows y macOS al recibir cambios en `main`, al abrir o actualizar una propuesta de cambios o al ejecutarlo manualmente.

- Comprueba la integridad del Jetpack y la creación de la copia.
- Repite el arranque después de simular una edición y verifica que se conserva.
- Revisa que el espacio personal y los archivos de configuración indicados queden fuera de la entrega.

Las pruebas se limitan al arranque. No abren Blender, llaman a OpenAI ni publican escenas. [Consultar las ejecuciones](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml).

</details>

### Créditos y permisos

El [Jetpack en miniatura](modelos/jetpack/Jetpack.STL) es obra de **Richard Harrison (Animal_Designs)**, de la colección [Jetpack & Helmet](https://www.thingiverse.com/thing:4391841). Se comparte sin cambios bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Conservá la atribución, usalo con fines no comerciales y mantené las adaptaciones en tu copia personal.

Para las aportaciones propias se proponen [MIT](https://opensource.org/license/mit) para el código y [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) para los recursos creativos. **Son propuestas pendientes de adopción.** Cada recurso de terceros conserva su licencia.

---

**[Abrir la guía de inicio →](GETTING_STARTED.md)** · [Ficha del Jetpack](modelos/jetpack/README.md) · [Reglas para asistentes](AGENTS.md)
