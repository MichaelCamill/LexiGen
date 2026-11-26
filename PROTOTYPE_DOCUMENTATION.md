# LexiGen AI — Prototype Documentation

Comprehensive technical and functional documentation derived directly from the **LexiGen AI** working prototype in `E:\AI_Mini`.

---

## 1. Project Overview

**LexiGen AI** is an interactive Generative AI & Prompt Engineering prototype built to transform vocabulary study into structured, domain-aware learning resources. As defined in the project specification banner in [`index.html`](file:///E:/AI_Mini/index.html#L69-L91):

* **Assigned Topic:** AI Vocabulary Learning Assistant
* **Practical Task:** Generate word meanings, synonyms, antonyms, and contextual examples
* **Target Output:** Comprehensive Vocabulary Learning Resource

The prototype operates in two modes:
1. **Zero-Setup Static Web App:** Open [`index.html`](file:///E:/AI_Mini/index.html) directly in a browser (via [`Open_Prototype.bat`](file:///E:/AI_Mini/Open_Prototype.bat)) using direct cloud API calls, a curated in-browser knowledge base, a public dictionary API fallback, or a built-in template fallback.
2. **Full-Stack FastAPI Server:** Run [`server.py`](file:///E:/AI_Mini/server.py) (via [`Start_AI_Server.bat`](file:///E:/AI_Mini/Start_AI_Server.bat)) to serve both the static frontend and the `/api/generate` and `/api/health` inference endpoints on `http://localhost:8000` (`127.0.0.1:8000`).

---

## 2. Prototype File Structure

### Core Prototype Files (Root Directory)
| File | Role | Key Responsibilities |
| :--- | :--- | :--- |
| [`index.html`](file:///E:/AI_Mini/index.html) | Single-Page Application UI | Defines the navbar, hero section, assignment specification card, 5 feature sections, and footer. |
| [`styles.css`](file:///E:/AI_Mini/styles.css) | Styling & Responsive Layout | Dark glassmorphism theme (`#0a0e17`), typography (`Plus Jakarta Sans`, `JetBrains Mono`), status animations, and `@media (max-width: 900px)` layout rules. |
| [`app.js`](file:///E:/AI_Mini/app.js) | Client-Side Application Logic | Holds `VOCAB_DATABASE`, `PROMPTS_DATA`, `QUIZ_QUESTIONS`, the 5-tier AI resolution waterfall, direct cloud API connectors, card rendering, clipboard export, accordion, and quiz logic. |
| [`server.py`](file:///E:/AI_Mini/server.py) | FastAPI Inference Backend | Exposes `/api/health` and `/api/generate`, builds engineered prompts, connects to Gemini/OpenAI/Groq APIs, provides local fallback (`KNOWLEDGE_BASE` + `dictionaryapi.dev`), and mounts static files. |
| [`Open_Prototype.bat`](file:///E:/AI_Mini/Open_Prototype.bat) | Windows Quick Launcher | Opens [`index.html`](file:///E:/AI_Mini/index.html) in the default browser with zero backend setup. |
| [`Start_AI_Server.bat`](file:///E:/AI_Mini/Start_AI_Server.bat) | Backend Server Launcher | Executes `python server.py` to start the FastAPI + Uvicorn server on port `8000`. |

### Supporting Project Assets
* [`README.md`](file:///E:/AI_Mini/README.md) — Project overview and quick-start instructions.
* [`AI_PROTOTYPE_TECHNICAL_DOCUMENTATION.md`](file:///E:/AI_Mini/AI_PROTOTYPE_TECHNICAL_DOCUMENTATION.md) — Earlier architecture summary and benchmark notes.
* `screenshots/` — 7 PNG screenshots covering LLM prompt tests (`chatgpt`, `gemini`, `claude/copilot`) and web prototype views (`assistant`, `prompt_lab`, `ai_compare`, `quiz`).
* `scripts/` — Python scripts (`generate_docx.py`, `generate_pdf.py`, `generate_pptx.py`, `generate_comparison_pdf.py`, `generate_tools_verification_pdf.py`) used to build the academic reports and presentations in `Reports_and_Presentation/` and `Archive_Full_Reports/`.

---

## 3. System Architecture & Inference Waterfall

When a user submits a word in the Vocabulary Assistant, [`executeAIGeneration()`](file:///E:/AI_Mini/app.js#L491-L584) measures execution latency with `performance.now()` and resolves the vocabulary resource card through a **5-tier client-side fallback pipeline**:

```mermaid
flowchart TD
    A["User enters word & clicks Generate"] --> B["Tier 1: POST http://localhost:8000/api/generate"]
    B -->|200 OK| Z["Render Result Card + Live Telemetry"]
    B -->|Backend unreachable or error| C{"Tier 2: API Key provided & provider != local?"}
    C -->|gemini| C1["callGeminiClientDirect() -> gemini-1.5-flash"]
    C -->|openai| C2["callOpenAIClientDirect() -> gpt-4o-mini"]
    C -->|groq| C3["callGroqClientDirect() -> llama-3.3-70b-versatile"]
    C1 & C2 & C3 -->|Success| Z
    C -->|No key / local / error| D{"Tier 3: Word in VOCAB_DATABASE?"}
    D -->|Match (14 curated words)| Z
    D -->|Not found| E["Tier 4: fetchPublicLexiconAndSynthesize() via api.dictionaryapi.dev"]
    E -->|200 OK & entry found| Z
    E -->|Not found or offline| F["Tier 5: generateDynamicBreakdown() template"]
    F --> Z
```

### Backend Waterfall ([`server.py`](file:///E:/AI_Mini/server.py#L360-L396))
When Tier 1 (`POST /api/generate`) is reached:
1. If `api_key` is present and `provider` is `"gemini"`, `"openai"`, or `"groq"`, the server calls `call_gemini_api()`, `call_openai_api()`, or `call_groq_api()`.
2. Otherwise (or if the cloud call raises any exception), the server falls back to `generate_local_linguistic_ai(word)`:
   * Checks the 8-word server-side `KNOWLEDGE_BASE`.
   * Queries `https://api.dictionaryapi.dev/api/v2/entries/en/{key}` (5-second timeout).
   * Returns a deterministic template dictionary if the external API is unreachable or returns non-200.

---

## 4. Frontend Modules & Features

The UI in [`index.html`](file:///E:/AI_Mini/index.html) is organized into a sticky navigation bar, hero banner, assignment specification card, and five main sections:

### 4.1 Feature 1: Vocabulary Learning Assistant (`#assistant`)
* **Controls ([`index.html`](file:///E:/AI_Mini/index.html#L101-L157), [`app.js`](file:///E:/AI_Mini/app.js#L435-L489)):**
  * **AI Model Engine (`#aiProviderSelect`):** `gemini` (Google Gemini 1.5 Flash), `openai` (OpenAI GPT-4o-mini), `groq` (Groq Llama 3.3-70B), or `local` (Built-In LexiGen Linguistic AI Engine, selected by default).
  * **Prompt Technique (`#promptTechniqueSelect`):** `role-based` (default), `few-shot`, `one-shot`, or `zero-shot`.
  * **Cloud API Key (`#apiKeyContainer` / `#apiKeyInput`):** Hidden when `local` is selected; shown when a cloud provider is chosen. Automatically saved to and restored from `localStorage` under key `lexigen_api_key`.
  * **Live Status Strip (`#modelStatusStrip`):** Updates dynamically with a green online dot or pulsing amber loading dot, active model label, round-trip latency in `ms`, and `200 OK Live Inference` badge.
  * **Quick-Suggestion Pills (`.pill-btn`):** 14 clickable buttons matching the 14 entries in `VOCAB_DATABASE`. On initial page load, `initSearchFeature()` automatically generates the card for `"Ephemeral"`.
* **Rendered Resource Card ([`renderResultCard()`](file:///E:/AI_Mini/app.js#L718-L796)):**
  * **Telemetry Bar:** Displays output badge, `modelLabel`, `technique`, and `latency` (ms).
  * **Word Hero:** Word title, IPA phonetic string, part-of-speech tag, and CEFR level badge.
  * **Core Definition Box:** Plain-English academic definition.
  * **Dual-Column Lexical Chips:** Nuanced synonyms (green `.chip-synonym`) and direct antonyms (red `.chip-antonym`).
  * **Multi-Domain Contextual Examples:** 3 domain cards with `<mark>` highlighting around the target word.
  * **Insight Cards:** Verified Etymology & Roots and Cognitive Mnemonic Retention Hook.
  * **Action Buttons:** `Copy Full Learning Resource` (`copyResourceToClipboard`) and `Print / Save Resource Card` (`window.print()`).

### 4.2 Feature 2: Prompt Engineering Experimentation Lab (`#prompt-lab`)
Implemented in [`initPromptLab()`](file:///E:/AI_Mini/app.js#L828-L879) using `PROMPTS_DATA` ([`app.js`](file:///E:/AI_Mini/app.js#L239-L374)). Five tabs allow side-by-side inspection of:
1. **Zero-Shot (`zero-shot`)** — Baseline prompt for `"Ephemeral"` without exemplars or constraints.
2. **One-Shot (`one-shot`)** — Single exemplar (`"Ubiquitous"`) enforcing structured domain formatting.
3. **Few-Shot (`few-shot`)** — Two exemplars (`"Alacrity"`, `"Pragmatic"`) calibrating IPA phonetics, CEFR ratings, High Register vs. Common synonym tiers, and etymology for `"Pernicious"`.
4. **Role-Based (`role-based`)** — Senior Lexicographer / GRE-SAT Verbal Coach persona applied to `"Esoteric"`.
5. **Iterative / Contextual (`iterative`)** — Two-turn error correction on `"Pernicious"` demonstrating negative constraints to prevent antonym inversion (`"salubrious"` listed as a synonym) and etymology hallucinations.

Each tab displays the experiment objective, HTML-escaped engineered prompt, a two-column comparison (Baseline/Flawed vs. Refined Output), and an engineering takeaway box.

### 4.3 Feature 3: Multi-LLM Comparative Evaluation (`#ai-comparison`)
Static three-card benchmark grid in [`index.html`](file:///E:/AI_Mini/index.html#L195-L303) comparing:
* **ChatGPT (`GPT-4o / GPT-3.5`):** Structural Consistency `95%`, Contextual Nuance `90%`, Hallucination Resistance `92%`.
* **Google Gemini (`Gemini 1.5 Pro / Flash`):** Structural Consistency `88%`, Contextual Nuance `94%`, Hallucination Resistance `89%`.
* **Anthropic Claude (`Claude 3.5 Sonnet`):** Structural Consistency `96%`, Contextual Nuance `98%`, Hallucination Resistance `95%`.

Each card lists two key strengths and one observed weakness.

### 4.4 Feature 4: Mandatory Generative AI Knowledge Hub (`#theory-hub`)
Collapsible accordion in [`index.html`](file:///E:/AI_Mini/index.html#L314-L373) powered by [`initAccordion()`](file:///E:/AI_Mini/app.js#L888-L901) (mutually exclusive expand/collapse; Item 1 opens by default):
1. Hierarchy of AI: AI vs. ML vs. Deep Learning vs. Generative AI
2. Large Language Models (LLMs), Tokens (BPE), and Context Windows
3. Prompt Engineering Taxonomy (Zero-Shot, One-Shot, Few-Shot, Role-Based, Iterative/Contextual)
4. AI Hallucinations, Verification Protocol (Merriam-Webster, OED), and Responsible AI

### 4.5 Feature 5: Interactive Knowledge Check (`#quiz-zone`)
5-question multiple-choice quiz managed by [`initQuiz()`](file:///E:/AI_Mini/app.js#L909-L980) using `QUIZ_QUESTIONS` ([`app.js`](file:///E:/AI_Mini/app.js#L379-L420)):
* Covers vocabulary (`Ephemeral` antonym, `Pernicious` definition) and GenAI theory (Zero-Shot vs. Few-Shot, AI Hallucination, Context Window).
* Tracks live progress bar (`#quizProgress`), question count (`#quizCount`), and running score (`#quizScore`).
* Locks options after selection, highlights `.correct` / `.incorrect` states, displays the explanation, and transitions to `Restart Quiz` after question 5.

---

## 5. Backend API & Cloud Connectors (`server.py`)

[`server.py`](file:///E:/AI_Mini/server.py) defines a FastAPI application (`title="LexiGen AI - Backend Server"`, `version="2.0.0"`) with wildcard CORS middleware (`allow_origins=["*"]`) and mounts `WORKSPACE_DIR` at `/` when `index.html` is present.

### 5.1 Endpoints
* **`GET /api/health`** ([`server.py`](file:///E:/AI_Mini/server.py#L351-L358))
  Returns service status, `"available_providers": ["gemini", "openai", "groq", "local_ai"]`, and `"version": "2.0.0"`.
* **`POST /api/generate`** ([`server.py`](file:///E:/AI_Mini/server.py#L360-L396))
  * **Request Body (`GenerateRequest`):**
    ```json
    {
      "word": "ephemeral",
      "provider": "gemini",
      "api_key": "optional-api-key",
      "technique": "role-based",
      "temperature": 0.3
    }
    ```
    *(Rejects empty/whitespace-only `word` with HTTP `400`.)*
  * **Response Body:**
    ```json
    {
      "success": true,
      "word": "ephemeral",
      "model_used": "Google Gemini 1.5 Flash",
      "technique_applied": "role-based",
      "latency_ms": 142,
      "prompt_executed": "...",
      "resource_card": {
        "word": "Ephemeral",
        "phonetic": "/ɪˈfem.ər.əl/",
        "pos": "Adjective",
        "cefr": "C2 (Mastery)",
        "definition": "...",
        "synonyms": ["..."],
        "antonyms": ["..."],
        "examples": [{"domain": "...", "text": "..."}],
        "etymology": "...",
        "mnemonic": "..."
      }
    }
    ```

### 5.2 LLM Provider Connectors
| Provider Key | Endpoint | Model Identifier | JSON Enforcement | Source Location |
| :--- | :--- | :--- | :--- | :--- |
| `gemini` | `generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent` | `gemini-1.5-flash` | `responseMimeType: "application/json"` | [`server.py`](file:///E:/AI_Mini/server.py#L229-L244), [`app.js`](file:///E:/AI_Mini/app.js#L642-L656) |
| `openai` | `api.openai.com/v1/chat/completions` | `gpt-4o-mini` | `response_format: {"type": "json_object"}` | [`server.py`](file:///E:/AI_Mini/server.py#L246-L266), [`app.js`](file:///E:/AI_Mini/app.js#L658-L676) |
| `groq` | `api.groq.com/openai/v1/chat/completions` | `llama-3.3-70b-versatile` | `response_format: {"type": "json_object"}` | [`server.py`](file:///E:/AI_Mini/server.py#L268-L288), [`app.js`](file:///E:/AI_Mini/app.js#L678-L696) |
| `local` / fallback | In-process + `api.dictionaryapi.dev` | `LexiGen Built-In AI Engine` | Native dictionary object | [`server.py`](file:///E:/AI_Mini/server.py#L290-L349), [`app.js`](file:///E:/AI_Mini/app.js#L549-L716) |

### 5.3 Server Prompt Construction (`build_engineered_prompt`)
[`build_engineered_prompt(word, technique)`](file:///E:/AI_Mini/server.py#L166-L227) generates:
* `"zero-shot"`: Minimal one-sentence instruction requesting valid JSON keys.
* `"few-shot"`: Includes a full `"Alacrity"` exemplar plus explicit JSON schema.
* Any other value (including `"role-based"` and `"one-shot"`): Injects the *Senior Cambridge Lexicographer and Elite GRE/SAT Verbal Coach* persona, 5 verification rules (including `<mark>` tags in contextual examples), and strict raw JSON schema output.

---

## 6. Curated Lexical Knowledge Bases

Both the client and server embed pre-verified study cards following the schema `{ word, phonetic, pos, cefr, definition, synonyms, antonyms, examples, etymology, mnemonic }`:

* **Client-Side `VOCAB_DATABASE` ([`app.js`](file:///E:/AI_Mini/app.js#L9-L234)) — 14 Words:**
  `ephemeral`, `ubiquitous`, `pernicious`, `alacrity`, `esoteric`, `quixotic`, `mellifluous`, `fastidious`, `loquacious`, `anachronism`, `sycophant`, `recalcitrant`, `serendipity`, `pragmatic`.
* **Server-Side `KNOWLEDGE_BASE` ([`server.py`](file:///E:/AI_Mini/server.py#L35-L164)) — 8 Words:**
  `ephemeral`, `ubiquitous`, `pernicious`, `alacrity`, `esoteric`, `quixotic`, `mellifluous`, `fastidious`.

Any English word outside these curated maps triggers a live lookup against `https://api.dictionaryapi.dev/api/v2/entries/en/{word}` (or the chosen cloud LLM if an API key is supplied), and gracefully falls back to a structured template if offline.

---

## 7. Running the Prototype

### Option A: Static Browser Mode (Zero Setup)
1. Double-click [`Open_Prototype.bat`](file:///E:/AI_Mini/Open_Prototype.bat) or open [`index.html`](file:///E:/AI_Mini/index.html) directly in a modern browser.
2. Select `Built-In LexiGen Linguistic AI Engine` for instant curated/public-lexicon results, or select a cloud provider and paste an API key into `#apiKeyInput` for direct browser-to-cloud inference.

### Option B: Full-Stack FastAPI Mode
1. Ensure Python dependencies imported by [`server.py`](file:///E:/AI_Mini/server.py#L7-L15) are installed:
   ```bash
   pip install fastapi uvicorn pydantic requests
   ```
2. Run [`Start_AI_Server.bat`](file:///E:/AI_Mini/Start_AI_Server.bat) or execute:
   ```bash
   python server.py
   ```
3. Open `http://localhost:8000` (or `http://127.0.0.1:8000`) in your browser. Verify backend status at `http://localhost:8000/api/health`.

---

## 8. Implementation Notes & Observed Caveats

The following behaviors are present in the current prototype source:
1. **Clipboard Copy Scope ([`app.js`](file:///E:/AI_Mini/app.js#L799-L823)):** `copyResourceToClipboard(wordKey)` reads data from `VOCAB_DATABASE[wordKey.toLowerCase()]`. Copying works completely for the 14 curated words, whereas dynamically generated or cloud-fetched words outside `VOCAB_DATABASE` will copy blank fields except for `wordKey`.
2. **Direct Browser Prompting vs. Backend Prompting:** In [`app.js`](file:///E:/AI_Mini/app.js#L642-L696), `callGeminiClientDirect`, `callOpenAIClientDirect`, and `callGroqClientDirect` accept `technique` as a parameter but send a fixed prompt string without switching templates by `technique`, whereas [`server.py`](file:///E:/AI_Mini/server.py#L166-L227) dynamically switches prompt templates for `zero-shot`, `few-shot`, and role-based modes.
3. **Default Provider Difference:** The frontend `<select id="aiProviderSelect">` defaults to `"local"`, while the backend `GenerateRequest` model defaults `provider` to `"gemini"` (falling back to local automatically when `api_key` is not supplied).
4. **Stylesheet Redundancy ([`styles.css`](file:///E:/AI_Mini/styles.css#L1225-L1351)):** `.ai-config-bar` through `.badge-live-ok` rules appear both at top-level ([`styles.css`](file:///E:/AI_Mini/styles.css#L398-L599)) and repeated inside the `@media (max-width: 900px)` block.
