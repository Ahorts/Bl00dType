"""Plays the program in a real terminal: a first visit, a whole test with music, and a boss's card.
Usage: python tools/smoke.py PROGRAM [FOLDER], to keep what the screens showed in FOLDER. On Windows it needs pywinpty."""
import codecs, glob, json, os, re, shutil, signal, subprocess, sys, tempfile, time

program, keep = os.path.abspath(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None
is_windows = os.name == "nt"
# A Mac's own temporary folders have names too long to put a socket in.
home = tempfile.mkdtemp(dir=None if is_windows else "/tmp")
data, config = (home + "/bl00dtype",) * 2 if is_windows else (home + "/.local/share/bl00dtype", home + "/.config/bl00dtype")
env = {**os.environ, "HOME": home, "LOCALAPPDATA": home, "TERM": "xterm-256color", "COLORTERM": "truecolor", "LANG": "en_US.UTF-8"}
for name in ("NO_COLOR", "XDG_DATA_HOME", "XDG_CONFIG_HOME", "SSH_CONNECTION"): env.pop(name, None)

class Terminal:
    def __init__(self, *options, rows=24, cols=80):
        self.raw = self.seen = ""
        self.decode = codecs.getincrementaldecoder("utf-8")("replace").decode
        self.log, self.start, self.size = [], time.time(), (rows, cols)
        if is_windows:
            import queue, threading
            from winpty import PtyProcess
            self.child = PtyProcess.spawn([program, *options], env=env, dimensions=(rows, cols))
            self.chunks = queue.Queue()
            def pump():
                try:
                    while True: self.chunks.put(self.child.read(65536))
                except EOFError: pass
            threading.Thread(target=pump, daemon=True).start()
        else:
            import fcntl, pty, struct, termios
            self.ours, theirs = pty.openpty()
            fcntl.ioctl(theirs, termios.TIOCSWINSZ, struct.pack("HHHH", rows, cols, 0, 0))
            self.child = subprocess.Popen([program, *options], stdin=theirs, stdout=theirs, stderr=theirs, env=env, start_new_session=True)

    def read(self, seconds=0.1):
        if is_windows:
            import queue
            text = ""
            try:
                text = self.chunks.get(timeout=seconds)
                while True: text += self.chunks.get_nowait()
            except queue.Empty: pass
        else:
            import select
            text = self.decode(os.read(self.ours, 65536)) if select.select([self.ours], [], [], seconds)[0] else ""
        if text: self.log.append((round(time.time() - self.start, 2), text))
        self.raw += text
        # Without the colours, which can change in the middle of a word.
        self.seen = re.sub(r"\x1b\[[\d;]*m", "", self.raw)

    def write(self, text): self.child.write(text) if is_windows else os.write(self.ours, text.encode())

    def exit_code(self):
        if is_windows: return None if self.child.isalive() else self.child.exitstatus
        return self.child.poll()

    def wait_for(self, what, done, seconds=20):
        end = time.time() + seconds
        while time.time() < end:
            self.read()
            if done(): print("ok:", what, flush=True); return
        sys.exit(f"never happened: {what}\nThe last of the screen:\n{re.sub(chr(27) + '[^a-zA-Z]*[a-zA-Z]', ' ', self.seen)[-1500:]}")

    def watch(self, seconds):
        end = time.time() + seconds
        while time.time() < end: self.read(0.02)

    def save(self, name):
        if keep:
            os.makedirs(keep, exist_ok=True)
            with open(f"{keep}/{name}.json", "w", encoding="utf-8") as out: json.dump({"size": self.size, "log": self.log}, out)

def check(what, is_so):
    if not is_so: sys.exit(f"wrong: {what}")
    print("ok:", what, flush=True)

# 1. The first visit. Calm keeps the scenery still, so text arrives in one piece. The ECG still moves.
t = Terminal("--calm")
t.wait_for("the name", lambda: "whatever you answer to" in t.seen)
t.write("Ama\r")
# Letters that match the screen before are not sent again, so wait for a line drawn over empty rows.
t.wait_for("the story", lambda: "sixteen patients" in t.seen)
t.write("\r")
t.wait_for("the guide", lambda: "Backspace mends" in t.seen or "flatline" in t.seen)
t.write("\r")
t.wait_for("the question", lambda: "bloodbath" in t.seen or "home row" in t.seen)
t.write("\r")
t.wait_for("the menu", lambda: "Take your pulse" in t.seen)
t.write("\r")
t.wait_for("the live screen", lambda: "Start typing" in t.seen)
t.write("a")
t.wait_for("a key is typed", lambda: "Bradycardia" in t.seen or "blood pressure" in t.seen or "Normal" in t.seen)
t.write("\x1b")
t.wait_for("Esc asks first", lambda: "Stop this test?" in t.seen)
# The picture must keep moving with no keys down.
before = len(t.seen)
t.wait_for("the heart beats on its own", lambda: len(t.seen) > before + 500)
before = len(t.seen)
t.write("y")
t.wait_for("back at the menu", lambda: "Take your pulse" in t.seen[before:])
t.write("q")
t.wait_for("leaving asks too", lambda: "Discharge yourself against" in t.seen)
t.write("y")
t.wait_for("it leaves cleanly", lambda: t.exit_code() == 0)
t.save("first-visit")

# 2. A whole test, with everything on, from a pack of our own so that we know what to type.
words = "the nurse on nights has a small lamp and a large mug and she is not to be asked about either of them before six in the morning by anybody who would like to keep both of their legs and most of their good name"
os.makedirs(data + "/packs", exist_ok=True); os.makedirs(config, exist_ok=True)
with open(data + "/packs/check.pack", "w") as out: out.write(f"@pack Check\n@difficulty 1\n\n{words}\n")
with open(config + "/config", "w") as out: out.write("effects=full\nmusic=on\nfollow=on\nname=Ama\n")
real, player_log = shutil.which("mpv"), home + "/mpv.log"
if real and not is_windows:
    # The real player, but silent, and it writes down what it is told.
    os.makedirs(home + "/bin")
    with open(home + "/bin/mpv", "w") as out: out.write(f'#!/bin/sh\nexec "{real}" --ao=null --msg-level=all=debug --log-file="{player_log}" "$@"\n')
    os.chmod(home + "/bin/mpv", 0o755)
    env["PATH"] = home + "/bin:" + env["PATH"]
t = Terminal("--pack", "check", rows=32, cols=110)
if is_windows:
    # It is Windows itself that plays, through PowerShell. Without a sound card it gives up at once, so look early.
    t.wait_for("a player is started", lambda: "powershell.exe" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq powershell.exe"], capture_output=True, text=True).stdout, 10)
t.watch(3)
for i, letter in enumerate(words):
    t.write(letter)
    t.watch(0.06)
    if i == 150 and real and not is_windows:
        told = open(player_log, errors="replace").read()
        check("the band is told to change", len(re.findall("af-command", told)) > 10)
        check("the band understands", not re.search("error running command|Error when evaluating|Missing '\\)'", told, re.I))
        # Losing the player must not take the program with it.
        subprocess.run(["pkill", "-9", "-f", f"log-file={player_log}"])
history = data + "/history.tsv"
t.wait_for("the result is saved", lambda: os.path.exists(history) and "\t" in open(history).read())
row = open(history).read().split("\n")[-2].split("\t")
print("   ", row)
check("every letter counted", row[2].startswith("check/") and row[5] == "100" and int(row[4]) > 20)
check("a blood type came back", os.path.exists(data + "/bloodwork.tsv"))
t.watch(3)
t.save("whole-test")
fonts = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout.lower() if shutil.which("fc-list") else ""
if not re.search("nerd| nf|awesome", fonts): check("no icons without a font for them", not re.search("[\ue000-\uf8ff]", t.raw))
if is_windows:
    tunes = glob.glob(data + "/music/*.wav")
    check("a tune was made", bool(tunes))
    ready = subprocess.run(["powershell", "-NoProfile", "-Command", f"$p = New-Object Media.SoundPlayer '{tunes[0]}'; $p.Load(); $p.IsLoadCompleted"], capture_output=True, text=True)
    check("Windows can read the tune", "True" in ready.stdout)
    begun = time.time()
    alone = subprocess.run(["powershell", "-NoProfile", "-Command", f"(New-Object Media.SoundPlayer '{tunes[0]}').PlaySync(); (Get-CimInstance Win32_SoundDevice | Measure-Object).Count"], capture_output=True, text=True)
    print(f"    played alone for {time.time() - begun:.1f} s; sound cards: {alone.stdout.strip()} {alone.stderr.strip()[:200]}")
t.write("\x03")
t.wait_for("Ctrl-C leaves at once", lambda: t.exit_code() is not None)

# 3. A boss's card, with their film in letters.
t = Terminal("boss", "nick", rows=32, cols=110)
t.watch(8)
check("a boss's card stays up", t.exit_code() is None and len(t.seen) > 5000)
t.save("boss")
t.write("\x03")
t.wait_for("and leaves", lambda: t.exit_code() is not None)
