"""Write one system-prompt line that fixes coding agents.

The line targets the broken verification loop: an agent declaring a task
done without ever running a test after its last edit. It names the exact
behavior — run the test, then paste the command and its result — so it can
be pasted into a system prompt or CLAUDE.md unchanged, and it closes the
loop the agent would otherwise skip: no test run, no "done".
"""

import os

LINE = "Never say a task is done until the test you ran after your last edit passes; paste the command and its result, not your summary of it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
