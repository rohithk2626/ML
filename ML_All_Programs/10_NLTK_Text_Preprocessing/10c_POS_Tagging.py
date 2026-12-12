import nltk
from nltk import word_tokenize,pos_tag
for r,p in [("tokenizers/punkt","punkt"),("tokenizers/punkt_tab","punkt_tab"),("taggers/averaged_perceptron_tagger","averaged_perceptron_tagger"),("taggers/averaged_perceptron_tagger_eng","averaged_perceptron_tagger_eng")]:
 try:nltk.data.find(r)
 except LookupError:nltk.download(p,quiet=True)
t=word_tokenize("The quick brown fox jumps over the lazy dog.")
print("Tokens:",t);print("POS tags:",pos_tag(t))
