---
name: pop-collage
description: Pop collage web style - archive photographs cut out with a paper edge and printed in halftone, dot fades, sun rays, starbursts, diagonal sections, opaque plates with thick black borders. Use when the user asks for the collage style, pop collage, découpes d'images, trames de points, pointillisme, rayons, or says a site looks too flat and wants this decor on another site.
---

# Pop collage

Picture of a finished page: `examples/tonprenom.png`. Same page live: https://tonprenom.pierref.eu/prenom/emma/

Use it only on a site where the user asks for it: dots, rays, thick borders and hard shadows are deliberate here and go against most plain design rules. Take the photographs from the new site's own subject, not from the example.

## Prompt to reuse

> Redesign this site as a pop collage. Keep its content, features and typefaces. Find real archive photographs of its subject (public domain or CC0), cut the figures out, give them a paper edge and a halftone print, and make each one stand on a section edge. Put the decor behind the content: dot fades growing from a corner, sun rays, starbursts, diagonal section cuts. Alternate strong flat fields. Put headings, forms, charts and key figures on opaque plates with a 3px black border and a hard offset shadow. One dominant thing per screen. Work on phone and desktop. No comments in the code.

## What makes it work

1. **One idea per photograph.** The picture says what the section says: a crowd for a generation, real twins for similar curves, faces filling the area of a chart. Never a random vintage object.
2. **Cut figures, not rectangles.** Rectangular photo bands look like a slideshow, not a collage.
3. **Every figure stands on something.** Its cut base goes under the next section's diagonal (`.stand`), or the figure is whole and sits on a starburst. Never floating, never a base cut in mid-air, no hard side edge inside the page. Bleed it off the side instead.
4. **Decor stays behind.** `::before` is the field, `::after` is the decor, both `pointer-events:none`, negative z-index inside an isolated section.
5. **Text never sits on dots or rays.** Put it on a plate. Only the giant title may.
6. **Priority.** One giant element per screen (the name, one number), the rest clearly smaller. Full colour fields alternate with quiet paper sections.

## Palette

Paper `#F6EEDF`, tone `#EBE0CB`, ink `#0E1311`, main lavender `#C0ADE7` and deep `#A892DA`, yellow `#FFD006` for actions, sun `#F7B519` with rays `#F3921B`, magenta `#E92A76` with rays `#D21F68`, teal `#23A89E`. On another site replace the main colour by the brand's own, then keep one sun, one magenta and one teal.

## Steps

1. Screenshot the site before. Work on a copy, keep a backup, put the decor in a separate `pop.css` so one line removes it.
2. Search pictures on Wikimedia Commons (the press agencies Rol and Meurisse are a good start) and in the open collection of the Met. Check each licence, look at every picture, refuse undressed children. Credit them in the footer. Share-alike pictures force the same licence on the cut-out: prefer public domain or CC0.
3. Cut them out. Once per machine: `python3 -m venv ~/.cache/pop-venv && ~/.cache/pop-venv/bin/pip install pillow numpy "rembg[cpu]"` (free, local, downloads a 180 MB model).
   `~/.cache/pop-venv/bin/python scripts/cutout.py photo.jpg site/img/name.webp --crop L T R B --width 1000 --cell 7`
   Plain backgrounds and clear figures work; small faces in a crowd and busy streets fail. `--crop` cuts the photo before the cut-out, `--trim` after it. Use `--trim` when there is a gap between figures: a tight `--crop` fills the gap (tested on the Dolly Sisters). Use `--crop` for the black film border. `--cell 9` for a wide crowd.
4. Decor: `python3 scripts/decor.py site/img/decor dots:mag:#E92A76 dots:main:#A892DA rays:main:#A892DA rays:sun:#F3921B burst:mag:#E92A76`
5. Start from `assets/pop.css`. Write real `width`, `height` and `alt` on images, `loading="lazy"` below the fold.
6. Version the files (`pop.css?v=1`) and serve HTML, CSS and JS with `no-cache`, or browsers keep showing the old design.
7. Check in a real browser with real scrolling at 1440, 820 and 390: no sideways scroll, no hidden text under a figure, feet not cut, headings readable, click through the decor, longest and shortest title, third-party widget buttons untouched. Then publish and look at it again live.

## Traps already met

- `--bg` is inherited: set it on every section nested in another one, and watch specificity (`.field.name`).
- Ray images are squares: use at least `max(230vw,2800px)` or the rays stop before the edge.
- Text on dots without a plate is unreadable, even one short line: plate every paragraph too.
- A dark section needs its heading on a paper plate too.
- A sideways parallax breaks the margins: do not use one.
