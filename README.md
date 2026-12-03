<div align="center">
  <!-- <img src="./abhinav_github_banner_v2.png" width="100%" alt="Abhinav Anand — AI/ML Engineer Banner" /> -->
  <br />
  <a href="https://linkedin.com/in/abhinav-anand-865926300">
    <img src="./profile-portrait.png" width="128" height="128" alt="Abhinav Anand" />
  </a>

  <h1>Abhinav Anand</h1>
  <h3>AI/ML Engineer · Computer Vision · Generative AI · Production ML Systems</h3>

  <p>
    <em>Designing end-to-end machine learning systems—from forensic vision and biometric embeddings to resilient, containerized inference APIs.</em>
  </p>

  <p>
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=15&duration=2400&pause=1000&color=00E5FF&center=true&vCenter=true&width=600&lines=Multimodal+Computer+Vision+%26+Forensics;Production+RAG+%26+Resilient+LLM+Pipelines;Biometric+Embeddings+%26+Explainable+ML;FastAPI+%C2%B7+Docker+%C2%B7+End-to-End+AI+Systems" alt="Technical Focus Areas" />
  </p>

  <p>
    <a href="https://coderabhinavanand.netlify.app/"><img src="https://img.shields.io/badge/Portfolio-Live_Site-00E5FF?style=for-the-badge&labelColor=0D1117" alt="Portfolio" /></a>
    <a href="https://linkedin.com/in/abhinav-anand-865926300"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&labelColor=0D1117&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
    <a href="mailto:abhinavanand9996@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-10B981?style=for-the-badge&labelColor=0D1117&logo=gmail&logoColor=white" alt="Email" /></a>
    <a href="https://github.com/abhinavbuilds2005"><img src="https://img.shields.io/badge/GitHub-abhinavbuilds2005-38BDF8?style=for-the-badge&labelColor=0D1117&logo=github&logoColor=white" alt="GitHub" /></a>
  </p>

  <p>
    <img src="./whoami-card.svg" width="100%" alt="Abhinav Anand — AI Engineer Snapshot" />
  </p>
</div>

---

## ⚡ Engineering Profile

> **"Models are prototypes until they survive bad inputs, latency budgets, and production traffic."**

I am a **B.Tech CSE (AI & ML)** undergraduate at **Lovely Professional University (2025–2029)** focused on applied machine learning and AI systems engineering. My work moves past static notebooks into deployed software—combining algorithmic verification, vector representations, explainable modeling, and containerized REST APIs backed by automated test suites.

| Domain | Modeling & Algorithms | Systems & Production Scope |
| :--- | :--- | :--- |
| **Computer Vision & Forensics** | Error Level Analysis (ELA), ORB + RANSAC copy-move detection, Laplacian variance, OCR | Multimodal evidence fusion, document verification pipelines, real-time camera streams |
| **Generative AI & NLP** | Rolling-window RAG, dense semantic embeddings (`all-MiniLM-L6-v2`), spaCy tokenization | Groq Llama 3.1 orchestration, deterministic fallback pipelines, PII boundary checks |
| **Biometrics & Deep Learning** | 128-d facial manifolds (`dlib`), acoustic speaker embeddings (`Resemblyzer`), SVMs | Low-latency multi-face/voice attendance, passwordless FaceID auth |
| **Applied ML & Explainability** | Logistic Regression, K-Means, PCA, custom feature pipelines, SHAP attribution | Real-time risk scoring dashboards, segment-level churn analytics |
| **AI Infrastructure** | Automated API & security testing, input sanitization, schema validation | FastAPI microservices, Docker containers, Supabase (PostgreSQL), CI/CD |

---

## 🚀 Featured Production AI Systems

### 1. 🔐 DocuShield AI — Multimodal Identity & Forensic Screening
**`FastAPI` `React 18` `OpenCV` `EasyOCR` `Docker` `Python`** · [💻 Repository](https://github.com/abhinavbuilds2005)

End-to-end forensic verification engine that classifies identity documents across 5 categories (Passports, Visas, National IDs, Driving Licences, Travel Permits) and detects digital tampering with calibrated risk scoring.

<details>
<summary><b>View Architecture, Forensics & Benchmark Details</b></summary>
<br/>

- **Image Forensics:** Combines Error Level Analysis (ELA), ORB + RANSAC copy-move manipulation detection, and Laplacian blur/quality variance.
- **Algorithmic Integrity:** Validates ICAO Doc 9303 MRZ 7-3-1 weighted modulus check digits and 12-digit Verhoeff checksums ($D_5$ dihedral group).
- **Hierarchical Evidence Fusion:** Aggregates text, forensic, and identity integrity signals into auditable evidence payloads for human reviewers.
- **Verification & Security:** Backed by **179 automated tests** covering endpoint contracts, payload limits, path-traversal prevention, and decompression bomb guards; achieved **100% classification accuracy** on a scoped 20-document forensic benchmark (10 authentic, 10 manipulated).

</details>

---

### 2. 📄 ATS Resume Analyzer — Heuristic Scorer & Semantic Gap Engine
**`FastAPI` `Sentence Transformers` `Groq (Llama 3.1)` `spaCy` `Supabase` `WeasyPrint`** · [💻 Repository](https://github.com/abhinavbuilds2005)

Career intelligence engine that parses PDF/DOCX resumes, validates claimed skills against work history, and scores alignment against target job descriptions.

<details>
<summary><b>View RAG Architecture & Resilience Details</b></summary>
<br/>

- **Chunked Semantic Matching:** Uses rolling embedding windows via `all-MiniLM-L6-v2` to eliminate 5,000-character truncation loss on long job descriptions.
- **Weighted Multi-Dimensional Scoring:** Evaluates formatting (20%), keyword match (25%), impact (25%), skill-to-experience substantiation (15%), and privacy compliance (15%).
- **Zero-Downtime Fallback:** Automatically degrades from Groq Llama 3.1 synthesis to deterministic rule-based NLP extraction during API throttling or outages.
- **Security & Privacy:** Enforces Supabase JWT tenant isolation and flags high-risk PII (street addresses, postal codes) while preserving city/state context.

</details>

---

### 3. 🎓 PresentAI — Multimodal Biometric Attendance Platform
**`FastAPI` `dlib` `Resemblyzer` `SVM` `Supabase (PostgreSQL)` `WebCam/Audio APIs`** · [💻 Repository](https://github.com/abhinavbuilds2005)

Low-latency classroom identification platform pairing real-time facial recognition with acoustic speaker verification and QR-based student self-enrollment.

<details>
<summary><b>View Biometric Pipeline Details</b></summary>
<br/>

- **Dual-Modality Verification:** Matches 128-dimensional facial embeddings (Euclidean distance thresholding) alongside acoustic voice prints for simultaneous multi-student attendance.
- **Passwordless Auth & Reporting:** Supports FaceID student login, aggregated attendance timelines, and one-click CSV exports persisted in Supabase PostgreSQL.

</details>

---

### 4. 🏦 CreditWise — Explainable Loan Default & Risk Scoring
**`Python` `Scikit-learn` `SHAP` `Streamlit`** · [🌐 Live App](https://coderabhinavanand.netlify.app/) · [💻 Repository](https://github.com/abhinavbuilds2005)

Real-time credit risk scoring application replacing black-box loan approvals with calibrated default probabilities and feature-level explainability.

<details>
<summary><b>View Modeling & Explainability Details</b></summary>
<br/>

- **Feature Engineering:** Computes debt-to-income ratios, credit score variances, scaling, and categorical encodings inside a unified inference pipeline.
- **Interpretable AI:** Surfaces per-applicant SHAP (SHapley Additive exPlanations) values directly in the UI to expose primary approval and risk drivers.

</details>

---

### 5. 🛒 SmartCart — Predictive Churn & Customer Segmentation
**`Python` `Scikit-learn` `K-Means` `PCA` `Streamlit`** · [💻 Repository](https://github.com/abhinavbuilds2005)

Unsupervised customer intelligence platform that clusters purchasing behavior to isolate high-value cohorts and flag early churn signals.

<details>
<summary><b>View Clustering & Analytics Details</b></summary>
<br/>

- **Interactive Dimensionality Reduction:** Applies PCA with explained variance ratios surfaced directly in the dashboard for cluster inspection.
- **Actionable Retention:** Maps K-Means behavioral clusters to segment-level churn probabilities to drive targeted retention playbooks.

</details>

---

## ⚙️ Production AI Architecture Pattern

Every system I ship follows a reproducible engineering lifecycle—prioritizing data validation, measurable evaluation, and fault-tolerant serving:

```mermaid
flowchart LR
    A["Raw Multimodal Data"] --> B["Validation & Feature Pipeline"]
    B --> C["Training / Vector Embeddings"]
    C --> D["Eval & SHAP / Forensics"]
    D --> E["FastAPI + Docker"]
    E --> F["Deterministic Fallbacks & Logs"]
```

---

## 🛠️ Tech Stack

```yaml
languages:      [Python, C++, SQL, JavaScript]
ml_and_dl:      [PyTorch, Scikit-learn, NumPy, Pandas, OpenCV, dlib, SHAP]
genai_and_nlp:  [Sentence Transformers, spaCy, Groq (Llama 3.1), Hugging Face, LangChain]
backend_and_db: [FastAPI, Supabase (PostgreSQL), Docker, Streamlit, REST APIs]
tooling:        [Git, GitHub, Linux/Bash, VS Code, Pytest]
```

<p align="center">
  <img src="https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=00E5FF" alt="Python" />
  <img src="https://img.shields.io/badge/C++-0D1117?style=flat-square&logo=cplusplus&logoColor=00E5FF" alt="C++" />
  <img src="https://img.shields.io/badge/PyTorch-0D1117?style=flat-square&logo=pytorch&logoColor=EE4C2C" alt="PyTorch" />
  <img src="https://img.shields.io/badge/Scikit--Learn-0D1117?style=flat-square&logo=scikitlearn&logoColor=F7931E" alt="Scikit-Learn" />
  <img src="https://img.shields.io/badge/OpenCV-0D1117?style=flat-square&logo=opencv&logoColor=10B981" alt="OpenCV" />
  <img src="https://img.shields.io/badge/FastAPI-0D1117?style=flat-square&logo=fastapi&logoColor=009688" alt="FastAPI" />
  <img src="https://img.shields.io/badge/PostgreSQL-0D1117?style=flat-square&logo=postgresql&logoColor=38BDF8" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Docker-0D1117?style=flat-square&logo=docker&logoColor=2496ED" alt="Docker" />
</p>

---

## 🔬 Active R&D Focus

- **Inference & Microservices:** Building containerized, async FastAPI inference backends with strict Pydantic contracts and automated test coverage.
- **Multimodal Forensics:** Expanding image tampering detection and multi-signal biometric authentication reliability.
- **Advanced RAG & Agents:** Implementing hybrid retrieval, cross-encoder rerankers, and fault-tolerant tool-use loops.
- **Algorithmic Efficiency:** Daily Data Structures & Algorithms optimization in C++.

---

## 📜 Certifications

| Certification | Authority | Status |
| :--- | :--- | :--- |
| **SQL (Advanced)** | HackerRank | Verified |
| **Introduction to Artificial Intelligence** | Infosys Springboard | Verified |
| **Machine Learning Foundations** | Course Certification | Verified |

---

## 📊 GitHub Telemetry

<div align="center">
  <p>
    <img src="https://github-stats-extended.vercel.app/api?username=abhinavbuilds2005&show_icons=true&hide_border=true&bg_color=0D1117&title_color=00E5FF&icon_color=10B981&text_color=E6EDF3&cache_seconds=1800" height="165" alt="Abhinav's GitHub Stats" />
    <img src="https://github-stats-extended.vercel.app/api/top-langs/?username=abhinavbuilds2005&layout=compact&hide_border=true&bg_color=0D1117&title_color=00E5FF&text_color=E6EDF3&cache_seconds=1800&hide=jupyter%20notebook" height="165" alt="Abhinav's Top Languages" />
  </p>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake.svg" />
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/abhinavbuilds2005/abhinavbuilds2005/output/github-snake-dark.svg" width="100%" />
  </picture>
</div>

---

## 🤝 Open to Opportunities

Actively looking for **AI/ML Engineering Internships**, **Applied Computer Vision / GenAI roles**, and high-impact open-source collaborations.

<div align="center">
  <a href="https://coderabhinavanand.netlify.app/"><img src="https://img.shields.io/badge/Portfolio-coderabhinavanand.netlify.app-00E5FF?style=for-the-badge&labelColor=0D1117" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/abhinav-anand-865926300"><img src="https://img.shields.io/badge/LinkedIn-Abhinav_Anand-0A66C2?style=for-the-badge&labelColor=0D1117&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:abhinavanand9996@gmail.com"><img src="https://img.shields.io/badge/Email-abhinavanand9996@gmail.com-10B981?style=for-the-badge&labelColor=0D1117&logo=gmail&logoColor=white" alt="Email" /></a>
</div>
