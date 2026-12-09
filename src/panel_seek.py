def onOffToOn(panelValue):
    parent.Musicplayer.op('transport').module.begin()
    return

def onOnToOff(panelValue):
    parent.Musicplayer.op('transport').module.end()
    return
