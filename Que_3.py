# Given a string, return a new string where "not " has been added to the front. However, if the string already begins with "not", return the string unchanged.

def not_string(s):
    if s.startswith("not"):
        return s
    else:
        return "not " + s  
    
s = input("Enter a string: ")
print("Result:", not_string(s))