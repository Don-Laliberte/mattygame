## Pop quizzes. Start one from a chapter with:  call pop_quiz("hero")
##
## Each entry: the question, the answers in order, and the correct answers
## (spelled exactly as in the list; there can be more than one). A quiz with no answers is skipped.

define QUIZZES = {
    "hero": ("What is Matthew's favourite marvel hero?",
        ["Sleepwalker", "Spider man", "The x-men as one entity"],
        ["Spider man"]),

    ## TODO: the script has no answers for this one yet, so the game skips it.
    "horror": ("What is Matthews favourite point and click Horror game?",
        [],
        []),

    "classes": ("How many classes is Matthew in?",
        ["1", "2", "5", "6", "9", "6 but feels like he's in a million"],
        ["6"]),

    "colour": ("Whats Matthews Favourite colour?",
        ["Is it pink…?", "Pink", "Red/Maroon", "Green", "Blue", "Yellow"],
        ["Red/Maroon", "Pink"]),

    "tadc": ("Who is Matthews favourite TADC Character?",
        ["Kinger", "Ragatha", "Jax", "Orbman", "Pomni"],
        ["Kinger"]),
}

## Joke answers: they get their own reply and don't cost a try.
define QUIZ_JOKES = {
    "Is it pink…?": "AYO??? We asked for his favourite COLOUR. Get your mind out of the gutter. (…but yes.)",
}

## Said after the 1st to 5th wrong answer. The 6th is game over.
define QUIZ_WRONG = [
    "was that a missclick? Try again",
    "haha okay youre funny",
    "Do you even know this guy?",
    "Are you brain dead?",
    "this is your last chance",
]

## Said when the 1st to 6th try is correct.
define QUIZ_RIGHT = [
    "Wow! Good job!",
    "Nice!",
    "haha, you were starting to scare me…",
    "are you trying to get these wrong?",
    "okay.",
    "Glad you heeded my warning. Smart choice.",
]

default quiz_misses = 0

label pop_quiz(key):
    $ quiz_question, quiz_answers, quiz_correct = QUIZZES[key]
    if not quiz_answers:
        return
    $ quiz_misses = 0
    $ sfx("quiz")

label .ask:
    ## Keeps the text box up, so the sprites still have something to stand on.
    window show
    call screen quiz(quiz_question, quiz_answers, len(QUIZ_WRONG) + 1 - quiz_misses)
    ## No rolling back to change an answer.
    $ renpy.block_rollback()

    if _return in QUIZ_JOKES:
        quizmaster "[QUIZ_JOKES[_return]]" with vpunch
        jump .ask

    if _return in quiz_correct:
        quizmaster "[QUIZ_RIGHT[quiz_misses]]"
        window auto
        return

    $ quiz_misses += 1
    if quiz_misses <= len(QUIZ_WRONG):
        quizmaster "[QUIZ_WRONG[quiz_misses - 1]]" with hpunch
        jump .ask

    ## Otherwise the text box would cover Retry and Quit.
    window hide
    call screen fake_friend with dissolve
    if _return == "retry":
        $ quiz_misses = 0
        jump .ask
    $ renpy.full_restart()


screen quiz(question, answers, tries):
    modal True
    zorder 1
    add "#1a1020b0"

    frame:
        style_prefix "quiz"
        align (0.5, 0.45)
        vbox:
            xalign 0.5
            spacing 20
            text "POP QUIZ!!" size 80 color "#ff7ade" bold True xalign 0.5
            text question xalign 0.5
            null height 6
            for answer in answers:
                textbutton answer action Return(answer) xalign 0.5
            text "Tries left: [tries]" size 28 color "#ffffff99" xalign 0.5

screen fake_friend():
    modal True
    add "#000"

    vbox:
        style_prefix "quiz"
        align (0.5, 0.5)
        spacing 50
        text "You have been labeled as" xalign 0.5
        text "FAKE FRIEND" size 150 color "#ff2020" bold True xalign 0.5
        text "You have been exterminated by the Mateo Rojas Fanclub…I’d be more careful with your answers next time." italic True xalign 0.5
        text "Retry or Quit?" xalign 0.5
        hbox:
            xalign 0.5
            spacing 60
            textbutton "Retry" action Return("retry") xminimum 300 yalign 0.5
            use art_button("quit", _("Quit"), Return("quit"))

style quiz_frame:
    background "#2a1530f0"
    padding (70, 45)
    xminimum 1000

style quiz_text:
    size 40
    textalign 0.5
    xmaximum 1300

style quiz_button:
    background "#ff7ade"
    hover_background "#8a1090"
    padding (40, 14)
    minimum (640, 0)

style quiz_button_text:
    size 36
    color "#ffffff"
    outlines [(2, "#8a1090", 0, 0)]
    xalign 0.5
