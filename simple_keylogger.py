print("Simple Keyboard Logger")
print("This will only save what YOU type here.")
print("Type 'stop' to end the program.\n")

agree = input("Do you want to continue? (yes/no): ")

if agree.lower() == "yes":
    
    log_file = open("log.txt", "a")
    
    while True:
        user_input = input("Enter text: ")
        
        if user_input.lower() == "stop":
            print("Program stopped.")
            break
        
        log_file.write(user_input + "\n")
    
    log_file.close()
    print("Data saved in log.txt")

else:
    print("You did not allow permission. Exiting program.")