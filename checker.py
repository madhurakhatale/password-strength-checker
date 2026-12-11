"""Core logic for the Password Strength Checker."""
import math
import re
import string

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "letmein", "admin", "welcome", "iloveyou", "monkey", "dragon",
    "111111", "password1", "qwerty123", "login", "football", "sunshine",
}
KEYBOARD_PATTERNS = ["qwerty", "asdfgh", "zxcvbn", "123456", "654321", "qazwsx"]
GUESSES_PER_SECOND = 1e10  # offline attack on a fast hash


def charset_size(pw: str) -> int:
    pool = 0
    if any(c in string.ascii_lowercase for c in pw):
        pool += 26
    if any(c in string.ascii_uppercase for c in pw):
        pool += 26
    if any(c in string.digits for c in pw):
        pool += 10
    if any(c in string.punctuation for c in pw):
        pool += len(string.punctuation)
    return pool


def entropy_bits(pw: str) -> float:
    pool = charset_size(pw)
    return len(pw) * math.log2(pool) if pool else 0.0


def crack_time(bits: float) -> str:
    seconds = (2 ** bits) / GUESSES_PER_SECOND / 2  # average case
    units = [("years", 31_536_000), ("days", 86_400), ("hours", 3600),
             ("minutes", 60), ("seconds", 1)]
    if seconds < 1:
        return "instantly"
    if seconds > 31_536_000 * 1e6:
        return "millions of years+"
    for name, size in units:
        if seconds >= size:
            return f"~{seconds / size:,.0f} {name}"
    return "instantly"


def check_password(pw: str) -> dict:
    feedback = []
    bits = entropy_bits(pw)
    penalty = 0
    low = pw.lower()

    if low in COMMON_PASSWORDS:
        penalty += 60
        feedback.append("This is one of the most commonly used passwords.")
    if any(p in low for p in KEYBOARD_PATTERNS):
        penalty += 20
        feedback.append("Contains a keyboard/number sequence (e.g. qwerty, 123456).")
    if re.search(r"(.)\1{2,}", pw):
        penalty += 15
        feedback.append("Avoid repeating the same character 3+ times.")
    if re.fullmatch(r"[A-Za-z]+\d{1,4}", pw):
        penalty += 10
        feedback.append("Word followed by a few digits is easy to guess.")

    if len(pw) < 12:
        feedback.append("Use at least 12 characters.")
    if not re.search(r"[a-z]", pw) or not re.search(r"[A-Z]", pw):
        feedback.append("Mix uppercase and lowercase letters.")
    if not re.search(r"\d", pw):
        feedback.append("Add numbers.")
    if not re.search(r"[^\w\s]", pw):
        feedback.append("Add special characters (!@#$...).")

    score = max(0, min(100, int(bits / 80 * 100) - penalty))
    if score < 30:
        label = "Very Weak"
    elif score < 50:
        label = "Weak"
    elif score < 70:
        label = "Moderate"
    elif score < 90:
        label = "Strong"
    else:
        label = "Very Strong"

    if not feedback:
        feedback.append("Looks great. Consider using a password manager.")
    return {
        "score": score,
        "label": label,
        "entropy_bits": round(bits, 1),
        "crack_time": crack_time(bits),
        "feedback": feedback,
    }


if __name__ == "__main__":
    import getpass
    result = check_password(getpass.getpass("Enter a password to test: "))
    print(f"\nStrength : {result['label']} ({result['score']}/100)")
    print(f"Entropy  : {result['entropy_bits']} bits")
    print(f"Crack time (offline): {result['crack_time']}")
    for tip in result["feedback"]:
        print(" -", tip)
