# Sales Analytics Dashboard - Business Analyst Portfolio Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-1.5+-green.svg)
![Tableau](https://img.shields.io/badge/Tableau-Public-orange.svg)

## 📋 Overview

This project demonstrates end-to-end business analytics capabilities including data cleaning, exploratory data analysis (EDA), KPI extraction, and interactive dashboard creation. The analysis examines sales performance across multiple dimensions: product lines, geographic regions, customer segments, and time periods.

**Business Objective**: Analyze historical sales data to identify trends, performance drivers, and opportunities for revenue optimization.

---

## 📊 Dataset Description

### Source
- **File**: `sales_data_sample.csv`
- **Records**: 2,824 transactions
- **Time Period**: 2003-2005
- **Dimensions**: 25 columns

### Key Fields
- **Order Information**: Order Number, Order Date, Order Status, Order Line Number
- **Product Data**: Product Line, Product Code, MSRP
- **Sales Metrics**: Quantity Ordered, Price Each, Sales Amount
- **Customer Data**: Customer Name, Contact Information
- **Geographic Data**: Country, Territory, City, State, Postal Code
- **Segmentation**: Deal Size (Small, Medium, Large)

### Data Quality
- Cleaned and preprocessed for analysis
- Missing values handled appropriately
- Date formats standardized
- Numeric fields validated

---

## 🛠️ Tools & Technologies

### Data Processing
- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations

### Visualization
- **Tableau Public**: Interactive dashboard creation (free)

### Version Control
- **Git**: Source code management
- **GitHub**: Project hosting and documentation

---

## 📈 Key Performance Indicators (KPIs)

### Revenue Metrics
- Total Revenue
- Average Order Value (AOV)
- Revenue Growth (YoY, MoM)
- Revenue by Product Line
- Revenue by Territory/Region

### Operational Metrics
- Total Orders
- Total Customers
- Orders per Customer
- Average Quantity per Order

### Performance Metrics
- Top 10 Customers by Revenue
- Top 10 Products by Revenue
- Product Line Performance
- Regional Performance
- Deal Size Distribution

### Trend Analysis
- Monthly Revenue Trends
- Quarterly Performance
- Year-over-Year Growth
- Seasonal Patterns

---

## 🔍 Key Insights

### 1. Product Performance
- Identification of top and bottom-performing product lines
- Revenue concentration analysis
- Cross-selling opportunities

### 2. Geographic Analysis
- Regional revenue distribution
- Country-level performance rankings
- Market penetration insights

### 3. Customer Segmentation
- Deal size distribution (Small, Medium, Large)
- Top customer identification
- Customer lifetime value indicators

### 4. Temporal Trends
- Seasonal patterns identification
- Growth trajectory analysis
- Peak sales period identification

### 5. Operational Insights
- Order status breakdown
- Disputed order analysis
- Fulfillment efficiency metrics

*For detailed insights, see [insights.md](./insights.md)*

---

## 📁 Project Structure

```
sales-analytics-project/
│
├── analysis.py                 # Main data analysis script
├── clean_sales.csv             # Cleaned dataset for Tableau
├── requirements.txt            # Python dependencies
│
├── kpi_*.csv                   # KPI summary tables
│   ├── kpi_monthly_revenue.csv
│   ├── kpi_product_performance.csv
│   ├── kpi_region_performance.csv
│   ├── kpi_country_performance.csv
│   ├── kpi_deal_size_performance.csv
│   ├── kpi_top_customers.csv
│   ├── kpi_top_products.csv
│   ├── kpi_status_analysis.csv
│   ├── kpi_yearly_revenue.csv
│   └── kpi_quarterly_performance.csv
│
├── dashboard_design.md         # Tableau dashboard guide
├── insights.md                 # Detailed insights & recommendations
├── README.md                   # This file
│
└── screenshots/                # Dashboard screenshots
    ├── dashboard_full.png
    ├── revenue_trend.png
    ├── product_performance.png
    └── regional_analysis.png
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd sales-analytics-project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare data**
   - Ensure `sales_data_sample.csv` is in the parent directory
   - Or update the path in `analysis.py`

4. **Run analysis**
   ```bash
   python analysis.py
   ```

5. **Import to Tableau**
   - Open Tableau Public
   - Connect to `clean_sales.csv`
   - Follow instructions in `dashboard_design.md`

---

## 📊 Dashboard

### Tableau Public Link
🔗 **[View Interactive Dashboard](https://public.tableau.com/app/profile/yourname/viz/YourDashboardName)**

*Replace with your actual Tableau Public link after publishing*

### Dashboard Features
- **Interactive Filters**: Year, Territory, Product Line, Deal Size
- **KPI Cards**: Total Revenue, Orders, Customers, AOV
- **Revenue Trend**: Monthly/Quarterly/Yearly line chart
- **Product Performance**: Horizontal bar chart
- **Regional Analysis**: Map or bar chart visualization
- **Top Customers**: Sortable table
- **Deal Size Distribution**: Pie or bar chart

### Screenshots

#### Full Dashboard View
![Dashboard Full View](./screenshots/dashboard_full.png)

#### Revenue Trend
![Revenue Trend](./screenshots/revenue_trend.png)

#### Product Performance
![Product Performance](./screenshots/product_performance.png)

*Add your actual screenshots after creating the dashboard*

---

## 📝 Analysis Process

### 1. Data Loading & Cleaning
- Import CSV data
- Handle missing values
- Standardize date formats
- Validate numeric fields
- Remove duplicates and outliers

### 2. Exploratory Data Analysis (EDA)
- Statistical summaries
- Data distribution analysis
- Correlation identification
- Pattern recognition

### 3. KPI Calculation
- Revenue metrics
- Customer metrics
- Product metrics
- Geographic metrics
- Temporal metrics

### 4. Data Export
- Clean dataset for visualization
- KPI summary tables
- Aggregated views

### 5. Visualization
- Dashboard design
- Chart creation
- Interactive elements
- Filter implementation

---

## 💡 Business Recommendations

### Short-Term (0-3 months)
- Resolve disputed orders
- Focus on top customer retention
- Optimize underperforming products

### Medium-Term (3-6 months)
- Regional expansion planning
- Cross-selling campaigns
- Customer loyalty programs

### Long-Term (6-12 months)
- Market expansion
- New product development
- Predictive analytics implementation

*For detailed recommendations, see [insights.md](./insights.md)*

---

## 🎯 Skills Demonstrated

- **Data Cleaning**: Handling missing values, data type conversion, outlier detection
- **Data Analysis**: Statistical analysis, trend identification, pattern recognition
- **KPI Development**: Metric calculation, performance measurement, benchmarking
- **Data Visualization**: Dashboard design, chart creation, interactive elements
- **Business Acumen**: Insight generation, root cause analysis, strategic recommendations
- **Technical Skills**: Python, Pandas, SQL concepts, Tableau, Git/GitHub

---

## 📚 Learning Outcomes

1. End-to-end analytics workflow from raw data to insights
2. Data preprocessing and quality assurance techniques
3. KPI development and performance measurement
4. Interactive dashboard creation and design
5. Business storytelling through data visualization
6. Root cause analysis and strategic thinking

---

## 🔄 Future Enhancements

- [ ] Predictive analytics (forecasting)
- [ ] Customer segmentation (RFM analysis)
- [ ] Profitability analysis (if cost data available)
- [ ] Real-time dashboard updates
- [ ] Automated reporting pipeline
- [ ] Machine learning models for sales prediction

---

## 📞 Contact & Links

- **GitHub**: [Your GitHub Profile](https://github.com/yourusername)
- **LinkedIn**: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)
- **Portfolio**: [Your Portfolio Website](https://yourwebsite.com)

---

## 📄 License

This project is for portfolio and educational purposes. The dataset is a sample dataset for demonstration.

---

## 🙏 Acknowledgments

- Sample dataset for analysis
- Tableau Public for free visualization platform
- Open-source Python community for excellent libraries

---

**Last Updated**: [Current Date]

**Project Status**: ✅ Complete - Ready for Portfolio

---

*This project demonstrates practical business analytics skills applicable to real-world scenarios. All analysis and insights are based on the provided dataset and should be validated with business stakeholders before implementation.*

# Sales-Analytics-Project
