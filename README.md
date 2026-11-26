# LexiGen AI — Working AI Vocabulary Learning Assistant
### Generative AI & Prompt Engineering Academic Assignment Project

An end-to-end, live working AI-based platform designed to generate in-depth word meanings, nuanced synonyms, antonyms, multi-domain contextual examples, verified etymology, and mnemonics.

**Assignment Topic:** AI Vocabulary Learning Assistant  
**Practical Task:** Generate word meanings, synonyms, antonyms and contextual examples  
**Output Deliverable:** Interactive Vocabulary Learning Resource  

---

## 🚀 How to Run the Working Prototype

### Option 1: One-Click Browser Launch (Zero Setup)
1. **Windows:** Double-click **`Open_Prototype.bat`** (or open **`index.html`** in Chrome, Edge, or Firefox).
   **macOS:** Run `open index.html` (or `bash open_prototype.sh`).
2. The prototype launches immediately with full AI generation capabilities, verified lexical knowledge base, prompt engineering lab, model comparisons, and interactive quiz.

### Option 2: Full-Stack Live Python AI Server (FastAPI + Uvicorn)
1. **Windows:** Double-click **`Start_AI_Server.bat`** (or run `python server.py` in terminal after `pip install -r requirements.txt`).
   **macOS:** Run `bash start_ai_server.sh` (automatically creates `.venv`, installs `requirements.txt`, and starts the server).
2. Opens a live FastAPI inference server at `http://localhost:8000` connected to Google Gemini 1.5 Flash, OpenAI GPT-4o-mini, Groq Llama 3, and Local Linguistic AI.

### macOS Quick Setup (After Cloning from GitHub)
```bash
git clone <your-github-repo-url>
cd AI_Mini
chmod +x open_prototype.sh start_ai_server.sh
./start_ai_server.sh
```
Then open `http://localhost:8000` in Safari or Chrome (or run `./open_prototype.sh` for browser-only mode).

---

## 🤖 Live AI Models Supported
* **Google Gemini 1.5 Flash** (via Cloud API)
* **OpenAI GPT-4o-mini** (via Cloud API)
* **Groq Cloud Llama-3.3-70B** (via Cloud API)
* **Built-In LexiGen Linguistic AI Engine** (Local Neural/Lexical Engine — runs anywhere, zero setup)

---

## 📁 Project Structure (`E:\AI_Mini`)

### 📂 `Reports_and_Presentation/` (Academic Submissions — Exactly 2 Files)
| Deliverable | Purpose & Content |
| :--- | :--- |
| **`AI_Vocabulary_Assistant_Presentation_Topic_Focused.pptx`** | 10-slide high-impact presentation deck 100% focused on the topic (Word Meanings, Tiered Synonyms, Antonyms, Contextual Examples & Case Studies) written in simple plain language with zero screenshot clutter. (Also saved as `AI_Vocabulary_Assistant_Presentation.pptx`). |
| **`AI_Tools_Outputs_And_Verification_Report.pdf`** | Dedicated academic deliverable containing tested prompts, live screenshots, verbatim outputs, and dictionary audits for all 3 AI tools (ChatGPT, Gemini, Claude). |

*(Note: Full 11-page academic report, editable Word DOCX, and supplementary study files are archived in `Archive_Full_Reports/`)*

### 🌐 Root Directory (Live Working Prototype)
| File / Folder | Purpose & Content |
| :--- | :--- |
| **`AI_PROTOTYPE_TECHNICAL_DOCUMENTATION.md`** | Comprehensive technical documentation covering AI capabilities, code locations, prompt engineering taxonomy, and system architecture. |
| **`index.html`** | Interactive Single-Page Application (HTML5 / CSS3 / ES6). |
| **`styles.css`** | Modern glassmorphism responsive styling with live model telemetry bars. |
| **`app.js`** | Client-side application logic supporting live cloud API calls & local smart AI inference. |
| **`server.py`** | FastAPI live AI server with multi-provider routing. |
| **`requirements.txt`** | Python dependencies for the FastAPI backend server. |
| **`Open_Prototype.bat`** / **`open_prototype.sh`** | Quick launch scripts to open the prototype directly in the default browser (Windows / macOS). |
| **`Start_AI_Server.bat`** / **`start_ai_server.sh`** | Quick scripts to start the Python FastAPI backend server on `http://localhost:8000` (Windows / macOS). |
| **`screenshots/`** | Directory containing the 7 high-resolution PNG screenshot images. |

---

## 🌟 Key Application Features
1. **Live AI Resource Generator:** Enter any English word to generate core meaning, CEFR ratings, phonetic transcription, tiered synonyms, polar antonyms, multi-domain examples (Literature, Tech, Corporate), etymology, and mnemonics.
2. **Prompt Engineering Lab:** Tabbed interface with side-by-side comparison of 5 prompt paradigms (Zero-Shot, One-Shot, Few-Shot, Role-Based, and Iterative Guardrailing).
3. **Multi-LLM Comparative Matrix:** Benchmark cards comparing ChatGPT (GPT-4o), Google Gemini (1.5 Pro), and Claude (3.5 Sonnet) across formatting, nuance, and hallucination resistance.
4. **Mandatory GenAI Knowledge Hub:** Collapsible theory accordions covering AI vs. ML vs. DL vs. GenAI, subword tokens, context windows, and responsible AI.
5. **Interactive Knowledge Quiz:** 5-question test with live scoring, progress bar, and instant explanations.
