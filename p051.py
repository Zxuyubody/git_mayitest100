import string

with open("p051.txt", "w") as file:
  for letter in string.ascii_lowercase:
    file.write(letter + "\n")
