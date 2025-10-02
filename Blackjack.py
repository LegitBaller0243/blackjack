##common structure of the assignment

##we have a player and a dealer
## we have a deck of cards - find some way to shuffle it
##player starts first - keeps responding yes or no to hit 
## then dealer has certain rules 
##we should deplay every card at exists

##therefore i can do it in one class - 
import collections, random
from Card import Card


class Blackjack():
    def __init__(self):
        suits = ['♠', '♥', '♦', '♣']
        nums = [str(i) for i in range(2, 11)] + ["J", "Q", "K", "A"]
        self.mapper = {"J": 10, "Q": 10, "K": 10, "A": 11}

        self.deck = [Card(num, suit) for suit in suits for num in nums]
        self.player = [[], 0] ##deck, aces
        self.dealer = [[], 0]

        self.visited = set()

    def hand_value(self, competitor):
        total_val = 0
        for card in competitor[0]:
            rank = card.rank
            if rank.isdigit(): 
                rank = int(rank)
            else:
                rank = self.mapper[rank]
            total_val += rank
        while total_val > 21 and competitor[1] > 0:
            total_val -= 10
            competitor[1] -= 1
        return total_val

    def deal(self, i, competitor):
        rank = self.deck[i].rank
        if rank == "A":
            competitor[1] += 1
        ## 
        competitor[0].append(self.deck[i])
        if competitor == self.player:
            print(f"Your cards are {competitor[0]}")
        
    def checkRes(self, competitor):
        if self.hand_value(competitor) == 21:
            print("Blackjack, You've won!")
            return False
        elif self.hand_value(competitor) > 21:
            print("Busted! Try again next year")
            return False
        return True

    def play(self):
        ## deal the player 
        random.shuffle(self.deck)
        i = 0

        ## set up the game
        while i < 4:
            if i % 2 == 0:
                self.deal(i, self.player)
            else:
                self.deal(i, self.dealer)
            i += 1
        if self.hand_value(self.player) == 21:
            print("Blackjack!! - Player 1 wins")
        #while in a loop for the player - ask hit or stay using some pattern matching
        stopped = False
        while not stopped:
            name = input("Hit or Stick\n").strip().lower()
            match name:
                case "hit":
                    self.deal(i, self.player)
                    if not self.checkRes(self.player):
                        return
                    i += 1
                    continue
                case "stick":
                    stopped = True
                case _:
                    print("Must play either Hit or Stick")


        ## dealers turn
        while self.hand_value(self.dealer) < 16:
            self.deal(i, self.dealer)
            if not self.checkRes(self.player):
                print("Dealer wins (or tie)!!!")
                return
            i += 1
        ##results 
        if self.hand_value(self.player) > self.hand_value(self.dealer):
            print("Player 1 wins!!!")
        else:
            print("Dealer wins (or tie)!!!")

        print(f"Player 1 cards: {self.player[0]}")
        print(f"Dealer's cards: {self.dealer[0]}")

    if __name__ == '__main__':
        play()
        
    





    



