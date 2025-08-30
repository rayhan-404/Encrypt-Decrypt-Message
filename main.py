print("Secret Message Generator\n*******************************\n\n")

alphabets = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]



def encrypt(message,password):
    encrypt_message = ""
    
        
    for i in message:
        if i in alphabets:
            index = alphabets.index(i)
            new_index = (index+password) % 26
            new_chracter = alphabets[new_index]
            encrypt_message += new_chracter
        else:
            encrypt_message += i
    
    print(f"Encrypted Message : {encrypt_message}")
    



def decrypt(message,password):
    decrypt_message = ""
    
        
    for i in message:
        if i in alphabets:
            index = alphabets.index(i)
            new_index = (index-password) % 26
            new_chracter = alphabets[new_index]
            decrypt_message += new_chracter
        else:
            decrypt_message += i
    
    print(f"Decrypted Message : {decrypt_message}")
    

msg = input("Your Message : ").lower()
pas = int(input("Password : "))
choice = int(input("\nWhat do you want ? \n 1. encrypt message \n 2. decrypt message\n"))

if choice == 1:
    encrypt(msg,pas)
elif choice == 2:
    decrypt(msg,pas)
else:
    print("Enter 1 or 2..")

