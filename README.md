AugustInnovate Support Chatbot

A customer-support chatbot for AugustInnovate, a company that provides CRM solutions, Salesforce and Freshworks services, and cash flow management. It is built with Flask and answers questions from a built-in knowledge base, inside a polished chat interface with a parallax background and an anime-style support assistant.

Features
Knowledge base answers for CRM, Salesforce, Freshworks, cash flow, pricing, timelines, support, security and more (28 articles in knowledge_base.json)
Keyword matching engine (kb_search.py) that picks the best answer for each message, with a friendly fallback
Modern chat UI: typing indicator, quick-reply buttons, timestamps, and chat history saved in the browser
Dark mode toggle that also follows the system setting
Parallax scene with SVG skyline, clouds, stars and falling petals that react to the mouse
Animated anime support assistant (inline SVG) that blinks and follows the cursor with her eyes
Responsive layout for desktop and mobile, with reduced-motion support
Safe rendering: bot replies are escaped before display to prevent XSS

This bot is rule-based. It does not use an LLM or any external AI service, so no API key is needed.

Tech stack
Python 3 and Flask
HTML, CSS and vanilla JavaScript
JSON knowledge base
Project structure
augustinnovate-bot/
├── app.py                 # Flask server and /chat route
├── kb_search.py           # Keyword matcher for the knowledge base
├── knowledge_base.json    # Articles: keywords + answers
├── templates/
│   └── index.html         # Chat page
└── static/
    ├── style.css          # Styles, parallax and animations
    └── AUGUST.png         # Company logo
Getting started
Clone the repository
bash
git clone https://github.com/Rajsinha7/Augustinnovate-chatbot.git
cd Augustinnovate-chatbot
Create and activate a virtual environment Windows (PowerShell):
powershell
python -m venv venv
venv\Scripts\activate

macOS / Linux:

bash
python3 -m venv venv
source venv/bin/activate
Install Flask
bash
pip install flask
Run the app
bash
python app.py
Open http://127.0.0.1:5000 in your browser.
How it works:
The browser sends the user's message to POST /chat as JSON: { "message": "..." }.
kb_search.py compares the message with the keywords of every article in knowledge_base.json. Longer matching phrases score higher.
The best-scoring article's answer is returned as { "reply": "..." }. If nothing matches, the fallback message is used.
Customising the knowledge base

Open knowledge_base.json and edit or add articles:

json
{
  "id": "pricing",
  "title": "Pricing",
  "category": "Pricing",
  "keywords": ["pricing", "price", "cost", "how much"],
  "answer": "Your answer here. **Bold**, bullets and links are supported."
}
The browser sends the user's message to POST /chat as JSON: { "message": "..." }.
kb_search.py compares the message with the keywords of every article in knowledge_base.json. Longer matching phrases score higher.
The best-scoring article's answer is returned as { "reply": "..." }. If nothing matches, the fallback message is used.
