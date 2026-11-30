# CFG Studio website

A complete static website for **https://cfgstudio.github.io/**. Upload the extracted files to the root of the existing GitHub Pages repository. The website is ready to publish; no installation, build command, database or subscription is required.

## Put it on GitHub Pages

1. Extract the ZIP on your computer.
2. Open the `cfgstudio.github.io` repository on GitHub, using the branch currently selected for Pages.
3. Upload **the contents of the extracted folder** into the repository root. `index.html`, `app-ads.txt`, `privacypolicy.html`, `assets/` and `games/` must be at the root, not inside another enclosing folder.
4. Replace the existing files with the same names and commit the upload.
5. Wait for the existing GitHub Pages deployment to complete, then open **https://cfgstudio.github.io/**. A hard refresh may be needed to clear the old stylesheet.

The uploaded `app-ads.txt` has been preserved byte-for-byte. The privacy policy retains its original wording, date and URL; its layout and navigation have been redesigned.

## Included pages

- Cinematic homepage, showing the complete collection.
- Searchable game catalog with genre filters.
- Eight individual game pages with six official store screenshots each, a full-screen viewer, game details, descriptions, related games and Google Play links.
- About the studio.
- Player support, game-specific email links and expandable FAQs.
- The existing `privacypolicy.html`, styled to match the rest of the site.
- A custom 404 page, sitemap and search-engine metadata.

## Games included

| Game | Android package |
| --- | --- |
| Animal Hunting: Shooting Games | `com.classic.jungle.deer.hunters` |
| 4x4 Mountain Climb Car Games | `com.classic.offroad.prado.suv.car.hummer.game2` |
| AisleCraft: Grocery Store Sim | `com.cfgstudio.shop.keeper.simulator` |
| Offroad Game Mountain Drive | `com.cfgstudio.offroad.prado.suv.car.hummer.game` |
| Velocity Chaos X: Car Racing | `com.classic.free.prado.car.stunts.game` |
| Track Master Deadly Challenges | `com.classic.free.sky.runners.ultimate.smashers.game` |
| Taxi Games Driving Car Game 3D | `com.classic.free.taxi.game` |
| Mountain Climb 4x4 Car Games | `com.classic.offroad.prado.suv.car.hummer.game` |

The catalog was checked on **30 November 2026** across the US, Pakistan, India, Great Britain, Brazil and Germany developer listings. Some countries show seven titles. The older **Mountain Climb 4x4 Car Games** is available in several checked regions and is included so the website represents the full public collection.

Titles, screenshots, icons, feature artwork, published descriptions and visible store details come from official Google Play listings. Ratings and download counts are a dated snapshot. All eight games use **classicfreegames3d@gmail.com** for player support.

## Edit the source

The HTML files, stylesheet and JavaScript are ordinary, editable source files. The generated HTML already contains the complete page content, so it does not depend on JavaScript to list games or display their details.

- `assets/css/styles.css`: colors, fonts, responsive layouts and motion.
- `assets/js/site.js`: mobile navigation, catalog search/filters, screenshot viewer and support controls.
- `data/editorial.json`: the short website descriptions, genre labels and feature highlights.
- `data/games.json`: store metadata, full descriptions and local asset paths.
- `data/privacy-content.html`: the original privacy-policy wording used for rebuilding.
- `data/SOURCES.md`: catalog research and attribution notes.
- `tools/build.py`: an optional static-page generator using only the Python 3 standard library.

If you edit the data files, run the following from the website folder and upload the resulting HTML files too:

```sh
python tools/build.py
```

The generator does not download assets or overwrite `app-ads.txt`. It regenerates the HTML pages, sitemap and robots file from the local source data.

## Preview on your computer

From the extracted website folder:

```sh
python -m http.server 8000
```

Then open **http://localhost:8000/**. Use a local web server for the same directory-link behavior as GitHub Pages.

## Assets and behavior

All artwork and fonts are bundled locally. No external image hotlinks, analytics scripts, tracking widgets or contact-form service have been added. The support buttons open the player's email app and do not send a message automatically.

Manrope and Space Grotesk are distributed under the SIL Open Font License; their license files are included in `assets/fonts/`. Game artwork belongs to its respective rights holders and was sourced from the CFG Studio store listings. The CFG Studio SVG mark was created for this design.
