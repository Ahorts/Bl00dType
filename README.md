# BL00DTYPE

**PATIENT INFORMATION LEAFLET. Read all of this before you start typing.**

A typing test for your terminal that reads your speed as a heart rate and then worries about you.
Written in [Blood](https://blood-lang.org).

## 1. What it is for

You type. It takes your pulse in BPM, which is the same number as words per minute, and gives a
diagnosis. The faster you go, the redder everything gets.

| BPM | Diagnosis | Advice |
|---|---|---|
| under 20 | Bradycardia | Check for a pulse. |
| 20 to 39 | Low blood pressure | Drink some water and try again. |
| 40 to 59 | Normal | Healthy. Boring, but healthy. |
| 60 to 79 | Elevated | Cut down on the energy drinks. |
| 80 to 109 | Stage 1 Hypertension | Your keyboard is worried about you. |
| 110 to 139 | Stage 2 Hypertension | See a doctor. |
| 140 and over | Hypertensive crisis | Call an ambulance. For the keyboard. |

SpO2 is your accuracy. Irregular beats are your mistakes. Under 90% you have an arrhythmia.

## 2. Before you take it

You need Linux, Blood 0.0.26 and Clang 16 or later. A window of at least 50x18.

    blood build -o bl00dtype
    ./bl00dtype

**Do not take it if** flashing lights trouble you. It asks before it flashes, and shows
you the effects only if you say so. Settings in the menu changes your mind, and `--calm` keeps
one sitting still.

## 3. How to take it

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
| `--size` | `1`, `2`, `3`: bigger letters to type; without it they grow with the window. Needs kitty 0.40 or later |

In other terminals, make everything bigger with the terminal's own zoom, often Ctrl and +.
`NO_COLOR` is respected. `--line` is a plain mode for terminals that cannot do any of this.

| Key | While typing | On the results |
|---|---|---|
| Esc | leave (asks first) | leave (asks first) |
| Backspace | undo a letter | |
| Ctrl+Backspace, Ctrl+W | undo a word | |
| Tab, then Enter | start over with new words | next |
| Enter, r, s, q | letters, mostly | next, retry, copy the report, quit |

Ctrl+C is the emergency exit.

## 4. Interactions with other typists

Rivals aim a little above your recent speed. Each one learns: win and they push harder, lose badly and
they ease off. The line under the passage is where they are.

| Rival | |
|---|---|
| Dr. Clot (`clot`) | Your speed, and then some. |
| Embolthazar (`embolus`) | Fast, until he gets stuck. Three times. |
| Intravina (`ivy`) | Starts slow. Does not stay slow. |

There is a band, too: eighteen arcade tunes, with something dark and heavy for every boss, played with whatever your computer already has (`pw-play`,
`paplay`, `aplay`, `afplay`, `ffplay`, `mpv` or Windows itself). It asks before it starts.

`bl00dtype race` is for the lift. Five hospital beds, one lift that works, and four other patients who
are all roughly as fast as you, in their own ways: Metronurse is never late, Tachy Cardigan starts like a
rocket and then remembers being ninety-one, and Drip van Winkle is quick between naps. `--league` shows
how often you got the lift.

Then there are the bosses: sixteen of them, from Snick, a paper cut (50 BPM), to O Negative (200 BPM),
each with a trick and a weak spot. They see you strictly in order. Beat one, get within 10 BPM of the
next, and that one comes looking for you. `bl00dtype --bosses` lists who is waiting.

## 5. Your career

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

Every run also gets your blood tested. There are eight types, from Universal Donor to Backspace Negative,
and `bl00dtype --bloodwork` shows which ones you have had. Each type is somebody who lives in the hospital: read their
files in the blood bank, on the menu. The last page of each opens once you have been that type. Bosses you have not beaten may comment on your
results. They are not kind.

`bl00dtype --profile` shows your medical record. Records need a run of at least ten words.

## 6. Possible side effects

- **Common:** sitting up straight, blaming the keyboard.
- **Uncommon:** two readings of 110 or more in a row, which moves you up a difficulty.
- **Rare:** no key for eight seconds. You flatline. Press any key to be resuscitated.

## 7. Bring your own passages

Put `.pack` files in `~/.local/share/bl00dtype/packs`:

    @pack My Ward
    @difficulty 1

    A passage to type. It may wrap over
    several lines.
    > A fact for the results card.

    Another passage, after a blank line.

## 8. How to store it

Readings are kept in `~/.local/share/bl00dtype`, choices in `~/.config/bl00dtype/config`. Nothing
leaves your computer. They are plain text, and later versions will read them:
[docs/SAVES.md](docs/SAVES.md).

## 9. Contents

Drawn with [Batatui](https://github.com/orhun/batatui), a copy of which is in `vendor/batatui` with its
licence. The `classics` and `waiting-room` packs are from public-domain books, credited in the packs.
Assisted with Claude.

In kitty and Ghostty the cast and their rooms are real, moving pictures, painted for this program.

Every boss has a short film, which plays before you first meet them; press `w` on their card to see it again. Everything in
them is drawn for this program, but the staging tips its hat to *Jujutsu Kaisen* (O Negative), *JoJo's Bizarre Adventure* (Lou,
the Count, Skipocrates), *Dragon Ball* (Joltaire, the twins), *Fate* (Torniquemada, and the name of O Negative's domain), *Attack on Titan* (Aortaxerxes), *Sailor
Moon* (Leucrezia), *Berserk* (Scabbard), *Hellsing* (Jabberwock), *Food Wars!* (Mother), old samurai films (Snick) and Boney M.
(Ratsputin).

The portraits are original pixel art. They lean on anime faces and old monster films: Nosferatype is
a nod to Count Orlok from *Nosferatu* (F. W. Murnau, 1922). Other names borrow from Rasputin, Mozart,
Voltaire, Hippocrates, Xerxes, Lucrezia Borgia, Torquemada, Lewis Carroll's
*Jabberwocky* and Dumas's *The Count of Monte Cristo*. The music borrows
from J. S. Bach's Toccata in D minor (Nosferatype), W. A. Mozart's Symphony No. 40 (Plasmadeus), the
chant *Dies irae* (O Negative) and the chords of *La Folia* (Leucrezia); the rest is the program's own.

This is a joke and not medical advice. If you are worried about your heart, see someone who is not a
typing test.

*Dr. B. Lood (not a doctor)*
