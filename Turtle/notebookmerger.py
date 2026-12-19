# NOTEBOOK MERGER
# TOPICS: with open() | split() | os.path.exsist() | os.remove() | file merge 

import os

#PART ONE: read with auto close

print(" === SCIENCE NOTES ===")
with open("Science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())
        print()


        # PART TWO: count words in each line
        print("=== WORD COUNT ===")
        with open("Maths-notes.txt", "r") as f:
            for line in f:
                words = line.split()
                print(len(words), "words ->", line.strip())
                print()


                # PART THREE: check and merge
                print("=== MERGING NOTES ===")
                if os.path.exist("all-notes.txt"):
                    print("all-notes.txt already exists - overwriting")
                else:
                    print("all-notes.txt Wasn't found - creating now")

                    content = ""
                    with open("Science-notes.txt", "r") as f:
                        content += "--- Science-notes.txt ---\n"
content += file.read() + "\n"

with open("Maths-notes.txt", "r") as f:
    content += "--- Maths-notes.txt ---\n"
    content += file.read() + "\n"

    with open("all-notes.txt", "w") as out:
        out.write(content)

        print("saved to: All-notes.txt")
        print()


        # PART FOUR: delete the merged file
        if os.path.exists("all-notes.txt"):
            os.remove("all-notes.txt")
            print("all-notes.txt has been deleted")
        else:
            print("all-notes.txt does not exsist")