# TouchDesigner Waveform Controller

A compact transport panel for an **existing Audio File In CHOP**: play/pause, a full-track waveform, drag-to-seek, and elapsed/total time.

![Waveform controller preview](preview.png)

[中文说明](README.zh-CN.md) · [Download the component](Waveform_Controller.tox)

## Quick start

1. Download `Waveform_Controller.tox` and drag it into your TouchDesigner network.
2. In its **Player** parameter page, drag an existing **Audio File In CHOP** into **Source**.
3. Set that audio node's **Play Mode** to **Sequential**. Keep your existing Audio Device Out connections.
4. Right-click the controller → **View**.

Click the play icon to toggle playback. Click or drag the waveform and release to seek. A paused source stays paused; a playing source resumes. Played audio is highlighted in cyan.

## What it controls

The component controls the source's Play and Cue parameters; it does not create an audio output or duplicate your sound. Systems reading the same source's position, such as camera paths, follow the new position. Stateful simulations and beat counters are not rewound or reconstructed.

| Parameter | Purpose |
| --- | --- |
| Source | An existing Audio File In CHOP |
| Refresh Waveform | Re-analyze audio after replacing a file at the same path |
| Status | Read-only configuration or waveform diagnostic |

An unconfigured component is safe to import. Unsupported source types or playback modes are not changed automatically.

## Requirements and limits

- Tested on **TouchDesigner 2025.33230, Windows**. Other builds/platforms have not been verified.
- The `.tox` contains its scripts and shader. No external Python packages or source-code folder are required at runtime.
- Waveform analysis uses TouchDesigner's File In CHOP decoder and runs when the source/file changes or Refresh is pressed. Playback coloring runs on the GPU.
- The full decoded audio is held in memory for waveform analysis. Long files can take time to load and use substantial memory.
- A local PCM WAV is the tested audio format. Other formats depend on the installed TouchDesigner decoder; network streams are not a supported use case.
- Release-to-seek is intentional; this is not continuous audible scrubbing.
- Use a panel width of **360 pixels or greater**. The default is 720 × 80.

## Editable source

The [src](src) directory contains the custom DAT scripts and shader embedded in the component. See [DEVELOPMENT.md](DEVELOPMENT.md) for the mapping and modification workflow. The `.tox` is the ready-to-use distribution; the text files alone are not a network builder.

No music files or audiovisual project files are included. TouchDesigner is a product of Derivative; this is an independent community component.

## License

[MIT](LICENSE) for the custom code and component modifications. TouchDesigner and its built-in components remain subject to their respective licenses.
