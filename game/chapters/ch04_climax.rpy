label ch04_climax:
    ## Matthew has gone back to the bar.
    ## The box stays up during the fade, under the sprites.
    window show
    scene bg rec booth
    show jaya neutral at stage_left
    show xanna neutral at stage_right
    with dissolve
    window auto
    $ music(None)
    don "Hey, what's that noise?"
    $ sfx("rumble")
    "*Rumble rumble*" with hpunch
    show jaya concerned
    show xanna concerned
    jaya "Yeah, what is that-"

    scene bg rec ceiling
    $ sfx("crash")
    "*CRASH*" with vpunch
    $ music("fight")
    scene fraud attack with hpunch
    "From the ceiling enters a monstrous cyborg Professor Fraud."
    cyborg "DON LALIBERTE, YOU FORGOT TO SUBMIT YOUR ASSIGNMENT I ASSIGNED LATE AND ON READING BREAK RAAAHHHH" with vpunch
    don "AAHHHH I'M SORRY!!!"

    scene black with dissolve
    "Don shuts his eyes, ready to accept his fate."
    unknown "Run away, I got this!"
    scene spiderman ass with dissolve
    "He opens his eyes to be greeted with a fat ass in his face, a fat ass that is all too familiar…"
    spiderman "Are you alright?"
    scene don closeup with dissolve
    don_closeup "I… yes I am. Ma-"
    don_closeup_think "That scent… it's unmistakable…"
    scene spiderman ass with dissolve
    spiderman "Great! I'm gonna need you to get to safety while I fight off this evil Prof. I can't keep holding this here for long!"
    don "o-okay!"

    scene bg rec front with fade
    "Don runs to find safety behind the booth where he was seated and makes his way to the entrance of the Wreck Room. There he is met with Xanna and Jaya."
    show jaya concerned at stage_left
    show xanna concerned at stage_right
    with dissolve
    xanna "{size=-6}{i}(Where is Matthew? He was just at the bar.){/i}{/size}"
    show xanna neutral
    jaya "{size=-6}{i}(Maybe he's still there hiding?){/i}{/size}"
    show jaya skeptic
    don "{size=-6}{i}(Maybe he's making his way out the back door. Come on, let's get outside.){/i}{/size}"

    $ music(None)
    scene black with fade
    centered "{size=60}5 minutes pass{/size}"
    scene bg rec front with fade
    ## No transition here: they appear together with the text box they stand on.
    show jaya concerned at stage_left
    show xanna neutral at stage_right
    jaya "I still don't see Matthew."
    show jaya skeptic
    show xanna concerned
    xanna "There's no way…"
    return
