# Art list

Art lives in `game/images/`, using the artist's own file names. To update a drawing, copy the new file over the old one.
`.png`, `.webp` and `.jpg` all work.

## Nice to have

| File | What it shows | Until then the game uses |
|---|---|---|
| `backgrounds/rr_outside_night` | The curb outside the Wreck Room at night | `rr_front_cropped`, darkened and blurred |
| `buttons/play_fancy` | Hover version of Play | Assembled from the other buttons |
| `buttons/retry`, `history`, `main_menu`, `return` (and `_fancy`) | Buttons | Assembled from the other buttons |

Sprites: same 2048x2048 transparent canvas as the current ones.
Don's portrait beside his lines is `sprites/don/don_portrait`.
Backgrounds: landscape, ideally 1920x1080. Other shapes get their edges cropped.

`rr_front_cropped` is the left side of `rr_front`, because someone is posing on the right.
`outside_csus2` and `library` have strangers' faces blurred. Blur them again if you replace the photos.
`rr_bar_sat` is not used.

## Music
Tracks are `game/audio/music_<track>`. `.ogg`, `.opus`, `.mp3`, `.flac` and `.wav` work.
`scene_music` at the top of `game/images.rpy` picks the track for each scene.

| Track | Scenes | Author and licence |
|---|---|---|
| [Fairy Lights (Troubadour)](https://opengameart.org/content/fairy-lights-troubadour) | Title | glitchart, troubadour, CC0 |
| [Baby Bear](https://opengameart.org/content/baby-bear) | Campus, class, credits | congusbongus, CC BY 4.0 |
| [Dirty Sexy Sax](https://opengameart.org/content/dirty-sexy-sax) | Romance, Spider Man at the end | 3xBlast, CC BY-SA 3.0 |
| [Look on the Bright Side](https://opengameart.org/content/look-on-the-bright-side) | Wreck Room | Purrple Cat, CC BY 4.0 |
| [Gaming Fight](https://opengameart.org/content/gaming-fight-combat-boss-loop) | Fight | CHAKRA (MELORAW), CC BY 4.0 |

## Optional sound effects
Also in `game/audio/`: `sfx_quiz`, `sfx_bell`, `sfx_rumble`, `sfx_crash`

The sound volume slider stays hidden until there is a sound effect.
