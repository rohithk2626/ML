import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
for r,p in [("corpora/stopwords","stopwords"),("tokenizers/punkt","punkt"),("tokenizers/punkt_tab","punkt_tab")]:
 try:nltk.data.find(r)
 except LookupError:nltk.download(p,quiet=True)
s="The students are learning natural language processing with useful examples."
t=word_tokenize(s);sw=set(stopwords.words("english"))
print("Tokens:",t);print("Without stop words:",[w for w in t if w.isalpha() and w.lower() not in sw])
