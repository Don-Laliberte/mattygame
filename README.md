# A MattyTD Christmas

A Ren'Py visual novel. Christmas present for Matthew. Follows "The GAME V2.md".

## Run it
    ~/tools/renpy-8.6.2-sdk/renpy.sh ~/projects/mattygame

## Change it
- **Dialogue:** `game/chapters/`
- **Pop quizzes and their remarks:** `game/quiz.rpy`. A quiz with no answers is skipped.
- **Opening message:** `game/opening.rpy`
- **Credits and Christmas message:** `game/chapters/ch99_ending.rpy`
- **Art and audio:** `ART_LIST.md`

## Sprite layout
One sprite per side, standing on the text box: `show jaya talk at stage_left`, `show xanna talk at stage_right`.
To swap someone, `hide` them first. Don is only the portrait beside his lines.

## Add a chapter
1. Create `game/chapters/ch05_name.rpy`:

       label ch05_name:
           scene bg rec booth with fade
           xanna "New line."
           call pop_quiz("hero")
           return

2. In `game/script.rpy`, add `call ch05_name` under "New chapters go here".

## Test and build
    cd ~/tools/renpy-8.6.2-sdk
    ./renpy.sh ~/projects/mattygame lint --error-code
    SDL_AUDIODRIVER=dummy ./renpy.sh ~/projects/mattygame test --overwrite-screenshots
    ./renpy.sh launcher distribute ~/projects/mattygame --package pc --destination ~/projects/mattygame/dist

The zip in `dist/` runs on Windows: unzip it, then open `AMattyTDChristmas.exe`.
