import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
# Download tokenizer (only first time)
# nltk.download('punkt')
def stem_sentence(sentence):
    ps = PorterStemmer()
    words = word_tokenize(sentence)
    stems = [ps.stem(word) for word in words]
    stem_string = " ".join(stems)
    return stem_string
user_input = input("Enter a Sentence: ")
result = stem_sentence(user_input)
print("\nOriginal Sentece: ")
print(user_input)
print("\nStemmed Sentence: ")
print(result)
p 