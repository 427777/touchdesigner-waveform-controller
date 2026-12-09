# Development

The component was authored in TouchDesigner 2025.33230. Custom code is embedded in its DATs; the files in `src/` are editable copies, not a standalone build system.

| Source file | DAT inside the component |
| --- | --- |
| `transport.py` | `transport` |
| `panel_play.py` | `panel_play` |
| `panel_seek.py` | `panel_seek` |
| `watch_source.py` | `watch_source` |
| `watch_file.py` | `watch_file` |
| `script_waveform_callbacks.py` | `script_waveform_callbacks` |
| `glsl_waveform_pixel.glsl` | `glsl_waveform_pixel` |

## Editing

1. Import the `.tox` into a test project and configure Source with a local audio node in Sequential mode.
2. Replace the corresponding DAT text with your edited source, or temporarily enable DAT file synchronization while developing.
3. For waveform callback changes, press Refresh Waveform. Check Status and operator errors.
4. Test play/pause, playing seek, paused seek, missing Source, source changes, file changes, and duplicate instances.
5. Before distributing, embed all DAT text, disable file synchronization/load-on-start, and clear external code-file paths.
6. Export an unconfigured copy with Source empty. Clear the waveform decoder's locked audio data so the component does not embed your music. Re-import the exported `.tox` and test configuring Source after the import completes.

For automated import-and-configure workflows, allow the component's parameter watchers to initialize before setting Source, or call `component.op('transport').module.refresh()` after configuration.

The waveform decoder holds the complete decoded file; analysis must stay out of per-frame callbacks. `glsl_waveform` performs playback coloring without re-analyzing the file. Preserve `Musicplayer` as the component's parent shortcut when changing its internals.

## Validation performed

- Unconfigured `.tox` import without external code files.
- Configuring Source after import regenerates the waveform.
- Playing seeks resume; paused seeks remain paused.
- Audio output remains nonzero after seeking; a camera reading source progress stays synchronized.
- Source/file changes regenerate the cache, including a one-second PCM WAV.
- Wrong playback modes are not modified.
- Copies resolve their own Source and do not depend on the original project shortcut.
- Static waveform cook count does not increase during normal playback.

These are manual/in-application checks, not an automated test suite.
