## EDIT ME: the chat on the curb before the voice is filler.
label ch05_curb:
    $ music(None)
    scene black with fade
    centered "{size=60}A blank amount of time passes{/size}"

    scene bg rec outside night with fade
    ## No transition here: they appear together with the text box they stand on.
    show jaya concerned at stage_left
    show xanna concerned at stage_right
    "Night has fallen. Don sits on the curb outside the Wreck Room with Jaya and Xanna."
    show jaya concernedtalk
    jaya "So… Professor Fraud is a cyborg."
    show jaya concerned
    show xanna concernedtalk
    xanna "And he came through the CEILING. Over an assignment."
    show xanna concerned
    don "And then Spider Man saved me…"
    unknown "Hey."
    show xanna concernedtalk
    xanna "Oh my God."
    show xanna concerned
    show jaya concernedtalk
    jaya "Holy s***."

    window hide
    scene don closeup with fade
    pause 1.5
    scene spiderman portrait with fade
    "Spider Man reaches out his hand."
    spiderman "Are you okay?"

    $ music("rizz")
    window hide
    scene spiderman rizz with dissolve
    ## Stays up until the player clicks.
    pause
    ## A slow fade; the music keeps playing until the credits.
    scene black with Dissolve(2.0)
    centered "You feel an impulse and suddenly you and Spider Man start making out and live happily ever after."
    centered "and although it wasn't said, he knows that Spider Man is really the one he loves the most...his fated mate. (his scent gives it away, but no one else notices)."
    return
