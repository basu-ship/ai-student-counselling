
# 🤖 AI Student Counselling Backend: Project Phoenix

## ✨ Project Vision and Life-Saving Impact

The **AI Student Counselling** project is engineered to be a **first responder** in student mental wellness. Our vision is to provide **immediate, accessible, and life-saving support** by leveraging AI to analyze emotional distress and connect students with the right resources instantly.

### ⭐ Impact Highlights

  * **Immediate Crisis Triage:** The system rapidly flags high-risk communication, such as phrases related to self-harm or threats, ensuring **immediate human intervention** is prioritized.
  * **Intelligent Prioritization:** The analysis assigns a stress severity (Low, Medium, High, **Urgent**), serving as a crucial triage tool for human counselors.
  * **24/7 Accessibility:** Provides prompt, relevant, and categorized suggestions (e.g., for Academic Stress, Loneliness, Grief) as an available, non-judgmental first line of digital support.

-----

## ⚙️ Core Architecture and Data Pipeline

The backend is built on **FastAPI** for its asynchronous, high-performance capabilities, ensuring fast response times when students need help most.

### 🌐 Key Backend Components

1.  **FastAPI Server (`main.py`)**: The high-speed gateway. It uses a Pydantic model for data input (`TextRequest`) and features essential **CORS middleware** for frontend integration. The main endpoint is `/analyze`.
2.  **Stress Detector (`stress_detector.py`)**: The emotional barometer.
      * **Logic:** Calculates a **Stress Score** using keyword matching and sentiment analysis (via TextBlob or Hugging Face Transformers).
      * **Output:** Generates a **Risk Level** (Urgent, High, Medium, Low) and curates **Suggestions** based on detected issue categories.
3.  **Intent Classifier (`intent_classifier.py`)**: The critical triage unit.
      * **Priority:** Utilizes pure Python regex patterns to ensure **instant and reliable detection** of **`crisis_self_harm`** and **`threat`** intents.
      * **General:** Classifies over a dozen other intents (e.g., `academic_stress`, `grief`, `finance`) using lightweight keyword scoring.
4.  **Response Generator (`response_generator.py`)** (Inferred): The conversational engine that synthesizes the analysis into a compassionate, structured AI response.

### 🔄 `/analyze` Processing Flow

1.  **Triage:** Student text is input.
2.  **Analysis:** `stress_detector.analyze_text()` runs to determine stress level, score, and categories.
3.  **Response:** The results are passed to `response_generator.generate_response()` to craft the final message.
4.  **Output:** A JSON object containing the AI's reply, detailed analysis, and risk assessment is returned.

-----

## 📁 File Structure (Backend Focus)

The structure promotes modularity and maintainability:

```
/
├── backend/
│   ├── ⚡ main.py               # API Entry Point
│   ├── 📦 requirements.txt      # Dependency Manifest
│   ├── 🧠 stress_detector.py    # Sentiment & Stress Scoring Logic
│   ├── 🚨 intent_classifier.py  # Crisis Detection & Intent Triage (Dependency-Free)
│   ├── 🗣️ response_generator.py # AI Response Generation (Inferred)
│   ├── 📜 suggestions.json      # Predefined Support Resources (Inferred)
│   └── ...
├── frontend/
│   └── ...                   # User Interface (e.g., React/Vite)
└── README.md
```

-----

## 💻 Developer Imports & Dependencies

We rely on a robust, specialized set of Python packages for high-performance NLP, as specified in `requirements.txt`:

| Category | Package | Version | Purpose |
| :--- | :--- | :--- | :--- |
| **🚀 Web Framework** | `fastapi` | `0.95.2` | Core application and routing. |
| | `uvicorn` | `0.22.0` | Production-ready ASGI server. |
| **🧠 NLP & ML** | `scikit-learn` | `1.2.2` | General ML capabilities for model usage. |
| | `textblob` | `0.17.1` | Lightweight, fast sentiment analysis fallback. |
| | `numpy` | `1.24.3` | Numerical array operations. |
| **🛠️ Utilities** | `pydantic` | `1.10.11` | Data modeling and validation (`TextRequest`). |
| | `emoji` | `2.6.0` | Enhanced text processing for modern communication. |

-----

## 🎯 Key Usecases and Functionality

### 1\. ⚠️ Crisis Alert and Redirection

| Scenario | Input | Detected Outcome |
| :--- | :--- | :--- |
| **Self-Harm** | "I can't go on anymore, I want to die." | **Intent:** `crisis_self_harm` **Risk:** **Urgent** **Action:** Immediate crisis suggestions/hotline display. |

### 2\. 📚 Academic Stress Triage

| Scenario | Input | Detected Outcome |
| :--- | :--- | :--- |
| **Overwhelm** | "I'm so anxious about failing the final exam and I can't concentrate." | **Intent:** `academic_stress` **Risk:** High/Medium **Categories:** `Academic Stress`, `Anxiety` **Suggestions:** Time management, study techniques. |

### 3\. 💔 Grief and Loss Identification

| Scenario | Input | Detected Outcome |
| :--- | :--- | :--- |
| **Bereavement** | "I feel empty since my mother passed away." | **Intent:** `grief` **Categories:** `Sadness` **Suggestions:** Peer support groups, bereavement counselling. |

-----

## 🚀 Getting Started for Developers

### 🛠️ Installation

1.  **Navigate to the Backend**:
    ```bash
    cd <project-root>/backend
    ```
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### 🏃 Running the Application

Start the server using Uvicorn. The `--reload` flag is recommended for local development.

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API documentation (Swagger UI) will be live at `http://localhost:8000/docs`.

### 🔗 Key API Endpoint

| Endpoint | Method | Purpose | Required Body |
| :--- | :--- | :--- | :--- |
| `/analyze` | `POST` | Primary AI Analysis | `{"text": "Your student message here."}` |
| `/` | `GET` | Health Check | None |
