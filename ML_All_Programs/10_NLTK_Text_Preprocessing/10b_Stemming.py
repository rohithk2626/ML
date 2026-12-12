from nltk.stem import PorterStemmer
words=["playing","played","plays","studies","studying","connected"]
s=PorterStemmer();print("Words:",words);print("Stems:",[s.stem(w) for w in words])
