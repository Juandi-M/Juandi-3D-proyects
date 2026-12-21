# Instructions for contributors and agents

> [!WARNING]
> **This repository is public.** Anyone can view published files, filenames, commit messages, and history.

- Use English throughout the project, including documentation, artwork, directory names, code, CLI messages, commits, and workflows.
- At the start of a task and before committing, pushing, or publishing, remind the user that this repository is public. List the files you intend to share.
- Keep the public warning visible here, in the README, and in both Git hooks.
- Review `git status --short`, staged files, and outgoing commits. Stage explicit paths. Exclude credentials, emails, private data, personal paths, and local MCP settings.
- Preserve originals when using Blender or Blender MCP. Work in `local/`. Check hidden objects, packed textures, scripts, paths, and metadata before sharing scenes or exports.
- Record the creator, source, license, and changes for each third-party asset. The [Jetpack](assets/models/third-party/jetpack/README.md) is shared unchanged under CC BY-NC-ND 4.0. Keep adaptations out of this public repository.
- For a model handoff, verify the requested model files themselves are tracked in the outgoing commit and present on the remote branch after pushing. A script or README alone does not complete an asset handoff. Separate independently built geometry from any restricted source parts. Report any omitted files explicitly.
- Keep print assets portable. Include units, orientation, support guidance, a preview and a slicer-ready file. Check the files from a fresh checkout and run the repository tests before publishing.
- Follow the [naming and cleanup guide](README.md#naming). Preserve published links. Keep temporary output in `local/temp/` and check for duplicate sections before committing documentation.
