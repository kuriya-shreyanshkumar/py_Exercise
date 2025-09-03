# front3('Java') → 'JavJavJav'
# front3('Chocolate') → 'ChoChoCho'
# front3('abc') → 'abcabcabc'


def front3(s):
    front = s[:3]
    return front * 3

s = input("Enter a string: ")
print("Result:", front3(s))