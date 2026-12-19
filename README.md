# Russian Caesar Cipher Brute-Force Decryptor

## Description

A Python-based tool designed to decrypt Russian Caesar cipher text using a brute-force approach.

The program tests all possible shift keys and evaluates each decrypted result using statistical language analysis. It combines letter frequency analysis, common word detection, and impossible bigram detection to estimate which decryption is most likely to produce meaningful Russian text.

## Features

- **Brute-Force Decryption:** Tests all possible Caesar cipher shift keys for the Russian alphabet.
- **Letter Frequency Analysis:** Compares the frequency of letters in decrypted text with predefined Russian language frequency values.
- **Common Word Detection:** Checks decrypted text for frequently used Russian words.
- **Bigram Analysis:** Penalizes combinations of letters that are considered impossible or highly unlikely in Russian.
- **Scoring System:** Combines multiple statistical criteria to rank decryption results.
- **Top-3 Results:** Displays the three most probable decryption candidates.
- **Full Results:** Allows users to display all possible decryption results ranked by their scores.

## How It Works

The program uses the following process:

1. **Input:** The user enters the encrypted text.
2. **Key Enumeration:** The program iterates through all possible shift keys in the Russian alphabet.
3. **Decryption:** Each character belonging to the Russian alphabet is shifted backwards according to the current key. Other characters remain unchanged.
4. **Frequency Analysis:** The frequency of each letter in the decrypted text is calculated and compared with predefined reference frequencies.
5. **Common Word Detection:** The program checks whether decrypted words match a predefined list of common Russian words.
6. **Bigram Analysis:** The program searches for predefined impossible letter combinations and applies penalties when they are found.
7. **Scoring:** The results are evaluated using a weighted scoring formula.
8. **Ranking:** All candidates are sorted by their scores, and the three highest-scoring results are displayed.

## Scoring Algorithm

The program combines three evaluation criteria:

- **Letter Frequency Score (60%):** Measures the similarity between the actual letter distribution and the predefined Russian language frequency distribution.
- **Common Word Score (weighted by 2.0):** Rewards decrypted texts containing frequently used Russian words.
- **Bigram Penalty:** Subtracts points for predefined impossible letter combinations.

The final score is calculated using the following formula:

`Total Score = (Frequency Score × 0.6) + (Word Score × 2.0) − Bigram Penalty`

A higher score indicates a potentially more plausible decryption result.

## Technologies Used

- Python 3
- Python Standard Library

No external dependencies are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/Hikka789/shifr
```

Navigate to the project directory:

```bash
cd shifr
```

## Usage

Run the Python script:

```bash
python vzlom_shifr_cesar.py
```

Enter the encrypted Russian text when prompted.

The program will display the three most probable decryption results, including their corresponding keys and scores.

Afterwards, the user can choose whether to display all possible decryption candidates by entering `y` or `n`.

## Limitations

- The program is designed specifically for the Russian alphabet.
- The scoring system relies on predefined letter frequencies and a limited list of common Russian words.
- Statistical analysis does not guarantee that the highest-scoring result is the correct decryption.
- Short ciphertexts may produce less reliable results because their letter distributions may not accurately represent the Russian language.
- The program is designed for the Caesar cipher and does not support other encryption algorithms.

## Future Improvements

Possible directions for further development:

- Improve the scoring algorithm using additional linguistic statistics.
- Expand the common word database.
- Add support for other languages and alphabets.
- Implement automated tests for decryption and scoring functionality.

## License

No license has been specified yet.
