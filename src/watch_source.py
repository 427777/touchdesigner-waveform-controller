def onValueChange(par, prev):
    if par.name == 'Source':
        parent.Musicplayer.op('transport').module.refresh()
    return

def onPulse(par):
    if par.name == 'Refresh':
        parent.Musicplayer.op('transport').module.refresh()
    return
