import re

text = "apple,banana,orange,grape"
pattern = r","

split_result = re.split(pattern, text)
print(type(split_result))
print("Split result:", split_result)
