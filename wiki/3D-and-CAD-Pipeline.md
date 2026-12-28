# 3D and CAD Pipeline

All heavy builds (`build123d`, `mne`, `k-Wave`, Blender) run in cloud CI via `.github/cloud-test.json` at `$0` spend (no local laptop load, no paid Meshy credits).

| Layer | Planned Tool | License |
| --- | --- | --- |
| Parametric mechanical CAD | `build123d==0.14.0` (cloud export) | `CC0 1.0 OR 0BSD` |
| Procedural 3D renders | Headless `Blender` 4.x | `CC0 1.0 OR 0BSD` |
| Browser 3D explorer | Vendored `Three.js` `0.170.0` (zero CDNs) | MIT (`LICENSES/MIT-threejs.txt`) |

## Palette and WCAG 2.2 AA

- Ground: `#F6F7FB`
- Navy ink floor: `#001970` (zero pure black)
- Light-ground AA accents: `#006B72` (never `#001970` text on `#006B72`), `#C43C1C`, `#5636D6`, `#8A6212`
- Prism `#14DFE0`: strictly `#001970`-backed chips, outlines, and glowing 3D pathways (`9.22:1` AAA on navy).
