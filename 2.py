file=open("sample.txt","r")
text=file.read().lower()
words=text.split()
freq={}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1
sorted_words=sorted(freq.items(),key=lambda x:x[1],reverse=True)
print("Top frequent words")
for i in range(min(10,len(sorted_words))):
    print(sorted_words[i])


