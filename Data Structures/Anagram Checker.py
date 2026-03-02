def are_anagrams(s1, s2):
    if len(s1) != len(s2):
        return False
    
    s1 = s1.lower()
    s2 = s2.lower()
    
    letters = {}
    
    for char in s1:
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1
    
    for char in s2:
        if char not in letters:
            return False
        letters[char] -= 1
        if letters[char] < 0:
            return False
    
    return True

print(are_anagrams("Triangle", "Integral"))
print(are_anagrams("apple", "papel"))
print(are_anagrams("cat", "dog"))