# systems/sanity.rpy
# Sanity HUD and helpers for Abnormal Guest

init python:
    def adjust_sanity(amount):
        store.sanity = max(0, min(100, store.sanity + amount))
        if amount < 0:
            renpy.notify("Sanity Decreased: " + str(amount) + "%")
        elif amount > 0:
            renpy.notify("Sanity Increased: +" + str(amount) + "%")
        
        # Check if sanity is 0
        if store.sanity <= 0:
            renpy.jump("stressed_ending")
        
        renpy.restart_interaction()

screen sanity_hud():
    zorder 100
    if sanity_unlocked:
        frame:
            xalign 0.98
            yalign 0.02
            background Solid("#111111bb")
            padding (12, 8)
            xsize 220
            
            vbox:
                spacing 4
                hbox:
                    xfill True
                    text "Sanity" size 16 color "#e0a0a0" bold True
                    text "[sanity]%" size 16 color "#ffffff" xalign 1.0
                
                bar:
                    value sanity
                    range 100
                    xsize 196
                    ysize 12
                    left_bar Solid("#b43c3c")
                    right_bar Solid("#222222")
