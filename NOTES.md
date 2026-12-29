# Notes

The original spec is in [docs/SPEC.md](docs/SPEC.md). Decisions below override it.

## Build
Blood 0.0.26 (pinned in `workspace.blood`) and Clang 16+.

    blood check && blood test
    blood build -o bl00dtype && ./bl00dtype

## What works
- **Checkpoint 1:** package, vendored Batatui, and a spike screen: single keys, truecolor,
  30 fps while typing, terminal restored after Esc and Ctrl-C (checked in a pseudo-terminal).

## UI library: Batatui
Used for drawing, widgets, frame diffs and key decoding. Its `run_app` loop is not used: app
callbacks cannot read the clock or write files, and we need exact key times and a save after each
reading. `src/ui.blood` has our own loop instead.

## Decisions that change the spec
- Esc quits while typing (`q` is a letter in the passages); `q` or Esc elsewhere. Quitting always
  asks first, with the clock paused. Ctrl-C leaves at once.
- Corrected mistakes still count against SpO2. The clock starts on the first key.
- The full-screen pulse stays under 3 flashes a second (photosensitivity).
- Every pack is open from the start; ranks unlock modes, themes and badges.
- Two extra packs: `classics` (public-domain, blood-themed) and `waiting-room` (general text).
- Nerd Font icons by default when detected, then Unicode, then ASCII; `--glyphs` overrides.

## Missing or awkward in Blood and Batatui
- Batatui does not check on 0.0.26 as a dependency, because its demo `main` provides
  `std.sys.Host`. The vendored copy drops that one function (see `vendor/batatui/VENDORED`).
- Batatui has no 256-colour or NO_COLOR fallback that we found: `theme` will do it.
- A kill signal (SIGTERM) skips our cleanup, so the terminal would need `reset`.

## Next
Checkpoint 2: `metrics`, `verdict` and `heat` with tests, plus sample passages.
