# Tableau Public Dashboard Design Guide

## Overview
This guide provides step-by-step instructions for building an interactive Sales Analytics Dashboard in Tableau Public (free version).

---

## 📋 Prerequisites

1. **Download Tableau Public** (free): https://public.tableau.com/
2. **Data Files Ready**: 
   - `clean_sales.csv` (main dataset)
   - KPI summary files (optional, for faster loading)

---

## 🎨 Dashboard Layout Design

### **Layout Structure: 3-Panel Dashboard**

```
┌─────────────────────────────────────────────────────────────┐
│                    DASHBOARD TITLE                           │
│              "Sales Performance Analytics"                  │
│                                                              │
│  [Filters: Year | Territory | Product Line | Deal Size]     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   KPI Cards  │  │   KPI Cards  │  │   KPI Cards  │     │
│  │  Total Rev   │  │  Total Orders│  │  Avg Order   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │         Revenue Trend (Line Chart)                   │   │
│  │         [Monthly/Quarterly/Yearly]                   │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────┐  ┌──────────────────────┐        │
│  │  Product Performance │  │  Regional Performance│        │
│  │  (Horizontal Bar)    │  │  (Map or Bar Chart)  │        │
│  └──────────────────────┘  └──────────────────────┘        │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │         Top Customers Table                          │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Step-by-Step Dashboard Creation

### **Step 1: Connect Data**

1. Open Tableau Public
2. Click **"Connect to Data"** → **"Text File"**
3. Select `clean_sales.csv`
4. Click **"Sheet 1"** to start building

---

### **Step 2: Create KPI Cards (Top Section)**

#### **KPI Card 1: Total Revenue**
1. Drag `SALES` to **Text** mark
2. Right-click → **Measure** → **Sum**
3. Format: Currency ($)
4. Add title: "Total Revenue"
5. Copy this sheet 3 times for other KPIs

#### **KPI Card 2: Total Orders**
1. Drag `ORDERNUMBER` to **Text** mark
2. Right-click → **Measure** → **Count Distinct**
3. Format: Number (0 decimals)
4. Add title: "Total Orders"

#### **KPI Card 3: Average Order Value**
1. Create calculated field: `SUM([SALES]) / COUNTD([ORDERNUMBER])`
2. Drag to **Text** mark
3. Format: Currency ($)
4. Add title: "Avg Order Value"

#### **KPI Card 4: Total Customers**
1. Drag `CUSTOMERNAME` to **Text** mark
2. Right-click → **Measure** → **Count Distinct**
3. Format: Number (0 decimals)
4. Add title: "Total Customers"

---

### **Step 3: Revenue Trend Chart (Line Chart)**

1. Create new sheet: **"Revenue Trend"**
2. Drag `ORDERDATE` to **Columns** (set to Month/Year)
3. Drag `SALES` to **Rows** → **Sum**
4. Change mark type to **Line**
5. Add trend line: **Analysis** → **Trend Lines** → **Show Trend Lines**
6. Format:
   - X-axis: Date format (MMM YYYY)
   - Y-axis: Currency ($)
   - Add title: "Monthly Revenue Trend"

**Optional Enhancements**:
- Add reference line for average
- Color by year for comparison
- Add forecast (if Tableau version supports)

---

### **Step 4: Product Performance (Horizontal Bar Chart)**

1. Create new sheet: **"Product Performance"**
2. Drag `PRODUCTLINE` to **Rows**
3. Drag `SALES` to **Columns** → **Sum**
4. Sort: Descending by Sales
5. Format:
   - Add data labels
   - Color bars by Sales (gradient)
   - Add title: "Revenue by Product Line"

**Enhancement**: Add `QUANTITYORDERED` as size or secondary axis

---

### **Step 5: Regional Performance**

#### **Option A: Bar Chart**
1. Create new sheet: **"Regional Performance"**
2. Drag `TERRITORY` to **Rows**
3. Drag `SALES` to **Columns** → **Sum**
4. Sort: Descending
5. Add data labels

#### **Option B: Map Visualization**
1. Create new sheet: **"Regional Map"**
2. Drag `COUNTRY` to **Detail**
3. Drag `SALES` to **Color** → **Sum**
4. If map doesn't appear, use **Map** → **Map Layers** to enable
5. Adjust color gradient

---

### **Step 6: Top Customers Table**

1. Create new sheet: **"Top Customers"**
2. Drag `CUSTOMERNAME` to **Rows**
3. Drag `SALES` to **Text** → **Sum**
4. Sort: Descending by Sales
5. Add filter: **Top 10** by Sales
6. Add `ORDERNUMBER` (Count Distinct) as second column
7. Format as table with headers

---

### **Step 7: Deal Size Analysis (Pie or Bar Chart)**

1. Create new sheet: **"Deal Size Distribution"**
2. Drag `DEALSIZE` to **Color**
3. Drag `SALES` to **Angle** (for pie) or **Rows** (for bar)
4. Add percentage labels
5. Format: Color by Deal Size category

---

### **Step 8: Create Dashboard**

1. Click **"New Dashboard"** (bottom tabs)
2. Set dashboard size: **Desktop Browser** (1000x800)

#### **Add Sheets to Dashboard**:
- Drag **KPI Cards** to top row (4 cards side by side)
- Drag **Revenue Trend** below KPIs (full width)
- Drag **Product Performance** and **Regional Performance** side by side
- Drag **Top Customers** below
- Drag **Deal Size Distribution** to corner

#### **Add Filters**:
1. Right-click `YEAR` → **Show Filter**
2. Right-click `TERRITORY` → **Show Filter**
3. Right-click `PRODUCTLINE` → **Show Filter**
4. Right-click `DEALSIZE` → **Show Filter**
5. Position filters at top of dashboard
6. Format filters: **Single Value (dropdown)** or **Multi-select**

#### **Format Dashboard**:
- Add title: "Sales Performance Analytics Dashboard"
- Set background color (light gray or white)
- Add borders between sections
- Align all objects properly

---

## 🎨 Design Best Practices

### **Color Scheme**
- Use consistent color palette (Tableau default or custom)
- Use color to highlight important metrics (red for alerts, green for positive)
- Ensure accessibility (colorblind-friendly)

### **Typography**
- Use clear, readable fonts
- Title: 18-24pt, bold
- Labels: 10-12pt
- Data labels: 8-10pt

### **Spacing**
- Add padding between elements
- Use containers for grouping
- Maintain consistent margins

### **Interactivity**
- Enable tooltips (hover for details)
- Add actions: **Filter** actions between charts
- Add **Highlight** actions for better UX

---

## 🔧 Advanced Features (Optional)

### **1. Calculated Fields**

**Profit Margin**:
```
[PROFIT_MARGIN] / [SALES] * 100
```

**Year-over-Year Growth**:
```
(SUM([SALES]) - LOOKUP(SUM([SALES]), -12)) / LOOKUP(SUM([SALES]), -12) * 100
```

### **2. Parameters**

Create **Date Range Parameter**:
1. **Create Parameter** → Name: "Date Range"
2. Data type: Date
3. Allowable values: Range
4. Use in filters for dynamic date selection

### **3. Actions**

**Filter Action**:
1. **Dashboard** → **Actions** → **Add Action** → **Filter**
2. Source sheet: Product Performance
3. Target sheets: All other sheets
4. Run action on: Select

**Highlight Action**:
1. **Dashboard** → **Actions** → **Add Action** → **Highlight**
2. Source: Any chart
3. Target: All charts
4. Run action on: Hover

---

## 📱 Publishing to Tableau Public

1. **File** → **Save to Tableau Public**
2. Sign in (create free account if needed)
3. Name your workbook: "Sales Analytics Dashboard"
4. Add description and tags
5. Click **Save**
6. Copy the public URL to share

---

## 📸 Screenshot Checklist

Before publishing, capture screenshots of:
- [ ] Full dashboard view
- [ ] Revenue trend chart
- [ ] Product performance chart
- [ ] Regional performance visualization
- [ ] Top customers table
- [ ] ] Dashboard with filters applied

Save screenshots in `/screenshots/` folder for your portfolio.

---

## 🎯 Dashboard Goals

Your dashboard should answer:
1. **What** is our total revenue and key metrics?
2. **When** do we see peak sales periods?
3. **Where** are our best-performing regions?
4. **Who** are our top customers?
5. **What** products drive revenue?

---

## 💡 Tips for Success

1. **Start Simple**: Build basic charts first, then enhance
2. **Test Interactivity**: Ensure filters work across all charts
3. **Mobile View**: Consider creating a mobile-optimized layout
4. **Performance**: If data is large, use extracts for faster loading
5. **Documentation**: Add text boxes explaining key insights

---

## 🔗 Resources

- [Tableau Public Learning Resources](https://www.tableau.com/learn/training/20201)
- [Tableau Community Forums](https://community.tableau.com/)
- [Tableau Public Gallery](https://public.tableau.com/en-us/s/gallery) (for inspiration)

---

*Good luck building your dashboard! Remember to iterate and refine based on feedback.*

