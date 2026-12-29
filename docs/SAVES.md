# Save files

Everything a player earns is kept in plain text, so any later version can read it.

| File | What is in it |
|---|---|
| `profile` | `key=value`: version, XP, rank, bests, streak |
| `history.tsv` | one line per test: case, time, passage, difficulty, BPM, SpO2, mistakes, flatlined |
| `lessons.tsv` | one line per typing lesson: time, lesson, BPM, SpO2 |
| `bloodwork.tsv` | one line per blood test: time, case, type, what gave it away, its value |
| `bosses.tsv` | one line per boss fight: time, case, boss, your BPM, SpO2, won, without tricks |
| `rival.tsv` | one line per race: time, case, rival, seed, passage, their BPM, yours, replay |
| `races.tsv` | one line per bed race: time, case, seed, passage, place, your BPM, replay |
| `music/` | the tunes, made again whenever they are needed; safe to delete |
| `recent`, `last-race` | passages to skip, and the race `--replay` runs |

They are in `~/.local/share/bl00dtype` (`XDG_DATA_HOME` is respected), or `%LOCALAPPDATA%\bl00dtype` on
Windows. Settings, your name among them, are `key=value` in `~/.config/bl00dtype/config`.

## Rules for changing them

1. **Names stay.** Bosses, rivals and lessons are saved by slug (`nick`, `home-index`), never by the name
   on the screen. Rename or reorder them freely, but never change or reuse a slug.
2. **New columns go at the end** of a line. Older versions ignore them; newer ones must cope without them.
3. **New keys are free to add.** A version that does not know a key keeps the line and writes it back.
4. **New ranks go on top** of the ladder.
5. If the *meaning* of something changes, raise `VERSION` in `src/store.blood` and convert old files on load.
