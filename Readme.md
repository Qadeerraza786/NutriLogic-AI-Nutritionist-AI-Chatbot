# NutriLogic AI — Professional Health Planning & Analysis

🌟 **Clinical-Grade Nutritional Intelligence**

NutriLogic AI is an advanced AI-driven assistant designed to deliver evidence-based nutritional analysis, metabolic calculations, and personalized meal planning. By leveraging the **Llama 3.3 70B** model, it provides high-reasoning dietary logic through a modern, responsive web interface.

🚀 **Project Purpose**

This project demonstrates how Large Language Models (LLMs) can be specialized for healthcare domains by:

* **Scientific Accuracy:** Calculating BMR and TDEE using clinical formulas (Mifflin-St Jeor).
* **Data Continuity:** Managing persistent chat sessions to track dietary progress over time.
* **Precision Response:** Using deterministic AI settings to ensure consistent macronutrient data.
* **User Empowerment:** Simplifying complex nutritional science into actionable meal plans.

🛠️ **Tech Stack**

| Tool | Role |
| --- | --- |
| **Python** | Core programming language |
| **Streamlit** | Interactive web interface framework |
| **Groq Cloud API** | High-speed LLM inference (Llama-3.3-70b) |
| **Python-Dotenv** | Secure environment variable management |
| **JSON** | Local persistent storage for chat history |

📂 **Project Structure**

```text
📁 NutriLogic_AI
│── main.py              # Main application entry point & UI
│── llm.py               # AI model config & Groq integration
│── memory.py            # Session handling & JSON storage logic
│── calculator.py        # Logic for BMR/Macro calculations
│── prompts.py           # System personas & instruction sets
│── chat_history.json    # Local database for saved sessions
│── README.md            # Project documentation
│── requirements.txt     # Dependency list
└── 📁 utils
    └── errors.py        # Standardized error handling

```

⚙️ **Setup Instructions**

1️⃣ **Create Virtual Environment**

```bash
python -m venv venv

```

2️⃣ **Activate Environment**

```bash
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

```

3️⃣ **Install Dependencies**

```bash
pip install streamlit groq python-dotenv

```

4️⃣ **Configure API Key**
Create a `.env` file in the root folder:

```env
GROQ_API_KEY=your_actual_key_here

```

▶️ **Run the Project**

```bash
streamlit run main.py

```

📊 **Key Functionalities**

* **Multi-Session Chat:** Save multiple nutrition consultations and switch between them via the sidebar.
* **Thread Deletion:** Clean up your history by removing specific chat sessions from the local database.
* **Streaming Logic:** Real-time typewriter effect for AI responses.
* **Formula Integration:** Automated calculation of macros based on user-provided biometrics.

🌟 **Project Highlights**

* **Llama 3.3 70B Integration:** Utilizes one of the most powerful open-source models for logic.
* **Deterministic Accuracy:** Temperature set to  to avoid "hallucinations" in nutritional facts.
* **Persistent Storage:** No data loss on browser refresh thanks to JSON memory management.
* **Modular Architecture:** Clean separation between UI, Logic, and Storage.

📘 **Disclaimer**
NutriLogic AI is for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.

---