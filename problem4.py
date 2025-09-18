def to_binary(value):
    if value.isdigit():
        return bin(int(value))[2:]
    else:
        return ''.join(format(ord(char), '08b') for char in value)  
    
    data = input("Enter a word or number ")
    print(f"The binary representation is: {to_binary(data)}")    
