#Write a program to reverse each word in a string *****
my_string = "Hello Everyone how are you"
my_string = my_string.strip()  # remove spaces at start and end

words = my_string.split()  # ['Hello', 'Everyone', 'how', 'are', 'you']
rev_words = []  # list to store reversed words

for word in words:
    rev_word = word[::-1]  # reverse each word
    rev_words.append(rev_word)

result = " ".join(rev_words)  # join them back with spaces
print(result)