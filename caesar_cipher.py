print("**** Caesar Cipher Program ****")

choice = input("Do you want to Encrypt or Decrypt? (e/d): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value (number): "))

result = ""

if choice.lower() == "d":
    shift = -shift

for letter in message:
    
    if letter.isalpha():  
        
        if letter.isupper():
            start = ord('A')
        else:
            start = ord('a')
        
        new_letter = chr((ord(letter) - start + shift) % 26 + start)
        result += new_letter
    
    else:
    
        result += letter

print("Result:", result)
