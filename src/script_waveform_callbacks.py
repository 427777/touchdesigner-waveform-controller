import numpy as np

def onCook(scriptOp):
    player = parent.Musicplayer
    image = np.zeros((64, 1200, 4), dtype=np.float32)
    image[:, :, 3] = 1.0
    source = player.op('transport').module.source()
    player.store('wave_error', '')
    player.store('wave_duration', 0.0)
    player.store('wave_samples', 0)
    if source is not None and source.par.file.eval():
        try:
            decoder = player.op('file_waveform')
            decoder.cook(force=True)
            if decoder.errors():
                raise RuntimeError('Cannot decode audio file')
            samples = decoder.numpyArray()
            if samples is None or samples.size == 0:
                raise RuntimeError('No waveform samples')
            # Preserve short transients and avoid stereo phase cancellation.
            mono = np.max(np.abs(samples), axis=0)
            columns = min(1200, len(mono))
            starts = np.linspace(0, len(mono), columns, endpoint=False, dtype=np.int64)
            peaks = np.maximum.reduceat(mono, starts)
            if columns < 1200:
                peaks = np.interp(np.linspace(0, columns - 1, 1200), np.arange(columns), peaks)
            peaks = np.nan_to_num(peaks, nan=0.0, posinf=1.0, neginf=0.0)
            peak = float(np.max(peaks))
            peaks = peaks / max(1.0, peak)
            y = np.abs(np.arange(64, dtype=np.float32)[:, None] - 31.5)
            mask = y <= np.maximum(0.6, peaks[None, :] * 29.0)
            image[:, :, :3] = mask[:, :, None]
            player.store('wave_samples', int(samples.shape[1]))
            player.store('wave_duration', samples.shape[1] / max(1.0, decoder.rate))
        except Exception as exc:
            player.store('wave_error', 'Waveform unavailable: ' + str(exc))
    scriptOp.copyNumpyArray(image)
    return
