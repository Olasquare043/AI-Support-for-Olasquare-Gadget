# Olasquare AI Customer Support Assistant

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)

A modern, professional AI-powered customer support interface for Olasquare Gadget and Laptop Company, built with Streamlit and LangGraph.

Access the live application: (https://ai-support-for-olasquare-gadget.streamlit.app/)

## ✨ Features

### 🎨 **Modern UI/UX Design**
- **Gradient Theme**: Beautiful purple-blue gradient color scheme
- **Animated Elements**: Smooth transitions and fade-in animations
- **Card-Based Layout**: Professional card components with shadows
- **Responsive Design**: Works seamlessly on desktop and mobile

### 🤖 **AI-Powered Support**
- **GPT-4o-mini Integration**: Advanced language model for natural conversations
- **Memory Management**: Persistent conversation memory using LangGraph checkpoints
- **Context-Aware Responses**: Maintains conversation context across sessions
- **Empathetic Tone**: Professional and friendly customer support persona

### 📱 **User Interface Components**
- **Real-time Chat Interface**: Beautiful message bubbles with avatars
- **Quick Action Buttons**: Common queries accessible with one click
- **Flowchart Visualization**: Interactive agent workflow diagram
- **Performance Dashboard**: Support metrics and statistics
- **Chat Export**: Export conversations as JSON files

### ⚙️ **Professional Features**
- **Session Management**: Start new conversations or continue existing ones
- **Typing Indicators**: Visual feedback during AI processing
- **Status Monitoring**: Real-time agent availability status
- **Error Handling**: Graceful error recovery and user-friendly messages

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/olasquare-ai-support.git
cd olasquare-ai-support
```

2. **Create a virtual environment (recommended)**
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

4. **Configure environment variables**
```bash
# Create .env file
echo "OPENAI_API_KEY=your_api_key_here" > .env
```
Replace `your_api_key_here` with your actual OpenAI API key.

### Running the Application

1. **Start the Streamlit app**
```bash
streamlit run app.py
```

2. **Access the application**
- Open your browser and navigate to `http://localhost:8501`
- The application will automatically open in your default browser

## 📁 Project Structure

```
olasquare-ai-support/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (create this)
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory with:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Customizing the AI Agent

The AI agent's behavior can be customized by modifying the system prompt in `app.py`:

```python
sys_prompt = """You are a Customer Support Assistant for Olasquare Gadget and Laptop Company...

# Modify guidelines here
Guidelines:
1. Always greet the customer politely...
2. Maintain a respectful, friendly tone...
# ... etc
"""
```

## 🎯 Usage Guide

### Starting a Conversation
1. Launch the application
2. Type your query in the chat input at the bottom
3. Press Enter or click the Send button

### Using Quick Actions
- Click any of the pre-defined buttons in the sidebar for common queries:
  - Product Issues
  - Technical Support
  - Order Status
  - Returns & Refunds
  - Warranty Information
  - Troubleshooting

### Managing Conversations
- **New Conversation**: Click "🔄 New Conversation" in sidebar
- **Export Chat**: Click "💾 Export Chat" to download conversation history
- **View Flowchart**: Click "📊 Show Flowchart" to see agent workflow

## 🖼️ Screenshots

*(Screenshots would be included here in actual documentation)*

**Main Interface**: Modern chat interface with gradient header and sidebar controls  
**Chat View**: User and AI messages in styled bubbles with avatars  
**Flowchart**: Visual representation of the agent's decision process  
**Mobile View**: Responsive design adapted for mobile devices  

## 🛠️ Development

### Local Development
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run with hot reload
streamlit run app.py --server.runOnSave true
```

### Code Structure
```python
# Main components:
# - load_css(): Custom CSS styling
# - init_session_state(): Session state management
# - initialize_agent(): AI agent setup
# - create_flowchart(): Visualization component
# - display_chat_messages(): Chat rendering
# - handle_user_input(): Message processing
# - main(): Application entry point
```

### Adding Features
1. **New Quick Actions**: Add to `quick_queries` list in `quick_actions()` function
2. **Custom Styling**: Modify CSS in `load_css()` function
3. **Additional Metrics**: Add new metric cards in sidebar
4. **New AI Features**: Extend the LangGraph agent in `initialize_agent()`

## 📊 Performance Metrics

The dashboard displays:
- **Avg. Resolution Time**: 4.2 minutes
- **Customer Satisfaction**: 94%
- **First Contact Resolution**: 89%
- **Response Time**: < 2 seconds

## 🔒 Security Notes

- **API Keys**: Never commit `.env` files to version control
- **Session Data**: Conversations are stored in session memory only
- **Input Validation**: All user inputs are processed securely through LangChain
- **Error Handling**: Comprehensive error handling prevents sensitive data leakage

## 🚀 Deployment

### Deploy to Streamlit Cloud
1. Push code to GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set environment variables in Streamlit Cloud settings
5. Deploy!

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 📈 Monitoring & Analytics

### Built-in Analytics
- Conversation length tracking
- Response time monitoring
- Error rate calculation
- User engagement metrics

### Custom Analytics Integration
Add custom analytics by extending the `handle_user_input()` function:
```python
# Log conversation metrics
def log_conversation_metrics(user_input, ai_response, response_time):
    # Add your analytics code here
    pass
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## 🙏 Acknowledgments

- **Streamlit** for the amazing web app framework
- **OpenAI** for GPT-4o-mini
- **LangChain/LangGraph** for the agent framework

---

<p align="center">
Made with ❤️ by Olasquare 
<br>
<a href="https://saheed-olayemi.vercel.app/">Visit our website</a> • 
<a href="mailto:olasquareconsults@gmail.com">Contact Support</a>
</p>