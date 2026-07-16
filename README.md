# Automated_invoice_matching-_and-_fraud-_detection
Project Summary
Project Title-AI Invoice Fraud Detection using Machine Learning

Project Overview
The AI Invoice Fraud Detection project is an end-to-end data science application designed to identify fraudulent invoices automatically. Organizations process thousands of invoices every day, making manual verification slow, expensive, and prone to human error.
This system uses historical invoice data, machine learning, and an interactive Streamlit dashboard to classify invoices as Fraudulent or Non-Fraudulent. It also provides business insights through visualizations and allows users to upload new invoice data for fraud prediction.
The project combines data preprocessing, exploratory data analysis (EDA), machine learning, and dashboard deployment into a single solution.

Project Objectives
Detect fraudulent invoices automatically.
Reduce manual verification effort.
Improve financial security.
Visualize invoice patterns using dashboards.
Predict fraud in new invoice datasets.
Support business decision-making with analytics.

 Technologies Used
Technology	Purpose
Python	Programming
Pandas	Data Cleaning & Analysis
NumPy	Numerical Operations
Scikit-learn	Machine Learning
Plotly	Interactive Charts
Matplotlib	Visualization
Seaborn	Statistical Charts
SQLite	Database Storage
Streamlit	Web Dashboard
Joblib	Save & Load ML Model

Dashboard KPI Explanation
dashboard displays four important business metrics.
1. Total Invoices
Meaning: Total invoices available in the dataset.
Business Insight: Shows the total number of invoices analyzed.
2. Fraud Cases
Meaning: Number of invoices identified as fraudulent.
Business Insight: Indicates the overall fraud detected by the system.
3. Fraud Percentage
Formula:
Fraud Percentage=Total Invoices/Fraud Cases*100
Business Insight: Represents the proportion of fraudulent invoices.
4. Average Invoice Amount
Meaning: Average value of all invoices.
Business Insight: Helps understand the typical transaction size.

 Graph 1: Fraud Distribution (Pie Chart)
Purpose
This graph shows the proportion of fraudulent and non-fraudulent invoices.
Chart Type: Pie Chart
What each slice means
🟢 green Non-Fraud (0): Genuine invoices
🔴  RED Fraud (1): Suspicious or fraudulent invoices
Interpretation
Larger green section → Most invoices are genuine.
Smaller red section → Fraud cases are relatively few.
Business Insight
Fraud is less common than genuine invoices.
The model focuses on identifying the minority fraud class accurately.
Graph 2: Department-wise Invoice Amount (Bar Chart)
Purpose
Shows the total invoice amount processed by each department.
X-axis
Departments (Finance, HR, IT, Sales, Procurement, etc.)
Y-axis
Total Invoice Amount (₹)
Interpretation
Taller bars indicate departments with higher spending.
Shorter bars indicate lower spending.
Business Insight
Departments with higher invoice amounts may require stricter monitoring because they handle larger financial transactions.

 Graph 3: Monthly Invoice Trend (Line Chart)
Purpose
Displays invoice amounts over time.
X-axis
Invoice Month
Y-axis
Total Invoice Amount
Interpretation
Upward trend → Invoice spending is increasing.
Downward trend → Spending is decreasing.
Peaks → Months with unusually high expenses.
Dips → Months with reduced invoice activity.
Business Insight
Finance teams can identify seasonal spending patterns and budget requirements.

Graph 4: Correlation Heatmap
Purpose
Shows relationships between numerical variables.
Correlation Values
Value	Meaning
+1	Strong Positive Correlation
0	No Correlation
-1	Strong Negative Correlation
Color Meaning
🔴 Red → Strong positive relationship
🔵 Blue → Strong negative relationship
⚪ Light colors → Weak relationship
Example
If Invoice Amount and Fraud have a high positive correlation, it suggests larger invoices are more likely to be fraudulent.
Business Insight
The heatmap helps identify which variables influence fraud and supports feature selection for the machine learning model.

Graph 5: Top Risk Vendors (Bar Chart)
Purpose
Shows vendors associated with the highest number of fraudulent invoices.
X-axis
Vendor Name
Y-axis
Fraud Count
Interpretation
Taller bars indicate vendors linked to more fraud cases.
Shorter bars indicate fewer fraud incidents.
Business Insight
Finance teams can prioritize audits and investigations for vendors with consistently high fraud counts.

Graph 6:Department Analysis (Bar Chart)
Purpose
Shows the total invoice amount processed by each department.
Interpretation
Departments with higher invoice values have greater financial exposure.
Lower-value departments may require less intensive monitoring.
Business Insight
Organizations can allocate audit resources based on financial activity.

Prediction Module
The user uploads a CSV file containing new invoice records.
The machine learning model predicts:
0 = Genuine Invoice
1 = Fraudulent Invoice

The dashboard displays:
Prediction results for each invoice.
Fraud probability.
Total invoices analyzed.
Fraud cases detected.
Fraud percentage.
Downloadable prediction report.

 Business Insights
The dashboard also provides:
High Value Invoices
Invoices above ₹200,000.
Purpose: Highlights transactions that may require additional verification.
Fraudulent Invoices
Displays the number of invoices predicted as fraud.
Purpose: Helps management monitor overall fraud levels.
