def clean_guests(line):
    names = []
    for slot in line.split(";"):
        name = " ".join(slot.replace("-", " ").split()).title()
        if name:
            names.append(name)
    return names


def format_guests(names):
    return ", ".join(names)


tests = ["  ana   RIOS ;;bo-CHEN; ", " ; ;; ", "MAYA lee;  tom   o'neil", "jo-ann  PARK;;;"]
for line in tests:
    guests = clean_guests(line)
    print(guests)
    print(repr(format_guests(guests)))
