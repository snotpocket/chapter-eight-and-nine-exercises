def reverse_sentence(sentence):
    sentences = sentence.split()
    sentences.reverse()
    return ' '.join(sentences).capitalize()
print(reverse_sentence('Reverse the sentence'))