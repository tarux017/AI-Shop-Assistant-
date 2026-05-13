# AI Shop Assistant 🛒
**A Voice-to-Ledger tool for local shopkeepers.**

### 💡 The Problem
Many local shopkeepers in India still use physical notebooks (Hisaab Kitaab) to track daily sales. This is slow, prone to errors, and hard to search.

### 🚀 The Solution
A hands-free digital ledger. Shopkeepers simply speak the transaction (in English, Hindi, or Hinglish), and Gemini AI extracts the customer name, item, amount, and transaction type into a clean digital dashboard.

### 🛠️ Tech Stack
* **Frontend:** HTML5, CSS3, JavaScript (Web Speech API)
* **Backend:** Python, Flask, Flask-CORS
* **AI Engine:** Google Gemini 2.5 Flash

### 🔧 Setup
1. Clone the repo.
2. Install requirements: `pip install flask flask-cors google-genai`.
3. Add your Gemini API Key in `app.py`.
4. Run `python app.py` and open `index.html`.
