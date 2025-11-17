
#system logic berlaku disini 
"""
menggunakan oop 
mempunyai 3 fungsi add remove list

"""
class spotify:
    def __init__(self, name):
        self.name = name #NAMA PLAYLIST
        self.songs = [] #SENARAI LAGU                               #2 varible sebagia pengalihan user 
    #add song section
    def add_song(self, song):
        self.songs.append(song)
        print(f"{song} telah berjaya dimasukkan :)")
    #remove section 
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print("success!!")
        else:
            print("error! your song not in list")
    #list section 
    def listall_song(self):
        print("+---listed song---+")
        #hiasan untuk senarai lagu dalam bentuk yang kemas
        for i, lagu in enumerate(self.songs):
            print(f"{i}. {lagu}")


#hiasan kepada user atau main section
def main():
    print("+---fanix song and airpod---+")
    user = input("please enter name of playlist: ")
    p1 = spotify(user)
    while True:
        user1 = input(f"C:/{user}:/ ")
        if user1.startswith("p1-add-sg"):
            local = input("please enter song: ")
            p1.add_song(local)
        elif user1.startswith("p1-list-sg"):
            p1.listall_song()
        elif user1.startswith("p1-remove-sg"):
            local1 = input("please enter song to remove And make sure song in favourite list!: ")
            p1.remove_song(local1)
        elif user1.startswith("p1-quit-sg"):
            break
        else:
            print("your command is not reconnized!")


        
#dibuat oleh farris the noid         



if __name__ == "__main__":
    main()
