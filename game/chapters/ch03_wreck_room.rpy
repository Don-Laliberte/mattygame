label ch03_wreck_room:
    scene bg rec front with fade
    $ music("wreckroom")
    centered "{size=70}{b}THEY GO TO THE WRECK ROOM{/b}{/size}"

    scene bg rec booth with fade
    ## No transition here: they appear together with the text box they stand on.
    show jaya neutral at stage_left
    show xanna neutral at stage_right
    ## One long paragraph in the script, split so it fits the text box.
    "They enter the building and are seated in a booth not far from the bar. Don gets a whiff of the pheromones that Matthew, his omega mate, is unfettering. It makes it hard to control his desires."
    "He has somewhat mastered the art of tranquility in an attempt to keep his member from standing at full salute every time he's remotely close to Matthew."
    "He knows it is unbecoming of the CSUS president, but his little pecker can't help but become enamored."
    $ music("romance")
    "Don sees Matthew begin to make his way to their table, as he is their server for tonight. He makes an attempt to look away so as not to make it too obvious that he was staring so intently that there might as well be holes in Matthew's cranium."

    call pop_quiz("colour")

    $ music("wreckroom")
    ## One sprite per side: Matthew and Xanna take turns on the right.
    hide xanna
    show matthew worktalk at stage_right
    with dissolve
    matthew "This is such a strange group of people."
    hide matthew
    show xanna talk at stage_right
    with dissolve
    xanna "Anyone who is a friend of yours is strange in general, Matty."
    show xanna neutral
    show jaya sparkle
    jaya "OOOOOOOO DON'T HURT 'EM, XANNA"
    show jaya neutral
    hide xanna
    show matthew worktalk at stage_right
    with dissolve
    matthew "Haha, alright, well, can I start you guys off with any drinks?"
    show matthew work
    don "How about a sip of you, you tall glass of water *wink*"
    show matthew worksurprised
    show jaya oopsie
    "Matthew stares at Don for a moment with his mouth open as if about to say something and then turns to Jaya and Xanna, awaiting their orders."

    call pop_quiz("tadc")
    return
