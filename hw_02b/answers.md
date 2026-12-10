# Lesson 2, Part 2

errors_practice.py is the working copy. Two plain print() lines were added to it, because the break that removes quotes needs a one-word string and a several-word string.

| Break | Error | Line | Prompt appeared? | Problem |
|---|---|---|---|---|
| 1 | SyntaxError | 9 | No | The parenthesis was never closed. |
| 2 | NameError | 9 | Yes | The f-string used a name that was never assigned. |
| 3, one word | NameError | 7 | Yes | Python read the word as a variable name. |
| 3, several words | SyntaxError | 8 | No | The words are not valid Python. |
| 4 | IndentationError | 10 | No | The line was indented with no block to belong to. |
