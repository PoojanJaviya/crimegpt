import spacy

nlp = spacy.load('en_core_web_sm')

def extract_entities(text: str) -> dict:
    doc = nlp(text)
    return {
        'PERSON': [ent.text for ent in doc.ents if ent.label_ == 'PERSON']
    }
