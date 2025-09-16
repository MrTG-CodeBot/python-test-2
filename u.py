#retrieves the letter 'oo' using re module
import re
with open('s.py', 'r') as file:
    for line in file:
        if re.search('oo', line):
            print(line, end='')