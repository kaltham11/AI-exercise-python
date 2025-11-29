#Exrecise 2
# Build a simple text analyzer. Problem: Write a function count_words(text) that:

# Accepts a paragraph of text
# Returns a dictionary where keys are words and values are how many times they appeared (case-insensitive)
# Example input: | text = "AI is the future. The future is now."

# Expected Output: {'ai': 1, 'is': 2, 'the': 2, 'future': 2, 'now.': 1}
# ---------------------------------------------------------------------------------------

import string
text = "AI is the future. The future is now."
text=text.translate(str.maketrans('','',  string.punctuation))
text=text.lower()
words=text.split()
word_dic={}

def my_function(my_string):
   for word in my_string:
      word_dic[word]=word_dic.get(word,0)+1
   return word_dic
      
print(my_function(words))