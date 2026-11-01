s = input("Enter Any String: ")

def palindrome(s):
    i = 0
    j = len(s) - 1

    while i < j:
        if s[i] != s[j]:
            print("Not Palindrome!!!")
            return
        i += 1
        j -=1
    print("Palindrome")


palindrome(s)