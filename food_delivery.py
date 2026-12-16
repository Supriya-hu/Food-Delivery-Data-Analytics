import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
data = pd.read_csv("Food_Delivery_Analytics_100_Samples.csv")
#data = pd.read_csv("Food_.csv")

# -----------------------------
# Display Dataset
# -------------------------
print("\nFood Delivery Dataset\n")
print(data.head(10))      # Displays the first 10 rows
# -----------------------------
# Basic Analysis
# -----------------------------
print("\n========== BASIC ANALYSIS ==========")

print("Total Orders :", data["Order_ID"].count())
print("Average Delivery Time :", round(data["Delivery_Time_Minutes"].mean(), 2), "Minutes")
print("Average Customer Rating :", round(data["Customer_Rating"].mean(), 2))
print("Total Revenue : ₹", data["Order_Amount"].sum())
print("Total Profit : ₹", data["Profit"].sum())

print("\nTop Restaurants")
print(data["Restaurant_Name"].value_counts())



# -----------------------------
# Chart 1 : Top Restaurants
# -----------------------------
plt.figure(figsize=(12,6))

data["Restaurant_Name"].value_counts().plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Top Restaurants", fontsize=18, fontweight="bold")
plt.xlabel("Restaurant Name", fontsize=14)
plt.ylabel("Orders", fontsize=14)

plt.xticks(rotation=20)

plt.tight_layout()
plt.show()

# -----------------------------
# Chart 2 : Food Distribution
# -----------------------------
# -----------------------------
# Food Distribution
# -----------------------------
food = data["Food_Item"].value_counts()

plt.figure(figsize=(10,8))
food.plot(kind="barh", color="orange")

plt.title("Food Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Food Item")

plt.tight_layout()
plt.show()
# -----------------------------
# Food Category
# -----------------------------
print("\nFood Category")

category = data["Food_Category"].value_counts()
print(category)
plt.figure(figsize=(10,6))

category.plot(
    kind="bar",
    color="coral",
    edgecolor="black"
)

plt.title("Food Category", fontsize=18, fontweight="bold")
plt.xlabel("Category")
plt.ylabel("Orders")

plt.tight_layout()
plt.show()
# -----------------------------
# Revenue by Restaurant
# -----------------------------
print("\nRevenue by Restaurant")

revenue = data.groupby("Restaurant_Name")["Order_Amount"].sum()

print(revenue)

plt.figure(figsize=(12,6))

revenue.plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Revenue by Restaurant", fontsize=18, fontweight="bold")
plt.xlabel("Restaurant Name", fontsize=14)
plt.ylabel("Revenue (₹)", fontsize=14)

plt.xticks(rotation=20)

plt.tight_layout()
plt.show()
# -----------------------------
# Profit by Restaurant
# -----------------------------
print("\nProfit by Restaurant")

profit = data.groupby("Restaurant_Name")["Profit"].sum()

print(profit)

plt.figure(figsize=(12,6))

profit.plot(
    kind="bar",
    color="darkgreen",
    edgecolor="black"
)

plt.title("Profit by Restaurant", fontsize=18, fontweight="bold")
plt.xlabel("Restaurant Name", fontsize=14)
plt.ylabel("Profit (₹)", fontsize=14)

plt.xticks(rotation=20)

plt.tight_layout()
plt.show()

# -----------------------------
# Average Ratings
# -----------------------------
print("\nAverage Ratings")

ratings = data.groupby("Restaurant_Name")["Customer_Rating"].mean()

print(ratings)

plt.figure(figsize=(12,6))

ratings.plot(
    kind="bar",
    color="green",
    edgecolor="black"
)

plt.title("Average Ratings by Restaurant", fontsize=18, fontweight="bold")
plt.xlabel("Restaurant Name", fontsize=14)
plt.ylabel("Rating", fontsize=14)

plt.ylim(0,5)

plt.xticks(rotation=20)

plt.tight_layout()
plt.show()

# -----------------------------
# Orders by City
# -----------------------------
print("\nOrders by City")

city_orders = data["City"].value_counts()

print(city_orders)

plt.figure(figsize=(12,6))

city_orders.plot(
    kind="bar",
    color="purple",
    edgecolor="black"
)

plt.title("Orders by City", fontsize=18, fontweight="bold")
plt.xlabel("City", fontsize=14)
plt.ylabel("Orders", fontsize=14)

plt.xticks(rotation=20)

plt.tight_layout()
plt.show()

print("\nProject Completed Successfully!")
# -----------------------------
# Orders by Payment Method
# -----------------------------
print("\nOrders by Payment Method")

payment = data["Payment_Method"].value_counts()

print(payment)

plt.figure(figsize=(10,6))

payment.plot(
    kind="bar",
    color="deepskyblue",
    edgecolor="black"
)

plt.title("Orders by Payment Method", fontsize=18, fontweight="bold")
plt.xlabel("Payment Method", fontsize=14)
plt.ylabel("Orders", fontsize=14)

plt.tight_layout()
plt.show()
# -----------------------------
# Orders by Status
# -----------------------------
print("\nOrders by Status")

status = data["Order_Status"].value_counts()

print(status)

plt.figure(figsize=(8,5))

status.plot(
    kind="bar",
    color="tomato",
    edgecolor="black"
)

plt.title("Order Status", fontsize=18, fontweight="bold")
plt.xlabel("Status")
plt.ylabel("Orders")

plt.tight_layout()
plt.show()

# -----------------------------
# Orders by Delivery Partner
# -----------------------------
print("\nOrders by Delivery Partner")

partner = data["Delivery_Partner"].value_counts()

print(partner)

plt.figure(figsize=(10,6))

partner.plot(
    kind="bar",
    color="limegreen",
    edgecolor="black"
)

plt.title("Orders by Delivery Partner", fontsize=18, fontweight="bold")
plt.xlabel("Delivery Partner", fontsize=14)
plt.ylabel("Orders", fontsize=14)

plt.tight_layout()
plt.show()


# -----------------------------
# Revenue by Date
# -----------------------------
print("\nRevenue by Date")

revenue_date = data.groupby("Order_Date")["Order_Amount"].sum()

print(revenue_date)

plt.figure(figsize=(12,6))

revenue_date.plot(
    kind="line",
    marker="o",
    linewidth=3,
    color="red"
)

plt.title("Revenue by Date", fontsize=18, fontweight="bold")
plt.xlabel("Order Date", fontsize=14)
plt.ylabel("Revenue (₹)", fontsize=14)

plt.grid(True)

plt.tight_layout()
plt.show()


# -----------------------------
# Orders Per Day
# -----------------------------
print("\nOrders Per Day")

orders_day = data["Order_Date"].value_counts().sort_index()

print(orders_day)

plt.figure(figsize=(12,6))

orders_day.plot(
    kind="bar",
    color="gold",
    edgecolor="black"
)

plt.title("Orders Per Day", fontsize=18, fontweight="bold")
plt.xlabel("Order Date", fontsize=14)
plt.ylabel("Orders", fontsize=14)

plt.tight_layout()
plt.show()


# -----------------------------
# Average Delivery Time by Partner
# -----------------------------
print("\nAverage Delivery Time by Delivery Partner")

delivery = data.groupby("Delivery_Partner")["Delivery_Time_Minutes"].mean()

print(delivery)

plt.figure(figsize=(10,6))

delivery.plot(
    kind="bar",
    color="mediumpurple",
    edgecolor="black"
)

plt.title("Average Delivery Time by Partner", fontsize=18, fontweight="bold")
plt.xlabel("Delivery Partner", fontsize=14)
plt.ylabel("Delivery Time (Minutes)", fontsize=14)

plt.tight_layout()
plt.show()

# -----------------------------
# Discount Analysis
# -----------------------------
print("\nDiscount Statistics")
print(data["Discount"].describe())

plt.figure(figsize=(10,6))

plt.hist(
    data["Discount"],
    bins=10,
    edgecolor="black"
)

plt.title("Discount Distribution", fontsize=18, fontweight="bold")
plt.xlabel("Discount (%)", fontsize=14)
plt.ylabel("Frequency", fontsize=14)

plt.tight_layout()
plt.show()

print("\nFood Delivery Analytics Project Completed Successfully!")