🔐 Password Generator & Strength Checker

A Python project that can generate secure passwords and analyze password strength based on entropy.
It also provides an estimated brute-force cracking time to give users a practical idea of security.

✨ Features

✅ ASCII Art Banner for a fun welcome screen

✅ Generate Passwords (custom length, choose to include uppercase, digits, symbols)

✅ Password Strength Checker

✅ Entropy Calculation with explanation

✅ Estimated Brute-Force Time (based on assumed attack speed)

✅ User-Friendly Menu (choose what to do next)

📖 What is Entropy?

Entropy measures unpredictability of a password in bits.

Higher entropy = stronger, harder to guess.

Example:

“abc123” → ~28 bits (weak)

“@f$9Lz!P7x” → ~65 bits (very strong)

💡 A one-liner explanation is also printed in the app when entropy is shown.

🧮 Brute Force Estimate

We calculate how long a password would take to crack by brute force:

Time
=
(Character Set Size)
Password Length
Guesses per second
Time=
Guesses per second
(Character Set Size)
Password Length
	​


Character Set Size depends on what you allow (lowercase, uppercase, digits, symbols).

Guesses per second is assumed as 1 billion/sec (a strong GPU rig).

Example:

12-char password using 94 chars → ~5 × 10^23 possibilities.

Crack time ≈ 15 million years.