import re

pattern = r"cat"
text = "The cat sat on the mat."

matches = re.findall(pattern, text)
print(matches)

#Task 2.1
pattern = r"at"
text = "The cat sat on the mat."

matches = re.findall(pattern, text)
print(matches)