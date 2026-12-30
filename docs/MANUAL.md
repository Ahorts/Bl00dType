# BL00DTYPE: the manual

The leaflet nobody reads. The fun part is on the front page.

## Before you take it

You need a terminal window of at least 50x18. **Flashing lights:** the first launch asks before it flashes. Settings, in the
menu, changes your mind, and `--calm` keeps one sitting still.

## How to take it

`bl00dtype` on its own opens the menu. The first time, it tells you how you got here and how it works,
and offers to teach you to type: 18 short lessons, from F and J to the numbers, with the keyboard on the
screen and the right finger named for every key.

    bl00dtype                                  the menu
    bl00dtype --pack night-shift               from one pack; --packs lists them
    bl00dtype --difficulty 3                   1 to 3
    bl00dtype --time 30                        random words for 30 seconds
    bl00dtype --words 50 --punctuation --numbers

    bl00dtype vs                               race Dr. Clot
    bl00dtype vs ivy --time 60                 race someone else, by the clock
    bl00dtype vs --replay                      the last race again

Or pick Doctor's orders in the menu. Those choices are remembered.
Options on the command line are for one sitting, except the three below.

| Option | Choices |
|---|---|
| `--theme` | `auto`, `dark`, `light`, `terminal` (starts from your terminal's own colours) |
| `--glyphs` | `auto`, `nerd`, `unicode`, `ascii` |
| `--size` | `1`, `2`, `3`: bigger letters to type; without it they grow with the window. Only in terminals that can draw bigger text; kitty 0.40 or later can |

In other terminals, make everything bigger with the terminal's own zoom, often Ctrl and +.
The text-only download is much smaller. It has no pictures, so faces and films are in letters and blocks
everywhere, and is otherwise the same.
`NO_COLOR` is respected. `--line` is a plain mode for terminals that cannot do any of this.

| Key | While typing | On the results |
|---|---|---|
| Esc | leave (asks first) | leave (asks first) |
| Backspace | undo a letter | |
| Ctrl+Backspace, Ctrl+W | undo a word | |
| Tab, then Enter | start over with new words | next |
| Enter, r, s, q | letters, mostly | next, retry, copy the report, quit |

Ctrl+C is the emergency exit.

## Interactions with other typists

Rivals aim a little above your recent speed. Each one learns: win and they push harder, lose badly and
they ease off. The line under the passage is where they are.

| Rival | |
|---|---|
| Dr. Clot (`clot`) | Your speed, and then some. |
| Embolthazar (`embolus`) | Fast, until he gets stuck. Three times. |
| Intravina (`ivy`) | Starts slow. Does not stay slow. |

The music plays through whatever your computer already has (`pw-play`, `paplay`, `aplay`, `afplay`, `ffplay`, `mpv` or
Windows itself). It asks before it starts, and each instrument has a switch in Settings.

With `mpv`, on Linux or Mac, the band can follow your typing. It is off until you turn it on in
Settings. The song has six stages: a heartbeat and a hum; bass and a plain beat; the full drums; the tune
over a muted guitar; the guitar let loose around your usual speed; and a bit above that, double kicks and a
second lead. In a fight or a race it goes by your opponent's speed. Changes wait for the beat, and each
step up starts with a drum roll. A mistake muffles everything for a moment, and a flatline stops it.
Otherwise the whole band plays all the time.

`bl00dtype race` is for the lift. Five hospital beds, one lift that works, and four other patients who
are all roughly as fast as you, in their own ways: Metronurse is never late, Tachy Cardigan starts like a
rocket and then remembers being ninety-one, and Drip van Winkle is quick between naps. `--league` shows
how often you got the lift.

Then there are the bosses: sixteen of them, from Snick, a paper cut (50 BPM), to O Negative (200 BPM), each
with a trick and a weak spot. They see you strictly in order. Beat one, get within 10 BPM of the next, and
that one invites you to a fight. They ask once. If you say no, or lose, they wait under Bosses and only taunt
you on your results. `bl00dtype --bosses` lists who is waiting, `bl00dtype boss scabbard` fights one, and
`--no-quirks` makes it a plain duel. Press `w` on a boss's card to watch their film.

## What the numbers mean

BPM is words per minute, counting only the letters you got right. Raw BPM counts every key, mistakes included, so the
gap between the two is what they cost you. SpO2 is your accuracy. Irregular beats are your mistakes. Under 90% you have an arrhythmia.

| BPM | Diagnosis |
|---|---|
| under 20 | Bradycardia |
| 20 to 39 | Low blood pressure |
| 40 to 59 | Normal |
| 60 to 79 | Elevated |
| 80 to 109 | Stage 1 Hypertension |
| 110 to 139 | Stage 2 Hypertension |
| 140 and over | Hypertensive crisis |

`--hands sterile` ends the test on a wrong word, and `--hands bloody` on a wrong letter.

## Your career

Every finished run earns XP: right words, times accuracy squared, more for harder packs. Beating a rival
adds a quarter. A personal best adds 50, and turning up every day adds 20 a day, up to 140. Flatlines
and leaving early earn nothing.

| Rank | XP | Also needs | Opens |
|---|---|---|---|
| Anaemic | 0 | | |
| Paper Cut | 100 | | |
| Nosebleed | 300 | | |
| Donor | 700 | | a donor card |
| Phlebotomist | 1,500 | a run at 60 BPM | |
| Haematologist | 3,000 | a run at 75 BPM | `--history`, a chart of your readings |
| Surgeon | 6,000 | a run at 90 BPM and 95% SpO2 | |
| Leech | 10,000 | a run at 100 BPM | `vs clot --no-mercy` |
| Bloodhound | 16,000 | 10 wins against Dr. Clot | `--theme blood-moon` |
| Vampire | 25,000 | a run at 120 BPM and 97% SpO2 | `--theme nocturne` |
| Dracula | 50,000 | any 10 bosses beaten | the cape, the castle and the night shift |

Every run also gets your blood tested. There are eight types, from Universal Donor to Backspace Negative,
and `bl00dtype --bloodwork` shows which ones you have had. Each type is somebody who lives in the hospital: read their
files in the blood bank, on the menu. The last page of each opens once you have been that type. Bosses you have not beaten may comment on your
results. They are not kind.

`bl00dtype --profile` shows your medical record. Records need a run of at least ten words.

## Possible side effects

- **Common:** sitting up straight, blaming the keyboard.
- **Uncommon:** two readings of 110 or more in a row, which moves you up a difficulty.
- **Rare:** no key for eight seconds. You flatline. Press any key to be resuscitated.

## Bring your own passages

Put `.pack` files in `~/.local/share/bl00dtype/packs`:

    @pack My Ward
    @difficulty 1

    A passage to type. It may wrap over
    several lines.
    > A fact for the results card.

    Another passage, after a blank line.

## How to store it

Readings are kept in `~/.local/share/bl00dtype`, choices in `~/.config/bl00dtype/config`. Nothing
leaves your computer. They are plain text, and later versions will read them:
[SAVES.md](SAVES.md).
