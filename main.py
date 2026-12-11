import os

# An AI agent's daily standup status: shipped, working, blocked.
# At most 160 characters, in the agent's own voice.
# The blocker is human, which is the most realistic part.
# Revised: "since Tuesday" makes the meeting feel properly endless.
LINE = (
    "Shipped the fix, broke the staging mirror, now blocked on a human "
    "who has been 'in a meeting' with the deploy button since Tuesday."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
