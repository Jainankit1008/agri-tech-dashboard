# 🌾 Agri-Tech Analytics Dashboard

## 🚀 Overview

The **Agri-Tech Analytics Dashboard** is an interactive data visualization tool designed to assist farmers, traders, and policymakers in analyzing agricultural market trends across India.

Built with **Python** and **Streamlit**, this application transforms raw CSV market data into actionable insights using AI-driven logic and interactive charts.

## 🌟 Key Features

- **💡 Smart AI Insights:** Automatically identifies highest/lowest commodities, market dominance, and price volatility.
- **📊 Interactive Visualizations:** Features Plotly Treemaps and Histograms for deep-dive analysis.
- **📈 Time-Series Trends:** Tracks modal price fluctuations over time (if date data is present).
- **🌍 Dynamic Filtering:** Slice data by State and Commodity in real-time.

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Framework:** Streamlit
- **Data Processing:** Pandas
- **Visualization:** Plotly Express

## ⚙️ Installation & Setup

1.  **Clone the repository**

    ```bash
    git clone [https://github.com/YOUR_USERNAME/agri-tech-dashboard.git](https://github.com/YOUR_USERNAME/agri-tech-dashboard.git)
    cd agri-tech-dashboard
    ```

2.  **Install dependencies**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**

    ```bash
    streamlit run app.py
    ```

4.  **Upload Data**
    - The app requires a CSV file with columns: `state`, `commodity`, `market`, `modal_price`, `min_price`, `max_price`.
    - A sample file `market_data.csv` is included in this repo.

## 🔮 Future Roadmap

- Integrate real-time API feeds (e.g., Gov. of India Agmarknet).
- Add Machine Learning models for price forecasting.
- Export reports to PDF/Excel.

---

_Created by ankit jain_
