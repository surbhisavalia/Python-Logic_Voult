# 🔐 LogicVault: A Text-Based Challenge System Using Python

## 📌 About the Project

LogicVault is a text-based puzzle game developed using Python. The player is locked inside a virtual vault and must solve four different puzzles to escape.

Each room contains a unique challenge. The player must answer correctly to open the door and move to the next room.

The game measures the player's escape time and adds a 10-second penalty for every wrong or invalid answer. After successfully escaping, the player's score is saved in a leaderboard.

## 🎯 Objectives

- Apply Python programming concepts in a practical application.
- Understand classes, objects, functions and modules.
- Use loops and conditional statements to solve puzzles.
- Implement file handling to read clues and save scores.
- Use random values to generate different challenges.
- Calculate execution time and penalties.
- Handle invalid inputs and missing files using exception handling.

## ✨ Game Features

- **Start Game:** Start a new game by entering the player's name.
- **Prime Door:** Find the next prime number after a randomly selected number.
- **Fibonacci Lock:** Find the missing next number in a Fibonacci sequence.
- **Triangle Gate:** Identify the right-angled triangle from three options.
- **Secret File:** Find the word that appears exactly three times in a text file.
- **Time Tracking:** Calculate the total time taken to escape.
- **Penalty System:** Add 10 seconds for every wrong or invalid answer.
- **Quit Option:** Allow the player to quit without saving a score.
- **Leaderboard:** Display the five fastest players with their escape times and dates.

## 🧩 Four Rooms and Concepts Used

| Room | Challenge | Python Concepts |
|---|---|---|
| Room 1 | Prime Door | Loops and Conditions |
| Room 2 | Fibonacci Lock | Loops and Modules |
| Room 3 | Triangle Gate | Tuples, Lists and Conditions |
| Room 4 | Secret File | File Handling, Strings and Dictionaries |

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Modules:**
  - `random` – Generates random puzzles.
  - `time` – Measures the game duration.
  - `datetime` – Records the leaderboard date.
  - `json` – Stores and retrieves leaderboard scores.
  - `collections` – Counts word frequency.
- **Concepts:**
  - Classes and Objects
  - Functions and Modules
  - Lists and Tuples
  - Dictionaries
  - Loops and Conditional Statements
  - File Handling
  - Exception Handling

## 📂 Project Structure

```text
LogicVault/
│
├── main.py
├── rooms.py
├── clues.txt
├── leaderboard.json
├── README.md
│
└── Screenshots/
    ├── main_menu.png
    ├── room1.png
    ├── room2.png
    ├── room3.png
    ├── room4.png
    └── leaderboard.png
```

## ▶️ How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2:** Open the project folder in VS Code.

**Step 3:** Make sure all Python and data files are present in the same folder.

**Step 4:** Run the following command:

```bash
python main.py
```

**Step 5:** Select an option from the menu and start playing.

## 🏆 Scoring System

The game calculates the final escape time using:

**Escape Time = Actual Time + Total Penalties**

- Every wrong answer adds 10 seconds.
- Every invalid answer adds 10 seconds.
- Correct answers allow the player to proceed.
- Quitting the game does not save a score.
- The five fastest players are displayed on the leaderboard.

## 📸 Screenshots

Screenshots of the application are included in the `Screenshots` folder.

They demonstrate:

1. Main menu of LogicVault.
2. Prime Door challenge.
3. Fibonacci Lock challenge.
4. Triangle Gate challenge.
5. Secret File challenge.
6. Final escape result and leaderboard.

## 🧪 Testing

| Test Case | Expected Result |
|---|---|
| Correct answer | Door opens |
| Wrong answer | 10-second penalty |
| Invalid answer | 10-second penalty |
| Type quit | Game ends without saving score |
| Complete all four rooms | Player successfully escapes |
| View leaderboard | Five fastest scores displayed |
| Missing clues file | Error message displayed |
| Missing leaderboard file | Empty leaderboard displayed |

## 📚 Learning Outcomes

By completing this project, I learned:

- How to divide a Python project into multiple modules.
- How to create and use classes and objects.
- How to generate random questions using the random module.
- How to solve problems using loops and conditions.
- How to read data from text files.
- How to store and retrieve scores using JSON.
- How to calculate time and penalties.
- How to handle invalid inputs and file errors.

## ⚠️ Limitations

- The game is text-based and runs in the Python terminal.
- The leaderboard is stored locally in a JSON file.
- The game does not provide graphical user interface features.

## 👩‍💻 Author

**Python Mini Project – LogicVault**

## 📄 Project Information

- Project Name: LogicVault
- Project Type: Python Mini Project
- Programming Language: Python
- Application Type: Text-Based Puzzle Game

---

⭐ Thank you for exploring LogicVault!
