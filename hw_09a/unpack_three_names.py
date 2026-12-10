def split_distance(meters):
    return meters // 1000, meters % 1000


first, second, third = split_distance(5300)
