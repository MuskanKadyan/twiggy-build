# 🎀 Twiggy Genie — Your little AI food buddy! 🍜

Hii! Welcome to **Twiggy Genie** 💗

Twiggy Genie is my little AI-powered food ordering project. I built it to make finding food and ordering it easier, smarter, and a little more fun!

Imagine having a food buddy who knows your food preferences, checks your budget, remembers your dietary restrictions, and helps you order your favourite meals. That's exactly what I wanted Twiggy Genie to do! ✨

## 🌷 What can Twiggy Genie do?

- 🍕 **Find restaurants** — Discover restaurants based on your preferences.
- 🍱 **Explore menus** — Check out available dishes and their prices.
- 🥗 **Diet-friendly choices** — Consider dietary preferences and food allergies.
- 💰 **Budget-friendly ordering** — Keep track of your spending.
- 🛒 **Smart cart** — Add dishes and manage your cart.
- 💌 **Order preview** — Review your order before confirming it.
- 🚚 **Order tracking** — Check your order status after placing it.
- 🔐 **Authentication** — Keep user sessions protected.

## 🧁 Tech I used

A little look at what's powering Twiggy Genie:

- Python
- FastAPI
- MCP (Model Context Protocol)
- SQLite
- JSON datasets
- Groq API

## 💻 Project structure

```text
twiggy-build/
│
├── data/
│   ├── dishes.json
│   ├── restaurants.json
│   └── intents.json
│
├── auth.py
├── cart.py
├── config.py
├── data.py
├── db.py
├── distance.py
├── guardrails.py
├── main.py
├── mcp_server.py
├── orders.py
├── search.py
├── test_mcp.py
├── test_rules.py
└── .gitignore
```

## 🚀 Let's run it!

Want to try Twiggy Genie on your laptop? Follow these steps:

**1. Clone the repository**

```bash
git clone https://github.com/MuskanKadyan/twiggy-build.git
cd twiggy-build
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate it (Windows)**

```powershell
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Add your environment variables**

Create a `.env` file and add your own Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

**6. Start the server**

```bash
uvicorn main:app --reload
```

Your server should now be running at `http://127.0.0.1:8000` 🌸


Made with lots of curiosity, code, and a little bit of pink energy! 🎀

**— Muskan 💗**
