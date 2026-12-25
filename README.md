# The Hallway Times

A newspaper your house writes about itself, made for a 31.5 inch six-colour e-paper panel (E Ink Spectra 6, 2560 × 1440, hung in portrait). Home Assistant collects the news, and the panel prints one front page every morning.

**[See the mockups](https://3djupp.github.io/hallway-times/)**

**Status: concept.** This repository holds a small website with two mock front pages. All data on them is made up. There is no firmware or Home Assistant app yet.

<p>
  <img src="daily.png" width="320" alt="Daily edition">
  <img src="sunday.png" width="320" alt="Sunday edition">
</p>

## Plan

1. A Home Assistant app gathers energy, weather, calendar, shopping list and device events, and renders the page.
2. It rotates the image and reduces it to the six panel colours.
3. An ESP32-S3 fetches the image over the local network once a day and refreshes the panel. No cloud.

## Files

- `index.html`, `daily.png`, `sunday.png`: the website, ready for GitHub Pages
- `src/`: HTML sources of the two pages and `render.py`, which turns them into six-colour PNGs
- `fonts/`: UnifrakturMaguntia, Playfair Display and Source Serif 4, see `fonts/LICENSE.txt`

## Licence

MIT for code and pages, see [LICENSE](LICENSE). The fonts keep their own licence. Not affiliated with Home Assistant or E Ink.
