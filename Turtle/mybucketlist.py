# file handling
# topics: open(), write(), readlines(), read(), close()
# file modes: r/, w/, a/

# PART ONE: write your bucketlist into a file
# w mode this creates the file if it doesn't exists, if it exists, w wipes the old content and starts afresh

file = open("bucket-list.txt","w")
file.write("1. Vist the Eiffel Tower\n")
file.write("2. Learn to play the guitar\n")
file.write("3. Code my own game\n")
file.close()
print("Bucket list saved to bucket-list.txt!")


# PART TWO: read the full file
# r mode this opens the file for reading only
# read() returns the entire content as one big string

file = open("bucket-list.txt","r")
content = file.read()
print("\n=== My Bucket list ===")
print(content)
file.close()


# PART THREE: counting the items
# reeadlines() - this returns a list - one item per line
# len() - this counts how many lines (items) are in the file

file = open("bucket-list.txt","r")
lines = file.readlines()
print(f"You have{len(lines)} items on your bucket list")
file.close()


# PART FOUR: append mode - add more items
# the 'a' mode opens a file and moves to the end
# write() - adds new content after the existing content - nothing is deleted

file = open("bucket-list.txt","a")
file.wrie("4. Travel to Japan\n")
file.write("5. Run a 5k marathon\n")
file.close()
print("\n2 more items added!")


# PART FIVE: reading the updated file
# open in 'r' mode to confirm if the neew items have been saved

file = open("bucket-list.txt", "r")
print("\n=== Updated Bucket List ===")
print(file.read())
file.close()
