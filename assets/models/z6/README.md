# Z-6 · Print guide

> [!WARNING]
> This folder is public. Save personal projects and printer profiles outside it.

For the smaller, detachable version, see the [V2 split collar, four mounts and studio](split-v2/README.md).

For the smaller, detachable version, see the [V2 split collar, four mounts and studio](split-v2/README.md).

**Start with [Z6-Easy.3mf](Z6-Easy.3mf).** Open it as geometry in your slicer and choose your own printer and filament. Both finishes use the same shape. Print twice if you want to paint both.

![The easy relief is on the left. The detailed display model is on the right.](Z6-Print-Comparison.png)

| Choose | Files | Size in mm (X × Y × Z) | What to expect |
| --- | --- | --- | --- |
| Easy · left | [3MF](Z6-Easy.3mf) · [STL](Z6-Easy.stl) | 85.74 × 120 × 19.51 | Flat relief with the gaps behind the front details filled in. A good first print. |
| Detailed · right | [3MF](Z6-Print.3mf) · [STL](Z6-Print.stl) | 85.63 × 120 × 19.50 | Keeps the curved sides, undercuts and nozzle openings. Enable supports. |

## First print with PLA

1. Use **Import as geometry** if your slicer asks. The 3MF stores millimeters. For STL, select millimeters. Keep the flat back down and the front details up. Center the part on the bed.
2. For a 0.4 mm nozzle, try 0.16 mm layers, three walls and 15% infill. Start with your printer's PLA profile for temperature and speed.
3. Slice **Easy** with supports off first. For **Detailed**, turn on automatic supports and inspect the missile, thrusters and small fittings. Enable support on the model where needed. Check the first layer and preview for floating outlines before sending the job.
4. Let the print cool before removing it. The tip and antennas are delicate. Use the color reference below for painting.

Both meshes were checked as one closed, consistently oriented solid each. At 0.16 mm layer intervals the easy relief had no isolated starts above 0.005 mm². This is a digital check. Neither file has been physically test printed. Small details may disappear on coarse settings.

## Color reference and editing

![Olive and weathered ochre studio finishes](Z6-Pair.png)

Open [Z6-Pair.blend](Z6-Pair.blend) in Blender (tested with 5.3.1). Save a working copy and press **F12** to render. The scene includes lighting, camera, materials and a packed wear mask. The print files are single-material geometry. Use the STL or 3MF rather than exporting the entire two-model studio.

## Source notes

Workshop fan study of the Z-6 jetpack. The studio geometry was modeled from primitives. The paint wear uses a mask derived from the [visual reference](https://static.wikia.nocookie.net/starwars/images/8/86/BobaFettZ6Jetpack-USW.png/revision/latest?cb=20220429040358) hosted by Wookieepedia. Star Wars designs and reference artwork belong to their respective owners. No third-party rights are granted here.

The separate [Animal_Designs sample](../third-party/jetpack/README.md) and its mounting loop are excluded from these meshes. For printing we joined the visible parts, connected twelve floating fasteners, flattened the back and simplified the surface. The easy version uses the front surface sampled on a 0.125 mm grid.
