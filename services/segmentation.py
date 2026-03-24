import spacy

nlp = spacy.load("en_core_web_sm")

def segment_text(text):
    doc = nlp(text)
    sentences = [sent.text.strip() for sent in doc.sents]
    return sentences[:5]