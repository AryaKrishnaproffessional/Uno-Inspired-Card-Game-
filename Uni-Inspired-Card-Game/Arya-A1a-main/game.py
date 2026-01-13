from data_structures.referential_array import ArrayR
from player import Player
from card import CardColor, CardLabel, Card
from random_gen import RandomGen
from constants import Constants
from data_structures.stack_adt import ArrayStack

class Game:
    """
    Game class to play the game
    """
    def __init__(self) -> None:
        """
        Constructor for the Game class

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """

        self.players = ArrayR(Constants.MAX_PLAYERS) #O(1)
        self.draw_pile = ArrayStack(Constants.DECK_SIZE)  #O(1)
        self.discard_pile = ArrayStack(Constants.DECK_SIZE)  #O(1)
        self.current_player = None  #O(1)
        self.current_color = None  #O(1)
        self.current_label = None  #O(1)
        self.next = 1#O(1)

    def generate_cards(self) -> ArrayR[Card]:
        """
        Method to generate the cards for the game

        Args:
            None

        Returns:
            ArrayR[Card]: The array of Card objects generated

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards in the deck
            Worst Case Complexity: O(N) - Where N is the number of cards in the deck
        """
        list_of_cards: ArrayR[Card] = ArrayR(Constants.DECK_SIZE)
        idx: int = 0

        for color in CardColor:
            if color != CardColor.CRAZY:
                # Generate 4 sets of cards from 0 to 9 for each color
                for i in range(10):
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1

                # Generate 2 of each special card for each color
                for i in range(2):
                    list_of_cards[idx] = Card(color, CardLabel.SKIP)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.REVERSE)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.DRAW_TWO)
                    idx += 1
            else:
                # Generate the crazy and crazy draw 4 cards
                for i in range(4):
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.CRAZY)
                    idx += 1
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.DRAW_FOUR)
                    idx += 1

        RandomGen.random_shuffle(list_of_cards)
        return list_of_cards

    def initialise_game(self, players: ArrayR[Player]) -> None:
        """
        Method to initialise the game

        Args:
            players (ArrayR[Player]): The array of players

        Returns:
            None

        Complexity:
            Best Case Complexity:O(N+P*C) N: The total number of cards in the deck P: The number of players C: Number of cards each player is supposed to recieve initially 
            Worst Case Complexity:O(N+P*C+I) N: The total number of cards in the deck P: The number of players C: Number of cards each player is supposed to recieve initially I: The total number of cards in the draw pile
        """
        
        self.players = players #O(1)
        all_cards = self.generate_cards() #O(N) 
        player_idx = 0#O(1)
        Card_label_operations = [CardLabel.REVERSE,CardLabel.SKIP, CardLabel.CRAZY, CardLabel.DRAW_TWO, CardLabel.DRAW_FOUR]#O(1)

        for i in range(Constants.NUM_CARDS_AT_INIT * len(players)):   #O(P*C)                            
            players[player_idx].add_card(all_cards[i])#O(1)
            player_idx = (player_idx + 1) % len(players)#O(1)
            
        for i in range(Constants.NUM_CARDS_AT_INIT * len(players),len(all_cards)):#O(N-P*C)                   
            self.draw_pile.push(all_cards[i]) #O(1)    
    
        while not self.draw_pile.is_empty(): #Best Case: O(1), Worst Case: O(I)
            top_card = self.draw_pile.pop() #O(1)           
            if top_card.label not in Card_label_operations:#O(1)
                self.current_color = top_card.color#O(1)
                self.current_label = top_card.label#O(1)
                self.discard_pile.push(top_card)#O(1)
                break
            self.discard_pile.push(top_card) #O(1)  
         
    
    def crazy_play(self, card: Card) -> None:
        """
        Method to play a crazy cardc

        Args:
            card (Card): The card to be played

        Returns:
            None

        Complexity:
            Best Case Complexity:O(D) D: The number of cards in the discard pile
            Worst Case Complexity:O(D+P) D: The number of cards in the discard pile  P: The total number of players in the game
        """
        self.current_color = CardColor(RandomGen.randint(0, 3))#O(1)

        if card.label == CardLabel.DRAW_FOUR:#O(1)
            next_player = self.next_player()#Best case: O(1) Worst Case: O(P)
            for _ in range(4):#O(1)
                self.draw_card(next_player, playing=False)#O(D)
            self.play_skip()#O(P)


    def play_reverse(self) -> None:
        """
        Method to play a reverse card
        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity:O(1)
            Worst Case Complexity:O(P) P: Total number of players in the game
        """
        self.next = self.next * -1 #O(1)
        self.current_player = self.next_player()#Best case: O(1) Worst Case: O(P)


    def play_skip(self) -> None:
        """
        Method to play a skip card
        P is the number of players 
        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity:O(1)
            Worst Case Complexity:O(P) P: Total number of players in the game
        """
        
        self.current_player = self.next_player()#Best Case: O(1) Worst Case: O(P)

    def draw_card(self, player: Player, playing: bool) -> Card | None:
        """
        Method to draw a card from the deck
        N is the size of the discard pile
        Args:
            player (Player): The player who is drawing the card
            playing (bool): A boolean indicating if the player is able to play the card

        Returns:
            Card - When drawing a playable card, other return None

        Complexity:
            Best Case Complexity:O(D) D: The total number of cards in the discard pile
            Worst Case Complexity:O(D) D: The total number of cards in the discard pile
        """

        if self.draw_pile.is_empty():#O(1)
            top_card = self.discard_pile.pop()#O(1)
            temp_array = ArrayR(len(self.discard_pile))#O(1)
            idx = 0#O(1)
            while not self.discard_pile.is_empty():#Best case: O(1) Worst Case: O(D)
                temp_array[idx] = self.discard_pile.pop()#O(1)
                idx += 1#O(1)
            RandomGen.random_shuffle(temp_array)#O(D)
            for i in range(idx):#Best case: O(1) Worst Case: O(D)
                self.draw_pile.push(temp_array[i])#O(1)
            self.draw_pile.push(top_card)#O(1)
            print('Reshuffled')
            
        if not self.draw_pile.is_empty():#O(1)
            card = self.draw_pile.pop()#O(1)
            if playing:#O(1)
                if (card.color == self.current_color or 
                    card.label == self.current_label or 
                    card.color == CardColor.CRAZY):#O(1)
                    self.current_color = card.color#O(1)
                    self.current_label = card.label#O(1)
                    return card#O(1)
            player.add_card(card)#O(1)
            return card#O(1)
    


    def next_player(self) -> Player:
        """
        Method to get the next player
        Args:
            None

        Returns:
            Player: The next player

        Complexity:
            Best Case Complexity:O(1)
            Worst Case Complexity:O(P) P: Total number of players in the game
        """

        if self.current_player is None:#O(1)
            return self.players[0]#Best case: O(1)

        current_idx = self.players.index(self.current_player)#Worst Case: O(P)
        next_index = (current_idx + self.next) % len(self.players)#O(1)
        return self.players[next_index]#O(1)

    def play_game(self) -> Player:
        """
        Method to play the game

        Args:
            None

        Returns:
            Player: The winner of the game

        Complexity:
            Best Case Complexity:Not Necessary
            Worst Case Complexity:Not Necessary
        """

        self.current_player = self.players[0] 
    
        while True:
            player = self.current_player
            played_card = None
            for cardCount in range(len(player.hand)):         
                card = player.hand[cardCount]
                if (card.color == self.current_color or
                    card.label == self.current_label or
                    card.color == CardColor.CRAZY):
                    played_card = card
                    break 
                                               
            if played_card is None:
                new_card = self.draw_card(player, playing=True)         
                if (new_card.color == self.current_color or
                new_card.label == self.current_label or
                new_card.color == CardColor.CRAZY):
                    played_card = new_card 
                                 
            if played_card:
                if played_card in player.hand:
                    player.hand.remove(played_card)
                    self.discard_pile.push(played_card) 
                self.current_color = played_card.color
                self.current_label = played_card.label
                if played_card.color == CardColor.CRAZY:
                    self.crazy_play(played_card)
                elif played_card.label == CardLabel.REVERSE:
                    self.play_reverse()
                elif played_card.label == CardLabel.SKIP:
                    self.play_skip()
                elif played_card.label == CardLabel.DRAW_TWO:
                    next_player = self.next_player()
                    self.draw_card(next_player, playing=False)
                    self.draw_card(next_player, playing=False)
                    self.play_skip()
                elif played_card.label == CardLabel.DRAW_FOUR:   
                    next_player = self.next_player()
                    for _ in range(4):
                        self.draw_card(next_player, playing=False)
                    self.play_skip() 

            self.current_player.count +=1

            if self.current_player.count > Constants.MAX_ROUNDS_PER_PLAYER:
                print(f'More than {Constants.MAX_ROUNDS_PER_PLAYER}, so.... I guess you are all winners!')
                break

            if len(player.hand) == 0:
                return player          

            self.current_player = self.next_player()


def test_case():
    #RandomGen.set_seed(123)
    players: ArrayR[Player] = ArrayR(4)
    players[0] = Player("Alice", 0)
    players[1] = Player("Bob", 1)
    players[2] = Player("Charlie", 2)
    players[3] = Player("David", 3)
    g: Game = Game()
    g.initialise_game(players)
    winner: Player = g.play_game()
    print(f"Winner is {winner.name}")    

if __name__ == '__main__':
    test_case()