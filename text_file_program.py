#Here’s a single comprehensive Python program (CBSE Class 12 – CS 083 style) that reads a text file and calculates all commonly asked metrics:

#count Lines, words, characters, uppercase letter, lowercase letters, vowels, consonants, words with length>5
file = open("sample.txt", "r")

lines = 0
words = 0
characters = 0
uppercase = 0
lowercase = 0
vowels = 0
consonants = 0
long_words = 0

vowels = "aeiouAEIOU"

for line in file:
    lines += 1
    
    characters += len(line)
    
    words = line.split()
    words += len(word_list)
    
    for word in words:
        if len(word) > 5:
            long_words += 1
    
    for ch in line:
        if ch.isalpha():
            if ch.isupper():
                uppercase += 1
            if ch.islower():
                lowercase += 1
            
            if ch in vowel_set:
                vowels += 1
            else:
                consonants += 1

file.close()

print("Number of lines:", lines)
print("Number of words:", words)
print("Number of characters:", characters)
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Words with length > 5:", long_words)

#is program ko bhi ache se learn kar lein yeh apke paper mein text file ka question aata hi hai is prgoram mein bas apko wahi variable lena hai, jo count karna hai, wahi condition lagani hai jo question mein count karne ke liye poochi hogi baki conditions aap hata dena
#question mein aap file ka name, function ka name jo diya hai usko ache se dekhege program mein unhi functions file ka name use krege
