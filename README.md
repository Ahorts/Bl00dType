<p align="center"><img src="docs/art/cover.webp" alt="BL00DTYPE, dripping, over a running heart monitor, while the hospital loudspeaker types out announcements" width="100%"></p>

<h3 align="center">The typing test that takes your pulse, and does not like what it finds.</h3>

<p align="center"><a href="https://blood-lang.org"><img src="docs/art/badge-blood.svg" alt="written in Blood"></a></p>

<p align="center"><a href="#get-admitted">Get admitted</a> · <a href="#requirements">Requirements</a> · <a href="#treatments">Treatments</a> · <a href="#the-band">The band</a> · <a href="#trailer">Trailer</a> · <a href="docs/MANUAL.md">Manual</a></p>

Bl00dType is a terminal typing game written in [Blood](https://blood-lang.org). It shows your typing speed as a heart rate,
gives you a diagnosis, and has sixteen bosses who would like a word.

<p align="center"><img src="docs/art/typing.webp" alt="A typing test speeding up from a calm screen to one marked CRISIS, ending on a results card"></p>

| BPM | Diagnosis | In plain words |
|---:|---|---|
| under 20 | Bradycardia | Are you still there? |
| 20 to 39 | Low blood pressure | A bit slow. You will warm up. |
| 40 to 59 | Normal | About average. |
| 60 to 79 | Elevated | Faster than most people. |
| 80 to 109 | Stage 1 hypertension | Properly quick. |
| 110 to 139 | Stage 2 hypertension | You own more than one keyboard. |
| 140 and up | Hypertensive crisis | Call an ambulance. For the keyboard. |

BPM is the same number as words per minute.

<a name="trailer"></a>
<h2><img src="docs/art/head-trailer.svg" alt="Now bleeding: the trailer" width="100%"></h2>

https://github.com/user-attachments/assets/583ee2f5-0e55-417f-b0fb-148237f37bd4

<a name="treatments"></a>
<h2><img src="docs/art/head-treatments.svg" alt="Treatments" width="100%"></h2>

| | |
|---|---|
| **Take your pulse** | Strange little hospital stories, or plain random words. Add numbers and punctuation if you like. |
| **Fight the bosses** | Sixteen of them, from 50 to 200 BPM, strictly in order. Get close to the speed of the next one and they come looking for *you*. |
| **Race a hospital bed** | Five beds, one working lift. Your opponents include Tachy Cardigan, Drip van Winkle and Plodysseus. |
| **Race a rival** | Dr. Clot, Embolthazar and Intravina learn from every race. Win and they push harder. Lose badly and they go easy on you. |
| **Get your blood tested** | Every run gives you one of eight types, from *Universal Donor* to *Backspace Negative*. Each is a person with a file. One of them is still on her way to work. |
| **Learn the keys** | Eighteen short lessons for people who look down. No judgement. Some judgement. |
| **Bloody hands** | One wrong letter and it is over. |
| **Climb the ranks** | Start as Anaemic. End as Dracula. |

<p align="center"><img src="docs/art/race.webp" alt="Five hospital beds racing for one lift while the player types"></p>

<a name="the-band"></a>
<h2><img src="docs/art/head-band.svg" alt="The band" width="100%"></h2>

The hospital has a house band, and it only plays in the dark. There are 29 tunes, made by the game itself as it runs:
heavy guitar, drums, organ, strings and one bell that never means anything good.

- **The band can follow you.** Turn it on in Settings, and the song builds with your speed, from a lone heartbeat to the
  whole band at full tilt. Every step up gets a drum roll. Mistakes sound like you fell in a bucket.
- **Every boss has a theme.** Open their card to hear it before you are brave enough to fight them.
- **Typing and racing** draw a different tune each time, so you never get the same one twice in a row.
- **You run the mixing desk.** Set the volume, or send any instrument home, in Settings.

It also comes in light and dark, in Nerd Font, Unicode or pure ASCII, with moving portraits in kitty and Ghostty. Other
terminals get the whole cast, films included, in text and blocks.

<a name="requirements"></a>
<h2><img src="docs/art/head-requirements.svg" alt="What to bring: requirements" width="100%"></h2>

| | |
|---|---|
| **To play** | Linux, Windows or an Apple Silicon Mac, and a terminal window of at least 50 by 18. |
| **For pictures and films** | A terminal that can show images: [kitty](https://sw.kovidgoyal.net/kitty/) or [Ghostty](https://ghostty.org). Others get text and blocks. |
| **For text that grows with the window** | A terminal that can draw bigger text, such as kitty 0.40 or later. |
| **For the icons** | A [Nerd Font](https://www.nerdfonts.com). Without one you get plain symbols. |
| **For music** | Nothing on Windows or Mac. On Linux, any common player, and most desktops have one. |
| **For the band to follow you** | [`mpv`](https://mpv.io), on Linux or Mac. Without it, everybody plays all the time. |

<a name="get-admitted"></a>
<h2><img src="docs/art/head-admitted.svg" alt="Get admitted" width="100%"></h2>

Find the binary for your OS on the [releases page](https://github.com/Ahorts/Bl00dType/releases). There is a full
version, and a 2 MB one without the pictures.

Or build it from source, with [Blood](https://blood-lang.org) 0.0.26 and Clang 16 or later:

```sh
git clone https://github.com/Ahorts/Bl00dType.git && cd Bl00dType
blood build -o bl00dtype
./bl00dtype
```

```sh
bl00dtype                 # the front desk
bl00dtype --time 30       # a quick jab
bl00dtype race            # five beds, one lift
bl00dtype vs              # Dr. Clot will see you now
bl00dtype boss            # you asked for this
```

Everything else, including how to add your own passages, is in the [manual](docs/MANUAL.md).

> [!WARNING]
> Bl00dType flashes, pulses and trembles. It asks before it does any of that, and `--calm` or Settings turns it all off.

<details>
<summary><b>Ingredients and credits</b></summary>

<br>

Drawn with [Batatui](https://github.com/orhun/batatui), a copy of which is in `vendor/batatui` with its
licence. The `classics` and `waiting-room` packs are from public-domain books, credited in the packs.

The people are built on [MakeHuman](http://www.makehumancommunity.org)'s public-domain (CC0) body, then dressed, posed and inked by
the scripts in `tools/paint`.

Everything in the films is drawn for this program, but the staging tips its hat to *Jujutsu Kaisen* (O Negative), *JoJo's Bizarre Adventure* (Lou,
the Count, Skipocrates), *Dragon Ball* (Joltaire, the twins), *Fate* (Torniquemada, and the name of O Negative's domain), *Attack on Titan* (Aortaxerxes), *Sailor
Moon* (Leucrezia), *Berserk* (Scabbard), *Hellsing* (Jabberwock), *Food Wars!* (Mother), old samurai films (Snick) and Boney M.
(Ratsputin).

The portraits are original too. They lean on anime faces and old monster films: Nosferatype is
a nod to Count Orlok from *Nosferatu* (F. W. Murnau, 1922). Other names borrow from Rasputin, Mozart,
Voltaire, Hippocrates, Xerxes, Lucrezia Borgia, Torquemada, Lewis Carroll's
*Jabberwocky* and Dumas's *The Count of Monte Cristo*. The music borrows
from J. S. Bach's Toccata in D minor (Nosferatype), W. A. Mozart's Symphony No. 40 (Plasmadeus), the
chant *Dies irae* (O Negative) and the chords of *La Folia* (Leucrezia); the rest is the program's own.

</details>

This is a joke, and not medical advice. If you are worried about your heart, see someone who is not a typing test.

<p align="right"><i>Dr. B. Lood (not a doctor)</i><br>Assisted by Claude.</p>
