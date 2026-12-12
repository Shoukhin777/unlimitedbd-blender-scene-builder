# UnlimitedBD Blender Scene Builder

Created and owned by Shoukhin.

Build bounded synthetic 3D scenes from a validated JSON description, using Blender's own background Python interpreter for actual scene creation and optional CPU rendering.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Validate the example with the CLI. For actual scene creation use Blender's background mode with factory startup and auto-execution disabled: blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python blender_scene.py -- example.json new-scene-dir --preview. The output directory must not already exist. The preview uses CPU Cycles with one sample; omit --preview to generate only the scene.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Scene dimensions and up to 32 primitive objects with names, locations, sizes and RGB colors; operator-selected new output directory.

Output: Validated scene plan or new .blend file and optional PNG preview.

Limitations: No arbitrary Python, asset import, external resources, add-on installation, AI generation or production GPU changes. Operator runs Blender 5.3 locally. CPU preview only, maximum 512 by 512 pixels, one frame.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #3d #ProceduralGeneration #SceneBuilder #Rendering #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
