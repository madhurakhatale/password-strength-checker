# 🔐 Password Strength Checker

A Python tool that rates password strength using entropy, common-password checks and pattern detection, then gives specific suggestions to improve it. Includes a command-line mode and a Streamlit web app.

## Features
- Entropy calculation based on character-set size and length
- Detects common passwords, keyboard sequences, repeated characters and "word + digits" patterns
- Estimates offline cracking time
- Actionable improvement tips
- Runs fully locally. Passwords are never stored or transmitted

## Tech Stack
`Python` `Streamlit`

## How to Run
```bash
git clone https://github.com/madhurakhatale/password-strength-checker.git
cd password-strength-checker
pip install -r requirements.txt

# Web app
streamlit run app.py

# Command line
python checker.py
```

## How It Works
Entropy is estimated as `length × log2(character pool size)`. Penalties are subtracted for predictable patterns, and the result is mapped to a 0-100 score. Crack time assumes 10 billion guesses per second (offline attack on a fast hash).

## Future Improvements
- Check passwords against the Have I Been Pwned API using k-anonymity
- Passphrase generator
- Dictionary-word detection

## Disclaimer
Built for learning. Use a password manager for real accounts.
