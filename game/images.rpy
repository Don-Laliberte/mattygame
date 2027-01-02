## Art and audio lookup.
##
## Art keeps the artist's file names and folders, so an updated drawing can be
## copied straight over the old one. See ART_LIST.md for what is still needed.
## Each image lists files in order of preference; the first one that exists is
## used. If none exist you get a labelled placeholder (art) or silence (audio).

## Which track plays in which scene: game/audio/music_<track>. To use a different
## one, change its name here. If you add a track, credit it in ch99_ending.rpy.
define -20 scene_music = {
    "title": "fairy_lights",
    "campus": "baby_bear",
    "romance": "dirty_sexy_sax",
    "class": "baby_bear",
    "wreckroom": "look_on_the_bright_side",
    "fight": "gaming_fight",
    "rizz": "dirty_sexy_sax",
    "credits": "baby_bear",
}

init -10 python:

    def find_file(folder, name, extensions):
        for ext in extensions:
            fn = "{}/{}.{}".format(folder, name, ext)
            if renpy.loadable(fn):
                return fn
        return None

    def find_art(*names):
        for name in names:
            fn = find_file("images", name, ("png", "webp", "jpg", "jpeg"))
            if fn:
                return fn
        return None

    def fill_screen(fn, yalign=0.5):
        return Fixed(
            Transform(fn, xysize=(1920, 1080), fit="cover", xalign=0.5, yalign=yalign),
            xysize=(1920, 1080))

    def background(names, label, color, yalign=0.5):
        fn = find_art(*names)
        if fn:
            return fill_screen(fn, yalign)
        return Fixed(
            Solid(color),
            Text(label, size=60, color="#ffffff66", xalign=0.5, ypos=40),
            ## The file name only shows while developing, not in the finished game.
            ConditionSwitch("config.developer", Text("placeholder: " + names[0] + ".png", size=26, color="#ffffff66", xalign=0.5, ypos=120), "True", Null()),
            xysize=(1920, 1080))

    ## The sprites are drawn on a 2048x2048 canvas with empty space around them.
    ## These boxes (x, y, width, height) trim it. They are the same for every
    ## expression, so faces don't jump around. Other image sizes are not trimmed.
    CANVAS = (2048, 2048)
    ## Sized so the tallest sprite (Matty) fits above the text box.
    SPRITE_ZOOM = 0.46
    MATTY_BOX = (600, 350, 1400, 1698)
    JAYA_BOX = (64, 512, 1040, 1536)
    XANNA_BOX = (1072, 688, 832, 1360)
    DON_BOX = (410, 327, 1013, 1135)

    def sprite(names, label, color, box, zoom=SPRITE_ZOOM):
        fn = find_art(*names)
        if not fn:
            return Fixed(
                Solid(color),
                Text(label, size=44, textalign=0.5, xalign=0.5, ypos=150),
                xysize=(440, 700))
        if renpy.image_size(fn) == CANVAS:
            return Transform(fn, crop=box, zoom=zoom)
        return Transform(fn, ysize=780, fit="contain")

    def matty(*names, **kwargs):
        return sprite(["sprites/matty/" + i for i in names], "MATTHEW", "#b03a3a", MATTY_BOX, **kwargs)

    def jaya_art(name):
        return sprite(["sprites/jaya/jaya_" + name], "JAYA", "#7a55c0", JAYA_BOX)

    def xanna_art(name):
        return sprite(["sprites/xanna/xanna_" + name], "XANNA", "#c79a2e", XANNA_BOX)

    ## Button art, trimmed and scaled for the menu. Each picture is made once and
    ## reused, so the buttons stay put when the menu refreshes.
    _button_art = {}

    def button_art(name, state="idle"):
        key = (name, state)
        if key not in _button_art:
            fancy = find_art("buttons/" + name + "_fancy") if state == "hover" else None
            ## One Transform only: wrapping it in a second one to add an effect
            ## makes the button invisible.
            effect = {}
            if state == "hover" and not fancy:
                effect["matrixcolor"] = BrightnessMatrix(0.12)
            elif state == "insensitive":
                effect["alpha"] = 0.4
            _button_art[key] = Transform(
                fancy or find_art("buttons/" + name),
                crop=(0, 440, 2048, 872), zoom=0.15, **effect)
        return _button_art[key]

    def find_audio(name):
        return find_file("audio", name, ("ogg", "opus", "mp3", "flac", "wav"))

    def has_audio(prefix):
        return any(fn.startswith("audio/" + prefix) for fn in renpy.list_files())

    def scene_track(name):
        return find_audio("music_" + scene_music[name])

    def music(name):
        """Loop a scene's track. None, or a missing file, fades to silence."""
        fn = name and scene_track(name)
        if fn:
            renpy.music.play(fn, fadeout=1.0, fadein=1.0, if_changed=True)
        else:
            renpy.music.stop(fadeout=1.0)

    def sfx(name):
        fn = find_audio("sfx_" + name)
        if fn:
            renpy.sound.play(fn)


## Where sprites stand: one on each side, resting on top of the text box.
transform stage_left:
    xanchor 0.5 xpos 0.2
    yanchor 1.0 ypos config.screen_height - gui.textbox_height

transform stage_right:
    xanchor 0.5 xpos 0.8
    yanchor 1.0 ypos config.screen_height - gui.textbox_height

## Backgrounds
image bg don room = background(["backgrounds/dons_room"], "DON'S ROOM", "#5a5346", yalign=0.05)
image bg don bathroom = background(["backgrounds/dons_bathroom"], "DON'S BATHROOM", "#8a8070", yalign=0.8)
image bg walkway = background(["backgrounds/outside_csus2"], "WALKWAY", "#4a5560", yalign=0.66)
image bg mathsci = background(["backgrounds/outside_csus"], "MATH SCIENCE", "#4a4540", yalign=0.46)
image bg hallway = background(["backgrounds/some_hallway"], "HALLWAY", "#8a8f94")
## Darkened, because big white text goes on top.
image bg library = Transform(background(["backgrounds/library"], "LIBRARY", "#5a6068", yalign=0.2), matrixcolor=TintMatrix("#777"))
image bg csus = background(["backgrounds/csus_room"], "CSUS ROOM", "#4f86a8", yalign=0.4)
image bg class = background(["backgrounds/classroom"], "PROFESSOR FRAUD'S CLASS", "#7a6248")
image bg rec booth = background(["backgrounds/rr_bar"], "WRECK ROOM", "#1b2145")
image bg rec ceiling = background(["backgrounds/rr_ceiling"], "WRECK ROOM CEILING", "#1b2145", yalign=0.0)
image fraud attack = background(["backgrounds/rr_ceiling_fraud"], "MONSTROUS PROFESSOR FRAUD", "#2f7a45", yalign=0.0)
image spiderman ass = background(["backgrounds/rr_spiderman_ass"], "SPIDER MAN", "#8a1030", yalign=0.0)
## Full drawing, not the screen crop, so the pan can reach the lower shading.
image spiderman_ass_glory = "images/backgrounds/rr_spiderman_ass.png"
## Larger square insert, circle-masked and vignetted so it floats over the scene.
image matthew twerk = Fixed(
    AlphaMask(
        Movie(channel="movie", play="videos/matthew_twerking.webm", loop=False, size=(360, 360), image=Null()),
        Transform("images/masks/twerk_circle.png", xysize=(360, 360)),
    ),
    Transform("images/masks/twerk_vignette.png", xysize=(360, 360)),
    xysize=(360, 360),
)
image spiderman portrait = background(["backgrounds/rr_spiderman_portrait"], "SPIDER MAN", "#8a1030", yalign=0.0)
image spiderman rizz = background(["backgrounds/rr_spiderman_rizz"], "SPIDER MAN", "#8a1030", yalign=0.0)

## Zoom in on the rescue shot, then sweep left to right across the lower
## drawing so the whole ass, including the bottom shading, crosses the frame.
transform ass_glory_pan:
    subpixel True
    zoom 0.95
    xalign 0.0
    yalign 0.0
    ease 2.0 zoom 1.30 yalign 0.78
    ease 7.2 xalign 1.0
    ease 1.4 yalign 1.0
    pause 1.4

## Floating insert in the top-right, clear of the text box.
## About 22% opacity so the circle reads as a ghost over the scene.
transform twerk_pip:
    alpha 0.22
    xanchor 1.0
    xpos 0.98
    yanchor 0.0
    ypos 0.03

## Scaled so his face fits above the text box; the navy matches the drawing.
image don closeup = Fixed(
    Solid("#041241"),
    Transform("images/backgrounds/don_background.png", crop=(0, 186, 2048, 1862), zoom=0.58, xalign=1.0),
    xysize=(1920, 1080))
## The left side of rr_front, because someone is posing on the right.
image bg rec front = background(["backgrounds/rr_front_cropped"], "WRECK ROOM ENTRANCE", "#1b2145")
## The curb at night. Until there is a rr_outside_night picture, this is the
## entrance darkened to look like night.
init python:
    if find_art("backgrounds/rr_outside_night"):
        renpy.image("bg rec outside night", background(["backgrounds/rr_outside_night"], "OUTSIDE THE WRECK ROOM", "#0a1030"))
    else:
        renpy.image("bg rec outside night", Transform(background(["backgrounds/rr_front_cropped"], "OUTSIDE THE WRECK ROOM", "#1b2145"), blur=6, matrixcolor=TintMatrix("#4a5590")))

## Matthew
image matthew talk = matty("matty_talk_direct")
image matthew away = matty("matty_talk_indirect")
image matthew blush = matty("matty_blush")
image matthew blushtalk = matty("matty_blush_talk")
## In his work shirt, for the Wreck Room
image matthew work = matty("rr_matty")
image matthew worktalk = matty("rr_matty_talk")
image matthew worksurprised = matty("rr_matty_surprised")

## Xanna
image xanna neutral = xanna_art("default")
image xanna talk = xanna_art("talk")
image xanna concerned = xanna_art("concerned")
image xanna concernedtalk = xanna_art("concerned_talk")
image xanna skeptic = xanna_art("skeptic")

## Jaya
image jaya neutral = jaya_art("default")
image jaya direct = jaya_art("default_direct")
image jaya talk = jaya_art("talk_direct")
image jaya sparkle = jaya_art("talk_closedeyes")
image jaya concerned = jaya_art("concerned")
image jaya concernedtalk = jaya_art("concerned_talk")
## The same drawing works for both moods.
image jaya skeptic = jaya_art("concerned")
image jaya oopsie = jaya_art("oopsie")

## Don's portrait beside his lines
init python:
    if find_art("sprites/don/don_portrait"):
        renpy.image("side don", Transform(find_art("sprites/don/don_portrait"), crop=DON_BOX, zoom=0.26, offset=(56, -4)))

## Main menu picture
init -10 python:
    def title_picture():
        fn = find_art("backgrounds/title_screen")
        if fn and renpy.image_size(fn) == (2160, 2880):
            ## A tall group photo: cropped so every face fits beside the menu,
            ## with a blurred copy filling the rest.
            return Fixed(
                Transform(fill_screen(fn), blur=24, matrixcolor=BrightnessMatrix(-0.15)),
                Transform(fn, crop=(0, 350, 2160, 1925), ysize=1080, fit="contain", xpos=420),
                xysize=(1920, 1080))
        if fn:
            return fill_screen(fn)
        return Fixed(
            Transform(fill_screen(find_art("backgrounds/rr_bar2")), blur=12),
            Transform(matty("matty_blush", zoom=0.6), xalign=0.75, yalign=1.0),
            xysize=(1920, 1080))
