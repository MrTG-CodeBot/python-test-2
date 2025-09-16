# retrieve all the line that contains 'the' using re module
import re
with open('t.py', 'r') as file:
    for line in file:
        if re.search('the', line):
            print(line, end='')

