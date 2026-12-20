# Juan Projects · Modelos 3D

> [!WARNING]
> **Este repositorio es público.** Cualquiera puede ver y descargar los modelos, las escenas, las texturas y el historial de Git. Revisá los archivos y sus metadatos antes de subirlos.

Proyectos de modelado e impresión 3D de Juan para trabajar con Blender, Blender MCP y laminadores.

## Modelos

| Modelo | Autor y fuente | Licencia |
| --- | --- | --- |
| [Jetpack en miniatura](modelos/jetpack/Jetpack.STL) | Richard Harrison (Animal_Designs) · [Jetpack & Helmet](https://www.thingiverse.com/thing:4391841) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) |

El Jetpack se comparte sin cambios. Podés redistribuir el original con atribución para fines no comerciales. La licencia no permite distribuir versiones modificadas. Consultá la [ficha del archivo](modelos/jetpack/README.md) para verificar su origen y escala.

## Trabajar con Blender

1. Importá el STL en Blender y verificá las dimensiones antes de imprimir. El formato STL no guarda unidades.
2. Guardá las pruebas y las escenas de Blender MCP en `local/`, una carpeta excluida de Git.
3. Antes de publicar un modelo, revisá los recursos incluidos, los datos personales y la licencia de cada pieza.

Para activar el aviso de repositorio público antes de cada commit y push en un clon nuevo, revisá los scripts de [`.githooks/`](.githooks/) y ejecutá desde la raíz del repositorio

```sh
git config --local core.hooksPath .githooks
```

El aviso es informativo. No revisa el contenido ni bloquea la publicación.
