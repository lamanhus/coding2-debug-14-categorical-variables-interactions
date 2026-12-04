"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "9b5e238d6c6982de0d6c1105f1d5bff6"
GRADE_HASH = "bf1b49ccb6ec382605c66562612d77722d2a60a68d59a5cf6afa1031595652f6"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
