print("🤖 Think of a number between 1 and 100...")
input("Press Enter when ready 😎")

low = 1
high = 100
guesses = 0

while True:
    guess = (low + high) // 2
    guesses += 1

    print(f"\nIs your number {guess}?")
    user = input("Enter (h) too high, (l) too low, (c) correct: ").lower()

    if user == 'c':
        print(f"🎉 Yay! I guessed your number in {guesses} tries!")
        break
    elif user == 'h':
  
        high = guess - 1
    elif user == 'l':
        low = guess + 1
    else:
        print("❌ Invalid input")