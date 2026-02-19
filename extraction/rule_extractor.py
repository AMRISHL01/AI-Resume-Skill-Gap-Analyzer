from extraction.skill_dictionary import SKILLS_DB  # type: ignore
from extraction.ner_model import NERModel  # type: ignore
try:
    from spacy.matcher import PhraseMatcher  # type: ignore
except Exception:
    PhraseMatcher = None

class RuleExtractor:
    def __init__(self, nlp):
        self.nlp = nlp
        if self.nlp and PhraseMatcher:
            self.matcher = PhraseMatcher(self.nlp.vocab, attr="LOWER")
            # Initialize patterns from DB
            patterns = [self.nlp.make_doc(text) for text in SKILLS_DB]
            self.matcher.add("SKILL", patterns)
        else:
            self.matcher = None

    def extract_skills(self, text: str) -> list:
        """
        Extracts skills using rule-based matching from the predefined dictionary.
        """
        if not self.nlp or not self.matcher:
            # Fallback: Regex matching if spaCy is broken
            try:
                import re
                extracted_skills = set()
                text_lower = text.lower()
                for skill in SKILLS_DB:
                    # Escape skill for regex and look for whole word boundaries
                    pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                    if re.search(pattern, text_lower):
                        extracted_skills.add(skill)
                return list(extracted_skills)
            except Exception:
                return []
        
        doc = self.nlp(text)
        matches = self.matcher(doc)
        
        extracted_skills = set()
        for match_id, start, end in matches:
            span = doc[start:end]
            extracted_skills.add(span.text)
            
        return list(extracted_skills)
