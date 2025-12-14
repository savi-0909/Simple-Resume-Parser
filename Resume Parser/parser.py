import os

print("Program started")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "resume.txt")

print("Looking for file at:")
print(FILE_PATH)

with open(FILE_PATH, "r") as file:
    content = file.read()

print("\nFile content:")
print("----------------")
print(content)

lines = content.split("\n")

print("\nExtracted Details:")
for line in lines:
    if line.startswith("Name:"):
        print("Name   :", line.replace("Name:", "").strip())
    elif line.startswith("Email:"):
        print("Email  :", line.replace("Email:", "").strip())
    elif line.startswith("Skills:"):
        print("Skills :", line.replace("Skills:", "").strip())
