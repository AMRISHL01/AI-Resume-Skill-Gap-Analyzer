import subprocess
import sys

class NERModel:
    def __init__(self, model_name: str = "en_core_web_sm"):
        self.output = None
        self.model_name = model_name
        self.nlp = None
        
        try:
            import spacy  # type: ignore
            if not spacy.util.is_package(self.model_name):
                print(f"Downloading {self.model_name}...")
                subprocess.check_call([sys.executable, "-m", "spacy", "download", self.model_name])
            
            self.nlp = spacy.load(self.model_name)
        except Exception as e:
            print(f"Warning: Failed to load spaCy model '{model_name}': {e}")
            print("NER features will be disabled. This is likely due to Python 3.14 incompatibility.")

    def extract_entities(self, text: str) -> dict:
        """
        Extracts entities using the spaCy NER model.
        Returns a dictionary of entity labels and their values.
        """
        if self.nlp is None:
            return {}
            
        doc = self.nlp(text)  # type: ignore
        entities = {}
        for ent in doc.ents:
            if ent.label_ not in entities:
                entities[ent.label_] = []
            if ent.text not in entities[ent.label_]:
                entities[ent.label_].append(ent.text)
        return entities

    def get_nlp(self):
        return self.nlp
