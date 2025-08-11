# 💧 AI-Powered Water Intake Tracker

A modern, intelligent water intake tracking application that combines a beautiful Streamlit dashboard with AI-powered hydration insights. Stay hydrated with personalized feedback and comprehensive tracking features.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.1+-orange.svg)

## ✨ Features

### 🎯 **Core Functionality**
- **Water Intake Logging**: Track your daily water consumption with ease
- **AI Hydration Assistant**: Get personalized feedback using OpenAI's GPT models
- **Real-time Dashboard**: Beautiful, responsive Streamlit interface
- **Data Persistence**: SQLite database for reliable data storage
- **User Management**: Support for multiple users with unique IDs

### 📊 **Analytics & Insights**
- **Daily Progress Tracking**: Visual progress bars and metrics
- **Weekly Trends**: Interactive charts showing 7-day intake patterns
- **Goal Setting**: Daily hydration targets (default: 2000ml)
- **Historical Data**: Complete intake history with date tracking

### 🎨 **User Experience**
- **Modern UI**: Gradient headers, beautiful cards, and smooth animations
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Intuitive Navigation**: Clean sidebar layout with organized sections
- **Success Feedback**: Balloons animation and success messages

### 🤖 **AI Capabilities**
- **Smart Analysis**: AI evaluates your hydration patterns
- **Personalized Tips**: Context-aware recommendations
- **Health Insights**: Professional hydration advice

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key (for AI features)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd water-intake
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🎮 Usage

### Running the Dashboard

1. **Start the Streamlit dashboard**
   ```bash
   streamlit run dashboard.py
   ```

2. **Open your browser**
   Navigate to `http://localhost:8501`

3. **Start tracking**
   - Enter your user ID
   - Log your water intake
   - Get AI-powered feedback
   - View your progress

### Running the API Server

1. **Start the FastAPI server**
   ```bash
   uvicorn src.api:app --reload
   ```

2. **Access the API**
   - API docs: `http://localhost:8000/docs`
   - Base URL: `http://localhost:8000`

## 🏗️ Project Structure

```
water-intake/
├── src/
│   ├── agent.py          # AI hydration assistant
│   ├── api.py            # FastAPI REST endpoints
│   ├── database.py       # SQLite database operations
│   └── logger.py         # Logging utilities
├── dashboard.py           # Streamlit dashboard
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .env                  # Environment variables (create this)
```

## 🔧 API Endpoints

### POST `/log_intake`
Log a new water intake entry
```json
{
  "user_id": "user123",
  "intake_ml": 250
}
```

### GET `/history/{user_id}`
Retrieve water intake history for a user
```json
{
  "user_id": "user123",
  "history": [
    [250, "2024-01-15"],
    [300, "2024-01-15"]
  ]
}
```

## 🎨 Dashboard Features

### **Welcome Screen**
- Beautiful gradient header
- Project description
- Start button to begin tracking

### **Main Dashboard**
- **Sidebar**: User input, AI assistant, settings
- **Metrics**: Today's intake, daily goal, progress
- **Charts**: Weekly trend visualization
- **History**: Recent intake records
- **Tips**: Hydration advice

### **Interactive Elements**
- Real-time data updates
- Responsive charts
- Success animations
- Error handling

## 🤖 AI Integration

The application uses OpenAI's GPT models through LangChain to provide:
- **Hydration Analysis**: Evaluate intake patterns
- **Personalized Feedback**: Context-aware recommendations
- **Health Tips**: Professional advice based on intake

## 🗄️ Database Schema

```sql
CREATE TABLE water_intake (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    intake_ml INTEGER,
    date TEXT
);
```

## 📦 Dependencies

- **Streamlit**: Web application framework
- **FastAPI**: REST API framework
- **LangChain**: AI/LLM integration
- **Plotly**: Interactive charts
- **Pandas**: Data manipulation
- **SQLite**: Database storage
- **Python-dotenv**: Environment variable management

## 🔒 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |

## 🚀 Deployment

### Local Development
```bash
# Dashboard
streamlit run dashboard.py

# API Server
uvicorn src.api:app --reload
```

### Production Deployment
- Use a production WSGI server (e.g., Gunicorn)
- Set up proper environment variables
- Configure database connections
- Set up logging and monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Streamlit** for the beautiful web framework
- **FastAPI** for the robust API framework
- **OpenAI** for the AI capabilities
- **LangChain** for LLM integration
- **Plotly** for interactive visualizations

## 📞 Support

If you have any questions or need help:
- Open an issue on GitHub
- Check the documentation
- Review the code examples

---

**💧 Stay hydrated, stay healthy!**

*Built with ❤️ using modern Python technologies*
