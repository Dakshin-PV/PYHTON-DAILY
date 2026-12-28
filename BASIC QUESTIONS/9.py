vowels = "aeiou"
count = 0
word = "Learning Python is fun!"
for char in word.lower():
    if char in vowels:
        count+=1
print(f"The number of vowels are {count}")
    
