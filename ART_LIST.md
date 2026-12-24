# Art list

Art lives in `game/images/`, using the artist's own file names. To update a drawing, copy the new file over the old one.
`.png`, `.webp` and `.jpg` all work.

## Still needed

| File (inside `game/images/`) | What it shows | Until then the game uses |
|---|---|---|
| `backgrounds/csus_room` | The CSUS room | Plain colour with a title |
| `backgrounds/classroom` | Professor Fraud's class | Plain colour with a title |
| `sprites/spiderman/spiderman` | Spider Man, mask on | Nobody on screen, just his name on the lines |

## Nice to have

| File | What it shows | Until then the game uses |
|---|---|---|
| `backgrounds/title_screen` | Main menu picture; buttons cover the left | Matty blushing in the Wreck Room |
| `buttons/play_fancy` | Hover version of Play | A brighter Play |

Sprites: same 2048x2048 transparent canvas as the current ones.
Backgrounds: landscape, ideally 1920x1080. Other shapes get their edges cropped.

`rr_front_cropped` is the left side of `rr_front`, because someone is posing on the right.
`rr_bar_sat` is not used.

## Optional audio
Put these in `game/audio/`. `.ogg`, `.opus`, `.mp3` and `.wav` work.

- Looping music: `music_campus`, `music_romance`, `music_class`, `music_wreckroom`, `music_fight`
- Sound effects: `sfx_quiz`, `sfx_bell`, `sfx_rumble`, `sfx_crash`
