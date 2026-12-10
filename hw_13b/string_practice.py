def clean_and_summarize(raw_input):
    cleaned = " ".join(raw_input.replace("!", "").replace(".", "").lower().split()).title()
    return f"{cleaned} ({len(cleaned.split())} words)"


tests = ["  The  QUIET   hours!!  ", "a   GOOD day.", "NORTH   star!", "  one  ", "...the END!!!"]
for text in tests:
    print(f"{text!r} -> {clean_and_summarize(text)}")
