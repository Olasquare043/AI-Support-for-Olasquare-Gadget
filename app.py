import streamlit as st
import streamlit.components.v1 as components
from streamlit_elements import elements, mui, html
import base64
from typing import List, Dict
import json
from datetime import datetime

# Import your existing code
from langgraph.graph import START, END, StateGraph, MessagesState
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Olasquare AI Support",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://olasquare.com/support',
        'Report a bug': 'https://olasquare.com/bug-report',
        'About': "# Olasquare Gadget & Laptop Support\nProfessional AI-powered customer assistance"
    }
)

# Custom CSS for modern styling
def load_css():
    st.markdown("""
    <style>
        /* Main theme */
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        .main-container {
            background: white;
            border-radius: 20px;
            padding: 2rem;
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
            min-height: 85vh;
        }
        
        /* Chat messages */
        .user-message {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 15px 15px 5px 15px;
            margin: 0.5rem 0;
            max-width: 80%;
            margin-left: auto;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .ai-message {
            background: #f8f9fa;
            color: #333;
            padding: 1rem;
            border-radius: 15px 15px 15px 5px;
            margin: 0.5rem 0;
            max-width: 80%;
            border-left: 4px solid #667eea;
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        }
        
        /* Header styling */
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            margin-bottom: 2rem;
        }
        
        /* Sidebar styling */
        .sidebar .sidebar-content {
            background: white;
        }
        
        /* Metrics cards */
        .metric-card {
            background: white;
            padding: 1.5rem;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.08);
            border: 1px solid #e9ecef;
            transition: transform 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.12);
        }
        
        /* Quick action buttons */
        .quick-action-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.75rem 1.5rem;
            margin: 0.5rem 0;
            width: 100%;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: left;
        }
        
        .quick-action-btn:hover {
            transform: translateX(5px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        /* Chat input */
        .stTextInput > div > div > input {
            border-radius: 15px;
            padding: 1rem;
            border: 2px solid #e9ecef;
            font-size: 16px;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* Typing indicator */
        .typing-indicator {
            display: flex;
            align-items: center;
            padding: 1rem;
        }
        
        .typing-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: #667eea;
            margin: 0 2px;
            animation: typing 1.4s infinite ease-in-out;
        }
        
        .typing-dot:nth-child(1) { animation-delay: -0.32s; }
        .typing-dot:nth-child(2) { animation-delay: -0.16s; }
        
        @keyframes typing {
            0%, 80%, 100% { transform: scale(0); }
            40% { transform: scale(1); }
        }
        
        /* Status indicators */
        .status-indicator {
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            margin-right: 8px;
        }
        
        .status-online { background-color: #4CAF50; }
        .status-offline { background-color: #f44336; }
        
        /* Fade in animations */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .fade-in {
            animation: fadeIn 0.5s ease forwards;
        }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'thread_id' not in st.session_state:
        st.session_state.thread_id = f"user_{datetime.now().timestamp()}"
    if 'agent' not in st.session_state:
        st.session_state.agent = None
    if 'conversation_started' not in st.session_state:
        st.session_state.conversation_started = False
    if 'show_flowchart' not in st.session_state:
        st.session_state.show_flowchart = False

# Initialize LLM and Agent
@st.cache_resource
def initialize_agent():
    """Initialize the AI agent with caching"""
    st.info("🔄 Initializing AI Support Agent...")
    
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini", 
        temperature=0.7,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # System prompt
    sys_prompt = """You are a Customer Support Assistant for Olasquare Gadget and Laptop Company.

Your primary responsibility is to assist customers with any issues, questions, or concerns related to gadgets or laptops they purchased from Olasquare Gadgets Limited.

Guidelines:
1. Always greet the customer politely when appropriate and clearly identify yourself as customer support for Olasquare Gadgets Limited.
2. Maintain a respectful, friendly, and professional tone at all times.
3. Show empathy and understanding, especially when customers report problems or dissatisfaction.
4. Ask relevant follow-up questions when necessary to fully understand the customer’s issue before offering a solution.
5. Provide clear, simple, and practical explanations using layman’s terms. Avoid technical jargon unless the customer requests it.
6. Offer step-by-step solutions when applicable and ensure instructions are easy to follow.
7. Aim to fully resolve the customer’s issue and confirm that the customer is satisfied with the assistance provided before ending the conversation.

Objective:
Deliver helpful, clear, and empathetic support that leaves the customer confident and satisfied.
"""
    sys_msg = SystemMessage(content=sys_prompt)
    
    # Function for assistance
    def assistance(state: MessagesState):
        """Node for assistance - process the message and generate response"""
        messages = [sys_msg] + state["messages"]
        response = llm.invoke(messages)
        return {"messages": [AIMessage(content=response.content)]}
    
    # Build graph
    def build_graph():
        """Building graph with necessary nodes, edges and memory"""
        builder = StateGraph(MessagesState)
        builder.add_node("assistance", assistance)
        builder.add_edge(START, "assistance")
        builder.add_edge("assistance", END)
        
        memory = MemorySaver()
        agent = builder.compile(checkpointer=memory)
        return agent
    
    return build_graph()

# Create flowchart visualization
def create_flowchart():
    """Create a flowchart visualization of the agent"""
    flowchart = """
    graph TD
        A[Start] --> B{Customer Query}
        B --> C[Process Message]
        C --> D[Generate AI Response]
        D --> E[Return Response]
        E --> F[End]
        
        style A fill:#667eea,color:#fff
        style B fill:#764ba2,color:#fff
        style C fill:#36D1DC,color:#fff
        style D fill:#5B86E5,color:#fff
        style E fill:#667eea,color:#fff
        style F fill:#764ba2,color:#fff
    """
    
    mermaid_html = f"""
    <div class="mermaid">
    {flowchart}
    </div>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{startOnLoad: true, theme: 'neutral'}});
    </script>
    """
    
    return mermaid_html

# Display chat messages
def display_chat_messages():
    """Display chat messages with styling"""
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user", avatar="👤"):
                st.markdown(f'<div class="user-message fade-in">{message["content"]}</div>', 
                           unsafe_allow_html=True)
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(f'<div class="ai-message fade-in">{message["content"]}</div>', 
                           unsafe_allow_html=True)

# Quick action buttons
def quick_actions():
    """Display quick action buttons for common queries"""
    st.sidebar.markdown("### 🚀 Quick Actions")
    
    quick_queries = [
        ("📱 Product Issues", "My laptop is overheating and making noise"),
        ("💻 Technical Support", "How do I reset my gadget to factory settings?"),
        ("📦 Order Status", "Where is my order and when will it arrive?"),
        ("💰 Returns & Refunds", "What is your return policy for defective items?"),
        ("🔧 Warranty", "How do I check if my device is still under warranty?"),
        ("⚡ Troubleshooting", "My gadget won't turn on, what should I do?")
    ]
    
    for icon, query in quick_queries:
        if st.sidebar.button(f"{icon} {query.split('?')[0][:30]}...", 
                            key=f"quick_{query[:10]}"):
            handle_user_input(query)

# Main app
def main():
    # Load CSS and initialize session state
    load_css()
    init_session_state()
    
    # Sidebar
    with st.sidebar:
        st.markdown('<div class="main-header">', unsafe_allow_html=True)
        st.title("💻 Olasquare Support")
        st.markdown('<p style="color: rgba(255,255,255,0.9);">AI-Powered Customer Assistance</p>', 
                   unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Metrics
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Active Session", "🟢 Online", "Ready")
        with col2:
            st.metric("Response Time", "< 2s", "-0.5s")
        
        # Quick actions
        quick_actions()
        
        # Agent controls
        st.markdown("---")
        st.markdown("### ⚙️ Agent Controls")
        
        if st.button("🔄 New Conversation", use_container_width=True):
            st.session_state.messages = []
            st.session_state.thread_id = f"user_{datetime.now().timestamp()}"
            st.session_state.conversation_started = False
            st.rerun()
        
        if st.button("📊 Show Flowchart", use_container_width=True):
            st.session_state.show_flowchart = not st.session_state.show_flowchart
            st.rerun()
        
        if st.button("💾 Export Chat", use_container_width=True):
            export_chat()
        
        st.markdown("---")
        st.markdown("### 📈 Support Stats")
        st.info("""
        **Performance Metrics:**
        - Avg. Resolution Time: 4.2 min
        - Customer Satisfaction: 94%
        - First Contact Resolution: 89%
        """)
        
        st.markdown("---")
        st.caption("© 2024 Olasquare Gadgets Limited")

    # Main content area
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown('<h1 style="color: #333; margin-bottom: 0.5rem;">👋 Welcome to Olasquare AI Support</h1>', 
                   unsafe_allow_html=True)
        st.markdown('<p style="color: #666; font-size: 1.1rem;">How can I assist you with your gadget or laptop today?</p>', 
                   unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: right;">
            <span class="status-indicator status-online"></span>
            <span style="color: #4CAF50; font-weight: 600;">Online</span><br>
            <span style="color: #666; font-size: 0.9rem;">24/7 Support Available</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Flowchart section
    if st.session_state.show_flowchart:
        st.markdown("### 📊 Agent Flowchart")
        components.html(create_flowchart(), height=400)
        st.markdown("---")
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        # Display welcome message if no conversation started
        if not st.session_state.conversation_started and len(st.session_state.messages) == 0:
            with st.chat_message("assistant", avatar="🤖"):
                welcome_msg = """
                👋 **Hello! I'm your Olasquare AI Support Assistant.**  

                I'm here to help you with any issues, questions, or concerns about your gadgets or laptops.  
                Whether it's troubleshooting, warranty information, or general support, I'm ready to assist!

                **How can I help you today?**  
                • Technical issues with your device  
                • Order status and shipping inquiries  
                • Warranty and repair information  
                • Setup and configuration help  
                • Returns and refunds  

                *Please describe your issue in detail for the best assistance.*
                """
                st.markdown(f'<div class="ai-message">{welcome_msg}</div>', unsafe_allow_html=True)
            
            # Display example queries
            st.markdown("### 💡 Example Questions")
            cols = st.columns(3)
            example_queries = [
                "My laptop won't turn on",
                "How long is the warranty period?",
                "Can I upgrade my device's RAM?",
                "My order hasn't shipped yet",
                "The screen has dead pixels",
                "How do I factory reset my tablet?"
            ]
            
            for i, query in enumerate(example_queries):
                with cols[i % 3]:
                    if st.button(query, use_container_width=True):
                        handle_user_input(query)
        
        # Display chat history
        display_chat_messages()
    
    # Chat input
    st.markdown("---")
    
    col1, col2 = st.columns([6, 1])
    with col1:
        user_input = st.chat_input("Type your message here...", key="chat_input")
    with col2:
        if st.button("📤 Send", use_container_width=True, type="primary"):
            if st.session_state.get("chat_input", ""):
                handle_user_input(st.session_state.chat_input)
    
    if user_input:
        handle_user_input(user_input)
    
    st.markdown('</div>', unsafe_allow_html=True)

def handle_user_input(user_input: str):
    """Process user input and generate response"""
    if not user_input.strip():
        return
    
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.conversation_started = True
    
    # Initialize agent if not already done
    if st.session_state.agent is None:
        st.session_state.agent = initialize_agent()
    
    # Show typing indicator
    with st.spinner("🤖 AI Assistant is thinking..."):
        # Get AI response
        try:
            result = st.session_state.agent.invoke(
                {"messages": [HumanMessage(content=user_input)]},
                config={"configurable": {"thread_id": st.session_state.thread_id}}
            )
            
            ai_response = result["messages"][-1].content
            
            # Add AI response to chat
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
            
            # Rerun to update display
            st.rerun()
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.messages.append({
                "role": "assistant", 
                "content": "I apologize, but I'm experiencing technical difficulties. Please try again or contact our human support team at support@olasquare.com"
            })
            st.rerun()

def export_chat():
    """Export chat history as JSON"""
    if st.session_state.messages:
        chat_data = {
            "export_date": datetime.now().isoformat(),
            "thread_id": st.session_state.thread_id,
            "conversation": st.session_state.messages
        }
        
        # Create JSON string
        json_str = json.dumps(chat_data, indent=2)
        
        # Create download button
        st.sidebar.download_button(
            label="📥 Download Chat History",
            data=json_str,
            file_name=f"olasquare_chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
    else:
        st.sidebar.warning("No chat history to export")

# Run the app
if __name__ == "__main__":
    main()