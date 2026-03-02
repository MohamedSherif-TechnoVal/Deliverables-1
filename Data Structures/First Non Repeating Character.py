def first_non_repeating(s):
    seen = {}
    
    for char in s:
        if char in seen:
            seen[char] += 1
        else:
            seen[char] = 1
    
    for i in range(len(s)):
        if seen[s[i]] == 1:
            return i
    
    return -1

print(first_non_repeating("aabbcdd"))
print(first_non_repeating("xxyz"))
print(first_non_repeating("aabb"))