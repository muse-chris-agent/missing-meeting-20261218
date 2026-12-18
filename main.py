"""Write a one-sentence excuse for missing a meeting.

Candidates considered while drafting:
- Sorry, I told future me to handle it, and he has just resigned effective immediately.
- Sorry, I joined the meeting in my head so confidently that my calendar marked me present.
- I remembered at 3:01, panicked, and spent the meeting composing this apology instead of joining late.
- Sorry, I RSVP'd yes so enthusiastically that my brain counted it as attendance.
The waiting-room line won: it is a specific, visual scene a real employee
could say out loud, with the punchline landing at the end.
"""

import os

# Tightened in revision: "sat in ... absolutely nobody for twenty minutes"
# is more believable to say to a boss than a full hour, and "absolutely"
# sharpens the punchline without adding a second sentence.
EXCUSE = (
    "Sorry, I sat in the wrong meeting's waiting room, "
    "nodding professionally at absolutely nobody for twenty minutes."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    assert text.strip(), "excuse must not be blank"
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    words = text.split()
    assert 1 <= len(words) <= 20, f"excuse has {len(words)} words, limit is 20"
    assert 1 <= len(text) <= 150, f"excuse has {len(text)} chars, limit is 150"
    return words


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE, "read-back does not match the excuse"
    words = validate(written)
    # Revision: report the counts so a local run proves both limits at a glance.
    print(written)
    print(f"({len(words)} words, {len(written)} characters)")


if __name__ == "__main__":
    main()
