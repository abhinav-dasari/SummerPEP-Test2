#Qustion 2
# Write a program to use filter() function and a lambda function to extract all strings longer than 5 characters from this list:  
# words = [‘python’, ‘fun’, ‘java’, ‘ai, ‘data analysis’, ‘practice’, ‘patience’, ‘go’]  

def filter_words(words):
    # long_words = []
    # for word in words:
    #     if len(word) > 5:
    #         long_words.append(word)
    # return long_words
    long_words = list(filter(lambda x: len(x)>5, words))
    return long_words

a = ['python', 'fun', 'java', 'ai', 'data analysis', 'practice', 'patience', 'go']
print(filter_words(a))

