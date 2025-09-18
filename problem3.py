
def network(number):
    if len(number) != 11 or not number.isdigit():
        return "Invalid input! Please enter an 11-digit phone number."
    
    key = number[2:4]
    network_dict = {
        "smart": ["13", "14", "20", "21", "17", "28", "29", "30"],
        "TNT": ["09", "10", "11", "12", "18", "19"],
        "sun":   ["22", "23", "32", "33"],
        "globe": ["15", "16", "17", "25", "26", "27"],
        "TM":   ["03", "04", "05", "06", "07"],
        "red":  ["01", "02", "24"],
        "dito": ["91", "92", "93", "94", "95", "96", "97", "98"]
    }
    for net, keys in network_dict.items():
        if key in keys:
            return net
    return "Unknown network"

number = input("Enter Mobile Number: ")
print(f"The network of the mobile number is: {network(number)}")