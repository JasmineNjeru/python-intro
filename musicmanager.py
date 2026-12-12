class Playlist:
    def __init__(self, name, genre):

        # parameterised constructor
        self.name = name
        self.genre = genre
        self.songs = []
        print(f"playlist '{self.name}' ({self.genre}) is ready!")

        # add a song
        def add_song(self, song):
            if song == "":
                print("song name cannot be empty.")
            else:
                self.songs.append(song)
                print(f"'{song}' added to {song.name}.")

# remove safely
def remove_song(self, song):
    if song in self.songs:
        self.songs.remove(song)
        print(f"'{song}' removed.")
    else:
        print(f"'{song}' is not in the playlist.")

# numbered list
def display(self):
    print(f"--- {self.name} ({self.genre}), songs: {len(self.songs)} ---")

    number = 1
    for song in self.songs:
        print(f" {number}. {song}")
        number = number + 1

        # destroctor
        def _del_(self):
            print(f"playlist '{self.name}' deleted. Goodbye! ")

my_Playlist = Playlist("Road Trip Mix", "pop")

while True:

    print("\n1. Add 2. Remove 3. View 4. Delete and Quit")
    choice = input("Choice: ").strip()

    if choice == "1":
     my_Playlist.add_song(input("Song name: ").strip())

    elif choice == "2":
        my_Playlist.remove_song(input("Song name: ").strip())

    elif choice == "3":
        my_Playlist.display()

    elif choice == "4":                                     # delete

        del my_Playlist
        break
    else:
        print("Please type 1, 2, 3 or 4")
        print("program finished")