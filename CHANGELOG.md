# Changelog

## 1.5.0 (2026-12-24)
- Accuracy trend chart per sound (step 10 and Progress), alone versus with help
- Help level on each try: alone, after model, visual cue. Only tries alone count toward the goal
- Two-player minimal-pair game on one device
- Homework links holding only sound and step codes; `index.html` now keeps the link's `#` part

## 1.4.0 (2026-12-24)
### Fixed
- 16 final-blend sentence sets were machine-made and partly meaningless
- Search found nothing for "th sound", "the k", "s blends", "nasals" and similar
- The header covered group headings and the screening meter
- Undo left an empty record that marked the sound as started
- Printing from dark mode was unreadable; Progress scrolled sideways on small phones
- Camera or microphone could stay on if permission arrived after the tab was hidden
- A large backup could be exported but not imported; a file with no usable data could erase progress
- A failed voice gave no message
### Added
- G / N / U keyboard scoring, voice speed choice, camera on/off state, backup counts before import

## 1.3.0 (2026-12-22)
- High-definition vector side view: nasal cavity, palate, tongue muscle, teeth, epiglottis, voice box
- Detailed front view with lips, individual teeth and tongue
- Contact glow, live air stream, stop-release puff, voice waves, smoother transitions
- Phase buttons, zoom, label toggle, full screen (where the browser supports it)
- Vowel chart and consonant place/manner chart with the current sound highlighted
- Fixed: two change-note comments carried the wrong version

## 1.2.0 (2026-12-21)
- Added a Teaching tips page and per-sound tips on step 3, summarized from named
  speech-language pathologists (CCC-SLP) and ASHA, with source links

## 1.1.0 (2026-12-21)
### Fixed
- Recording and camera were lost when changing steps
- A met step reverted when a new practice day started
- A malformed backup could erase all progress; import now asks first
- Two open tabs could overwrite each other's progress
- Unreadable saved data was overwritten
- Search found nothing for "ee" or "lisp"
- "Play word" stopped working after answering in the listening game
- First spoken word could use an online voice while voices were loading
- Camera stayed on in a hidden tab, or after failing to start
- "Clear answers" did not ask first; "forehead" removed from /h/ words
### Added
- Redesigned interface: phone tab bar, dashboard, dark mode toggle, progress bars,
  status colors, search suggestions, diagram key, listening rounds of 10

## 1.0.0 (2026-12-21)
- Initial release: vowels, diphthongs, r-colored vowels, consonants and blends
- Animated side and front mouth diagrams
- 10-step program, listening game, scoring, screening, problem finder, search
- Mirror camera, recorder, progress backup, print sheet
