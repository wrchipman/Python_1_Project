# NameError version:
# def count_apples(picked):
#     leftover = picked - 2
# count_apples(5)
# print(leftover)
# leftover exists only while count_apples() runs.


def count_apples(picked):
    leftover = picked - 2
    return leftover


leftover = count_apples(5)
print(leftover)

# UnboundLocalError version:
# visits = 0
# def add_visit():
#     visits = visits + 1
# add_visit()
# Assigning to visits makes it local, so it is read before it has a value.


def add_visit(visits):
    return visits + 1


visits = 0
visits = add_visit(visits)
print(visits)
