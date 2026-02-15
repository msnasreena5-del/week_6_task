import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import os

# 1. Setup & Data Loading
if not os.path.exists('visualizations'):
    os.makedirs('visualizations')

df = pd.read_csv('data/sales_data(3).csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.strftime('%Y-%m')

# --- STATIC SEABORN VISUALIZATIONS ---

# Chart 1: Box Plot (Sales Distribution)
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")
sns.boxplot(x='Product', y='Total_Sales', data=df, palette='Set2')
plt.title('Sales Distribution by Product Category')
plt.savefig('visualizations/1_sales_boxplot.png')

# Chart 2: Violin Plot (Quantity Distribution)
plt.figure(figsize=(10, 6))
sns.violinplot(x='Region', y='Quantity', data=df, palette='pastel', inner="quart")
plt.title('Quantity Spread by Region')
plt.savefig('visualizations/2_quantity_violin.png')

# Chart 3: Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df[['Quantity', 'Price', 'Total_Sales']].corr(), annot=True, cmap='coolwarm')
plt.title('Numerical Correlation Matrix')
plt.savefig('visualizations/3_correlation_heatmap.png')

# --- INTERACTIVE PLOTLY VISUALIZATIONS ---

# Chart 4: Interactive Sales Trend
monthly_sales = df.groupby('Month')['Total_Sales'].sum().reset_index()
fig_line = px.line(monthly_sales, x='Month', y='Total_Sales', 
                   title='Interactive Monthly Sales Trend', markers=True)
fig_line.write_html('visualizations/4_interactive_trend.html')

# Chart 5: Interactive Regional Pie Chart
region_sales = df.groupby('Region')['Total_Sales'].sum().reset_index()
fig_pie = px.pie(region_sales, values='Total_Sales', names='Region', 
                 title='Market Share by Region', hole=0.4)
fig_pie.write_html('visualizations/5_interactive_region.html')

print("All charts generated in the 'visualizations/' folder!")