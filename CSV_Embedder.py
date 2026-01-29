import sys
import os
import csv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

# --- CONFIG ---
GOOGLE_API_KEY = "AIzaSyBCL06onES7bx0b5-j9xqhidYcLV-QdrX0"
DB_PATH = "faiss_index_store"  # Folder where we save the DB

def build_and_save_vector_db(csv_path: str):
    """
    ADMIN FUNCTION: Run this ONLY when you update 'master.csv'.
    It reads the CSV, creates embeddings, and saves the Index to disk.
    """
    if not os.path.exists(csv_path):
        print("❌ CSV not found.")
        return

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004", 
        google_api_key=GOOGLE_API_KEY
    )

    documents = []
    print("📂 Reading CSV...")
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # We embed the "Rich Context" but keep metadata separate
            content = f"Category: {row['Category']} | Skills: {row['Keywords']} | Detail: {row['Description']}"
            doc = Document(page_content=content, metadata=row)
            documents.append(doc)

    print(f"🧠 Vectorizing {len(documents)} items (this may take a moment)...")
    vector_db = FAISS.from_documents(documents, embeddings)
    
    # Save to local folder
    vector_db.save_local(DB_PATH)
    print(f"✅ Database saved to local folder: '{DB_PATH}/'")

if __name__ == "__main__":
    
    print(f"Do you want to Vectorize your work(CSV)?\n Y for Yes \n N for No\n[This Step needs to be done only once or when u have Updated your CSV]\n")
    ip=input('Your Input is =')
    if ip == 'Y':
        build_and_save_vector_db("Master.csv")
    elif ip == 'N':
        sys.exit()
    else:
        print('Unexpected Input') 
    