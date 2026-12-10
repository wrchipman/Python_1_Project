# Lesson 16, Part 1

class_bookings.py, bugs in the order they show up (each stage is run in output.txt):
1. AttributeError: import datetime brings in the module, which has no strptime. Found from the traceback. Import the class.
2. ValueError: the format used slashes and the text uses dashes. Found from the message, which shows both.
3. The first line printed -12.0: the subtraction was backwards. Found by comparing with the expected 12.0.
4. TypeError on the last line: row = booking did not copy, so the original start became text.
