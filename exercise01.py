print(reversed('parrot'))
print(list(reversed('parrot')))
print(''.join(reversed('parrot')))
def reverse_word(word):
    return ''.join(reversed(word))


print(reverse_word('parrot'))

def is_palindrome(word):
    words = ''.join(reversed(word))
    if words == word:
        return True
    return False
print(is_palindrome('noon'))