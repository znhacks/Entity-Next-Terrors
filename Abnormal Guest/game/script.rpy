# script.rpy — Entry point only. No story content here.
# Story lives in story/chapter_01_mall.rpy
# Characters defined in characters/characters.rpy
# Flags/variables defined in systems/flags.rpy

# ── Image Definitions ─────────────────────────────────────────────────
# Backgrounds: scaled to fill 1920x1080 screen
image bg mall = im.Scale("images/bg/bg_mall.png", 1920, 1080)
image bg mall quiet = im.Scale("images/bg/bg_mall_quiet.png", 1920, 1080)
image bg home = im.Scale("images/bg/bg_home.png", 1920, 1080)
image bg rented exterior = "images/bg/bg_rented_exterior.png"
image bg rented exterior night = "images/bg/bg_rented_exterior_night.png"
image bg rented interior = "images/bg/bg_rented_interior.png"
image bg rented interior night = "images/bg/bg_rented_interior_night.png"
image bg backyard = "images/bg/bg_backyard.png"
image bg crime scene = "images/bg/bg_crime_scene.png"
image bg kitchen night = "images/bg/bg_kitchen_night.png"
image bg bedroom night = "images/bg/bg_bedroom_night.png"

# ── Sprites ──────────────────────────────────────────────────────────
image sprite grass_patch = "images/sprites/grass_patch.png"

# Mrs. sprite — semua pakai TAG 'mrs' + attribute
# Ini kunci agar show mrs stares menggantikan show mrs stills secara otomatis
# tanpa tumpang tindih / override
image mrs stills = "images/mrs/mrs_stills.png"
image mrs stares = "images/mrs/mrs_stares.png"
image mrs talks  = "images/mrs/mrs_talks.png"

# ── Reusable Transforms ───────────────────────────────────────────────
transform at_left:
    xalign 0.15 yalign 1.0

transform at_center:
    xalign 0.5 yalign 1.0

transform at_right:
    xalign 0.85 yalign 1.0

# ── Game Entry Point ──────────────────────────────────────────────────
label start:
    jump chapter_01
