# systems/minigames.rpy
# Minigames for Abnormal Guest

# ── Grass Cutting: Python helper ───────────────────────────────────────
init python:
    def cut_grass(grass_var):
        """Mark a grass patch as cut, increment count, return screen if done."""
        setattr(store, grass_var, True)
        store.cut_grass_count += 1
        renpy.restart_interaction()
        if store.cut_grass_count >= 5:
            renpy.run(Return())

# ── Grass Cutting Styles ───────────────────────────────────────────────
style grass_btn is button:
    background Solid("#2e5c1e")
    hover_background Solid("#4a8f30")
    padding (20, 15)
    xsize 200
    ysize 80

style grass_btn_text is text:
    color "#ffffff"
    hover_color "#e0ffe0"
    size 20
    align (0.5, 0.5)

# ── Grass Cutting Screen ───────────────────────────────────────────────
screen grass_cutting_minigame():
    modal True
    
    # Backyard green canvas
    add Solid("#121f10")
    
    vbox:
        xalign 0.5 yalign 0.1
        spacing 10
        text "MINIGAME: BERSIHKAN HALAMAN" size 30 color "#8ef573" bold True xalign 0.5
        text "Klik 5 patch rumput tinggi yang berkilau untuk memotongnya." size 18 color "#cccccc" xalign 0.5
        text "Sudah dibersihkan: [cut_grass_count] / 5" size 22 color "#ffffff" xalign 0.5
    
    if not g1:
        textbutton "Rumput Tinggi 🌾" xpos 250 ypos 350 action Function(cut_grass, "g1") style "grass_btn"
    else:
        text "✂ Dipotong" xpos 270 ypos 370 color "#8ef573" size 18

    if not g2:
        textbutton "Rumput Tinggi 🌾" xpos 850 ypos 300 action Function(cut_grass, "g2") style "grass_btn"
    else:
        text "✂ Dipotong" xpos 870 ypos 320 color "#8ef573" size 18

    if not g3:
        textbutton "Rumput Tinggi 🌾" xpos 1400 ypos 380 action Function(cut_grass, "g3") style "grass_btn"
    else:
        text "✂ Dipotong" xpos 1420 ypos 400 color "#8ef573" size 18

    if not g4:
        textbutton "Rumput Tinggi 🌾" xpos 500 ypos 650 action Function(cut_grass, "g4") style "grass_btn"
    else:
        text "✂ Dipotong" xpos 520 ypos 670 color "#8ef573" size 18

    if not g5:
        textbutton "Rumput Tinggi 🌾" xpos 1100 ypos 600 action Function(cut_grass, "g5") style "grass_btn"
    else:
        text "✂ Dipotong" xpos 1120 ypos 620 color "#8ef573" size 18



# ── Curtain Minigame Styles ───────────────────────────────────────────
style curtain_btn_active is button:
    background Solid("#a83232")
    hover_background Solid("#cf3e3e")
    padding (20, 15)
    xsize 220
    ysize 90

style curtain_btn_active_text is text:
    color "#ffffff"
    size 18
    align (0.5, 0.5)

style curtain_btn_highlight is button:
    background Solid("#cf8c1d")
    hover_background Solid("#f5a623")
    padding (20, 15)
    xsize 220
    ysize 90

style curtain_btn_highlight_text is text:
    color "#ffffff"
    size 18
    align (0.5, 0.5)
    bold True

style curtain_btn_locked is button:
    background Solid("#333333")
    padding (20, 15)
    xsize 220
    ysize 90

style curtain_btn_locked_text is text:
    color "#888888"
    size 16
    align (0.5, 0.5)

# ── Curtain Minigame Screen ───────────────────────────────────────────
screen close_curtains_minigame():
    modal True
    
    # Dark indoor house canvas
    add Solid("#0b0c10")
    
    vbox:
        xalign 0.5 yalign 0.1
        spacing 10
        text "MINIGAME: SECURE THE HOUSE" size 30 color "#ff5c5c" bold True xalign 0.5
        text "Close all curtains in order: Kitchen ➔ Bedroom ➔ Living Room last." size 18 color "#cccccc" xalign 0.5
    
    # Kitchen Curtain
    vbox:
        xpos 250 ypos 380
        spacing 10

        text "Kitchen Window" size 20 color "#ffffff" xalign 0.5
        if not curtain_kitchen:
            textbutton "Close Curtain 🪟" action [SetVariable("curtain_kitchen", True), renpy.restart_interaction] style "curtain_btn_active"
        else:
            text "CLOSED ✓" size 22 color "#8ef573" bold True xalign 0.5
            
    # Bedroom Curtain
    vbox:
        xpos 850 ypos 380
        spacing 10

        text "Bedroom Window" size 20 color "#ffffff" xalign 0.5
        if not curtain_bedroom:
            textbutton "Close Curtain 🪟" action [SetVariable("curtain_bedroom", True), renpy.restart_interaction] style "curtain_btn_active"
        else:
            text "CLOSED ✓" size 22 color "#8ef573" bold True xalign 0.5
            
    # Living Room Curtain
    vbox:
        xpos 1400 ypos 380
        spacing 10

        text "Living Room Window" size 20 color "#ffffff" xalign 0.5
        if not curtain_livingroom:
            if curtain_kitchen and curtain_bedroom:
                textbutton "Close Curtain 🪟" action [SetVariable("curtain_livingroom", True), Return()] style "curtain_btn_highlight"
            else:
                textbutton "Locked 🔒" action Notify("Secure Kitchen and Bedroom windows first!") style "curtain_btn_locked"
        else:
            text "CLOSED ✓" size 22 color "#8ef573" bold True xalign 0.5
