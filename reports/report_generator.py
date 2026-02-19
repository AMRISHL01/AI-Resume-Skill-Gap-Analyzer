import pandas as pd  # type: ignore
import json

class ReportGenerator:
    def __init__(self, match_results: list):
        self.match_results = match_results
        self.df = pd.DataFrame(match_results)

    def generate_csv(self) -> str:
        """
        Generates a CSV report from the match results.
        """
        return self.df.to_csv(index=False).encode('utf-8')

    def generate_json(self) -> str:
        """
        Generates a JSON report from the match results.
        """
        return self.df.to_json(orient="records").encode('utf-8')

    def get_summary(self) -> dict:
        """
        Returns a summary of the report.
        """
        summary = {
            "Total Skills": len(self.df),
            "Strong Matches": len(self.df[self.df["status"] == "Strong Match"]),
            "Partial Matches": len(self.df[self.df["status"] == "Partial Match"]),
            "Missing Skills": len(self.df[self.df["status"] == "Missing"])
        }
        return summary
