# Lesson 4, Part 1

Group rules:
- Floor division rounds down, toward negative infinity.
- Modulo gives the remainder, which is 0 when the division is exact.
- Mixing an int with a float gives a float.
- A negative or fractional exponent gives a float.

Trace and repair:
- print(note + total) raises TypeError: str on the left, int on the right.
- print("-" * 2.5) raises TypeError: str on the left, float on the right.
- The last line prints 7 1, because laps *= 2 + 1 makes laps 36.
- Running the original only confirms the first error, since the program stops there.
