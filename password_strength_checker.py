print("Password Strength Checker")
print("__________________________")

pwd = input("Enter your password: ")

score = 0


if len(pwd) >= 8:
    score += 1
else:
    print("Password is too short (minimum 8 characters needed)")


upper_found = False
for ch in pwd:
    if ch.isupper():
        upper_found = True

if upper_found:
    score += 1
else:
    print("Add at least one uppercase letter")


lower_found = False
for ch in pwd:
    if ch.islower():
        lower_found = True

if lower_found:
    score += 1
else:
    print("Add at least one lowercase letter")

number_found = False
for ch in pwd:
    if ch.isdigit():
        number_found = True

if number_found:
    score += 1
else:
    print("Include at least one number")

special = False
symbols = "!@#$%^&*()_-+=<>?/{}[]"

for ch in pwd:
    if ch in symbols:
        special = True

if special:
    score += 1
else:
    print("Include at least one special character")

print("\nResult:")
if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")

print("Score:", score, "out of 5")