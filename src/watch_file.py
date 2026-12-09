def onValueChange(par, prev):
    parent.Musicplayer.op('transport').module.refresh()
    return

def onPulse(par):
    parent.Musicplayer.op('transport').module.refresh()
    return
