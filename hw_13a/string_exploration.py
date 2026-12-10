# String method exploration. Prediction, then result.
# 1. strip()      predicted "THE long WINTER"    got 'THE long WINTER'
# 2. lower()      predicted "the long winter"    got 'the long winter'
# 3. title()      predicted "Mira Holt"          got 'Mira Holt'
# 4. upper()      predicted "FICTION"            got 'FICTION'
# 5. replace()    predicted "non-fiction"        got 'non-fiction'
# 6. split()      predicted ['mira', 'holt']     got ['mira', 'holt']
# 7. join()       predicted "THE long WINTER"    got 'THE long WINTER'
# 8. strip() with the result not caught, then print(book["title"]):
#    the title still has its spaces, because strings never change in place.
