# Python Guessing Game and Word Frequency Counter

## Project Description
A Python-based terminal application that combines a number guessing game and a text file word frequency counter.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Allows 7 attempts.
- Displays Too High or Too Low hints.
- Awards 100 points initially and deducts 10 points for each wrong valid guess.
- Tracks the best score.
- Supports replay.

### 2. Word Frequency Counter
- Reads text files safely using UTF-8 encoding.
- Ignores uppercase and lowercase differences.
- Removes punctuation.
- Counts total and unique words.
- Displays the top 10 most common words.
- Handles missing files with a friendly message.

## Technologies Used
- Python 3
- random module
- string module
- collections.Counter

## How to Run
1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

## Scoring Rule
The player starts with 100 points. Each wrong valid guess deducts 10 points. The maximum score is 100.

## Note
Common words such as "the", "and", and "is" may appear frequently in word frequency results.

## Files
- main.py – Main Python application.
- sample.txt – Sample text for word counting.

## Author
Niranjana
