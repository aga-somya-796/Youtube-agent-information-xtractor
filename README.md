# YouTube AI Information Extractor 🤖

An AI-powered YouTube Information Extraction Agent built using Python and the Agno Framework to extract, process, and retrieve meaningful information from YouTube videos using Large Language Models.

## 🚀 Overview

The YouTube AI Information Extractor is an intelligent agent designed to simplify information retrieval from YouTube videos.

Instead of manually watching lengthy videos, users can leverage AI to extract and process video-related information and gain meaningful insights more efficiently.

Built with the Agno Framework and powered by Groq LLM inference, this project demonstrates the practical application of AI agents in information extraction and retrieval.

## ✨ Features

- 🎥 YouTube video information extraction.
- 🤖 AI-powered information processing using LLMs.
- 🧠 Intelligent agent development using Agno Framework.
- ⚡ Fast LLM inference through Groq.
- 💬 Interactive user interface using Streamlit.
- 🔍 Simplified access to information from video content.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **AI Agent Framework:** Agno
- **LLM Provider:** Groq
- **Language Model:** Qwen
- **Frontend:** Streamlit
- **Video Content Extraction:** YouTube Transcript API
- **Environment Management:** Python-dotenv

## 🏗️ Architecture

```text
User
  |
  v
Streamlit Interface
  |
  v
YouTube AI Agent (Agno)
  |
  v
YouTube Content Extraction
  |
  v
Transcript Processing
  |
  v
Groq + Qwen LLM
  |
  v
Information Processing
  |
  v
AI-Generated Response
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aga-somya-796/Youtube-agent-information-xtractor.git
```

### 2. Navigate to the Project Directory

```bash
cd Youtube-agent-information-xtractor
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 6. Run the Application

```bash
streamlit run ui.py
```

The application will run locally at:

`http://localhost:8501`

## 🌐 Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Connect the repository to Streamlit Cloud.
3. Select `ui.py` as the main file.
4. Configure `GROQ_API_KEY` under Streamlit Secrets.
5. Deploy the application.

## 🔐 Security

- Store API keys in environment variables.
- Never expose API credentials in source code.
- Add `.env` and other sensitive files to `.gitignore`.

## 🎯 Learning Outcomes

- Understanding AI Agent architecture.
- Working with the Agno Framework.
- Integrating LLMs using Groq.
- Extracting and processing YouTube video content.
- Building interactive AI applications with Streamlit.
- Managing API integrations and environment variables.

## 🔮 Future Enhancements

- Automatic video summarization.
- Timestamp-based information retrieval.
- Multi-language video support.
- Conversational question-answering.
- Multiple video analysis.
- Exporting extracted information into PDF.

## 👨‍💻 Author

**Somya Agarwal**

GitHub: [@aga-somya-796](https://github.com/aga-somya-796)

---

⭐ If you find this project useful, consider giving it a star!

**Learn → Build → Experiment → Improve.** 🚀
