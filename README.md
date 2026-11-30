<div align="center">

# 🤖 AugustInnovate Support Chatbot

**A customer-support chatbot for CRM, Salesforce, Freshworks and cash flow management**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Styling-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript&logoColor=black)

</div>

---

## 📖 About

A customer-support chatbot for **AugustInnovate**, a company that provides CRM solutions, Salesforce and Freshworks services, and cash flow management.

It is built with **Flask** and answers questions from a built-in knowledge base, inside a polished chat interface with a parallax background and an anime-style support assistant.

> ℹ️ This bot is **rule-based**. It does not use an LLM or any external AI service, so **no API key is needed**.

---

## ✨ Features

- 💬 **Knowledge base answers** for CRM, Salesforce, Freshworks, cash flow, pricing, timelines, support, security and more (28 articles in `knowledge_base.json`)
- 🔍 **Keyword matching engine** (`kb_search.py`) that picks the best answer for each message, with a friendly fallback
- 🎨 **Modern chat UI** with typing indicator, quick-reply buttons, timestamps, and chat history saved in the browser
- 🌙 **Dark mode** toggle that also follows the system setting
- 🌌 **Parallax scene** with SVG skyline, clouds, stars and falling petals that react to the mouse
- 🧑‍🎤 **Animated anime support assistant** (inline SVG) that blinks and follows the cursor with her eyes
- 📱 **Responsive layout** for desktop and mobile, with reduced-motion support
- 🔒 **Safe rendering**: bot replies are escaped before display to prevent XSS

---

## 🛠 Tech Stack

- Python 3 and Flask
- HTML, CSS and vanilla JavaScript
- JSON knowledge base

---

## 📂 Project Structure

```
augustinnovate-bot/
├── app.py                 # Flask server and /chat route
├── kb_search.py           # Keyword matcher for the knowledge base
├── knowledge_base.json    # Articles: keywords + answers
├── templates/
│   └── index.html         # Chat page
└── static/
    ├── style.css          # Styles, parallax and animations
    └── AUGUST.png         # Company logo
```

---

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/Rajsinha7/Augustinnovate-chatbot.git
cd Augustinnovate-chatbot
```

**2. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install Flask**

```bash
pip install flask
```

**4. Run the app**

```bash
python app.py
```

**5. Open in your browser:** [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## ⚙️ How It Works

1. The browser sends the user's message to `POST /chat` as JSON: `{ "message": "..." }`.
2. `kb_search.py` compares the message with the keywords of every article in `knowledge_base.json`. Longer matching phrases score higher.
3. The best-scoring article's answer is returned as `{ "reply": "..." }`. If nothing matches, the `fallback` message is used.

---

## 🧠 Customising the Knowledge Base

Open `knowledge_base.json` and add or edit articles:

```json
{
  "id": "pricing",
  "title": "Pricing",
  "category": "Pricing",
  "keywords": ["pricing", "price", "cost", "how much"],
  "answer": "Your answer here. **Bold**, bullets and links are supported."
}
```

> ⚠️ Values written as `[LIKE THIS]` (prices, emails, phone numbers, timelines) are placeholders. Replace them with your real details before going live.

To change the theme colour, edit `--primary` and `--primary-2` at the top of `static/style.css`.

---

## 🗺 Roadmap

- [ ] Connect an LLM (for example the Claude API) for natural-language answers
- [ ] Lead-capture form with email notifications
- [ ] Admin page to edit articles without touching the JSON file

---

## 👤 Author and Contributions

**Rajsinha** · [GitHub](https://github.com/Rajsinha7)
**Manasa Srinivas** · [GitHub](https://github.com/manasasrinivas30)
---

<div align="center">

⭐ If you found this project useful, please give it a star!

</div>
