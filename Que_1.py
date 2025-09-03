#  We have a loud talking parrot. The "hour" parameter is the current hour time in the range 0..23. We are in trouble if the parrot is talking and the hour is before 7 or after 20. Return True if we are in trouble.


talking_input = input("Is the parrot talking? (yes/no): ").strip().lower()
hour = int(input("Enter the current hour (0 to 23): "))

if talking_input == "yes":
    talking = True
else:
    talking = False

def parrot_trouble(talking, hour):
    if talking and (hour < 7 or hour > 20):
        return True
    else:
        return False
    

print("Are we in trouble?", parrot_trouble(talking, hour))