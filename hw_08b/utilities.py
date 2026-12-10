def format_border(width, char):
    return char * width


def format_header(title, width):
    border = format_border(width, "=")
    return border + "\n" + title.center(width) + "\n" + border


def format_time_estimate(minutes):
    return f"{minutes} min ({round(minutes / 60, 1)} hrs)"


if __name__ == "__main__":
    print(format_border(20, "="))
    print(format_border(5, "-"))
    print(format_header("SCORES", 12))
    print(format_time_estimate(90))
    print(format_time_estimate(45))
