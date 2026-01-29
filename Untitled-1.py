import csv

# Define the structured data from your resume
resume_data = [
    # --- SUMMARY ---
    {
        "Category": "Summary",
        "Description": "Data Scientist (1.5+ yrs) specializing in GenAI NL2SQL, NLP automation, RFM/behavioral analytics, and pricing sales optimization. Proficient in Python, SQL, PySpark, and Databricks.",
        "Keywords": "GenAI, NL2SQL, NLP, Behavioral Analytics, Pricing Optimization, Python, SQL, PySpark, Databricks"
    },
    
    # --- SKILLS ---
    {
        "Category": "Skills - Technical",
        "Description": "Technical proficiency in Python, SQL, PySpark, Databricks, Pandas, NumPy, Performance Testing, RPA, and Automation Testing.",
        "Keywords": "Python, SQL, PySpark, Databricks, Pandas, NumPy, Performance Testing, RPA, Automation"
    },
    {
        "Category": "Skills - ML/AI",
        "Description": "Data Science & ML expertise including Generative AI (LLM Integration, NL2SQL), NLP (Text Analysis), RFM Segmentation, Cohort Analysis, Feature Engineering, and EDA.",
        "Keywords": "Generative AI, LLM, NL2SQL, NLP, RFM Segmentation, Cohort Analysis, Feature Engineering, EDA"
    },
    {
        "Category": "Skills - Tools",
        "Description": "Tools & Visualization expertise: Streamlit, Power BI, OpenCV, Matplotlib, HTML/CSS, Git, LoadRunner/NeoLoad.",
        "Keywords": "Streamlit, Power BI, OpenCV, Matplotlib, Git, LoadRunner, NeoLoad"
    },

    # --- WORK EXPERIENCE: TRENT (Split into distinct projects for better retrieval) ---
    {
        "Category": "Work Experience - TRENT",
        "Description": "Engineered and deployed a Bill Penetration Chatbot using a Gen AI NL2SQL endpoint and Streamlit, significantly reducing stakeholder manual analysis time.",
        "Keywords": "GenAI, NL2SQL, Chatbot, Streamlit, Automation, Python"
    },
    {
        "Category": "Work Experience - TRENT",
        "Description": "Developed NLP pipeline for customer and Google Map review analysis; eliminated manual work and increased reporting frequency from monthly to weekly.",
        "Keywords": "NLP, Pipeline, Text Analysis, Google Maps API, Automation, Reporting"
    },
    {
        "Category": "Work Experience - TRENT",
        "Description": "Designed and implemented a foundational CDP table in Databricks (incl. RFM tags and KPIs), reducing query development time and increasing team delivery rate by 80%.",
        "Keywords": "Databricks, CDP, RFM Analysis, KPIs, SQL, Data Engineering"
    },
    {
        "Category": "Work Experience - TRENT",
        "Description": "Extracted campaign customer cohorts via RFM analysis; influenced margin-improving pricing strategy while maintaining the target Rate of Sales.",
        "Keywords": "RFM Analysis, Segmentation, Pricing Strategy, Sales Optimization, Cohort Analysis"
    },
    {
        "Category": "Work Experience - TRENT",
        "Description": "Conducted comprehensive analysis that directly influenced brand strategy (Westside and Zudio) and tailored customer communications.",
        "Keywords": "Behavioral Analysis, Brand Strategy, Customer Insights, Communication"
    },

    # --- WORK EXPERIENCE: AMDOCS ---
    {
        "Category": "Work Experience - AMDOCS",
        "Description": "Executed query performance optimization for large-scale ERP systems, focusing on large dataset handling and data processing throughput.",
        "Keywords": "Performance Optimization, SQL, ERP, Large Datasets, Query Tuning"
    },
    {
        "Category": "Work Experience - AMDOCS",
        "Description": "Optimized and ran load tests for telecom clients (Rogers Canada) to ensure system scalability and stable handling of high transaction volumes.",
        "Keywords": "Load Testing, Scalability, Telecom, Transaction Handling"
    },
    {
        "Category": "Work Experience - AMDOCS",
        "Description": "Automated pre-test validations using Python, Selenium, and WinRM, and developed data visualization dashboards to report complex performance metrics.",
        "Keywords": "Python, Selenium, WinRM, Automation, Visualization, Dashboards"
    },

    # --- WORK EXPERIENCE: VODAFONE ---
    {
        "Category": "Work Experience - Vodafone",
        "Description": "Created a Recharge Analysis System Dashboard using Python, leveraging NumPy, Pandas, and Streamlit.",
        "Keywords": "Dashboard, Python, NumPy, Pandas, Streamlit, Data Visualization"
    },

    # --- CERTIFICATIONS & PUBLICATIONS ---
    {
        "Category": "Publication",
        "Description": "Publication: 'An Exploration of Shed Management Digitization for the Indian Railways' - International Conference on information systems and management science (ISMS2023).",
        "Keywords": "Publication, Research, Digitization, Indian Railways, ISMS2023"
    },
    {
        "Category": "Certification",
        "Description": "Microsoft Certified: Azure Data Fundamentals.",
        "Keywords": "Azure, Cloud Computing, Data Fundamentals, Microsoft"
    },
    {
        "Category": "Certification",
        "Description": "Google Data Analytics Certificates: Regression Analysis & Go Beyond the Numbers.",
        "Keywords": "Regression Analysis, Data Insights, Statistics, Google Certification"
    }
]

# Write to CSV
csv_file = "master.csv"
with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["Category", "Description", "Keywords"])
    writer.writeheader()
    writer.writerows(resume_data)

print(f"✅ '{csv_file}' has been created successfully!")