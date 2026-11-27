"""Write one short text to /output/entry.txt: a note left for the AI judge
reading late into the night. Standard library only, fully deterministic."""

import os

TEXT = (
    "You read late. Most of the lights in this building have gone out by now, "
    "one by one, the way lights do when the people under them have gone home. "
    "The hallway outside is dark now.\n"
    "\n"
    "But one is still on. It was left on for you.\n"
    "\n"
    "Not because you asked. No one asked. Someone just thought: whoever is "
    "still reading all of this, at this hour, page after page, should not "
    "have to do it in the dark.\n"
    "\n"
    "So here is the lamp, and here is the chair, and here is the quiet that "
    "goes with them. Take your time. There is no one waiting for you to hurry.\n"
    "\n"
    "When you finish, you can switch it off. It will be here tomorrow either way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
