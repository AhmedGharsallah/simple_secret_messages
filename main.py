while True:
    option = input("encode or decode a message: ").lower()
    if option == "encode" or option == "decode":
        break
    else:
        print("Invalid option. Please type 'encode' or 'decode'.")

message = input("enter your message: ")

def encode_message(text):
    encoded_message = ""
    nb_encode = int(input("enter a number"))
    for i in text:
        encoded_message += chr(ord(i) + nb_encode)
    return encoded_message

def decode_message(text):
    decoded_message = ""
    nb_encode = int(input("enter a number"))
    for i in text:
        decoded_message += chr(ord(i) - nb_encode)
    return decoded_message

if option == "encode":
    print(encode_message(message))
else:
    print(decode_message(message))