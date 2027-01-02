## Automated playthroughs. Not included in the finished game.
## Run with: SDL_AUDIODRIVER=dummy ~/tools/renpy-8.6.2-sdk/renpy.sh ~/projects/mattygame test
## The dummy audio driver lets the music checks pass on a machine without sound.

testsuite global:
    before testcase:
        $ _test.transition_timeout = 0.05
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu" timeout 30.0

    ## Getting it right on each try gives the matching remark.
    testcase quiz_tries:
        parameter misses = [0, 1, 2, 3, 4, 5]
        click "Play" until not screen "main_menu"
        advance until screen "quiz" timeout 30.0
        while eval (quiz_misses < misses):
            click "Sleepwalker"
            pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_WRONG[quiz_misses - 1]) timeout 5.0
            advance until screen "quiz" timeout 10.0
        click "Spider Man"
        pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_RIGHT[misses]) timeout 5.0
        advance until "WELL ANYWAY" timeout 10.0

    ## Six wrong answers end the game; Retry resets the quiz, Quit leaves.
    testcase fake_friend:
        click "Play" until not screen "main_menu"
        advance until screen "quiz" timeout 30.0
        while eval (quiz_misses < 5):
            click "Sleepwalker"
            pause 0.3
            advance until screen "quiz" timeout 10.0
        click "Sleepwalker"
        pause until screen "fake_friend" timeout 5.0
        pause 1.0
        screenshot "30_fake_friend"
        move "Retry"
        pause 0.5
        screenshot "31_retry_hover"
        click "Retry"
        pause until screen "quiz" timeout 5.0
        assert eval (quiz_misses == 0)
        while eval (quiz_misses < 5):
            click "Sleepwalker"
            pause 0.3
            advance until screen "quiz" timeout 10.0
        click "Sleepwalker"
        pause until screen "fake_friend" timeout 5.0
        click "Quit"
        pause until screen "main_menu" timeout 10.0

    ## His favourite colour varies, so both answers are right.
    testcase colour:
        parameter answer = ["Red/Maroon", "Pink"]
        run Start("ch03_wreck_room")
        advance until screen "quiz" timeout 30.0
        if eval (answer == "Pink"):
            click "Pink"
        else:
            click "Red/Maroon"
        pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_RIGHT[0]) timeout 5.0
        assert eval (quiz_misses == 0)

    testcase playthrough:
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("title"))
        screenshot "00_title"
        click "Play" until not screen "main_menu"
        advance until "Augh- my neck" timeout 30.0
        pause 1.0
        screenshot "01_wake_up"
        advance until "Don wakes up" timeout 5.0
        pause 1.0
        screenshot "01b_room"
        advance until "get ready for school" timeout 5.0
        pause 1.0
        screenshot "01c_bathroom"
        advance until "Teleport" timeout 5.0
        pause 1.0
        screenshot "01d_walkway"
        advance until "Just another lonely" timeout 5.0
        pause 1.0
        screenshot "01e_mathsci"
        advance until "As he walks to the CSUS" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("romance"))
        screenshot "02_csus"
        advance until "H-hey, Matty" timeout 30.0
        pause 1.0
        screenshot "02b_don_portrait"
        advance until screen "quiz" timeout 30.0
        pause 1.0
        screenshot "03_quiz_hero"
        click "Spider Man"
        advance until "AND he did that" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("campus"))
        screenshot "04_lustful_sigh"
        advance until eval (_last_say_what and "TIME SKIP" in _last_say_what) timeout 30.0
        pause 1.0
        screenshot "04b_library"
        advance until screen "quiz" timeout 30.0
        pause 1.0
        screenshot "05_quiz_classes"
        click "6"
        pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_RIGHT[0]) timeout 5.0
        advance until "Professor Fraud gives Don a look" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("class"))
        screenshot "06_class"
        advance until "Despite having a presence" timeout 30.0
        pause 1.0
        screenshot "06b_hallway"
        advance until "They enter the building" timeout 30.0
        pause 1.0
        screenshot "07_booth"
        run ShowMenu("preferences")
        pause until screen "preferences" timeout 5.0
        pause 1.0
        screenshot "20_game_menu"
        click "Resume"
        pause until not screen "preferences" timeout 5.0
        advance until screen "quiz" timeout 30.0
        click "Is it pink"
        pause until eval ("AYO" in renpy.substitute(_last_say_what or "")) timeout 5.0
        pause 1.0
        screenshot "07b_pink_joke"
        advance until screen "quiz" timeout 10.0
        assert eval (quiz_misses == 0)
        click "Red/Maroon"
        pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_RIGHT[0]) timeout 5.0
        advance until "strange group of people" timeout 30.0
        pause 1.0
        screenshot "07b2_matthew_work"
        advance until "Anyone who is a friend" timeout 30.0
        pause 1.0
        screenshot "07c_xanna"
        advance until "sip of you" timeout 30.0
        pause 1.0
        screenshot "07d_matthew_listens"
        advance until "Matthew stares at Don" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("wreckroom"))
        screenshot "08_order"
        advance until screen "quiz" timeout 30.0
        click "Kinger"
        pause until eval (renpy.substitute(_last_say_what or "") == QUIZ_RIGHT[0]) timeout 5.0
        advance until "DON LALIBERTE" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("fight"))
        screenshot "09_cyborg"
        advance until "stronger than the auto-cocks" timeout 30.0
        pause 1.0
        screenshot "09b_blink"
        advance until eval (renpy.showing("spiderman_ass_glory")) timeout 10.0
        pause 1.5
        assert eval (renpy.music.get_playing() is None)
        assert eval (not renpy.get_screen("say"))
        assert eval (not renpy.showing("matthew twerk"))
        screenshot "09c_awkward_silence"
        pause 5.0
        screenshot "09c2_ass_pan"
        advance until "fat ass that is all too familiar" timeout 30.0
        pause 1.0
        assert eval (not renpy.showing("matthew twerk"))
        screenshot "09c4_ass_dialog"
        advance until "Are you alright" timeout 30.0
        pause 1.5
        assert eval (renpy.showing("matthew twerk"))
        assert eval (renpy.music.get_playing() is None)
        assert eval (renpy.music.get_playing("_movie_1") is not None)
        screenshot "10_spiderman"
        advance until "yes I am" timeout 5.0
        pause 1.0
        screenshot "10b_don_answers"
        advance until "Where is Matthew" timeout 30.0
        pause 1.0
        assert eval (not renpy.showing("matthew twerk"))
        assert eval (renpy.music.get_playing() == scene_track("fight"))
        screenshot "11_entrance"
        advance until "still don't see Matthew" timeout 30.0
        pause 2.0
        assert eval (renpy.music.get_playing() is None)
        advance until eval (_last_say_what and "blank amount of time" in _last_say_what) timeout 30.0
        pause 1.0
        screenshot "11b_time_passes"
        advance until "Night has fallen" timeout 30.0
        pause 1.0
        screenshot "11b2_curb_quiet"
        advance until "through the CEILING" timeout 10.0
        pause 1.0
        screenshot "11b3_curb_xanna_talks"
        advance until "Spider Man saved me" timeout 10.0
        pause 1.0
        screenshot "11b4_curb_don_talks"
        advance until "Holy s" timeout 30.0
        pause 1.0
        screenshot "11c_curb"
        advance until eval (renpy.showing("don closeup")) timeout 10.0
        pause 1.0
        screenshot "11c2_don_looks_up"
        advance until "Are you okay" timeout 30.0
        pause 1.0
        screenshot "11d_portrait"
        advance until eval (renpy.showing("spiderman rizz")) timeout 10.0
        pause 2.0
        assert eval (renpy.music.get_playing() == scene_track("rizz"))
        screenshot "11e_rizz"
        advance until eval (_last_say_what and "happily ever after" in _last_say_what) timeout 10.0
        pause 1.0
        assert eval (renpy.music.get_playing() == scene_track("rizz"))
        assert eval (not renpy.showing("spiderman rizz"))
        screenshot "11f_happily_ever_after"
        advance until eval (_last_say_what and "Starring" in _last_say_what) timeout 30.0
        pause 1.0
        assert eval (renpy.music.get_playing() == scene_track("credits"))
        screenshot "12_credits"
        advance until eval (_last_say_what and "congusbongus" in _last_say_what) timeout 10.0
        pause 1.0
        screenshot "12b_music_credits"
        advance until eval (_last_say_what and "Merry Christmas" in _last_say_what) timeout 30.0
        pause 1.0
        screenshot "13_message"
        advance until screen "main_menu" timeout 30.0

    ## The opening message fades in, then the main menu appears.
    testcase opening:
        $ _test.transition_timeout = 5.0
        run Start("splashscreen")
        pause until eval (renpy.showing("opening_1")) timeout 10.0
        pause until eval (renpy.showing("opening_3")) timeout 20.0
        pause 2.0
        screenshot "40_opening"
        pause until screen "main_menu" timeout 20.0

    ## One single click on Play must always start the game.
    testcase play_button:
        parameter n = list(range(5))
        click "Play"
        pause until not screen "main_menu" timeout 4.0

    ## Hovering a drawn button must never make it vanish.
    testcase hover_play:
        move "Play"
        pause 1.0
        screenshot "00b_play_hover"
        click "Preferences"
        pause until screen "preferences" timeout 5.0
        move "Return"
        pause 0.5
        screenshot "21_main_menu_preferences"
        click "Return"
        pause until not screen "preferences" timeout 5.0
