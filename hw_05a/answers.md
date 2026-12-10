# Lesson 5, Part 1

Trace (conditions checked in order, then the branch):
- Mia, 60, n: name check, height >= 54. FULL.
- Leo, 45, n: name check, >= 54, >= 42, has_adult. WAIT.
- Sam, 38, y: name check, >= 54, >= 42, else. TOO SHORT.
- Empty name: only the name check. NO NAME. The height is never checked because the first condition is True and the chain stops.

Bugs:
1. Separate if statements, so the last True one wins. Use elif.
2. The lower threshold is tested first. Test 30 before 10.
3. No else, so letter is never created for a low score.
4. The else belongs to the outer if. Each if needs its own else.
