<p align="center"><img src="docs/art/cover.webp" alt="BL00DTYPE, dripping, over a line-up of its bosses and a running heart monitor" width="100%"></p>

<h3 align="center">The typing test that takes your pulse, and does not like what it finds.</h3>

<p align="center"><a href="https://github.com/Ahorts/Bl00dType/actions/workflows/build.yml"><img src="https://github.com/Ahorts/Bl00dType/actions/workflows/build.yml/badge.svg" alt="Build status"></a> <img src="docs/art/badge-pulse.svg" alt="pulse: rising"> <img src="docs/art/badge-verdict.svg" alt="side effects: several"> <img src="docs/art/badge-doctor.svg" alt="approved by: 0 doctors"> <img src="docs/art/badge-bosses.svg" alt="bosses: 16, all rude"> <img src="docs/art/badge-bpm.svg" alt="BPM is just WPM, but worse"> <img src="docs/art/badge-blood.svg" alt="written in: Blood"></p>

<p align="center"><a href="#get-admitted">Get admitted</a> · <a href="#meet-the-staff">Meet the staff</a> · <a href="#treatments">Treatments</a> · <a href="docs/MANUAL.md">Manual</a></p>

You type. Bl00dType reads your speed as a heart rate, in your terminal, and gives you a diagnosis. Go faster and the screen
goes red, the monitor climbs, the borders shake, and somebody in the building starts walking towards you.

<p align="center"><img src="docs/art/typing.webp" alt="A typing test speeding up from a calm dark screen to a red one marked CRISIS, ending on a results card" width="88%"></p>

> **Hypertensive crisis.** Call an ambulance. For the keyboard.


<p align="center"><img src="docs/art/pulse.svg" alt="" width="100%"></p>

## A message from our sponsor

<p align="center"><a href="docs/advert.mp4"><img src="docs/art/advert.webp" alt="Play the advert, 71 seconds, with sound" width="80%"></a></p>


<p align="center"><img src="docs/art/pulse.svg" alt="" width="100%"></p>

## Meet the staff

Sixteen bosses, from 50 to 200 BPM. Each has their own passage, their own dark little theme tune, a trick that will annoy you
and a weak spot. They see patients strictly in order. Beat one, get close to the speed of the next, and that one comes
looking for *you*.

<p align="center"><img src="docs/art/cast.webp" alt="Portraits of all sixteen bosses with their speeds, from Snick at 50 BPM to O Negative at 200 BPM" width="88%"></p>

They also each have a film, because of course they do.

<table>
<tr><td width="50%" valign="top"><img src="docs/art/film-donor.webp" alt="O Negative: Uses five other bosses against you. In order." width="100%"><br><b>O Negative</b><br>Uses five other bosses against you. In order.</td><td width="50%" valign="top"><img src="docs/art/film-nosferatype.webp" alt="Nosferatype: Turns the lights off while you are reading." width="100%"><br><b>Nosferatype</b><br>Turns the lights off while you are reading.</td></tr>
<tr><td width="50%" valign="top"><img src="docs/art/film-nick.webp" alt="Snick: A paper cut. You will feel it in a second." width="100%"><br><b>Snick</b><br>A paper cut. You will feel it in a second.</td><td width="50%" valign="top"><img src="docs/art/film-bypass.webp" alt="Skipocrates: Skips words. Calls it medicine." width="100%"><br><b>Skipocrates</b><br>Skips words. Calls it medicine.</td></tr>
<tr><td width="50%" valign="top"><img src="docs/art/film-aorta.webp" alt="Aortaxerxes: Has never made a typing mistake. Mentions it." width="100%"><br><b>Aortaxerxes</b><br>Has never made a typing mistake. Mentions it.</td><td width="50%" valign="top"><img src="docs/art/film-rat.webp" alt="Ratsputin: Copies you, then does it better." width="100%"><br><b>Ratsputin</b><br>Copies you, then does it better.</td></tr>
</table>

### What it looks like when it goes well

<p align="center"><img src="docs/art/boss.webp" alt="A fight against O Negative at over 200 BPM, with the words fading to black halfway" width="94%"></p>

### What patients are told

> *"I have given blood to everyone in this building. You, I would have to think about."*
> **O Negative**

> *"They poisoned me, shot me and drowned me, and I still did not type like that."*
> **Ratsputin**

> *"You look pale, love. You type pale, too."*
> **Mother of All Globins**


<p align="center"><img src="docs/art/pulse.svg" alt="" width="100%"></p>

## Treatments

| | |
|---|---|
| 🩸 **Take your pulse** | Strange little hospital stories, or plain random words by time or length, with numbers and punctuation if you deserve them. |
| 🛏️ **Race a hospital bed** | Five beds. One working lift. Your opponents include Tachy Cardigan, Drip van Winkle and Plodysseus. |
| 🧛 **Race a rival** | Dr. Clot, Embolthazar and Intravina learn from every race. Win and they push harder. |
| 🧪 **Get your blood tested** | Every run gives you one of eight types, from *Universal Donor* to *Backspace Negative*. Each is a person, with a file, and a last page you have to earn. |
| 🎓 **Learn the keys** | Eighteen short lessons for people who look down. No judgement. Some judgement. |
| 🧤 **Bloody hands** | One wrong letter and it is over. For people who find joy suspicious. |
| 🦇 **Climb the ranks** | Start as Anaemic. End as Dracula. There is a story, and you are in it. |

<p align="center"><img src="docs/art/race.webp" alt="Five hospital beds racing for one lift while the player types" width="88%"></p>

It has a full soundtrack of its own, light and dark themes, Nerd Font, Unicode and pure ASCII looks, and moving portraits in
kitty and Ghostty. Other terminals get the whole cast, films included, in text and blocks. Everything stays on your computer.


<p align="center"><img src="docs/art/pulse.svg" alt="" width="100%"></p>

## Get admitted

**Ready-made programs** for Linux, Windows and Apple Silicon Macs will be on the
[releases page](https://github.com/Ahorts/Bl00dType/releases) with the first release. Nothing else to install.

**From source**, with [Blood](https://blood-lang.org) 0.0.26 and Clang 16 or later:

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


<p align="center"><img src="docs/art/pulse.svg" alt="" width="100%"></p>

## Side effects

**Common:** sitting up straight, blaming the keyboard. **Uncommon:** hearing your own pulse, hearing somebody else's.
**Rare:** no key for eight seconds, after which you flatline. Press any key to be resuscitated.
**Very rare:** vampirism, from 25,000 XP.

Do not take Bl00dType if you are allergic to semicolons.

<details>
<summary><b>Ingredients and credits</b></summary>

<br>

Drawn with [Batatui](https://github.com/orhun/batatui), a copy of which is in `vendor/batatui` with its
licence. The `classics` and `waiting-room` packs are from public-domain books, credited in the packs.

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

<p align="right"><i>Dr. B. Lood (not a doctor)</i><br>Assisted with Claude.</p>
