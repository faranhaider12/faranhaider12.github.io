"""Module 8: tokenization, BoW, smoothed TF-IDF and cosine similarity."""
import math, re

def tokenize(text):
    return re.findall(r"[a-z]+",text.lower())

def vectors(documents, mode="tfidf"):
    tokens=[tokenize(d) for d in documents]
    vocab=sorted(set(t for doc in tokens for t in doc))
    n=len(tokens); df={t:sum(t in doc for doc in tokens) for t in vocab}
    result=[]
    for doc in tokens:
        row=[]
        for term in vocab:
            tf=doc.count(term)
            row.append(tf if mode=="bow" else tf*(math.log((1+n)/(1+df[term]))+1))
        result.append(row)
    return vocab,result

def cosine(a,b):
    denom=math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    return sum(x*y for x,y in zip(a,b))/denom if denom else 0.0

if __name__=="__main__":
    vocab,vec=vectors(["AI learns from data","Machine learning uses data"],"tfidf")
    print(vocab,vec,cosine(*vec))
