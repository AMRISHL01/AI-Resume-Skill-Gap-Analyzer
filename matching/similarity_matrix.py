import pandas as pd  # type: ignore
import plotly.express as px  # type: ignore

class SimilarityMatrix:
    @staticmethod
    def categorize_matches(match_results: list) -> dict:
        """
        Categorizes matches into Strong, Partial, and Missing counts.
        """
        categories = {"Strong Match": 0, "Partial Match": 0, "Missing": 0}
        
        for result in match_results:
            status = result["status"]
            if status in categories:
                categories[status] += 1
            else:
                # Fallback for unforeseen status, though shouldn't happen with current logic
                categories["Missing"] += 1
                
        return categories

    @staticmethod
    def calculate_overall_score(match_results: list) -> float:
        """
        Calculates an overall match percentage based on the number of non-missing skills.
        Weighted approach: Strong (1.0) + Partial (0.5).
        """
        total_skills = len(match_results)
        if total_skills == 0:
            return 0.0
        
        weighted_score = 0.0
        for result in match_results:
            if result["status"] == "Strong Match":
                weighted_score += 1.0
            elif result["status"] == "Partial Match":
                weighted_score += 0.5
        
        return (weighted_score / total_skills) * 100

    @staticmethod
    def generate_chart(categories: dict):
        """
        Generates a pie chart for the match distribution.
        """
        df = pd.DataFrame(list(categories.items()), columns=["Status", "Count"])
        fig = px.pie(df, values='Count', names='Status', title='Skill Gap Analysis',
                     color='Status',
                     color_discrete_map={
                         "Strong Match": "green",
                         "Partial Match": "orange",
                         "Missing": "red"
                     })
        return fig
