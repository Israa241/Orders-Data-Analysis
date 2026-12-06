# E-Commerce Orders Data Analysis

## Project Overview
A Python project for cleaning, analyzing, and visualizing e-commerce orders data to understand sales performance and identify useful insights.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- OpenPyXL

## Data Cleaning
- Cleaned column names and text values.
- Converted dates and numeric columns.
- Handled missing values.
- Removed duplicates and invalid records.

## Data Analysis
- Revenue by category and product.
- Monthly and daily revenue trends.
- Payment methods and order status distribution.

## Data Visualization

### Revenue by Category
![Revenue by Category](images/Figure_1.png)

### Daily Revenue
![Daily Revenue](images/Figure_2.png)

## Output
Exported the cleaned dataset to `cleaned_orders.xlsx`, including calculated columns for total, order year, and order month.

## How to Run

```bash
pip install numpy pandas matplotlib openpyxl
python main.py
```

Make sure `ecommerce_orders.xlsx` is in the project directory.

## Project Structure

```text
E-Commerce-Orders-Analysis/
├── images/
│   ├── Figure_1.png
│   └── Figure_2.png
├── ecommerce_orders.xlsx
├── cleaned_orders.xlsx
├── main.py
└── README.md
```

## Author
**Esraa Khalaf**"# Orders-Data-Analysis" 
