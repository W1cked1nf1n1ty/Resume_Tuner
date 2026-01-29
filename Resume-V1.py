import sys
import os
from typing import Dict, List, Set
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
# from langchain.prompts import PromptTemplate
from langchain_core.prompts import PromptTemplate  # Still valid in v1   

# --- CONFIG ---
GOOGLE_API_KEY = "AIzaSyBCL06onES7bx0b5-j9xqhidYcLV-QdrX0"
DB_PATH = "faiss_index_store"

class CareerAgent:
    def __init__(self, api_key: str):
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004", 
            google_api_key=api_key
        )
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3, 
            google_api_key=api_key
        )
        self.vector_db = None
        self.master_keywords_set = set() # Cache for fast keyword matching
        self._load_db()

    def _load_db(self):
        """Loads the vector DB and caches user keywords for scoring."""
        if os.path.exists(DB_PATH):
            self.vector_db = FAISS.load_local(
                DB_PATH, self.embeddings, allow_dangerous_deserialization=True
            )
            # Extract all keywords from metadata to speed up scoring
            for doc in self.vector_db.docstore._dict.values():
                if 'Skills' in doc.metadata:
                    skills = [s.strip().lower() for s in doc.metadata['Skills'].split(',')]
                    self.master_keywords_set.update(skills)
            print("✅ DB Loaded & Keywords Cached.")
        else:
            raise FileNotFoundError(f"DB not found at {DB_PATH}. Run build_db first!")

    def parse_jd_to_concise_format(self, raw_jd: str) -> str:
        """Step 1: Strips fluff from JD."""
        prompt = f"""
        TASK: Summarize this Job Description for a Vector Search.
        INPUT: {raw_jd}
        OUTPUT FORMAT:
        Role: [Title]
        Tech Stack: [List of hard skills]
        Key Tasks: [List of 3 main technical responsibilities]
        """
        return self.llm.invoke(prompt).content

    def _extract_jd_keywords(self, concise_jd: str) -> List[str]:
        """Step 2: Identifies the 'Necessary Keywords'."""
        prompt = f"Extract the top 10 hard technical skills (tools, languages, frameworks) from this summary. Return comma-separated ONLY: {concise_jd}"
        res = self.llm.invoke(prompt).content
        return [k.strip() for k in res.split(',') if k.strip()]

    def _calculate_match_score(self, concise_jd: str, jd_keywords: List[str]) -> float:
        """Step 3: Calculates Score (0-10) based on Vector Distance + Keyword Overlap."""
        # A. Semantic Score (70% weight)
        # Get distance to the single closest project in your DB
        docs_and_scores = self.vector_db.similarity_search_with_score(concise_jd, k=1)
        # FAISS L2 distance: Lower is better (0 is perfect, >1.5 is bad)
        l2_distance = docs_and_scores[0][1] 
        semantic_score = max(0, (1.5 - l2_distance) / 1.5) * 10  # Normalize to 0-10

        # B. Keyword Score (30% weight)
        match_count = sum(1 for k in jd_keywords if k.lower() in self.master_keywords_set)
        keyword_score = (match_count / len(jd_keywords) * 10) if jd_keywords else 0

        final_score = (semantic_score * 0.7) + (keyword_score * 0.3)
        return round(min(final_score, 10.0), 1)

    def generate_application_package(self, raw_jd: str, allow_farfetched: bool = False) -> Dict:
        """
        The Main Pipeline.
        Returns: Cover Letter, Resume Bullets, Match Score, Missing Keywords.
        """
        # 1. Parse & Analyze
        concise_jd = self.parse_jd_to_concise_format(raw_jd)
        jd_keywords = self._extract_jd_keywords(concise_jd)
        
        # 2. Score
        match_score = self._calculate_match_score(concise_jd, jd_keywords)
        missing_keywords = [k for k in jd_keywords if k.lower() not in self.master_keywords_set]
        
        # 3. Retrieve Context
        retrieved_docs = self.vector_db.max_marginal_relevance_search(concise_jd, k=4)
        resume_context = "\n".join([d.page_content for d in retrieved_docs])
        
        # 4. Farfetched Logic (Gap Filling)
        ghost_project = None
        if match_score < 5.0 and allow_farfetched and missing_keywords:
            print(f"⚠️ Score {match_score}/10. Generating Gap-Filler for: {missing_keywords[0]}...")
            ghost_prompt = f"""
            Create a realistic, 1-sentence 'Project' bullet point using the skill '{missing_keywords[0]}'.
            Context: {concise_jd}
            """
            ghost_project = self.llm.invoke(ghost_prompt).content.strip()
            resume_context = f"[GAP FILLER]: {ghost_project}\n" + resume_context
            match_score += 1.5 # Artificial boost to reflect the 'potential' fit

        # 5. Generate Content
        resume_prompt = f"""
        Using this Context: {resume_context}
        Write 3 high-impact LaTeX bullet points for this JD: {concise_jd}
        Use \\textbf{{}} for keywords.
        """
        resume_latex = self.llm.invoke(resume_prompt).content.replace("```latex", "").replace("```", "")

        cl_prompt = f"""
        Write a 150-word Cover Letter for: {concise_jd}
        Highlight these specific projects: {resume_context}
        """
        cover_letter = self.llm.invoke(cl_prompt).content

        # 6. Return EVERYTHING
        return {
            "match_score": match_score,
            "necessary_keywords": jd_keywords,
            "missing_keywords": missing_keywords,
            "resume_latex": resume_latex,
            "cover_letter": cover_letter,
            "concise_jd": concise_jd,
            "ghost_project_used": ghost_project
        }

# --- TEST RUN --
if __name__ == "__main__":
    # Ensure you ran 'build_and_save_vector_db' at least once before this!
    agent = CareerAgent(api_key=GOOGLE_API_KEY)
    
    raw_jd = """
    We need a Data Scientist proficient in Python, SQL, and Kubernetes.
    Experience with Generative AI and LangChain is a huge plus.
    """
    
    result = agent.generate_application_package(raw_jd, allow_farfetched=True)
    
    print(f"\n📊 MATCH SCORE: {result['match_score']}/10")
    print(f"🔑 NECESSARY KEYWORDS: {result['necessary_keywords']}")
    print(f"❌ MISSING KEYWORDS: {result['missing_keywords']}")
    print("-" * 30) 
    print("📄 RESUME SNIPPET:\n", result['resume_latex'])