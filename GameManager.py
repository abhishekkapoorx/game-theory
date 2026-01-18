import os
import json
import random

class GameManager:
    def __init__(self, turn_limit: int = 500):
        self.turn_count = 0
        self.turn_limit = turn_limit
        self.__load_prev_turns()

    def __load_prev_turns(self):
        print("Loading previous turns...")
        if os.path.exists("prev_turns.json"):

            flush_file = input("File exists. Flush file? (y/n): ")
            if flush_file == "y":
                with open("prev_turns.json", "w") as f:
                    json.dump({"program1": [], "program2": [], "total": [0, 0]}, f)
            
            with open("prev_turns.json", "r") as f:
                self.prev_turns = json.load(f)
        else:
            with open("prev_turns.json", "w") as f:
                json.dump({"program1": [], "program2": [], "total": [0, 0]}, f)
            self.prev_turns = json.load(f)
        # set turn count to the number of previous turns
        self.turn_count = len(self.prev_turns['program1'])
        print("Previous turns loaded.")

    def program1_cooperate(self) -> bool:
        return random.choice([True, False])

    def program2_cooperate(self) -> bool:
        return random.choice([True, False])

    def run(self):
        print("Running game...")
        print(f"Turn limit: {self.turn_limit}")
        print(f"Turn count: {self.turn_count}")
        while self.turn_count < self.turn_limit:
            res_program1 = self.program1_cooperate()
            res_program2 = self.program2_cooperate()
            if res_program1 == res_program2 == True:
                self.prev_turns['total'][0] += 3
                self.prev_turns['total'][1] += 3

            elif res_program1 == True and res_program2 == False:
                self.prev_turns['total'][0] += 0
                self.prev_turns['total'][1] += 5

            elif res_program1 == False and res_program2 == True:
                self.prev_turns['total'][0] += 5
                self.prev_turns['total'][1] += 0

            elif res_program1 == False and res_program2 == False:
                self.prev_turns['total'][0] += 1
                self.prev_turns['total'][1] += 1

            self.prev_turns['program1'].append(res_program1)
            self.prev_turns['program2'].append(res_program2)
            self.turn_count += 1
            with open("prev_turns.json", "w") as f:
                json.dump(self.prev_turns, f)
        return self.prev_turns['total'][0], self.prev_turns['total'][1]

    def get_total_points(self):
        return self.prev_turns['total'][0], self.prev_turns['total'][1]

    def get_winner(self):
        if self.prev_turns['total'][0] > self.prev_turns['total'][1]:
            return "Program 1"
        elif self.prev_turns['total'][0] < self.prev_turns['total'][1]:
            return "Program 2"
        else:
            return "Tie"

if __name__ == "__main__":
    turn_limit = input("Enter turn limit: ")
    game_manager = GameManager(turn_limit=int(turn_limit))
    game_manager.run()
    print(f"Total points: \n\tProgram 1: {game_manager.get_total_points()[0]}\n\tProgram 2: {game_manager.get_total_points()[1]}")
    print(f"Winner: {game_manager.get_winner()}")