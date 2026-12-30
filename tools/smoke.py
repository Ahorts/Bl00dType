"""Opens the live screen in a real terminal, goes through the menu, presses a key, and leaves.
Usage: python tools/smoke.py PROGRAM. On Windows it needs pywinpty."""
import os, re, sys, tempfile, time

# Calm keeps the scenery still, so text arrives in one piece. The ECG still moves.
command = [os.path.abspath(sys.argv[1]), "--calm"]
home = tempfile.mkdtemp()
env = {**os.environ, "HOME": home, "LOCALAPPDATA": home, "TERM": "xterm-256color", "LANG": "en_US.UTF-8"}
env.pop("NO_COLOR", None)

if os.name == "nt":
    import queue, threading
    from winpty import PtyProcess
    child = PtyProcess.spawn(command, env=env, dimensions=(24, 80))
    chunks = queue.Queue()
    def pump():
        try:
            while True: chunks.put(child.read(65536))
        except EOFError: pass
    threading.Thread(target=pump, daemon=True).start()
    def read():
        try: return chunks.get(timeout=0.1)
        except queue.Empty: return ""
    write = child.write
    def exit_code(): return None if child.isalive() else child.exitstatus
else:
    import fcntl, pty, select, struct, subprocess, termios
    ours, theirs = pty.openpty()
    fcntl.ioctl(theirs, termios.TIOCSWINSZ, struct.pack("HHHH", 24, 80, 0, 0))
    process = subprocess.Popen(command, stdin=theirs, stdout=theirs, stderr=theirs, env=env, start_new_session=True)
    def read():
        return os.read(ours, 65536).decode(errors="replace") if select.select([ours], [], [], 0.1)[0] else ""
    def write(text): os.write(ours, text.encode())
    exit_code = process.poll

raw = seen = ""
def wait_for(what, done, seconds=20):
    global raw, seen
    end = time.time() + seconds
    while time.time() < end:
        # Without the colours, which can change in the middle of a word.
        raw += read()
        seen = re.sub(r"\x1b\[[\d;]*m", "", raw)
        if done(): print("ok:", what); return
    sys.exit(f"never happened: {what}\nThe last of the screen:\n{re.sub(chr(27) + '[^a-zA-Z]*[a-zA-Z]', ' ', seen)[-1500:]}")

wait_for("the name", lambda: "whatever you answer to" in seen)
write("Ama\r")
# Letters that match the screen before are not sent again, so wait for a line drawn over empty rows.
before = len(raw)
wait_for("the opening film", lambda: len(raw) > before + 20000)
write(" ")
wait_for("the story", lambda: "sixteen of them" in seen)
write("\r")
wait_for("the guide", lambda: "Backspace mends" in seen or "flatline" in seen)
write("\r")
wait_for("the question", lambda: "bloodbath" in seen or "home row" in seen)
write("\r")
wait_for("the menu", lambda: "Take your pulse" in seen)
write("\r")
wait_for("the live screen", lambda: "Start typing" in seen)
write("a")
wait_for("a key is typed", lambda: "Bradycardia" in seen or "blood pressure" in seen or "Normal" in seen)
write("\x1b")
wait_for("Esc asks first", lambda: "Stop this test?" in seen)
# The picture must keep moving with no keys down.
before = len(seen)
wait_for("the heart beats on its own", lambda: len(seen) > before + 500)
write("y")
time.sleep(1)
write("q")
wait_for("leaving asks too", lambda: "medical advice" in seen)
write("y")
wait_for("it leaves cleanly", lambda: exit_code() == 0)
