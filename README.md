# AI-Powered Product Recommendation Chatbot

A smart chatbot that recommends products based on user queries and price constraints. It features a modern, responsive UI and a Python-based recommendation engine that supports both live internet search and a local product database.

## Features
- **Live Product Search**: Uses **SearchApi.io** to fetch real-time product data (prices, availability) from Google Shopping.
- **Smart Recommendations**: Suggests products based on keywords and price limits.
- **Fallback Mechanism**: Automatically switches to a local database (`products.json`) if no API key is provided or the internet is unavailable.
- **Interactive Chat Interface**: User-friendly chat UI with a premium dark theme.
- **Visual Richness**: Displays high-quality product images within the chat.
- **Direct Purchase**: Includes "Buy Now" buttons that link directly to product pages.
- **Localized Pricing**: Displays prices in Rs. for relevant markets.

## Tech Stack
- **Frontend**: React, Vite, Vanilla CSS (Custom Design System)
- **Backend**: Python, Flask, SearchApi.io Integration
- **Data**: JSON-based product database (fallback)

## Prerequisites
- Node.js (v14+ recommended)
- Python (v3.8+ recommended)

## Installation & Setup

### 1. Backend Setup
Navigate to the backend directory and install dependencies:

```bash
cd backend
pip install flask flask-cors requests python-dotenv
```

#### Configuration (Optional but Recommended)
To enable live product search, you need a free API key from [SearchApi.io](https://www.searchapi.io/).

1. Create a file named `.env` in the `backend` folder.
2. Add your API key:
   ```
   SEARCHAPI_KEY=your_api_key_here
   ```
3. If you skip this, the bot will use the sample data in `products.json`.

Start the Flask server:

```bash
python app.py
```
The backend will run on `http://localhost:5000`.

### 2. Frontend Setup
Open a new terminal, navigate to the frontend directory, and install dependencies:

```bash
cd frontend
npm install
```

Start the development server:

```bash
npm run dev
```
The frontend will run on `http://localhost:5173`.

## Usage
1. Open your browser and go to `http://localhost:5173`.
2. In the chat input, type what you are looking for.
   - Example: *"I need a gaming laptop under 80000"*
   - Example: *"Show me some headphones"*
3. The chatbot will reply with the best matching products from the live search (or local database).

## Project Structure
```
product_recommendation_chatbot/
├── backend/
│   ├── app.py              # Flask API application
│   ├── products.json       # Local product database (fallback)
│   ├── recommender.py      # Recommendation logic (Live + Local)
│   ├── .env                # Environment variables (API Key)
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/     # React components (ChatInterface, ProductCard)
│   │   ├── App.jsx         # Main App component
│   │   └── index.css       # Global styles
│   └── package.json        # Frontend dependencies
└── README.md               # Project documentation
```
