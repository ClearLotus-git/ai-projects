vocab = {
    "error": 0, 
    "login": 1,
    "failed": 2,
    "success": 3,
    "user": 4,
}

def text_to_vector(text):
    
    words = text.lower().split()
    vector = []
    
    for w in words: 
        if w in vocab:
            vector.append(vocab[w])
        else:
            vector.append(-1)
    
    return vector

log1 = "user login success"
log2 = "user login failed"
log3 = "system crash error"

print("Log 1 vector:", text_to_vector(log1))
print("Log 2 vector:", text_to_vector(log2))
print("Log 3 vector:", text_to_vector(log3))
