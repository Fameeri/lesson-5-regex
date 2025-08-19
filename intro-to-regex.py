import re

sample_text = "I love Python programming, Python is awesome for data science."

python_match = re.search(r"Python", sample_text)

print(python_match)

if python_match:
    print(f"Found: {python_match.group()}")
    print(f"Start Position: {python_match.start()}")
    print(f"End Position: {python_match.end()}")
else:
    print("No match found...")

java_match = re.search(r"Java", sample_text)
if java_match:
    print(f"Found Java: {java_match.group()}")
else:
    print("Java not found...")

programming_match = re.search(r"programming", sample_text)
if programming_match:
    print(f"Found: {programming_match.group()}")
