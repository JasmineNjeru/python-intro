# a parent class
class Sport:
def _init_(self, player,score):
    self.player = player                # Anyone may read it
    self._score = 0                     # python stores it as _sport_score
    self.set_score(score)               # even the starting score goes through the setter


    # the getter
    def get_score(self):
        return self._score

        # the setter, the only way to change the score
        def set_score(self, new_score):

            # validate the new score
            valid = type(new_score) is int and new_score >= 0
            if valid:
                self._score = new_score
            else:
                print (f"Rejected {new_score!r}: a score is a whole number, 0 or more.")
                return valid

            # the parent versions of info() and play()
            def info(self):
             print(f"{self.player}: {self.get_score()} points")

             def play(self):
                 print(f"{self.player} plays.")


                 # baseball overrides info()
                 def Baseball(Sport):
                     def info(self):                # overide info() for baseball
                         print(f"Baseball - {self.player}: {self.get_()} runs")

def play(self):
    print(f"{self.player} hits a home run.")


     def Football(Sport):
                         def info(self):                
                             print(f"Football - {self.player}: {self.get_()} goals")
    
    def play(self):                                     # overides() play for Football
        print(f"{self.player} scores a goal.")


 def Basketball(Sport):
                     def play(self):                # a new sport added without changing the loop

                         # add a sport, keep the loop
                         print(f"{self.player} shoots and scores a three-pointer!")


                         player = input("Baseball player name? ")
                         runs = int(input("Baseball runs? "))
                         score_board = [Baseball(player, runs), Football("John", 2), Basketball("Sara", 12)]


                         # one loop many behaviors
                         for sport in score_board:
                               sport.info()
                               sport.play()
                               Baseball, Football = score_board[0], score_board[1]
                               Baseball._score = 999
                               print("After baseball._score = 999, get_score() gives", Baseball.get_score())
                               print("Atributes really stored: ", sorted(vars(Baseball)))


                               for value in [100, -5, "abc"]:
                                     Baseball.set_score(value)
                                     print("Final: ", Baseball.get_score(), "runs and", football.get_score(), "goals")

                                     
Sport("Nobody", -3).info()              # a bad starting score




