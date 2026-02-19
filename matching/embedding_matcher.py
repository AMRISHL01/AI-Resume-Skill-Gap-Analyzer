from sentence_transformers import SentenceTransformer, util  # type: ignore
import numpy as np  # type: ignore

class EmbeddingMatcher:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model_name = model_name
        # Using a lightweight model for speed and efficiency
        self.model = SentenceTransformer(self.model_name)

    def compute_similarity(self, text1: str, text2: str) -> float:
        """
        Computes cosine similarity between two text strings.
        """
        embeddings1 = self.model.encode(text1, convert_to_tensor=True)
        embeddings2 = self.model.encode(text2, convert_to_tensor=True)
        cosine_score = util.cos_sim(embeddings1, embeddings2)
        return float(cosine_score[0][0])

    def compare_skills(self, jd_skills: list, resume_skills: list) -> list:
        """
        Compares JD skills against Resume skills using embedding similarity.
        Returns a list of dicts with match details.
        """
        match_results = []
        
        # If no resume skills found, all JD skills are missing
        if not resume_skills:
            for skill in jd_skills:
                match_results.append({
                    "jd_skill": skill,
                    "match_score": 0.0,
                    "status": "Missing",
                    "matched_skill": None
                })
            return match_results

        resume_embeddings = self.model.encode(resume_skills, convert_to_tensor=True)

        for jd_skill in jd_skills:
            jd_embedding = self.model.encode(jd_skill, convert_to_tensor=True)
            
            # Find the best match in resume skills
            cos_scores = util.cos_sim(jd_embedding, resume_embeddings)[0]
            best_match_idx = np.argmax(cos_scores.cpu().numpy())
            best_score = float(cos_scores[best_match_idx])
            best_match_skill = resume_skills[best_match_idx]

            status = "Missing"
            if best_score > 0.75:
                status = "Strong Match"
            elif best_score >= 0.4:
                status = "Partial Match"

            match_results.append({
                "jd_skill": jd_skill,
                "match_score": best_score,
                "status": status,
                "matched_skill": best_match_skill
            })
            
        return match_results
