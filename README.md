# Adaptive Wellness Guide 🌿

A context-aware AI wellness information assistant built with Python, LangChain, Groq, and Streamlit. The application uses concern-specific questionnaires, conditional prompts, conversational memory, and rule-based safety guardrails to help adults explore general wellness information.

> **Educational project:** This application is not a medical diagnosis or treatment system. Its outputs are not clinically validated and should not replace professional medical care.

## Problem statement

Generic health chatbots often provide broad or irrelevant answers without considering the user's concern, context, or previous questions. This project explores how structured inputs, adaptive prompting, and safety-aware response routing can make AI-generated wellness information more relevant and easier to understand.

## Key features

- **Adaptive questionnaires:** 95 health concerns across 18 categories, plus an "Other" option.
- **Context-aware prompting:** Incorporates selected concerns, duration, recent changes, and relevant preferences into the conversation.
- **Conditional response generation:** Provides general wellness suggestions for four supported mild concerns (constipation, bloating, mild neck pain, and sleep difficulty) and educational information for other concerns.
- **Conversational memory:** Uses recent chat history to maintain context across follow-up questions.
- **Safety-aware routing:** Checks questionnaire responses, example warning-sign phrases, and model stop signals to redirect selected high-risk situations toward professional care.
- **User-friendly interface:** Interactive Streamlit forms, downloadable concern summaries, optional AI guides, and rotating wellness tips.
- **Privacy-conscious workflow:** Requires explicit consent before sending questionnaire answers and chat messages to the Groq API.

## Architecture

```mermaid
flowchart TD
    A[Select health category and concern] --> B[Concern-specific questionnaire]
    B --> C{Safety validation}
    C -->|Warning signs or uncertainty| D[Pause AI and display care guidance]
    C -->|Completed eligible questionnaire| E[Local concern summary]
    E --> F{Consent to AI processing}
    F -->|No| G[Local summary only]
    F -->|Yes| H[Select educational or wellness prompt]
    H --> I[LangChain LCEL chain]
    I --> J[Groq LLM]
    J --> K[Output parsing and safety-stop handling]
    K --> L[AI guide or chatbot reply]
    L --> M[Session conversation history]
    M -->|Follow-up question| H
```

The application uses prompt-based generation rather than RAG. It does not retrieve or verify generated responses against a clinical knowledge base.

## Tech stack

| Component | Technology |
| --- | --- |
| Programming language | Python |
| LLM orchestration | LangChain, LCEL |
| Language model | OpenAI GPT-OSS 120B via Groq |
| Prompt templates | ChatPromptTemplate, MessagesPlaceholder |
| Output parsing | StrOutputParser |
| User interface | Streamlit |
| Session state | Streamlit session state |
| Configuration | python-dotenv |

## Project structure

```text
adaptive-wellness-guide/
├── app.py               # Interface, questionnaires and workflow routing
├── wellness.py          # LLM initialization, prompts, chains and safety checks
├── health_data.py      # Original health category directory (optional in latest app)
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes credentials, environments and caches
└── README.md           # Project documentation
```

## Run locally

1. Clone the repository and open the project folder:

   ```bash
   git clone https://github.com/kiranma-i/adaptive-wellness-guide.git
   cd adaptive-wellness-guide
   ```

2. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS or Linux, use `source .venv/bin/activate`.

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local `.env` file with your Groq API key:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   ```

   Obtain an API key from the [Groq Console](https://console.groq.com/keys). Never commit your real key or `.env` file.

5. Launch the application:

   ```bash
   streamlit run app.py
   ```

## Example workflow

1. Enter an adult age and select a health concern.
2. Complete the relevant follow-up questions and safety prompts.
3. Review the concern summary.
4. Enable AI processing if you agree to send information to the external model provider.
5. Optionally generate a guide, or ask the context-aware chatbot a follow-up question.

## Testing

During development, simulated application and backend checks were performed using mocked UI and LLM components.

| Check | Result |
| --- | --- |
| Concern routes reaching chat for completed, non-blocked questionnaires | 96 of 96 |
| Explicit warning-sign and uncertainty routes preventing API use | 182 checks passed |
| Conversation memory, consent and profile reset | Passed in mock tests |
| Python syntax compilation | Passed |

These results verify selected software behaviors only. They do not demonstrate medical accuracy, exhaustive safety coverage, clinical effectiveness, or live API reliability. The mock test harness is not included in this repository; a reproducible evaluation suite is a future improvement.

## Deployment

To deploy using [Streamlit Community Cloud](https://share.streamlit.io/), select the GitHub repository, its branch, and `app.py` as the entrypoint. Configure the following secret in the application's settings:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Do not commit API keys, real health data, or private conversation logs. Use fictional examples when demonstrating the app.

## Limitations and future improvements

- Model responses can be inaccurate; generated answers are not verified against a medical knowledge base.
- Rule-based safety checks and model guardrails can miss important symptoms or incorrectly flag benign questions.
- The app does not diagnose, prescribe medication, or provide individualized treatment plans.
- With consent, inputs are sent to an external AI provider; avoid entering identifying details or confidential health information.
- Future work: structured outputs, source-grounded health education, a reproducible evaluation suite, improved safety testing, and further modularization.

**This project is intended for learning and demonstrating LLM application engineering, not clinical use.**
