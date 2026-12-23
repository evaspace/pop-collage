# pop-collage

Turn an archive photograph into a cut-out halftone figure with a paper edge, draw the dots, rays and starbursts that go behind it, and lay them out with one CSS file.

![Page about the first name Emma: a 1930s press photograph of a woman holding a child, cut out and printed in halftone, on lavender sun rays with a fade of magenta dots](examples/tonprenom.png)

This is a real page, [tonprenom.pierref.eu](https://tonprenom.pierref.eu/prenom/emma/). Everything runs on your computer, for free.

## Cut out a photograph

```
python3 -m venv venv
venv/bin/pip install pillow numpy "rembg[cpu]"
venv/bin/python scripts/cutout.py photo.jpg figure.webp --width 1000 --cell 7
```

The first run downloads the cut-out model (about 180 MB).

| Option | Effect |
|---|---|
| `--crop L T R B` | cuts the photograph before the figure is found, for example to remove a black film border |
| `--trim L T R B` | cuts the result after the figure is found |
| `--width` | width of the whole photograph before the empty sides are removed, in pixels |
| `--cell` | size of the halftone dots |
| `--mix` | strength of the halftone, from 0 to 1 |
| `--edge` | width of the paper edge |
| `--ink`, `--paper` | the two colours |

Clear figures on plain backgrounds work. Small faces in a crowd and busy streets fail.

## Draw the decor

No dependency. Each item is `shape:name:#colour`, with the shape `dots`, `rays` or `burst`.

```
python3 scripts/decor.py img/decor dots:mag:#E92A76 dots:main:#A892DA rays:main:#A892DA rays:sun:#F3921B burst:mag:#E92A76
```

## Lay out the page

Link `assets/pop.css`. It expects the five files above in `img/decor/`, next to the CSS file. Put `<section>` elements directly in `<main>` and give each one a class:

- `pop-main`, `pop-sun`, `pop-ink`, `pop-paper`: background colour and decor of the section
- `plate`, `card`: opaque box for text, because text on dots cannot be read
- `fig`: a cut-out figure
- `stand`: a section whose figure stands on the next diagonal edge

`SKILL.md` holds the design rules, the steps and the mistakes to avoid.

## Test

```
venv/bin/python -m unittest test_pop_collage
```

## Licence

Code: MIT. Photograph in the example: [Concours de beauté](https://commons.wikimedia.org/?curid=161243782), Agence Meurisse, public domain, via Wikimedia Commons, cropped, cut out and tinted.
