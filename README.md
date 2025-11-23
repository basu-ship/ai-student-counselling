
# AI Student Counselling Backend

## 🌟 Project Vision and Impact

The **AI Student Counselling** project aims to provide a preliminary, accessible, and immediate layer of mental wellness support for students. The core objective is to rapidly analyze textual input from a student to determine their stress level, classify their underlying intent, and provide relevant, actionable suggestions and automated responses.

### 💡 Impact

  * **Early Intervention:** Automatically flags high-risk communication (self-harm, threat) for immediate human follow-up.
  * **Triage and Prioritization:** Assesses stress severity (Low, Medium, High, Urgent) to help human counselors prioritize cases.
  * **Resource Accessibility:** Provides immediate, categorized suggestions (e.g., for Academic Stress, Loneliness, Grief) as a first line of support, available 24/7.

-----

## ⚙️ Architecture and Data Flow

The project is built as a modular Python **FastAPI** backend, designed for rapid processing and high concurrency.

### Components

1.  **FastAPI Server (`main.py`)**: The entry point for all API traffic.
      * Exposes a `/health` endpoint for status check.
      * Exposes the primary `/analyze` endpoint that accepts a `TextRequest` (a Pydantic model) containing the student's message.
      * Includes CORS middleware for cross-origin requests.
2.  **Stress Detector (`stress_detector.py`)**:
      * Calculates a **Stress Score** based on keyword matching for categories (e.g., Sadness, Anxiety, Academic Stress) and detected sentiment (using TextBlob or a Hugging Face Transformer model).
      * Maps the score to one of four **Risk Levels**: Low, Medium, High, or Urgent.
      * Picks pre-defined **Suggestions** based on the detected categories and risk level.
3.  **Intent Classifier (`intent_classifier.py`)**:
      * A dependency-free module using pure Python regex and keyword matching for speed.
      * **High-Priority Check:** Uses specific regex patterns to detect **`crisis_self_harm`** or **`threat`** intents (highest priority).
      * **Keyword Scoring:** Identifies intents like `academic_stress`, `relationship_issues`, `grief`, and `finance` through keyword scoring.
4.  **Response Generator (`response_generator.py`)** (Inferred): Generates the final conversational response and structures the analytical data before sending it back to the client.

### 🔄 Processing Flow (`/analyze` endpoint)

1.  The incoming text is passed to `stress_detector.analyze_text(text)` to get the stress level, score, categories, and suggestions.
2.  The text and stress analysis are passed to `response_generator.generate_response(text, stress)` to form the AI's reply and any structured sections.
3.  The combined data (`response_text`, `sections`, `stress`) is returned to the user.

-----

-----

## 🖥️ Developer Imports and Dependencies

The backend requires the following Python packages, listed in `requirements.txt`:

### Core Frameworks

| Package | Version | Purpose |
| :--- | :--- | :--- |
| **`fastapi`** | `0.95.2` | High-performance API framework. |
| **`uvicorn`** | `0.22.0` | ASGI server to run the FastAPI application. |
| **`pydantic`** | `1.10.11` | Data validation and settings management (used for `TextRequest` model). |

### NLP & ML Tools

| Package | Version | Purpose |
| :--- | :--- | :--- |
| **`textblob`** | `0.17.1` | Used as a lightweight fallback for sentiment detection. |
| **`scikit-learn`** | `1.2.2` | General machine learning library (may be used for training intent/response models). |
| **`numpy`** | `1.24.3` | Core library for numerical operations, dependency for ML/NLP packages. |
| **`emoji`** | `2.6.0` | Library for handling/processing emoji characters. |

-----

## 🛠️ Usecases and Functionality

The application can be used for the following key functionalities:

### 1\. High-Risk Crisis Triage

  * **Input:** "I'm going to kill myself, I can't go on anymore."
  * **Output:** The `intent_classifier` immediately tags the intent as `crisis_self_harm` with high confidence, and the `stress_detector` calculates an "Urgent" risk level. This triggers the highest priority response and a predefined crisis suggestion.

### 2\. General Stress Assessment

  * **Input:** "I am so overwhelmed with all these upcoming project deadlines and tests, I can't focus."
  * **Output:**
      * **Categories:** `Academic Stress`, `Anxiety`.
      * **Stress Level:** High/Medium (depending on score calculation).
      * **Suggestions:** Specific resources for time management, study skills, and anxiety reduction.

### 3\. Emotion/Issue Categorization

  * **Input:** "I feel completely alone since my best friend moved away."
  * **Output:**
      * **Intent:** `loneliness`.
      * **Categories:** `Loneliness`.
      * **Sentiment:** Negative.
      * **Suggestions:** Prompts to join clubs or find social activities.

-----

## 🚀 Getting Started for Developers

### Installation

1.  **Clone the Repository** (Assume this step)
2.  **Navigate to the backend directory**:
    ```bash
    cd basu-ship/ai-student-counselling/.../backend
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    # NOTE: Depending on your setup and if you use transformers,
    # you may need additional dependencies not listed in the snippet.
    ```

### Running the Application

Use `uvicorn` to start the FastAPI server:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API should now be accessible at `http://localhost:8000`.

### Key Endpoints

| Endpoint | Method | Function | Payload/Body |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | Health Check | None |
| `/analyze` | `POST` | Primary analysis endpoint | `{"text": "Your student message here."}` |
