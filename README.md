# 🔐 Password Strength Checker

🔗 **Live demo:** https://madhura-password-checker.streamlit.app/

![Demo](Screenshot.png)

A Python tool that rates password strength using entropy, common-password checks and pattern detection, then gives specific suggestions to improve it. Includes a command-line mode and a Streamlit web app.

> ⚠️ **Demo only:** please don't enter your real passwords into the hosted demo. This app doesn't store passwords, but for real ones, run it locally or use a password manager.

## Features
- Entropy calculation based on character-set size and length
- Detects common passwords, keyboard sequences, repeated characters and "word + digits" patterns
- Estimates offline cracking time
- Gives actionable improvement tips
- Doesn't store passwords. For real passwords, run it locally; the hosted demo is for testing only

## Tech Stack
`Python` `Streamlit`

## How to Run Locally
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
Entropy is estimated as `length × log2(character pool size)`. Penalties are subtracted for predictable patterns, and the result is mapped to a 0-100 score. Crack time assumes 10 billion guesses per second (an offline attack on a fast hash).

## Project Structure
```
password-strength-checker/
├── app.py            # Streamlit web interface
├── checker.py        # Core scoring logic + CLI
├── requirements.txt
└── README.md
```

## Future Improvements
- Check passwords against the Have I Been Pwned API using k-anonymity
- Passphrase generator
- Dictionary-word detection

## Disclaimer
Built for learning. Use a password manager for real accounts.
