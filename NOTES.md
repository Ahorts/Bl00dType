# Notes

The original spec is in [docs/SPEC.md](docs/SPEC.md). Decisions below override it.

## Build
Blood 0.0.26 (pinned in `workspace.blood`) and Clang 16+.

    blood check && blood test
    blood build -o bl00dtype && ./bl00dtype

## What works
- **Checkpoint 1:** package, vendored Batatui, and a spike screen: single keys, truecolor,
  30 fps while typing, terminal restored after Esc and Ctrl-C (checked in a pseudo-terminal).
- **Checkpoint 2:** `metrics` (BPM, SpO2, pausable stopwatch), `verdict` (one threshold table),
  `heat` (heat, blending, pulse timing), the dark and light palettes, all tested.
- **Checkpoint 3:** a playable line mode with `--pack`, `--packs` and `--difficulty`; case numbers,
  history, skipping recent passages, escalating treatment, and the user's own packs. Two passages
  per pack so far.
- **Checkpoint 4:** the live screen. Each key colours its letter, backspace works, Esc asks before
  leaving with the clock paused, and pasted text is ignored. `--line` keeps line mode, which is also
  used when input or output is not a terminal.
- **Checkpoint 5:** the bedside monitor. Heat tint, beating heart, ECG, drip bar, borders that change
  with heat, vignette, tremor, crisis banner and splash. `--theme`, `--glyphs` (both remembered) and
  `--calm`; 256 colours and NO_COLOR. Needs 50x18 or larger.
- **Checkpoint 6:** the checkup card (next, retry, copy, quit), flatline, problem keys, 40 original
  passages and 11 public-domain ones, and the README.
- **Typing options:** random words by count or by the clock, punctuation, numbers, an options menu on
  Tab, bigger letters in kitty, and Ctrl+Backspace.
- **Milestone 7, rivals:** `vs` with Dr. Clot, and two more the user asked for, Prof. Embolus and Ivy
  Drip. Lanes, the lead in words, their place in the passage, `--replay`, and a menu row.
- **Milestone 8, ranks:** XP, ten ranks and numbered vampires, the promotion screen, the rank in the
  header, `--profile`, `--history`, `--no-mercy`, and the Blood Moon and Nocturne themes.

## Benchmarks
`blood bench src/bench.blood`. A frame has 33 ms. Medians on the development machine:

| Work | Time |
|---|---|
| Frame, 80x24, calm | 0.05 ms |
| Frame, 80x24, crisis | 0.09 ms |
| Frame, 300x80, crisis | 0.71 ms |
| Splash frame, 80x24 | 0.015 ms |
| Scoring a line (line mode) | 0.18 ms |
| Loading the built-in packs | 0.025 ms |
| Big letters, 120x40 | 0.003 ms |
| Words for a 600-second test | 0.69 ms |
| Setting up a 600-second race | 0.05 ms |
| Promotion frame, 80x24 | 0.02 ms |

## Packs
`packs/*.pack` are the source. Run `tools/embed_packs.sh` after editing one: it copies them into
`src/pack_data.blood`, so the program needs no files beside it. A test fails if they differ.

Voice: a tired, kind person telling you one small story. Contractions, specific details, one joke
that lands at the end. Not a list of punchlines. 20 to 60 words, keyboard characters only.

## Files it keeps
In `$XDG_DATA_HOME/bl00dtype` (or `~/.local/share/bl00dtype`): `history.tsv` (case, UTC seconds,
passage or test, difficulty, BPM, SpO2, mistakes, 1 if flatlined), `recent`, and the user's `packs/*.pack`.
Also `rival.tsv` (UTC seconds, case, rival, seed, passage, their BPM, your BPM, win or loss, race or
replay) and `last-race`, what `--replay` needs.
`profile` holds XP, rank, bests, streak and last day (UTC) as `key=value`. A damaged one is copied to
`profile.bak` and a new one started.
In `$XDG_CONFIG_HOME/bl00dtype` (or `~/.config/bl00dtype`): `config`, with the look and
the choices from the options menu.

## UI library: Batatui
Used for drawing, widgets, frame diffs and key decoding. Its `run_app` loop is not used: app
callbacks cannot read the clock or write files, and we need exact key times and a save after each
reading. `src/ui.blood` has our own loop instead.

## Decisions that change the spec
- Esc quits while typing (`q` is a letter in the passages); `q` or Esc elsewhere. Quitting always
  asks first, with the clock paused. Ctrl-C leaves at once.
- Line mode times from the passage appearing, as it cannot see the first key. It lines the typed
  text up with the passage, so one missed letter is one mistake.
- `--pack` or `--difficulty` beats escalating treatment.
- Corrected mistakes still count against SpO2. The clock starts on the first key.
- The full-screen pulse stays under 3 flashes a second (photosensitivity).
- Every pack is open from the start; ranks unlock modes, themes and badges.
- Two extra packs: `classics` (public-domain, blood-themed) and `waiting-room` (general text).
- Nerd Font icons by default when detected, then Unicode, then ASCII; `--glyphs` overrides.
- Whole numbers are rounded down everywhere, so the verdict always matches the BPM on screen.
- The spec's untyped grey (#6B5A5D) has a contrast of only 2.0-3.0 on the dark backgrounds.
  Untyped text now brightens with heat, and mistake red lifts a little. A test keeps text at 4.5+
  and the accent at 3.0+ in every look.
- Themes: `--theme auto|dark|light|terminal`, saved in the config file. `auto` asks the terminal
  for its background and picks dark or light, dark if it does not answer. `terminal` starts from
  the terminal's own background and text when calm and flushes towards crimson; right and wrong
  letters keep our green and red. Blood Moon and Nocturne (milestone 8) become more palettes.
- The margin around the text follows the heat too, on truecolor terminals that report their
  background. The old background is put back on leaving.
- `s` copies with the terminal's own clipboard code (OSC 52). We cannot tell whether it worked, so copied
  reports are also printed on leaving.
- Only passages escalate and only passages are skipped when recent. Random words are difficulty 1, plus
  1 each for punctuation and numbers.
- A flatline stops the clock of a timed test too. The key that resuscitates is not typed.
- Bigger letters use kitty's text sizing (OSC 66), drawn over Batatui's frame, as Batatui cannot do
  them. The whole screen is redrawn when they move. They do not tremble.
- Every rival ends exactly on their target speed, whatever happens on the way; pauses, typos and clots
  only move time around. So all three are equally hard on average. A race is won on BPM, so typing
  nonsense quickly does not win.
- Each rival has their own margin, worked out from `rival.tsv`. Replays do not count towards it.
- Prof. Embolus stops three times for 7% of the race each. Ivy goes from 20% under to 25% over.
- Ranks: rivals are open from the start, like the packs. Ranks open `--history`, `--no-mercy` and two
  themes; the others bring a joke. Readings from before milestone 8 earn no XP.
- The profile does not store Dr. Clot's wins or margin: both are worked out from `rival.tsv`, so they
  cannot disagree. It stores the best BPM at 95% and at 97% accuracy, which Surgeon and Vampire need.
- Beating any rival gives the 25%, except in a replay. Personal bests need ten right words.
- The ECG and the heart follow the speed of the last three seconds; the BPM, the colours and the verdict
  follow the whole run. Beats grow with speed and each differs from the last.
- Names and small labels lean towards the text colour in a crisis: red on crimson was hard to read.

## Missing or awkward in Blood and Batatui
- Batatui does not check on 0.0.26 as a dependency, because its demo `main` provides
  `std.sys.Host`. The vendored copy drops that one function (see `vendor/batatui/VENDORED`).
- Batatui has no 256-colour or NO_COLOR fallback that we found, so `theme` does it.
- Benchmarks cannot use services such as the clock, so `draw` is given the time and BPM.
- Blood has no documented way to embed a file (`@include_bytes` appears in the compiler, but we
  could not get it to parse), hence the script above.
- A terminal set to send ^H for plain Backspace would erase whole words: that is what Ctrl+Backspace
  sends elsewhere.
- A kill signal (SIGTERM) skips our cleanup, so the terminal would need `reset`, and may
  keep the tinted background.

## Next
The main version is done. Waiting for the go-ahead: `--images`, `--daily`, then milestones 9 to 11 in the
spec.
