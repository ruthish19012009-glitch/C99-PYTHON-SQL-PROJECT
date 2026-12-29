
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# MYSQL DATABASE CONNECTION
# ==========================================

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Dhin@2002",
    database="RETAIL_BUSINESS_DB"
)

print("Connection established successfully!")

query = "SELECT * FROM products"

df = pd.read_sql(query, con)

con.close()

print(df.head())

sns.set_style("whitegrid")

# ==========================================
# DASHBOARD 1 - RETAIL BUSINESS ANALYSIS
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

fig.suptitle(
    "RETAIL BUSINESS - DASHBOARD 1",
    fontsize=20,
    fontweight="bold"
)

# 1. LINE CHART

sns.lineplot(
    data=df,
    x=df.index,
    y="Selling_Price",
    marker="o",
    color="green",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Product Selling Price Trend")
axes[0, 0].set_xlabel("Product Index")
axes[0, 0].set_ylabel("Selling Price")

# 2. BAR CHART

category_count = df["Category"].value_counts()

bars = sns.barplot(
    x=category_count.index,
    y=category_count.values,
    hue=category_count.index,
    palette="viridis",
    legend=False,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Category-wise Product Count")
axes[0, 1].set_xlabel("Category")
axes[0, 1].set_ylabel("Product Count")
axes[0, 1].tick_params(axis="x", rotation=30)

for container in axes[0, 1].containers:
    axes[0, 1].bar_label(container)

# 3. HORIZONTAL BAR CHART

top_products = df.nlargest(10, "Selling_Price")

bars = axes[1, 0].barh(
    top_products["Product_Name"],
    top_products["Selling_Price"],
    color="teal"
)

axes[1, 0].set_title("Top 10 Expensive Products")
axes[1, 0].set_xlabel("Selling Price")
axes[1, 0].set_ylabel("Product Name")
axes[1, 0].invert_yaxis()

axes[1, 0].bar_label(bars, padding=3)

# 4. SCATTER PLOT


# 4. SCATTER PLOT

sns.scatterplot(
    data=df,
    x=df.index,
    y="Selling_Price",
    hue="Category",
    s=100,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Category-wise Product Selling Price")
axes[1, 1].set_xlabel("Product Index")
axes[1, 1].set_ylabel("Selling Price")

# FINAL SETTINGS

plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig(
    "Retail_Dashboard_1.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==========================================
# DASHBOARD 2 - ADVANCED PRODUCT ANALYSIS
# ==========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

fig.suptitle(
    "RETAIL BUSINESS - ADVANCED PRODUCT ANALYSIS",
    fontsize=19,
    fontweight="bold"
)

# 5. DONUT CHART

category_data = df["Category"].value_counts()

axes[0, 0].pie(
    category_data,
    labels=category_data.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.80,
    wedgeprops={
        "width": 0.4,
        "edgecolor": "white"
    }
)

axes[0, 0].text(
    0, 0,
    f"Total\n{len(df)}",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold"
)

axes[0, 0].set_title("Category-wise Product Distribution")

# 6. BOX PLOT

sns.boxplot(
    data=df,
    x="Category",
    y="Selling_Price",
    hue="Category",
    palette="Set3",
    legend=False,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Category-wise Price Comparison")
axes[0, 1].tick_params(axis="x", rotation=30)

# 7. HISTOGRAM

sns.histplot(
    data=df,
    x="Selling_Price",
    bins=15,
    kde=True,
    color="royalblue",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Selling Price Frequency Distribution")
axes[1, 0].set_xlabel("Selling Price")
axes[1, 0].set_ylabel("Number of Products")

# 8. HEATMAP

numeric_df = df.select_dtypes(include="number")

correlation = numeric_df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    ax=axes[1, 1]
)

axes[1, 1].set_title("Product Numerical Correlation")

# FINAL SETTINGS

plt.tight_layout(
    rect=[0, 0, 1, 0.95],
    pad=3
)

plt.savefig(
    "Retail_Dashboard_2.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Both dashboards generated successfully!")
