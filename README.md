🎭 AI Debate System: Multi-Model Battle Arena
Watch AI models debate each other! Groq's Llama argues FOR, Google's Gemini argues AGAINST, and an AI judge decides the winner.
🌟 Features

AI vs AI: Groq Llama 3.1 vs Google Gemini 2.5
Built with LangChain: Clean LCEL-powered code
AI Judge: Scores and declares winners
4-Round Format: Arguments → Rebuttals → Judgment
100% Free: Uses free API tiers
Any Topic: Debate whatever you want

⚡ Quick Start
bash# Clone and setup
git clone https://github.com/yourusername/ai-debate-system.git
cd ai-debate-system
pip install -r requirements.txt

# Add API keys to .env
cp .env.example .env
# Edit .env with your keys from:
# - Groq: console.groq.com
# - Google: aistudio.google.com

# Run it!
python debate.py
```

## 🏗️ How It Works
```
Pro Agent (Groq) → Argues FOR
Con Agent (Gemini) → Argues AGAINST
Judge (Groq) → Scores both sides
Moderator → Manages flow
```

## 📊 Sample Output
```
Topic: AI will do more good than harm for humanity

Round 1 - Pro: AI revolutionizes healthcare, education, sustainability...
Round 2 - Con: AI causes job loss, privacy risks, inequality...
Round 3 - Pro: Addresses concerns with regulation...
Round 4 - Con: Regulations insufficient, risks too high...

🏆 WINNER: Con (8/10) over Pro (6/10)
Reas 

📁 Project Structure

ai-debate-system/
├── agents/
│   ├── pro_agent.py          # Groq debater (native LangChain support)
│   ├── con_agent.py          # Gemini debater (uses custom wrapper)
│   ├── gemini_langchain.py   # Custom wrapper for Gemini-LangChain compatibility ⚙️
│   ├── judge.py              # Evaluator
│   └── moderator.py          # Flow manager
├── debate.py
├── requirements.txt
└── .env.example

🔧 Technical Note: Custom Gemini Integration
LangChain has native support for Groq, but Google Gemini required a custom wrapper to work properly with LangChain's architecture. The gemini_langchain.py file implements a custom BaseLLM class that bridges the Google Generative AI SDK with LangChain's interface.
Why this was necessary:

Groq works natively with LangChain → Used directly in pro_agent.py
Gemini's API wasn't compatible with LangChain's standard LLM interface → Required custom wrapper in gemini_langchain.py
The wrapper translates between Gemini's response format and LangChain's expected structure

This allows seamless integration of both models while maintaining clean, consistent code architecture.


🎯 Usage
Custom Topics:
python debate.py
# Edit line 77 in debate.py to change topic
Debate Ideas:

"Remote work vs office work"
"Social media: harm or benefit?"
"Nuclear energy for climate change"
"Space exploration worth it?"

🔧 Troubleshooting

429 Error: Wait 60s, rate limited
401 Error: Check API keys in .env
Import Error: Run pip install -r requirements.txt

📝 License
MIT License

Built with LangChain, Groq, and Google Gemini ❤️




Example output:
🎭 AI MODEL BATTLE DEBATE SYSTEM
Built with LangChain | Groq vs Google Gemini
======================================================================

Topic: Artificial Intelligence will do more good than harm for humanity

📍 Round 1: Pro (Groq Llama 3.1)
----------------------------------------------------------------------
💡 CLAIM: AI will do more good than harm for humanity

1. AI can revolutionize healthcare by enabling early disease detection,
   personalized treatment, and improved patient outcomes.

2. AI can optimize resource allocation, reduce waste, and enhance 
   sustainability leading to environmental benefits and economic growth.

3. AI-powered education tools can provide personalized learning experiences,
   improve access to quality education, and bridge the global knowledge gap.

🎯 By embracing AI responsibly, we can harness its potential to drive 
positive change and create a better future for all humanity.

📍 Round 2: Con (Google Gemini)
----------------------------------------------------------------------
💡 CLAIM: AI fundamentally poses a greater threat than benefit to humanity

1. **Massive Socioeconomic Disruption:** AI-driven automation triggers 
   widespread job displacement across nearly every sector...

2. Claims of AI fostering sustainability are undermined by its immense 
   energy consumption and resource depletion...

3. AI's foray into personalized education masks significant ethical dangers
   including privacy vulnerabilities and algorithmic biases...

🎯 AI creates a net negative impact on the human condition.

📍 Judge's Decision
======================================================================
🏆 WINNER: Con (Gemini)

📊 SCORES:
   Pro (Groq):   6/10 ⭐⭐⭐⭐⭐⭐
   Con (Gemini): 8/10 ⭐⭐⭐⭐⭐⭐⭐⭐

💭 REASONING:
The Con arguments presented a more comprehensive and well-reasoned case.
Their points on massive job displacement, autonomous weapons proliferation,
and erosion of human autonomy were well-supported and difficult to counter.




