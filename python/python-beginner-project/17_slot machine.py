import random
def spin_row():
    symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]
    # result = []
    # for symbol in range(3):
    #     result.append(random.choice(symbols))
    # return result
    return [random.choice(symbols) for _ in range(3)] # basicly what we are saying is every iteration in rage 3 return  random symbols
def print_row(row):
    print("********************")
    print(" | ".join(row)) # bacically what we are saying user the join methods taking our iterable(list in this case row) join each element by a space 

def get_payout(row, bet):
    if row[0] == row[1] and row ==[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍉':
            return bet * 4
        elif row[0] == '🍋':
            return bet * 5
        elif row[0] == '🔔':
            return bet * 10
        elif row[0] == '⭐':
            return bet * 20
    return 0

def main():
    balance = 100

    print("Welcome to Python Slots")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐") # use (Window Key + ;) to get they symbol
    print("***********************")

    while balance > 0:
        print(f"current balance: ${balance} ")
        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("Please Enter the valid number: ")
            continue # this key word will stop iteration in the loop and start from the beginning
        bet = int(bet)

        if bet > balance:
            print("Insufficiet Funds")
            continue
        if bet <= 0:
            print("But must be greater that 0")
            continue
        balance -= bet
        row = spin_row()
        print("Spinning...\n")
        print_row(row)

        payout = get_payout(row, bet)
        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("Sorry you lost this round")
        balance += payout

        pay_again = input("Do you want to play again? (Y/N): ").lower()
        if pay_again != 'y':
            break
    print("**********************************************")
    print(f"Game is over! Your final balance is ${balance}")
    print("**********************************************")
    
if __name__ == '__main__':
    main()
