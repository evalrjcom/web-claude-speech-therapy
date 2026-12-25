# Developer Guide: Speech Sound Studio v1.5.0

One self-contained file, `speech_therapy_v1.5.0.html`. No dependencies or build step.

## Layout of the script
| Part | Purpose |
|---|---|
| `POSE` | Side-view tongue points, jaw opening (0–1), lip shape |
| `add` / `vowel` / `blend` | Sound table |
| `PROBLEMS` | Problem finder mapping |
| `ALIASES`, `FILLER`, `groupIds` | Search terms |
| `SOURCES`, `GENERAL_TIPS`, `SOUND_TIPS` | Teaching tips; paraphrase only, and add only pages that state the author's credential |
| `frames`, `mouthView` | Animation timeline and controls |
| `sideView`, `frontView` | Vector anatomy; static parts drawn once, moving parts updated per frame |
| `CONTACT`, `VOWEL_AT`, `PLACES`/`MANNERS` | Contact points and the two placement charts |
| `sanitize`, `cleanPlan` | Validate all stored, imported or linked data |
| `trendChart`, `pageGame`, `pagePlan` | Trend chart, two-player game, homework links |
| `update` | Reload, change, save: use it for every write |
| `route` | Hash router; step changes redraw only `#panel`, other moves run cleanups |

## After any script edit
The CSP allows only the script whose SHA-256 it lists:

    python3 tools/check_v1.5.0.py --fix   # rewrite the hash
    python3 tools/check_v1.5.0.py         # verify hash and version names

## Releasing a new version
Rename the app, both guides and the check tool to the new version. Update every in-file
version string, `index.html`, `README.md` and `CHANGELOG.md`. Then run the check.
The storage key `speech-practice-v1` changes only if the data format breaks.

## Browser storage
| Key | Holds |
|---|---|
| `speech-practice-v1` | Progress (validated by `sanitize`) |
| `speech-practice-theme` | Light or dark |
| `speech-practice-rate` | Voice speed |

## Data shapes
- A day: `{c, t, m?: {c, t}, v?: {c, t}}`. `c`/`t` are correct and total tries; `m` and `v`
  are the cued share. `alone()` subtracts them. Old records count as alone.
- `plan`: up to 8 `{id, stage}` items. Link form: `index.html#/plan/r.words,s.alone`.
  Keep sound ids stable and free of `.` and `,` so old links keep working.
- A release older than 1.5.0 sharing the same storage discards help levels and the plan.

## Security notes
- No `innerHTML`, `eval` or network requests; `connect-src 'none'`.
- Route parameters are checked with `Object.hasOwn` or matched as plain text.
- `frame-ancestors` cannot be set from a meta tag, and GitHub Pages sends no custom headers.
- Diagrams are schematic teaching drawings, not anatomical measurements.

## Sources
- Crowe, K. & McLeod, S. (2020). Children's English consonant acquisition in the United
  States: A review. AJSLP 29(4). https://doi.org/10.1044/2020_AJSLP-19-00168
- Step order follows the traditional (Van Riper) articulation hierarchy. The 80% / 20-try
  goal is a common convention, not a validated standard.
