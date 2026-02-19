import streamlit as st  # type: ignore
import pandas as pd  # type: ignore
import plotly.express as px  # type: ignore
from parser.pdf_parser import PDFParser  # type: ignore
from parser.docx_parser import DocxParser  # type: ignore
from parser.txt_parser import TxtParser  # type: ignore
from preprocessing.cleaner import TextCleaner  # type: ignore
from extraction.skill_dictionary import SKILLS_DB  # type: ignore
# RuleExtractor import might fail if spacy model not loaded, handled inside
from extraction.ner_model import NERModel  # type: ignore
from extraction.rule_extractor import RuleExtractor  # type: ignore
from matching.embedding_matcher import EmbeddingMatcher  # type: ignore
from matching.similarity_matrix import SimilarityMatrix  # type: ignore
from reports.report_generator import ReportGenerator  # type: ignore

# Page Config
st.set_page_config(page_title="AI Resume Skill Gap Analyzer", layout="wide")

# Title and Description
st.title("AI Resume Skill Gap Analyzer 🚀")
st.markdown("Analyze resumes against job descriptions to find skill gaps using AI & NLP.")

# Sidebar for Uploads
st.sidebar.header("Upload Documents")
uploaded_resume_files = st.sidebar.file_uploader("Upload Resumes (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"], accept_multiple_files=True)
uploaded_jd_file = st.sidebar.file_uploader("Upload Job Description (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"])

# Initialize Models (Lazy Loading)
@st.cache_resource
def load_models():
    ner_model = NERModel()
    nlp = ner_model.get_nlp()
    rule_extractor = RuleExtractor(nlp)
    embedding_matcher = EmbeddingMatcher()
    return ner_model, rule_extractor, embedding_matcher

# Main Logic
if uploaded_resume_files and uploaded_jd_file:
    with st.spinner("Loading AI Models..."):
        ner_model, rule_extractor, embedding_matcher = load_models()

    # Process JD
    jd_text = ""
    if uploaded_jd_file.name.endswith(".pdf"):
        jd_text = PDFParser(file_stream=uploaded_jd_file).extract_text()
    elif uploaded_jd_file.name.endswith(".docx"):
        jd_text = DocxParser(file_stream=uploaded_jd_file).extract_text()
    elif uploaded_jd_file.name.endswith(".txt"):
        jd_text = TxtParser(file_stream=uploaded_jd_file).extract_text()
    
    jd_text = TextCleaner.clean_text(jd_text)
    
    # Extract Skills from JD
    jd_skills = rule_extractor.extract_skills(jd_text)
    st.sidebar.success(f"Extracted {len(jd_skills)} skills from JD.")

    if not jd_skills:
        st.warning("No skills found in Job Description. Please check the file content.")
    
    # Process Resumes
    results = []
    
    for resume_file in uploaded_resume_files:
        resume_text = ""
        if resume_file.name.endswith(".pdf"):
            resume_text = PDFParser(file_stream=resume_file).extract_text()
        elif resume_file.name.endswith(".docx"):
            resume_text = DocxParser(file_stream=resume_file).extract_text()
        elif resume_file.name.endswith(".txt"):
            resume_text = TxtParser(file_stream=resume_file).extract_text()
        
        resume_text = TextCleaner.clean_text(resume_text)
        resume_skills = rule_extractor.extract_skills(resume_text)
        
        # Match Skills
        match_data = embedding_matcher.compare_skills(jd_skills, resume_skills)
        match_summary = SimilarityMatrix.categorize_matches(match_data)
        overall_score = SimilarityMatrix.calculate_overall_score(match_data) # This function was missing but inferred from context
        
        results.append({
            "filename": resume_file.name,
            "overall_score": overall_score,
            "match_data": match_data,
            "summary": match_summary
        })

    # Display Results
    st.header("Analysis Results")
    
    # Summary Table
    summary_data = []
    for res in results:
        summary_data.append({
            "Resume": res["filename"],
            "Score": f"{res['overall_score']:.2f}%",
            "Strong Matches": res["summary"]["Strong Match"],
            "Partial Matches": res["summary"]["Partial Match"],
            "Missing Skills": res["summary"]["Missing"]
        })
    
    st.table(pd.DataFrame(summary_data))

    # Detailed Drill-down
    for i, res in enumerate(results):
        with st.expander(f"Details for {res['filename']}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Skill Match Distribution")
                fig = SimilarityMatrix.generate_chart(res["summary"])
                st.plotly_chart(fig)
            
            with col2:
                st.subheader("Skill Gap Report")
                report_gen = ReportGenerator(res["match_data"])
                st.dataframe(report_gen.df)
                
                # Download Buttons
                csv = report_gen.generate_csv()
                json_data = report_gen.generate_json()
                
                st.download_button(
                    label="Download CSV Report",
                    data=csv,
                    file_name=f"{res['filename']}_report.csv",
                    mime="text/csv",
                    key=f"csv_{i}"
                )
                
                st.download_button(
                    label="Download JSON Report",
                    data=json_data,
                    file_name=f"{res['filename']}_report.json",
                    mime="application/json",
                    key=f"json_{i}"
                )

else:
    st.info("Please upload both Resumes and Job Description to start analysis.")
