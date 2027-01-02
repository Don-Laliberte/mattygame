## The message that fades in when the game is launched, before the main menu.
## Clicking skips ahead. It doesn't replay when returning to the menu.

image opening_1 = Text("This game was made by Don and Jaya out of love for a special friend <3", style="opening_text")
image opening_2 = Text("We really hope he enjoys what we've put together and has a happy holiday!", style="opening_text")
image opening_3 = Text("Love, Jaya and Don :3", style="opening_text", color="#ff7ade", size=58)

style opening_text:
    size 50
    color "#ffffff"
    textalign 0.5
    xmaximum 1400

define opening_fade = Dissolve(1.2)

label splashscreen:
    scene black
    with Pause(0.6)
    show opening_1 at Position(xalign=0.5, yalign=0.32)
    with opening_fade
    with Pause(1.8)
    show opening_2 at Position(xalign=0.5, yalign=0.5)
    with opening_fade
    with Pause(1.8)
    show opening_3 at Position(xalign=0.5, yalign=0.68)
    with opening_fade
    with Pause(3.0)
    scene black
    with opening_fade
    return
