
## Text Based Adventuer Game 

class AdventureGame:

    def __init__(self):
        self.player_name=""
        self.is_alive=True

    def start_game(self):
        print("*"*80)
        print("\n Welcome to Text Based Adventure Game\n")
        print("*"*80)
        self.player_name=input("Enter your name: ")
        print(f"\n Hello {self.player_name}")
        print(f"\n You are standing in front of a dark forest {self.player_name}")
        print("\n Do you want to go 'left' or 'right'?")

        choice =input("\n Enter your choice: ").lower()

        if choice=="left":
            self.forest_path()
        elif choice=="right":
            self.cave_path()
        else:
            print("\n Invalid choice. Try again ")


    def forest_path(self):
        print("\n You are walking into a forest")
        print("\n Do you want to 'swim' or 'buildboat'?")

        choice=input("\n Enter your choice: ").lower()

        if choice=="swim":
            print("\n Ohh! A crocodile attacks you.")
            print("\n Game Over!")
            self.is_alive=False

        elif choice=="buildboat":
            print("\n You safely crossed the river and found the treasure. ")
            print("\n Congratulations! You won. ")

        else:
            print("Invalid choice. Try again")

    def cave_path(self):
        print("\n You found a cave ")
        print("\n Do you want to 'enter' or 'run'?")

        choice=input("\n Enter your choice: ").lower()

        if choice=="enter":
            print("\n A wizard gives you Gold ")
            print("\n You win ")

        elif choice=="run":
            print("\n You fell into the trap.\n Game Over!")
            self.is_alive=False

        else:
            print("\n Invalid choice. Try again")



game=AdventureGame()
game.start_game()

print("\n Thanks for playing the Game!\n")




