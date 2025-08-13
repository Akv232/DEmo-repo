Eg_dict={}

n=int(input("how many key value pair do you want"))

for i in range(n):
    key = input(f"Enter key {i+1}: ")
    value = input(f"Enter value for '{key}': ")
    Eg_dict[key] = value
    print("Final Dictionary:", Eg_dict)