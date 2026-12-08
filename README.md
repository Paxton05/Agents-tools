# 🏙️ City AI Agent

A simple AI-powered City Assistant built using **LangChain, Groq, Tavily, OpenWeatherMap, and Streamlit**.

The agent helps users get current weather information and the latest news about Indian cities through a conversational chat interface.

## 🚀 Features

- **Weather Information:** Get current weather conditions and temperature for a city.
- **Latest News:** Search for the latest news about a city using Tavily.
- **AI Agent:** Uses LangChain's agent framework to decide which tool to call.
- **Interactive UI:** Chat with the agent through a Streamlit interface.
- **LLM Integration:** Uses Groq's LLM API.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain Groq
- Groq API
- Tavily Search API
- OpenWeatherMap API
- Streamlit
- Python dotenv
- Requests

## 📂 Project Structure

```text
AI_Agents/
│
├── .venv/
├── .env
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### 2. Navigate to the project folder

```bash
cd YOUR_REPOSITORY
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API keys

Create a `.env` file in the project root directory.

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

Get API keys from:

- Groq: https://console.groq.com/
- Tavily: https://tavily.com/
- OpenWeatherMap: https://openweathermap.org/api

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 Example Queries

- What is the current weather in Bengaluru?
- Tell me the latest news in Mumbai.
- Get the weather in Hyderabad.
- Show me the latest news in Delhi.

## 🔮 Future Improvements

- Add human approval before executing tools.
- Add conversational memory.
- Improve error handling.
- Support international cities.
- Deploy the application online.

## 👨‍💻 Author

Built as a learning project to explore **Generative AI, LangChain, AI Agents, API integrations, and Streamlit**.
