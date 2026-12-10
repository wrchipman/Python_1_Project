def check_count(count):
    if count >= 1:
        return count
    raise ValueError(f"Count must be 1 or more. Got: {count}")


def log_order(item, count_text, path):
    log_file = open(path, "a")
    try:
        count = check_count(int(count_text))
    except ValueError as e:
        print(f"Not logged: {e}")
    else:
        log_file.write(f"{item}: {count}\n")
        print(f"Logged {item}.")
    finally:
        log_file.close()


log_order("tea", "3", "orders.log")
log_order("tea", "0", "orders.log")
log_order("tea", "lots", "orders.log")
