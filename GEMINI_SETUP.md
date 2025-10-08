# 🤖 Gemini AI Integration Setup

## 🚀 Quick Setup (Free!)

### **1. Get Free Gemini API Key**
```bash
# Visit: https://makersuite.google.com/app/apikey
# Click "Create API Key"
# Copy your key (starts with "AIza...")
```

### **2. Set Environment Variable**

**Windows:**
```cmd
set GEMINI_API_KEY=your_api_key_here
python web_dashboard.py
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY=your_api_key_here
python web_dashboard.py
```

**Or create `.env` file:**
```bash
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

### **3. Install Dependencies**
```bash
pip install google-generativeai
```

---

## 🎯 How It Works

### **Gemini Integration Features:**

#### **1. Context-Aware Responses**
Gemini knows your current network state:
- CPU Usage: 45.2%
- Memory Usage: 62.1%
- Active Users: 23
- Latency: 12.5ms
- UPF Replicas: 2

#### **2. AI Agent Knowledge**
Gemini understands all 7 agents:
- ADR-Agent (Isolation Forest)
- Predictive-Agent (LSTM)
- Experience-Agent (Random Forest)
- Coordinator-Agent (Multi-agent RL)
- Executor-Agent (Safe execution)
- INO-Agent (Intent processing)
- Explainability-Agent (Transparency)

#### **3. Smart Prompting**
```python
# Automatic context injection:
"""
You are an expert 5G network AI assistant working with autonomous AI agents.

Current Network State:
- CPU Usage: 45.2%
- Memory Usage: 62.1%
- Active Users: 23
- Latency: 12.5ms

Our AI Agent System:
- ADR-Agent: Anomaly Detection & Remediation
- Predictive-Agent: Load Forecasting
- [... full context ...]

Question: {user_question}
"""
```

---

## 💬 Example Questions

### **Network Operations:**
- "Why is CPU usage at 75%?"
- "Should I scale UPF now?"
- "What's causing high latency?"
- "How are the agents performing?"

### **AI Agent Insights:**
- "Which agent detected the last anomaly?"
- "How does the Predictive-Agent work?"
- "What decisions did Coordinator make today?"
- "Explain the last scaling action"

### **Technical Analysis:**
- "Compare Isolation Forest vs LSTM performance"
- "What's the ROI of our AI agents?"
- "How to optimize network efficiency?"
- "Predict tomorrow's peak load"

---

## 🎬 Demo Conversations

### **Example 1: Network Analysis**
```
User: "CPU is at 78%, should I be concerned?"

Gemini: "At 78% CPU utilization, you're approaching the ADR-Agent's 
anomaly threshold of 80%. The Isolation Forest model will likely 
trigger scaling recommendations soon. With 23 active users and 
12.5ms latency, the system is still performing well, but proactive 
scaling would prevent potential degradation. I recommend monitoring 
for the next 5 minutes - if it hits 80%, the ADR-Agent will 
automatically propose UPF scaling to the Coordinator-Agent."
```

### **Example 2: Agent Performance**
```
User: "How are our AI agents collaborating?"

Gemini: "Your 7-agent system is performing excellently! The 
Predictive-Agent's LSTM model is forecasting load trends, while 
ADR-Agent's Isolation Forest maintains 95%+ confidence in anomaly 
detection. The Coordinator-Agent is successfully orchestrating 
decisions with minimal conflicts. With current metrics showing 
stable performance, the agents are operating in harmony - exactly 
what you want for autonomous network management."
```

---

## 🔧 Advanced Configuration

### **Custom Prompts**
Edit `web_dashboard.py`:
```python
network_context = f"""
Your custom system prompt here...
Current Network State: {network_state}
Question: {question}
"""
```

### **Different Models**
```python
# Use different Gemini models:
gemini_model = genai.GenerativeModel('gemini-pro')        # Default
gemini_model = genai.GenerativeModel('gemini-pro-vision') # With vision
```

### **Response Tuning**
```python
response = gemini_model.generate_content(
    network_context,
    generation_config={
        'temperature': 0.3,      # Lower = more focused
        'max_output_tokens': 500, # Limit response length
    }
)
```

---

## 🚨 Troubleshooting

### **"Gemini API key not configured"**
- Set `GEMINI_API_KEY` environment variable
- Restart the dashboard after setting the key

### **"Error connecting to Gemini AI"**
- Check your API key is valid
- Verify internet connection
- Check API quota limits

### **"Rate limit exceeded"**
- Gemini free tier has limits
- Wait a few minutes and try again
- Consider upgrading to paid tier

---

## 💡 Tips

### **Best Questions:**
✅ Specific network scenarios
✅ Agent behavior analysis  
✅ Performance optimization
✅ Technical explanations

### **Avoid:**
❌ General questions unrelated to networks
❌ Very long questions (>500 chars)
❌ Rapid-fire questions (rate limits)

---

## 🎯 Integration Benefits

### **For Operators:**
- **Instant expertise** - Ask any network question
- **Context awareness** - Knows your current state
- **Agent insights** - Understand AI decisions
- **Learning tool** - Improve network knowledge

### **For Presentations:**
- **Interactive demos** - Answer stakeholder questions
- **Technical depth** - Explain complex concepts
- **Real-time analysis** - Analyze current scenarios
- **Professional polish** - AI-powered insights

---

## 🌟 Free Tier Limits

**Gemini Free Tier:**
- ✅ 60 requests per minute
- ✅ 1,500 requests per day
- ✅ No cost for basic usage
- ✅ Perfect for demos and development

**Perfect for:**
- Dashboard demonstrations
- Development and testing
- Small team usage
- Proof of concept

---

## 🚀 Ready to Use!

1. ✅ Get API key from Google AI Studio
2. ✅ Set `GEMINI_API_KEY` environment variable  
3. ✅ Start dashboard: `python web_dashboard.py`
4. ✅ Ask questions in the Gemini input box
5. ✅ Get intelligent, context-aware responses!

**Your 5G AI network now has a conversational AI assistant! 🎉**
