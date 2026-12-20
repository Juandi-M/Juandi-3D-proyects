[← Volver al taller](README.md)　 ·　 [Descargar el ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip)　 ·　 [Ficha del Jetpack](modelos/jetpack/README.md)

# Getting Started · Tu primera pieza

> [!WARNING]
> **Este repositorio es público.** Trabajá sobre una copia. Guardá las pruebas en `local/` y las credenciales fuera del taller. Los archivos publicados pueden seguir en el historial aunque después los borrés.

## 1 · Elegí tu punto de partida

| Quiero… | Necesito… | Empiezo por… |
| --- | --- | --- |
| Ver el Jetpack | Un visor 3D o laminador | [Descargar solo el STL](https://raw.githubusercontent.com/Juandi-M/Juandi-3D-proyects/main/modelos/jetpack/Jetpack.STL) |
| Editar una copia | Blender y el archivo de trabajo | [Preparar mi carpeta](#inicio) |
| Aportar un diseño propio | Una copia del repositorio y permiso para compartir los recursos | [Trabajar en equipo](#equipo) |

Podés arrancar sin cuenta de GitHub, sin clave de OpenAI y sin configurar Blender MCP. Si solo descargaste el STL, duplicalo antes de experimentar y pasá al [paso 3](#abrir).

<a id="inicio"></a>

## 2 · Prepará tu carpeta

[Descargá el ZIP](https://github.com/Juandi-M/Juandi-3D-proyects/archive/refs/heads/main.zip) y **extraelo** en una carpeta personal donde puedas guardar archivos. Si ya tenés un clon propio, usá esa carpeta. Buscá el nivel donde están `README.md`, `cli/` y `modelos/`.

### Sin terminal

1. Creá una carpeta llamada `local` junto a `README.md` y dentro de ella otra llamada `experiments`.
2. Copiá `modelos/jetpack/Jetpack.STL` a `local/experiments/`. Dejá el original en su sitio.
3. Si ya tenías una copia editada, conservala y poné otro nombre a la copia nueva.

### Con Python 3

Si preferís preparar todas las carpetas de una vez, abrí una terminal en la raíz del taller. Elegí **un solo comando** según tu equipo.

| Equipo | Comando |
| --- | --- |
| Windows · PowerShell | `py -3 cli/start.py` |
| macOS · Terminal | `python3 cli/start.py` |
| Linux · Terminal | `python3 cli/start.py` |

Si Windows usa `python` en lugar de `py`, comprobá que `python --version` muestre Python 3 y ejecutá `python cli/start.py`. Si no tenés Python, podés seguir la ruta manual.

El [arranque](cli/start.py) verifica el original, crea cinco carpetas dentro de `local/` y copia el Jetpack si todavía no existe. Podés repetirlo sin perder ediciones. No instala paquetes ni envía archivos a servicios externos.

```text
local/
├── experiments/
│   └── Jetpack.STL      ← Abrí esta copia
├── private-models/        Modelos de uso personal
├── cache/                 Datos que se pueden regenerar
├── temp/                  Archivos de paso
└── renders/               Pruebas de imagen
```

<a id="abrir"></a>

## 3 · Abrí y revisá el Jetpack

1. En [Blender](https://www.blender.org/download/), abrí una escena vacía o eliminá el cubo inicial de una escena nueva.
2. Elegí **Archivo → Importar → STL** y seleccioná `local/experiments/Jetpack.STL`. Usá **Encuadrar selección** si no ves la pieza.
3. Revisá las dimensiones. El archivo original mide aproximadamente **15,24 × 18,80 × 15,34 unidades**. Un STL no indica si son milímetros o pulgadas. Confirmá el tamaño físico deseado en el laminador.
4. Guardá la escena como `local/experiments/jetpack-prueba.blend`. Cerrala y volvé a abrirla para comprobar que podés retomar el trabajo.

**Ya terminaste el arranque** cuando podés abrir tu escena y el [original](modelos/jetpack/Jetpack.STL) sigue intacto.

> [!IMPORTANT]
> El Jetpack de Richard Harrison (Animal_Designs) se distribuye bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Podés experimentar con él en privado para fines no comerciales. No publiques adaptaciones bajo esta licencia. Para ensayar una entrega pública, usá una pieza propia.

<a id="equipo"></a>

## 4 · Trabajá en equipo

### Una persona, una copia

Cada integrante trabaja en una carpeta propia, incluso si comparte computadora. Usá cuentas del sistema separadas si necesitás privacidad. El taller no gestiona usuarios ni sincroniza escenas en vivo. Si dos personas van a editar el mismo `.blend`, acuerden quién trabaja en él o separen las piezas en escenas distintas.

**Para pasar un diseño a otro equipo**, agrupá lo que necesita la otra persona. Este ejemplo usa una lámpara propia.

```text
lampara/
├── README.md             Autor, permisos, medidas y versión de Blender
├── blender/
│   └── lampara.blend     Escena editable
├── textures/
│   └── aluminio.png      Imagen que usa la escena
└── exports/
    └── lampara.glb       Vista portable del producto
```

En Blender, guardá primero la escena y convertí las rutas de los recursos a relativas desde **Archivo → Datos externos**. Para el ejemplo, la ruta de la textura desde la escena sería `//../textures/aluminio.png`. Verificá la entrega en otra carpeta sin acceso a los originales. Usá los mismos nombres, incluidas mayúsculas y minúsculas, en todos los equipos.

### Qué se comparte y qué queda en tu equipo

| Compartí después de revisar | Dejá fuera de la entrega |
| --- | --- |
| Modelo propio, autoría, licencia y escala | Adaptaciones sin permiso y referencias privadas |
| Texturas autorizadas y rutas relativas | Carpetas personales, ubicaciones de red y datos de clientes |
| Escena limpia, exportaciones e imágenes finales | Copias automáticas, pruebas, cachés y archivos temporales |
| Instrucciones reproducibles | Claves, mensajes, ajustes de tu editor y configuración personal de MCP |

**Qué se ignora automáticamente.** En un clon, las reglas excluyen `local/` de la raíz, `.env` y sus variantes, `.mcp.json`, respaldos numerados de Blender, archivos de correo `.eml` y `.mbox`, entornos `.venv/` y ajustes locales de los editores indicados en [la lista completa](.gitignore).

**Qué depende de vos.** Un `.blend`, un STL o una imagen fuera de `local/` se pueden publicar. [Las exclusiones no ocultan archivos ya registrados](https://docs.github.com/en/get-started/git-basics/ignoring-files). Tampoco protegen una carpeta sincronizada con la nube o un ZIP que armes a mano. Si enviás un ZIP, preparalo solo con los archivos de la entrega.

### Antes de compartir

- [ ] Confirmé quién creó cada pieza, textura, fuente y referencia, y qué permite su licencia.
- [ ] Verifiqué medidas, orientación y apariencia. Probé el archivo exportado fuera de la carpeta de trabajo.
- [ ] Revisé objetos ocultos, imágenes empaquetadas, metadatos y rutas personales dentro de la escena.
- [ ] Revisé los scripts de archivos externos antes de permitir su ejecución en Blender.
- [ ] Dejé las claves fuera del proyecto. Antes de conectar un servicio externo, revisé qué datos se enviarían y qué costo podría tener.
- [ ] Revisé la lista exacta de archivos que quedarán públicos.

<details>
<summary><strong>Para colaborar desde un clon y activar los avisos de publicación</strong></summary>

Si vas a proponer cambios, usá tu propio fork o un clon donde tengas acceso de escritura. Trabajá en una rama y abrí una solicitud de cambios para que otra persona pueda revisar la entrega. El ZIP sirve para explorar el taller, pero no incluye el historial.

```sh
git clone https://github.com/Juandi-M/Juandi-3D-proyects.git
cd Juandi-3D-proyects
```

Si trabajás desde un fork, sustituí la URL por la de tu copia. Revisá los [dos scripts de aviso](.githooks/) y activalos en cada clon si querés que Git te recuerde que la publicación es pública.

```sh
git config --local core.hooksPath .githooks
git check-ignore -v local/experiments/Jetpack.STL
git status --short
git diff --cached --name-status
```

Los avisos son informativos. No bloquean la publicación ni inspeccionan escenas. Si la copia de trabajo aparece entre los archivos por publicar, detenete y comprobá que esté bajo `local/` en la raíz.

[GitHub Actions](https://github.com/Juandi-M/Juandi-3D-proyects/actions/workflows/checks.yml) prueba el arranque en tres sistemas. La revisión visual y los permisos de uso de cada recurso siguen a cargo de quien lo aporta.

</details>

### Si algo falla

| Lo que ves | Qué hacer |
| --- | --- |
| No se encuentra `cli/start.py` | Extraé el ZIP y abrí la terminal donde está `README.md`. |
| El original cambió | Conservá tus ediciones aparte y recuperá el STL desde una copia limpia. |
| El programa conserva una copia anterior | Renombrá esa copia si querés empezar otra desde el original. |
| La pieza se ve enorme o diminuta | Encuadrá la selección y comprobá las unidades antes de cambiar la escala. |
| Una superficie aparece rosa | Revisá las imágenes externas, sus nombres y sus rutas relativas. |

[Volver al mapa del taller ↑](README.md#arbol)
