import math

def owner():
    return me.parent()

def source():
    n = owner().par.Source.eval()
    return n if n is not None and n.OPType == 'audiofileinCHOP' else None

def status():
    n = source()
    if n is None:
        return 'Drop an Audio File In CHOP into Source'
    if n.par.playmode.eval() != 'sequential':
        return 'Set source Play Mode to Sequential'
    if n.errors():
        return 'Audio source error'
    return owner().fetch('wave_error', '') or 'Ready'

def state(name, default=0.0):
    if source() is None:
        return default
    c = owner().op('null_state')[name]
    return float(c.eval()) if c is not None else default

def duration():
    length = state('file_length') / max(1.0, state('sample_rate', 44100.0))
    return length if length > 0 else owner().fetch('wave_duration', 0.0)

def position():
    if source() is None:
        return 0.0
    track = owner().op('track')
    value = float(track.panel.u) if track.panel.lselect else state('fraction')
    return min(1.0, max(0.0, value))

def clock(seconds):
    seconds = max(0, int(seconds))
    return f'{seconds // 60:02d}:{seconds % 60:02d}'

def time_text():
    if source() is None:
        return '--:-- / --:--'
    length = duration()
    return clock(position() * length) + ' / ' + clock(length)

def play_text():
    n = source()
    return 'Ⅱ' if n is not None and n.par.play else '▶'

def ready():
    n = source()
    return n is not None and n.par.playmode.eval() == 'sequential' and state('open') >= 0.5 and duration() > 0

def toggle():
    n = source()
    if ready():
        n.par.play = not bool(n.par.play.eval())

def cancel():
    session = owner().fetch('seek_session', None)
    if session is not None:
        old = op(session['path'])
        if old is not None and old.id == session['id']:
            old.par.play = session['play']
        owner().unstore('seek_session')

def begin():
    cancel()
    if ready():
        n = source()
        owner().store('seek_session', dict(path=n.path, id=n.id, play=bool(n.par.play.eval())))
        n.par.play = False

def seek(fraction, resume):
    fraction = float(fraction)
    if not math.isfinite(fraction):
        raise ValueError('Invalid seek position')
    if not ready():
        return False
    n = source()
    seconds = min(max(0.0, min(1.0, fraction)) * duration(), max(0.0, duration() - 0.05))
    try:
        n.par.cue = False
        n.par.cuepointunit = 'seconds'
        n.par.cuepoint = seconds
        n.par.cuepulse.pulse()
    finally:
        n.par.play = bool(resume)
    return True

def end():
    session = owner().fetch('seek_session', None)
    n = source()
    if session is None:
        return
    try:
        if n is not None and n.id == session['id']:
            seek(float(owner().op('track').panel.u), session['play'])
    finally:
        cancel()

def refresh():
    cancel()
    decoder = owner().op('file_waveform')
    n = source()
    owner().store('wave_error', '')
    if n is None or not n.par.file.eval():
        decoder.lock = True
        decoder.par.file = ''
    else:
        decoder.par.file = n.par.file.eval()
        decoder.lock = False
    owner().op('script_waveform').cook(force=True)
