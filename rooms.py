
import random
from collections import Counter


# Room 1: Prime Door
def room1(add_penalty):
    number = random.randint(10, 50)

    # Find the next prime number
    next_prime = number + 1

    while True:
        is_prime = True

        for i in range(2, next_prime):
            if next_prime % i == 0:
                is_prime = False
                break

        if is_prime:
            break

        next_prime += 1

    print("\nROOM 1: PRIME DOOR")
    print("Enter the next prime number after", number)

    while True:
        answer = input(">> ").strip()

        if answer.lower() == "quit":
            return None

        try:
            if int(answer) == next_prime:
                print("Door opened!")
                return True
            else:
                print("Wrong. 10-second penalty.")
                add_penalty()

        except ValueError:
            print("Invalid input. 10-second penalty.")
            add_penalty()


# Room 2: Fibonacci Lock
def room2(add_penalty):
    fibonacci = [0, 1]

    for i in range(10):
        fibonacci.append(fibonacci[-1] + fibonacci[-2])

    # Select a random starting position
    start = random.randint(0, 5)

    sequence = fibonacci[start:start + 6]
    correct_answer = fibonacci[start + 6]

    print("\nROOM 2: FIBONACCI LOCK")
    print("Find the next number:")
    print(", ".join(map(str, sequence)), "?")

    while True:
        answer = input(">> ").strip()

        if answer.lower() == "quit":
            return None

        try:
            if int(answer) == correct_answer:
                print("Door opened!")
                return True
            else:
                print("Wrong. 10-second penalty.")
                add_penalty()

        except ValueError:
            print("Invalid input. 10-second penalty.")
            add_penalty()


# Room 3: Triangle Gate
def room3(add_penalty):
    print("\nROOM 3: TRIANGLE GATE")

    # One right-angled triangle and two incorrect options
    triangles = [
        (3, 4, 5),
        (5, 12, 13),
        (6, 8, 10),
        (8, 15, 17)
    ]

    correct_triangle = random.choice(triangles)

    wrong_triangles = [
        (2, 3, 4),
        (5, 5, 5),
        (4, 5, 6),
        (3, 5, 7),
        (6, 7, 8)
    ]

    options = [correct_triangle]
    options.extend(random.sample(wrong_triangles, 2))

    random.shuffle(options)

    correct_option = "ABC"[options.index(correct_triangle)]

    print("Which is a right-angled triangle?")

    for i in range(3):
        print("{}. {}".format("ABC"[i], options[i]))

    while True:
        answer = input(">> ").strip().upper()

        if answer == "QUIT":
            return None

        if answer not in ["A", "B", "C"]:
            print("Invalid option. 10-second penalty.")
            add_penalty()

        elif answer == correct_option:
            print("Door opened!")
            return True

        else:
            print("Wrong. 10-second penalty.")
            add_penalty()


# Room 4: Secret File
def room4(add_penalty):
    print("\nROOM 4: SECRET FILE")

    try:
        with open("clues.txt", "r") as file:
            clues = file.readlines()

        # Select a random clue
        clue = random.choice(clues).strip()

        words = clue.split()

        # Count how many times each word appears
        word_count = Counter(words)

        # Find the word appearing exactly three times
        correct_word = None

        for word, count in word_count.items():
            if count == 3:
                correct_word = word
                break

        if correct_word is None:
            print("Invalid clue file. Game cannot continue.")
            return None

        print("The file contains:", clue)
        print("Which word appears exactly three times?")

        while True:
            answer = input(">> ").strip()

            if answer.lower() == "quit":
                return None

            if answer.lower() == correct_word.lower():
                print("Door opened!")
                return True

            else:
                print("Wrong. 10-second penalty.")
                add_penalty()

    except FileNotFoundError:
        print("Error: clues.txt file not found.")
        return None
