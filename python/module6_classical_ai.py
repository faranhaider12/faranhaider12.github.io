"""Module 6: constrained ELIZA patterns and linear equation solver."""
import re

def eliza(text):
    m=re.search(r"\bi feel (.+)",text,re.I)
    if m: return f"Why do you feel {m.group(1)}?"
    m=re.search(r"\bi am (.+)",text,re.I)
    if m: return f"How long have you been {m.group(1)}?"
    return "I do not recognize that pattern. Could you rephrase?"

def solve_linear(text):
    m=re.fullmatch(r"\s*([+-]?\d+)\s*x\s*([+-]\s*\d+)\s*=\s*([+-]?\d+)\s*",text.replace(" ",""))
    if not m: raise ValueError("Use an equation like 2x+4=10")
    a,b,c=map(lambda x:int(x.replace(" ","")),m.groups())
    if a==0: raise ValueError("Coefficient of x cannot be zero")
    return (c-b)/a

if __name__=="__main__":
    print(eliza("I feel worried"))
    print("x =",solve_linear("2x+4=10"))
