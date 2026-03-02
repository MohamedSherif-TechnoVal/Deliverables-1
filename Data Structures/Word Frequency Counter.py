def word_frequency(text):
    words = text.lower().split()
    freq = {}
    
    for word in words:
        clean = ""
        for char in word:
            if char.isalpha():
                clean += char
        
        if clean == "":
            continue
        
        if clean in freq:
            freq[clean] += 1
        else:
            freq[clean] = 1
    
    return freq

print(word_frequency("the dog ran and the cat ran too"))