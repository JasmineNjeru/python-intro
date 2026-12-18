# TOPICS: read(n) | readlines() | loop through file | filter lines | copy old lines

# PART ONE: sneak peak

n = int(input("How many characters to preveiw? "))
file = open("class-notes.txt", "r")
print(file.read(n))
file.close()
print()


# PART TWO: all lines as a list
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()
print("Total lines: ", len(lines))

for i in range(len(lines)):
    print( i + 1, "->", lines[i].strip())
    print()


# PART THREE: filter lines
word = input("Skip lines starting with: ")
file = open("class-notes.txt", "r")

for line in file:
    if line.startswith(word):
        print("Skip ->", line.strip())
    else:
        print("keep ->", line.strip())
        file.close()
        print()

    
    #PART FOUR: copy old lines to a new file
    file = open("class-notes.txt", "r")
    lines = file.readlines()
    file.close()
out = open("odd-lines.txt", "w")

for i in range (0, len(lines), 2):
    out.write(lines[i])
    out.close()
    print("odd lines saved to odd-lines.txt")