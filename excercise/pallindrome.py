def pallindrome(word):
    if word==word[::-1]:
        return "pallindrome"
    else:
        return "not a pallindrome"
print(pallindrome("madam"))