<div align="center">

<a href="https://linkedin.com/in/abhinav-anand-865926300">
  <img src="./profile-portrait.png" width="130" height="130" alt="Abhinav Anand" />
</a>

# Abhinav Anand

### AI/ML Engineer in Progress · Computer Vision · NLP · GenAI

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=2600&pause=1200&color=00C9FF&center=true&vCenter=true&width=600&lines=Data+%E2%86%92+Model+%E2%86%92+API+%E2%86%92+Product;Computer+Vision+and+Document+Forensics;LLM+Pipelines+with+Deterministic+Fallbacks;Explainable+Machine+Learning" alt="Technical focus" />

<p>
  <a href="https://coderabhinavanand.netlify.app/"><img src="https://img.shields.io/badge/Portfolio-00C9FF?style=for-the-badge&labelColor=0D1117" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/abhinav-anand-865926300"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:abhinavanand9996@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

<img src="./whoami-card.svg" width="100%" alt="AI engineer snapshot" />

</div>

---

## `whoami`

```yaml
name: Abhinav Anand
education: B.Tech CSE (AI & ML), Lovely Professional University, 2025-2029
focus: [Computer Vision, NLP, Generative AI, Applied ML]
approach: Take ideas past the notebook into APIs and usable interfaces
open_to: AI/ML engineering internships, applied ML and CV roles, open-source work
```

---

## Featured Systems

| Project | Problem | Core techniques | Links |
| :--- | :--- | :--- | :--- |
| **DocuShield AI** | Screening identity documents for forgery | OCR, ELA, ORB + RANSAC, checksums | [Code](https://github.com/abhinavbuilds2005/DocuShield) |
| **ATS Resume Analyzer** | Resume to job description gap analysis | Embeddings, spaCy, LLM | [Code](https://github.com/abhinavbuilds2005/ATS-RESUME-ANALYZER) |
| **PresentAI** | Biometric classroom attendance | Face embeddings, voice prints | [Code](https://github.com/abhinavbuilds2005/AI-Powered-Attendance-Platform) |
| **CreditWise** | Interpretable loan risk scoring | Logistic Regression, SHAP | [Live](https://credishield-one.vercel.app) · [Code](https://github.com/abhinavbuilds2005/credit-wise-loan-system) |
| **SmartCart** | Customer segmentation and churn | K-Means, PCA | [Code](https://github.com/abhinavbuilds2005/Smartcart-Recommendation-system) |

---

### 🔐 DocuShield AI · Multimodal Document Forensics

`FastAPI` `React 18` `EasyOCR` `OpenCV` `Docker`

```mermaid
flowchart LR
    A[Document] --> B[Classification]
    B --> C[OCR]
    B --> D[Image Forensics<br/>ELA · Copy-Move · Blur]
    C --> E[Integrity Checks<br/>MRZ · Verhoeff]
    C --> F[Evidence Fusion]
    D --> F
    E --> F
    F --> G[Risk Score + Evidence<br/>for human review]
```

<details>
<summary><b>Engineering details</b></summary>

- Handles 5 document categories: passports, visas, national IDs, driving licences and travel permits
- Detects manipulation with Error Level Analysis, ORB + RANSAC copy-move detection and Laplacian variance
- Validates ICAO 9303 MRZ check digits (7-3-1 weighting) and Aadhaar Verhoeff checksums
- 179 automated tests covering endpoints, payload limits, path traversal and decompression safety
- Pilot benchmark: all 20 documents (10 authentic, 10 manipulated) classified correctly. This is a small, controlled set and not a measure of real-world accuracy

</details>

---

### 📄 ATS Resume Analyzer · Semantic Career Intelligence

`FastAPI` `spaCy` `Sentence Transformers` `Groq Llama 3.1` `Supabase` `WeasyPrint`

```mermaid
flowchart LR
    A[PDF / DOCX] --> B[Text Extraction]
    B --> C{LLM available?}
    C -- yes --> D[Groq Analysis]
    C -- no --> E[Rule-based NLP]
    B --> F[Chunked Embeddings<br/>vs Job Description]
    D --> G[Weighted Score]
    E --> G
    F --> G
```

<details>
<summary><b>Engineering details</b></summary>

- Scoring: formatting 20%, keywords 25%, content impact 25%, skill validation 15%, privacy 15%
- Rolling chunked embeddings (`all-MiniLM-L6-v2`) avoid losing text to truncation
- Flags skills that are listed but not supported by the experience section
- Falls back to deterministic extraction when the LLM API is unavailable
- Supabase JWT auth isolates user history; excess personal information is flagged

</details>

---

### 🎓 PresentAI · Biometric Attendance

`FastAPI` `dlib` `SVM` `Resemblyzer` `Supabase`

```mermaid
flowchart LR
    A[Camera] --> B[128-d Face Embedding] --> D[Identity Match]
    C[Microphone] --> E[Voice Embedding] --> D
    D --> F[(Supabase)] --> G[Analytics + CSV]
```

<details>
<summary><b>Engineering details</b></summary>

- QR-code self-enrollment and passwordless FaceID login
- Marks several students from one classroom snapshot or audio recording
- Attendance timelines with one-click CSV export

</details>

---

### 🏦 CreditWise · Explainable Risk Scoring

`Scikit-learn` `Logistic Regression` `SHAP` `Streamlit`

- Engineered debt-to-income and credit score variance features
- Shows model confidence and per-applicant SHAP risk drivers instead of a bare yes/no

### 🛒 SmartCart · Customer Intelligence

`Scikit-learn` `K-Means` `PCA` `Streamlit`

- Segments purchase behaviour and links clusters to churn probability and retention actions
- Surfaces PCA explained variance in the UI for cluster exploration

---

## Tech Stack

| Layer | Tools |
| :--- | :--- |
| **Languages** | Python · C++ · SQL · JavaScript |
| **ML / DL** | Scikit-learn · PyTorch · NumPy · Pandas |
| **Vision** | OpenCV · EasyOCR · dlib |
| **NLP / GenAI** | spaCy · Sentence Transformers · Hugging Face · LangChain · Groq |
| **Serving / Data** | FastAPI · Docker · Streamlit · Supabase (PostgreSQL) |
| **Tooling** | Git · Linux · VS Code · Jupyter |

---

## Engineering Principles

- **Baseline first:** earn model complexity with measured improvement
- **Explain the output:** show evidence and confidence, not only a verdict
- **Plan for failure:** keep a fallback when an external model or API is down
- **State the limits:** report what a benchmark does and does not prove

---

## Currently Exploring

- Retrieval-Augmented Generation, rerankers and agent loops
- Containerized inference services with structured validation
- Stronger evaluation for image tampering and biometric systems
- Data structures and algorithms in C++

---

## Certifications

- **SQL (Advanced)**, HackerRank
- **Introduction to Artificial Intelligence**, Infosys Springboard
- **Machine Learning Foundations**, course certificate

---

## GitHub Activity

<div align="center">

<img src="https://github-stats-extended.vercel.app/api?username=abhinavbuilds2005&show_icons=true&hide_border=true&bg_color=0D1117&title_color=00C9FF&icon_color=7C3AED&text_color=F5F7FA&cache_seconds=1800" height="165" alt="GitHub stats" />
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=abhinavbuilds2005&layout=compact&hide_border=true&bg_color=0D1117&title_color=00C9FF&text_color=F5F7FA&cache_seconds=1800&hide=jupyter%20notebook" height="165" alt="Top languages" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake-dark.svg" width="100%" />
</picture>

**Building one intelligent system at a time.**

</div>
