from tkinter import Image


Image

print("Simple Image Encryption Tool")
print("-----------------------------")


option = input("Type 'e' to encrypt or 'd' to decrypt: ")

file_name = input("Enter image file name (example: photo.png): ")
key = int(input("Enter any number as key (example: 25): "))

image = Image.open(file_name)
width, height = image.size

pixels = image.load()


new_image = Image.new("RGB", (width, height))
new_pixels = new_image.load()


for i in range(width):
    for j in range(height):

        r, g, b = pixels[i, j]

        if option.lower() == 'e':
            
            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

        elif option.lower() == 'd':
            
            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

        new_pixels[i, j] = (r, g, b)


if option.lower() == 'e':
    new_image.save("encrypted_image.png")
    print("Encryption completed. Saved as encrypted_image.png")

elif option.lower() == 'd':
    new_image.save("decrypted_image.png")
    print("Decryption completed. Saved as decrypted_image.png")

else:
    print("Invalid option selected.")