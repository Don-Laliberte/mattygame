# Art list

Art lives in `game/images/`, using the artist's own file names. To update a drawing, copy the new file over the old one.
`.png`, `.webp` and `.jpg` all work.

## Nice to have

| File | What it shows | Until then the game uses |
|---|---|---|
| `backgrounds/title_screen` | Main menu picture; buttons cover the left | Matty blushing in the Wreck Room |
| `buttons/play_fancy` | Hover version of Play | A brighter Play |

Sprites: same 2048x2048 transparent canvas as the current ones.
Don's portrait beside his lines is `sprites/don/don_portrait`.
Backgrounds: landscape, ideally 1920x1080. Other shapes get their edges cropped.

`rr_front_cropped` is the left side of `rr_front`, because someone is posing on the right.
`rr_bar_sat` and `rr_spidermans_ass` are not used.

## Optional audio
Put these in `game/audio/`. `.ogg`, `.opus`, `.mp3` and `.wav` work.

- Looping music: `music_campus`, `music_romance`, `music_class`, `music_wreckroom`, `music_fight`
- Sound effects: `sfx_quiz`, `sfx_bell`, `sfx_rumble`, `sfx_crash`
