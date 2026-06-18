import random
import pic
print(pic.logo)
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
def deal_card():
    return random.choice(cards)
user_cards=[]
computer_cards=[]
for _ in range(2):
    user_cards.append(deal_card())
    computer_cards.append(deal_card())
def calculate_score(cards):
    if len(cards)==2 and sum(cards)==21:
        return 0
    if sum(cards)>21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
    return sum(cards)
print(f"user card: {user_cards}")
print(calculate_score(user_cards))
print(f"computer card: {computer_cards[0]}")
cont=""
while cont!="n":
    def task9():
        c=calculate_score(computer_cards)
        c1=calculate_score(user_cards)
        if c==0:
            print(f"computer cards: {computer_cards}")
            print(f"user cards: {user_cards}")
            print("You lose!")
        elif c1>21:
            print(f"computer cards: {computer_cards}")
            print(f"user cards: {user_cards}")
            print("Computer wins!")
    cont=input("Do you want to draw card again? (y/n): ")
    if cont=="y":
        user_cards.append(deal_card())
        task9()
        print(user_cards)


while sum(computer_cards)<17:
    computer_cards.append(deal_card())

def compare():
    if sum(computer_cards)==sum(user_cards):
        print("its a draw")
    elif sum(computer_cards)==21 and len(computer_cards)==2:
        print("computer wins")
    elif sum(user_cards)==21 and len(user_cards)==2:
        print("user wins")
    elif sum(user_cards)>21:
        print("user loses bust")
    elif sum(computer_cards)>21:
        print("computer loses bust")
    elif sum(computer_cards)>sum(user_cards):
        print("computer wins")
    else:
        print("user wins")
compare()
print(f"computer cards: {computer_cards}")
print(f"user cards: {user_cards}")








