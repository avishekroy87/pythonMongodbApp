import collections as col

from random import shuffle

Card = col.namedtuple('Card', ['rank', 'suit'])

class FrenchSuite:
    ranks =[str(n) for n in range(2,11)] + list('JQKA')
    suits = 'spades diamonds hearts clubs'.split()

    def __init__(self):
        self.cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self):
        return len(self.cards)

    def __getitem__(self, position):
        return self.cards[position]

if __name__ == '__main__':
    deck = FrenchSuite()
    print("Deck:", deck.cards)
    print(Card('A', 'spades') in deck)
    # print(f"Deck size: {len(deck)}")
    # print("First card:", deck[0])
    # print("Last card:", deck[-1])
    # print("First 5 cards:", deck[:5])
    # shuffle(deck.cards)
    # print("Shuffled first card:", deck[0])
    # print("Shuffled last card:", deck[-1])

