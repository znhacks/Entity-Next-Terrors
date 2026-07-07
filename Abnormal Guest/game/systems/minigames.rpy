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
    
    # Timer to check completion safely
    timer 0.1 action If(cut_grass_count >= 5, Return()) repeat True

    # Backyard green canvas
    add "bg backyard"
    
    vbox:
        xalign 0.5 yalign 0.05
        spacing 10
        text "MINIGAME: BERSIHKAN HALAMAN" size 30 color "#8ef573" bold True xalign 0.5 outlines [(2, "#000000", 0, 0)]
        text "Klik 5 rumput tinggi untuk memotongnya." size 18 color "#ffffff" xalign 0.5 outlines [(1, "#000000", 0, 0)]
        text "Sudah dibersihkan: [cut_grass_count] / 5" size 22 color "#ffffff" xalign 0.5 outlines [(2, "#000000", 0, 0)]
    
    if not g1:
        imagebutton idle "sprite grass_patch" hover "sprite grass_patch" xpos 250 ypos 350 action Function(cut_grass, "g1")
    
    if not g2:
        imagebutton idle "sprite grass_patch" hover "sprite grass_patch" xpos 850 ypos 300 action Function(cut_grass, "g2")
    
    if not g3:
        imagebutton idle "sprite grass_patch" hover "sprite grass_patch" xpos 1350 ypos 450 action Function(cut_grass, "g3")
    
    if not g4:
        imagebutton idle "sprite grass_patch" hover "sprite grass_patch" xpos 500 ypos 650 action Function(cut_grass, "g4")
    
    if not g5:
        imagebutton idle "sprite grass_patch" hover "sprite grass_patch" xpos 1100 ypos 600 action Function(cut_grass, "g5")
