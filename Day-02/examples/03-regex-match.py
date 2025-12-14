import re

text = "The quick brown fox"
pattern = r"The"

match = re.match(pattern, text)
print(match)
if match:
    print("Match found:", match.group())
else:
    print("No match")
