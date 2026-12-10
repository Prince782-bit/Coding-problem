# 1. Write a program to calculate the total sales from a list.
"      use the sum() function to calculate the total of all values.      "
sales = [1200,1500,1800,2000,1700]
total_sales = sum(sales)
print("Total Sales:",total_sales)


# 2. Write a program to calculate the average sales.
"    Average = Total sales / Number of sales records"
sales = [1200,1500,1800,2000,1700]
average = sum(sales) / len(sales)
print(average)



# 3. write a program to find the highest sales value.
"  Use the max() function. "
sales = [1200,1500,1800,2000,1700]
highest = max(sales)
print("Highest sales: ", highest)



# 4. Write a program to find the minimum sales value.
"    Use the min() functions.   "
sales = [1200,1500,1800,2000,1700]
lowest = min(sales)
print("Lowest Sale: ",lowest)



# 5. Write a program to count the total number of orders.
"  Use the len() function.   "
sales = [1200,1500,1800,2000,1700]
count = len(sales)
print(count)



# 6. Write a program to print all even order IDs.
"    Use a for loop with the modulus(%) operator."
orders = [101,102,103,104,105,106]
for order in orders:
    if order % 2 == 0:
        print(order, end=" ")



# 7. Write a proram to sort sales values.
"     Use the sorted() function   "
sales = [1200,1500,1800,2000,1700]
sorted_sales = sorted(sales)
print(sorted_sales)



# 8. Write a program to remove duplicate customer IDs.
" use the set() function.    "
customers = [101, 102, 101, 103, 102, 104]
unique_customer = list(set(customers))
print(unique_customer)



# 9. Write a program to check whether customer ID 103 exists.
"   use the in operator.    "
customers = [101,102,103,104]
if 103 in customers:
    print("Customer Found")
else:
    print("customer not found")

 

# 10. Wrtie a program to calculate total revenue from price and quantity.
"      multiply price by quantity and accumulate the result.  "
price = [100,200,150]
quantity = [2,3,4]
revenue = 0
for p, q in zip(price, quantity):
    revenue += p * q
print("Total Revenue: ", revenue)



# 11. write a program to find the product with the highest sales. 
"  use the max() function with a dictionary   "
sales = {
    "Laptop": 45000,
    "Mobile": 32000,
    "Tablet": 18000,
    "Headphone": 8000
}
highest = max(sales, key=sales.get)
print("highest selling product: ", highest)
print("Sales: ", sales[highest])



# 12. Write a program to find the product with the lowest sales.
"    use the min() function with a dictionary.  " 
sales = {
    "Laptop": 45000,
    "Mobile": 32000,
    "Tablet": 18000,
    "Headphone": 8000
}
lowest = min(sales, key=sales.get)
print("Lowest selling product: ", lowest)
print("Sales: ", sales[lowest])


# 13. Write a program to count customers whose age is greater than 30.
"  use a for loop and conditional statement. "
ages = [22,35,41,28,33,25,39]
count = 0
for age in ages:
    if age > 30:
        count += 1
print("customer above 30: ", count)



# 14. write a program to count orders whose amount is greater than 1000.
"  use a loop with an if condition"
orders = [800,1200,950,1500,2100,600]
count = 0
for amount in orders:
    if amount > 1000:
        count += 1
print("Order above 1000:",count)



# 15. Write a program to calculate total profit
"   profit = sales - cost  "
sales = [1200, 1500, 1800]
cost = [700, 900, 1100]
profit = 0
for s, c in zip(sales, cost):
    profit += (s - c)
print("Total profit:", profit)


# 16. Write a program to calculate the percentage of target achieved
" percentage = (achieved / target) x 100"
target = 100000
achieved = 85000
percentage = (achieved / target) * 100
print("Target achieved: ", percentage,"%")


# 17. Write a program to separate even and odd customer IDs.
"  use a loop with the modulus(%) operator   "
customer_ids = [101,102,103,104,105,106]
even = []
odd = []
for cid in customer_ids:
    if cid % 2 == 0:
        even.append(cid)
    else:
        odd.append(cid)
print("Even IDs:", even)
print("Odd IDs:", odd)




# 18. Write a proram to find duplicate customer IDs.
"Use sets to track visited values."
customers = [101,102,103,102,104,101]
seen = set()
duplicate = set()
for customer in customers: 
    if customer in seen:
        duplicate.add(customer)
    else:
        seen.add(customer)
print("Duplicate IDs:", duplicate)



# 19. write a program to calculate sales growth from the previous month.
"   Growth = Customer month - previous month"
previous_month = 45000
current_month = 52000
growth = current_month - previous_month
print("Sales growth: ", growth)




# 20. Write a program to print customers whose purchase amount is greater than 5000.
"  use a dictionary and an if condition.   "
customer = {
    "Amit": 6500,  
    "Rahul": 4200,
    "Neha": 8000,
    "Priya": 3000
}
for name, amount in customer.items():
    if amount > 5000:
        print(name, amount)



# # 21. Write a program to read a csv file.
# "  Use pandas.read_csv() to load CSV data into a DF   "
import pandas as pd
# df = pd.read_csv(r"C:\Users\mcr\Desktop\datasets\loan.csv")
# print(df)


# 22. Write a program to display the first five rows of a dataset.
"   Use head().   "
df = pd.read_csv(r"C:\Users\mcr\Desktop\datasets\loan.csv")
print(df.head())





# 23. write a program to display the last five rows.
" Use  tail().  "
print(df.tail())



# 24. Write a program to find the number of rows and columns.
"   Use  .shape. "
print(df.shape)



# 25. Write a program to print all column names.
"  Use  .columns.   "
print(df.columns)


# 26. Write a program to find missing values.
"   Use isnull().sum()    "
print(df.isnull().sum())
print()


# 27. Write a program to remove rows containing missing values.
"   use dropna().   "
df = df.dropna()
print(df)


# 28. Write a program to replace missing values with 0.
"   use fillna().   "
df = df.fillna(0)
print(df)



# 29. write a program to calculate total loanamount.
"  use  .sum().   "
print(df["LoanAmount"].sum())


# 30. Write a program to calculate average sales.
"   Use  .mean().   "
print(df["LoanAmount"].mean())
print()



# 31. Write a program to find the customers whose sales are greater than 2000.
" Use pandas boolean filtering to select rows based on a condition.  "
import pandas
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Rahul", "Priya"],
    "Sales": [1500, 2500, 1800, 3200]
})
result = df[df["Sales"] > 2000]
print(result)




# 32. write a program to sort customers by sales in descending order.
"   Use sort_values() with ascending=False. "
result = df.sort_values("Sales", ascending=False)
print(result)



# 33. write a program to find the unique product category.
"  use unique() to get distinct value "
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Table", "Laptop", "Mobile"],

    "Category": ["Electronics", "Electronics", "Electronics", "Electronics", "Electronics"]
})
print(df["Category"].unique())




# 34. Write a program to count the number od orders in each category.
"   Use value_counts() to count occurrences of each category.  "
df = pd.DataFrame({
    "Category": ["Electronics", "Clothing", "Electronics", "Grocery", "Clothing", "Electronics"]
})
print(df["Category"].value_counts())



# 35. write a program to calculate total sales for each category.
"  Use groupby() with sum()  "
df = pd.DataFrame({
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing"],
    "Sales": [5000, 3000, 7000, 2000]
})
result = df.groupby("Category")["Sales"].sum()
print(result)
print()



# 36. write a program to calculate average sales for each category.
"  Use group by () with mean() "
result = df.groupby("Category")["Sales"].mean()
print(result)



# 37. write a program to find the duplicate records in a dataset.
"  Use duplicated() to identify duplicate rows  "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Amit", "Rahul"],
    "Sales": [2000, 3000, 2000, 4000]
})
duplicate = df[df.duplicated()]
print(duplicate)



# 38 write a program to remove duplicate records.
"  use drop_duplicates()  "
df = df.drop_duplicates()
print(df)





# 39. write a program to find the top 3 customers based on sales.
" Sort sales in descending order and use head(3)  "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Rahul", "Priya", "Ravi"],
    "Sales": [1500, 4500, 2800, 6000, 3500]
})
result = df.sort_values("Sales", ascending=False).head(3)
print(result)




# 40. write a program to calculate the region and sum() to calculate total sales.
"  use group by to group data by region and sum() to calculate total sales  "
df = pd.DataFrame({
    "Region": ["North", "South", "North", "West", "South"],
    "Sales": [5000, 3000, 7000, 4000, 6000]
})
result = df.groupby("Region")["Sales"].sum()
print(result)





# 41. write a program to find the maximum sales in each region.
"  Use groupby() and max()  " 
result = df.groupby("Region")["Sales"].max()
print(result)




# 42. write a program to count the number of orders in each region.
"  use groupby() with count() "
df = pd.DataFrame({
    "Region": ["North", "South", "North", "West", "South"],
    "Order_id": [101, 102, 103,104,105]
})
result = df.groupby("Region")["Order_id"].count()
print(result)





# 43. write a program to calculate the total quality of products sold.
"  Use sum() on the Quantity column "
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop"],
    "Quantity": [2,5,3,4]
})
total = df["Quantity"].sum()
print("Total Quantity:", total)



# 44. write a program to find the product with the highest total quantity sold.
"  use groupby() and sum(), then find the maximum.  "
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Laptop", "Tablet", "Mobile"],
    "Quantity": [2,5,4,3,6]
})
result = df.groupby("Product")["Quantity"].sum()
print(result)
print("Most Sold Product:", result.idxmax())





# 45. write a program to calculate profit for each order.
"   Profit = Sales - Cost. pandas allows column-wise arithmetic. "
df = pd.DataFrame({
    "Sales": [5000, 7000, 4000],
    "Cost": [3000, 4500, 2500]
})
df["Profit"] = df["Sales"] - df["Cost"]
print(df)




# 46. write a program to calculate profit margin for each order.
"  Profit_margin = (profit / sales) * 100.  "
df = pd.DataFrame({
    "Sales": [5000, 7000, 4000],
    "Profit": [2000, 2500, 1500]
})
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100
print(df)




# 47. write a program to find the all customers from the north region.
"  use pandas filtering with a condition.  "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Rahul", "Priya"],
    "Region": ["North", "South", "North", "West"]
})
result = df[df["Region"] == "North"]
print(result)



# 48. write a program to find the customers whose sales are between 2000 and 5000.
"   use multiple conditions with &. "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Rahul", "Priya"],
    "Sales": [1500, 2500, 4500, 60000]
})
result = df[(df["Sales"] >= 2000) & (df["Sales"] <= 5000)]
print(result)




# 49. write a program to rename the Sales column to Total_Sales.
"  use rename() "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha"],
    "Sales": [2000, 3000]
})
df = df.rename(columns={"Sales": "Total_Sales"})
print(df)
print()




# 50. write a program to find the second highest sales value.
"  use sort_values(), remove duplicates with drop_duplicates(), and select the second value. "
df = pd.DataFrame({
    "Customer": ["Amit", "Neha", "Rahul", "Priya"],
    "Sales": [5000, 8000, 6500, 8000]
})
sales = df["Sales"].drop_duplicates().sort_values(ascending=False)
second_highest = sales.iloc[1]
print("Second Highest sales: ", second_highest)




