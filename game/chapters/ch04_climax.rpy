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
    "From the ceiling enters a monstrous cyborg Professor Fraud"
    cyborg "DON LALIBERTE YOU FORGOT TO SUBMIT YOUR ASSIGNMENT I ASSIGNED LATE AND ON READING BREAK RAAAHHHH" with vpunch
    don "AAHHHH IM SORRY!!!"

    scene black with dissolve
    "Don shuts his eyes and braces for impact, but is instead met with groaning, and opens his eyes to be greeted with a fat ass in his face, a fat ass that is all too familiar…"
    scene spiderman rescue with dissolve
    spiderman "Are you alright?"
    don "I… yes I am. Ma-"
    don_think "That scent… its unmistakable…"
    spiderman "Great! Im gonna need you to get to safety while I fight off this evil Prof, I cant keep holding this here for long!"
    don "o-okay!"

    scene bg rec front with fade
    "Don runs to find safety behind the booth where he was seated and makes his way to the entrance of the Wreck room. There he is met with Xanna and Jaya."
    show jaya concerned at stage_left
    show xanna concerned at stage_right
    with dissolve
    xanna "{size=-6}{i}(where is Matthew? He was just at the bar.){/i}{/size}"
    show xanna neutral
    jaya "{size=-6}{i}(Maybe he’s still there hiding?){/i}{/size}"
    show jaya skeptic
    don "{size=-6}{i}(Maybe hes making his way out the back door, come on lets get outside.){/i}{/size}"

    scene black with fade
    centered "{size=60}5 minuets pass{/size}"
    ## The box stays up during the fade, under the sprites.
    window show
    scene bg rec front
    show jaya concerned at stage_left
    show xanna neutral at stage_right
    with fade
    window auto
    jaya "I still don’t see Matthew."
    show jaya skeptic
    show xanna concerned
    xanna "Theres no way"
    return
