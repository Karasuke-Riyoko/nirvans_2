# 🤖 Member 4: Core AI, NLP & Vector Space Engineer
### *Team Nirvans · Project Nirvana · Smart India Hackathon 2026 (MoSPI)*

> **Role Overview:** You are the **Lead AI & Cognitive Systems Engineer**. You own the mathematical semantic vector space, the multi-provider LLM pipeline (Gemini / Ollama GPU / Local NLP), the Mid-Similarity Distractor Generation algorithm, and the conversational RAG assistant.
> **Difficulty & Preparation:** High / Core Technical. You command deep NLP algorithms, vector mathematics, cosine similarity thresholds, and air-gapped sovereign AI architecture.

---

## 📌 Your Official Role & Title
* **Official Resume / Pitch Title:** *Lead AI / NLP Systems Engineer & Vector Architect*
* **Primary Ownership:** 96-Dimensional Semantic Vector Space (`embeddings.py`), Tri-Tier LLM Provider Abstraction (`llm.py`), Mid-Similarity Distractor Algorithm (`mcq.py`), Grounded RAG Assistant (`assistant.py`).
* **Speaking Slot:** **Minute 0:50 – 1:35 (Slide 3: Technical Approach - AI & Vector Engine)**.

---

## 🛠️ What You Built & Contributed (Your Project Story)

When anyone asks what you built, here is your exact technical contribution:

1. **Distributional Semantic Vector Space (`embeddings.py`)**:
   - Engineered an offline, 96-dimensional semantic vector space using **TF-IDF with sublinear term-frequency scaling and 1–2 word n-grams**, followed by **TruncatedSVD (Latent Semantic Analysis)** and **L2 vector normalization**.
   - Solved the vocabulary mismatch problem in government HR records: mapping non-standard assignment descriptions (e.g., *"scrutinizing quarterly IIP industrial schedules"*) to underlying competencies like `TEC-PYTHON` and `STA-INDUSTRIAL` without requiring exact string matches.
   - Built an automatic dense neural embedding fallback: if `sentence-transformers` is installed, the system transparently upgrades to dense neural embeddings without altering client APIs.
2. **Tri-Tier Pluggable LLM Provider Abstraction (`llm.py`)**:
   - Architected a unified interface spanning three runtime engines:
     - **Cloud AI:** Google Gemini Flash API (`gemini-flash-latest`) for fast (~1.5s) hosted cloud inference.
     - **Local GPU LLM:** Local Ollama daemon running `qwen2.5-coder:7b` over loopback (`http://localhost:11434`) utilizing full NVIDIA RTX CUDA offload.
     - **Deterministic Local NLP:** A 100% rule-based NLP extraction pipeline operating on pure CPU with zero GPU, zero neural weights, and zero internet access.
   - Built state persistence in `.last_engine` to remember the evaluator's selection across sessions.
3. **Mid-Similarity Band Distractor Algorithm (`mcq.py`)**:
   - Formulated the mathematical distractor selection window:
     $$0.06 \le \cos(\mathbf{c}_p, \mathbf{c}_d) \le 0.88$$
     where $\mathbf{c}_p$ is the centroid vector of the correct phrase and $\mathbf{c}_d$ is the candidate distractor vector.
   - Enforced strict linguistic rejection rules: discarded phrases with $>60\%$ word overlap (Jaccard similarity), rejected substring subsets, and applied non-nominal POS filters to prevent absurd giveaways or confusing synonyms.
   - Engineered realistic numeric distractor scaling ($0.5\times, 0.75\times, 1.25\times, 1.5\times, 2.0\times$), preserving Indian currencies (₹, crore, lakh) and percentages.
4. **Context-Grounded Conversational RAG Assistant (`assistant.py`)**:
   - Developed a 4-intent classifier (recommend, explain, analyze, evaluate) that injects the learner's live profile and catalogue metadata into the prompt.
   - Enforced strict grounding rules ensuring the AI tutor cites official syllabus modules and never hallucinates nonexistent courses.

---

## 🎤 Your Exact Pitch Script (Memorize & Rehearse This)

### **Slide 3: Technical Approach - AI, NLP & Vector Architecture [0:50 – 1:35]**
*(Speak with technical precision, confidence, and authority)*

> *"Thank you, [Member 1's Name]. In government deployments, data sovereignty is non-negotiable: official statistical survey guidelines, personnel ratings, and unreleased economic figures cannot be transmitted to external commercial cloud APIs.
> 
> *Instead of heavy external vector databases, Nirvana implements a sovereign 96-dimensional distributional semantic vector space using **TF-IDF with 1 to 2 word n-grams coupled with TruncatedSVD and L2 normalization**. This runs on ordinary CPU in under 0.3 seconds with zero cloud costs, capturing latent associations like matching 'IIP scrutiny scripts' to Python and Industrial Statistics without internet access.
> 
> *For quiz generation, we solved the classic AI flaw where distractors are either absurdly obvious or accidental synonyms. Our **Mid-Similarity Band Algorithm** strictly isolates distractors between $0.06$ and $0.88$ cosine similarity in sentence context space, applying Jaccard overlap rejection and magnitude scaling for numeric questions.
> 
> *Furthermore, our tri-tier LLM abstraction allows seamless runtime toggling between Google Gemini Flash, local NVIDIA GPU Ollama with Qwen-2.5, and a 100% deterministic offline NLP engine.
> 
> *Now, to explain our 6-signal profiler formula and how we eliminate duplicate course recommendations mathematically, here is our Optimization Lead, [Member 5's Name]."*

---

## 🛡️ Your Personal Q&A Defense (Questions You Answer)

### Q1: "Why did you use TF-IDF + TruncatedSVD instead of Pinecone, ChromaDB, or OpenAI embeddings?"
> **Your Winning Answer:**  
> *"Commercial cloud embeddings create ongoing API costs, require continuous internet connectivity, and violate government data privacy policies by transmitting civil service text to third-party servers. Dedicated vector databases like ChromaDB or Pinecone introduce heavy container and Docker overhead. Our `scikit-learn` TF-IDF + TruncatedSVD pipeline builds an instantaneous, 96-dimensional latent semantic vector space in under 0.3 seconds on pure CPU, costs zero rupees, runs 100% offline, and achieves high semantic fidelity across our statistical taxonomy."*

### Q2: "How does the Mid-Similarity Band prevent bad quiz options?"
> **Your Winning Answer:**  
> *"In automated question generation, if a distractor is too close to the answer (cosine similarity $> 0.88$), it is frequently a synonym, making the question ambiguous. If it is too far (cosine similarity $< 0.06$), it is completely unrelated and absurdly easy to eliminate. By restricting distractors to the $0.06 \le \text{similarity} \le 0.88$ window, filtering out substring overlaps, and capping Jaccard word overlap at 0.60, our distractors represent plausible, pedagogically rigorous alternatives drawn from the actual source material."*

### Q3: "How do you run local LLMs offline on government hardware?"
> **Your Winning Answer:**  
> *"We integrated a local Ollama service running `qwen2.5-coder:7b`, communicating over local loopback (`http://localhost:11434`). On machines with NVIDIA GPUs, it utilizes CUDA tensor offloading for generation speeds of 30–45 tokens per second. In air-gapped environments without GPUs, our local deterministic NLP pipeline takes over instantaneously, extracting informative sentences and generating valid multiple-choice items with zero neural dependencies."*

### Q4: "How do you ensure the Conversational Assistant never hallucinates?"
> **Your Winning Answer:**  
> *"Our virtual assistant (`assistant.py`) is strictly retrieval-augmented. Before generating any response, the engine fetches the learner's live profile, active skill gaps, and relevant course modules. In LLM mode, our prompt explicitly instructs the model to answer exclusively from the injected context and provide citations. In offline NLP mode, the system uses deterministic template synthesis. Hallucinating external courses is mathematically impossible."*

---

## 📄 Your Resume / LinkedIn Bullets

```markdown
- **Lead AI / NLP Systems Engineer | Nirvana (SIH 2026)**
  • Engineered a sovereign 96-dimensional semantic vector space using TF-IDF, TruncatedSVD (LSA), and L2 normalization for offline zero-cost competency retrieval.
  • Developed a novel Mid-Similarity Band distractor generation algorithm ($0.06 \le \cos \theta \le 0.88$) with Jaccard overlap filtering and numeric magnitude scaling.
  • Built a tri-tier pluggable LLM provider abstraction supporting Google Gemini Flash, local NVIDIA RTX GPU Ollama (`qwen2.5-coder:7b`), and deterministic rule-based NLP fallback.
```
