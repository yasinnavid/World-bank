# 🌍 European Development Indicators

### Interactive World Bank Data Application built with Python & Streamlit

**European Development Indicators** is an interactive analytical application that connects directly to the **World Bank Indicators API** and transforms public development data into dynamic KPIs, country comparisons, geographic views, and historical trends.

> **World Bank API → Python / Pandas → Plotly → Streamlit**

The project demonstrates how public API data can be retrieved, processed, visualized, and deployed as a lightweight analytical product without requiring a local database or static dataset.

---

## 📌 Project Overview

The application provides a simple way to explore and compare major development indicators across **European countries**.

Instead of downloading World Bank datasets manually, the application retrieves the selected indicator directly from the World Bank API. Users choose the countries, development indicator, and time period they want to analyze, and the dashboard updates dynamically.

The project focuses on four core areas:

- API-based data acquisition
- Python data transformation
- Interactive data visualization
- Web-based analytical application development

---

## 🏗️ Architecture

```text
               WORLD BANK
             Indicators API
                   │
                   ▼
             Python Requests
                   │
                   ▼
             Pandas Processing
                   │
         Clean • Filter • Format
                   │
                   ▼
               Streamlit
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
      KPIs       Charts       Map
                   │
                   ▼
          Interactive Analysis
```

Unlike a traditional BI solution, the application does not depend on a pre-built data warehouse. The World Bank API acts as the live public data source and Python handles the analytical processing required by the interface.

---

## 🔌 World Bank API Integration

The application accesses development indicators using the **World Bank Indicators API**.

API requests are constructed dynamically according to the user's selections, allowing the application to retrieve only the data needed for the current analysis.

Conceptually:

```text
User selections
      │
      ├── Country / Countries
      ├── Development Indicator
      └── Year Range
      │
      ▼
World Bank Indicators API
      │
      ▼
JSON Response
      │
      ▼
Python / Pandas
      │
      ▼
Interactive Dashboard
```

This means the repository does not need to contain a large development dataset.

---

## 🌍 European Focus

The application is intentionally focused on **European countries** rather than the full World Bank country catalog.

This narrower scope creates a more coherent analytical interface and makes country comparisons easier to interpret.

Countries available in the application include economies across different parts of Europe, allowing users to compare development patterns within the region.

---

## 🎛️ Interactive Filters

The dashboard includes a horizontal filter area directly below the main header.

Users can select:

- **Country / Countries**
- **Development Indicator**
- **Year Range**

The visualizations and headline figures automatically respond to these selections.

This allows the same application to answer many different analytical questions without requiring separate dashboards for each indicator.

---

## 📊 Dynamic Indicator Cards

The application presents the latest available values for the selected indicator using KPI-style cards.

The section title changes dynamically according to the indicator selected by the user.

For example:

```text
GDP per capita selected
        ↓
Card section → GDP per capita

Population selected
        ↓
Card section → Population

Unemployment selected
        ↓
Card section → Unemployment rate
```

Large values are automatically formatted into readable units such as:

- **K** → thousands
- **M** → millions
- **B** → billions
- **T** → trillions

This keeps the dashboard readable even when indicators have very different numerical scales.

---

## 📊 Country Comparison

The comparison bar chart allows users to quickly compare the selected development indicator across European countries.

This view is particularly useful for questions such as:

- Which selected country has the highest value?
- How large are differences between countries?
- Which economies have similar indicator levels?
- How does one country's latest value compare with its European peers?

---

## 🗺️ Interactive Bubble Map

The application includes a geographic bubble map focused on Europe.

Each marker represents a country and its size is proportional to the selected indicator value.

The map combines geographic context with quantitative analysis and provides interactive tooltips containing information such as:

- Country
- Capital
- Reporting year
- Indicator value

The light basemap and consistent green markers are designed to keep attention on the data rather than decorative map elements.

---

## 📈 Historical Trend Analysis

A historical line chart shows how the selected indicator has changed over the chosen period.

Users can use this view to identify:

- Long-term development trends
- Periods of growth or decline
- Differences in trajectories between countries
- Structural changes over time
- Convergence or divergence between European economies

The trend analysis complements the latest-value comparison by adding historical context.

---

## 🎨 Interface Design

The application uses a distinct **green visual identity** to separate it visually from my Eurostat asylum analytics project.

The interface includes:

- Wide dashboard layout
- Green analytical theme
- Large branded header
- Horizontal filter panel
- Responsive KPI cards
- Interactive Plotly visualizations
- European bubble map
- Consistent typography and spacing
- Dynamic indicator labels

The dashboard is intentionally kept on **one page**, allowing users to move naturally from filters and headline figures to country comparisons, geographic analysis, and historical trends.

---

## 🛠️ Technology Stack

| Area | Technology |
|---|---|
| Data Source | World Bank Open Data |
| API | World Bank Indicators API |
| Language | Python |
| Data Processing | Pandas |
| HTTP / API Requests | Requests |
| Visualization | Plotly |
| Application Framework | Streamlit |
| Deployment | Streamlit Community Cloud |
| Version Control | Git / GitHub |

---

## 📁 Repository Structure

The application uses a lightweight repository structure:

```text
world-bank-indicators/
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

Because data is retrieved directly from the World Bank API, the application does not require a local CSV or database containing the development indicators.

---

## 🚀 Running the Application

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd world-bank-indicators
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

A typical `requirements.txt` contains:

```text
streamlit
pandas
plotly
requests
```

### 3. Launch the application

```bash
streamlit run streamlit_app.py
```

The application will open locally and retrieve the selected indicator data from the World Bank API.

---

## ☁️ Deployment

The application can be deployed directly from GitHub using **Streamlit Community Cloud**.

The core deployment requires:

```text
streamlit_app.py
requirements.txt
```

Since the application uses publicly accessible World Bank data, the analytical data source does not require database credentials or a private API key.

---

## 💡 Analytical Questions

Depending on the selected indicator, the application can help explore questions such as:

- How do European countries compare on a selected development indicator?
- Which countries currently have the highest or lowest values?
- How has an indicator changed over time?
- Are selected European countries converging or diverging?
- Which countries show similar development patterns?
- How much has a country's indicator changed within the selected period?
- Where are the highest and lowest values geographically concentrated?

Because the indicator is user-selectable, the same application can support multiple economic, social, demographic, and development-oriented analyses.

---

## 🎯 What This Project Demonstrates

### API Integration

Retrieving live public development data programmatically through the World Bank Indicators API rather than relying on static files.

### Data Transformation

Using Python and Pandas to clean, organize, filter, and reshape API responses for analytical use.

### Dynamic Analytics

Building calculations and visualizations that automatically adapt to the user's selected countries, indicator, and time range.

### Data Visualization

Presenting the same underlying data through complementary analytical views including KPI cards, bar charts, geographic maps, and historical trends.

### Application Development

Turning a Python analysis workflow into a usable interactive web application with Streamlit.

### Deployment

Packaging the project into a lightweight GitHub repository that can be deployed through Streamlit Community Cloud.

---

## 🔄 Project Workflow

```text
SELECT ANALYSIS
Country • Indicator • Years
          ↓
WORLD BANK API
Retrieve observations
          ↓
PYTHON / PANDAS
Clean • Transform • Filter
          ↓
ANALYTICAL LAYER
KPIs • Comparisons • Trends
          ↓
STREAMLIT / PLOTLY
Interactive web application
```

---

## 🚀 Potential Future Improvements

Possible future extensions include:

- Additional World Bank development indicators
- Indicator categories and search functionality
- EU and regional benchmark averages
- Country ranking tables
- Percentage-change calculations
- Correlation analysis between two indicators
- Multi-indicator comparison
- Downloadable filtered datasets
- Automated caching and performance optimization
- Additional regional dashboards beyond Europe

---

## 👤 Author

**Yasin Navid**

*Data Analytics Portfolio Project | Python • World Bank API • Pandas • Plotly • Streamlit*
