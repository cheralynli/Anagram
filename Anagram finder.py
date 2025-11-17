def find_anagrams(word, candidates):
    #new list of words for the output
    listofanagrams=[]
    #check if each kata in candidates is an anagram
    for kata in candidates:
    #turn it into lowercase first
        kata_lower = kata.lower()
        if kata_lower==word.lower():
            continue
        if len(kata_lower)!=len(word):
            continue
        if sorted(kata_lower)==sorted(word.lower()):
            listofanagrams.append(kata)
    return listofanagrams
                
word= input("Enter the word: ")
candidates= input("Enter the candidates separated by commas: ").split(",")
candidates = [candidate.strip() for candidate in candidates]
anagrams = find_anagrams(word, candidates)
print("Anagrams found:", anagrams)