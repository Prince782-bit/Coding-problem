import matplotlib.pyplot as plt
"""# 1. write a program to create a simple line chart.
"  Use plt.plot() to create a line chart and plt.show() to display it.  "
import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [10,20,15,25,30]
plt.plot(x, y)
plt.show()

"""


"""# 2. write a program to add a title and axis labels to a chart.
"   Use plt.title(), plt.xlabel() and plt.ylabel() to make a chart understandable. "
months = ["jan","feb","mar","apr"]
sales = [100,150,120,180]
plt.plot(months, sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
"""



"""# 3. Write a program to create a bar chart.
" Use plt.bar() to compare values between different categories. "
product = ["Laptop", "Mobile", "Tablet", "Watch"]
sales = [50,80,40,30]
plt.bar(product, sales)
plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()"""




"""# 4. write a program to create a scatter plot.
" Use plt.scatter() to show the relationship between two numerical variable "
height = [150, 160, 170, 180, 190]
weight = [50,55,65,75,85]
plt.scatter(height, weight)
plt.title("Height VS Weight")
plt.xlabel("Height")
plt.ylabel("Weight")
plt.show()
"""




"""# 5. write a program to create a pie chart.
" use plt.pie() to show how a total is divided among different categories.  "
labels = ["python", "sql", "excel", "power bi"]
values = [40,30,20,10]
plt.pie(values, labels=labels, autopct="%1.1f%%")
plt.title("Data Analyst Skills")
plt.show()"""




"""# 6. write a program to change the line color and style.
"  Use parameters such as color and linestyle with plt.plot() to customeize a line. "
x = [1,2,3,4,5]
y = [10,20,15,25,30]
plt.plot(x, y, color = "red", linestyle = "-")
plt.title("Sales Trend")
plt.show()"""




"""# 7. write a program to add markers to a line chart.
"  use the marker parameter to highlight individual data points.  "
x = [1,2,3,4,5]
y = [10,20,15,25,30]
plt.plot(x,y, marker="o")
plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()"""



"""
# 8. write a program to create a histogram.
"  use plt.hist() to understand the distribution of numerical data.  "
marks = [45,50,55,60,62,65,70,72,75,80,85,90]
plt.hist(marks, bins=5)
plt.title("Marks distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()"""




"""# 9. write a program to display two lines on the same chart.
"  Call plt.plot() multiple times to compare two datasets on one graph.  "
months = ["Jan","Feb","Mar","Apr"]
sales_2025 = [100, 150, 120, 180]
sales_2026 = [120, 170, 160, 200]
plt.plot(months, sales_2025, label="2025")
plt.plot(months, sales_2026, label="2026")

plt.title("Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.legend()
plt.show()"""




"""# 10. write a program to save a matplotlib chart as an image.
"   use plt.savefig() to save the generated chart to a file.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
plt.plot(months, sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("sales_chart.png")
plt.show()"""






"""# 11. write a program to create a horizontal bar chart.
"  Use plt.barh() to create horizontal bars.  "
product = ["Laptop", "Mobile", "Tablet", "Watch"]
sales = [50,80,40,30]
plt.barh(product, sales)
plt.title("Product Sales")
plt.xlabel("Sales")
plt.ylabel("Products")
plt.show()"""




"""# 12. Write a prorgam to add a grid to a chart.
"  Use plt.grid() to display grid lines and make values easier to read.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)
plt.show()"""





"""# 13. write a program to change the figure size.
"  Use plt.figure(figsize=(width, height)) to control the size of the chart.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()"""



"""
# 14. write a program to create multiple subplots.
" Use plt.subplot() to display multiple charts in one figure. " 
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
profit = [20,40,25,50]
plt.subplot(1,2,1)
plt.plot(months, sales)
plt.title("Sales")
plt.subplot(1,2,2)
plt.plot(months, profit)
plt.title("Profit")
plt.show()"""




"""# 15. write a program to create a pie chart with an exploded slice.
"   Use the explode parameter to separate a particular section of a pie chart.  "
labels = ["python", "sql", "excel", "power bi"]
values = [40, 30, 20, 10]
explode = [0.1, 0, 0, 0]
plt.pie(values, labels=labels, explode=explode, autopct="%1.1f%%")
plt.title("Data Analyst Skills")
plt.show()"""




"""# 16. write a program to add a legend to a chart.
"   Use label inside the plot and plt.legend() to identify different datasets.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
profit = [20,40,25,50]

plt.plot(months, sales, label="Sales")
plt.plot(months, profit, label="Profit")

plt.title("Sales and Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.show()"""




"""# 17. write a program to add text annotation to a chart.
"    Use plt.annotate() to point out an important data point.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
plt.plot(months, sales, marker="o")

plt.annotate("Highest Sales", xy=("Apr", 180), xytext=("Feb",170), arrowprops=dict(arrowstyle="->"))
plt.title("Monthly Sales")
plt.show()"""





"""# 18. write a program to set X-axis and Y-axis limits.
"   Use plt.xlim() and plt.ylim() to control the visible range of the axes.  "
x = [1,2,3,4,5]
y = [10,20,30,40,50]
plt.plot(x, y, marker = "o")
plt.xlim(1, 5)
plt.ylim(0, 60)

plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("sales")
plt.show()"""





"""# 19. write a program to create a box plot.
"    Use plt.boxplot() to understand the distribution of data and identify possible ouliers.   "
salary = [20000, 22000, 25000, 27000, 30000, 32000, 35000, 80000]
plt.boxplot(salary)
plt.title("Salary Distribution")
plt.ylabel("Salary")
plt.show()"""



"""# 20. Write a program to create a stacked bar chart.
"   Use multiple plt.bar() calls with the bottom parameter to stack categories.  "
months = ["Jan","Feb","Mar","Apr"]
online = [40,50,60,70]
offline = [30,40,35,45]
plt.bar(months, online, label="Online")
plt.bar(months, offline, bottom=online, label="Offline")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()"""




"""# 21. write a program to create a grouped bar chart.
"  Use multiple plt.bar()  calls with different X positions to compare two or more categories side by side.  "
product = ["Laptop", "Mobile", "Tablet"]
sales_2025 = [50,80,40]
sales_2026 = [70,90,60]
x = [0, 1, 2]
plt.bar(x, sales_2025, width=0.4, label="2025")
plt.bar([i + 0.4 for i in x], sales_2026, width=0.4, label="2026")

plt.xticks([i + 0.2 for i in x], product)
plt.title("Product Sales comparison")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.legend()
plt.show()"""





"""# 22. write a program to create a chart with custom tick labels.
"   Use plt.xticks() and plt.yticks() to customize axis tick values or labels.  "
x = [1, 2, 3, 4]
sales = [100, 150, 200, 250]
plt.plot(x, sales, marker="o")
plt.xticks([1,2,3,4], ["Jan","Fab","Mar","Apr"])
plt.yticks([100, 150, 200, 250])

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()"""





"""# 23. write a program to add data values on top of bars.
"   loop through the bar objects and use plt.text() to display the actual values.  "
product = ["Laptop", "Mobile", "Tablet"]
sales = [50, 80, 40]
bars = plt.bar(product, sales)

for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), str(bar.get_height()), ha="center")

plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()"""





"""# 24. Write a program to create a chart using fig, ax.
"  The object oriented matplotlib approach uses fig and ax to create and control charts.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
fix, ax = plt.subplots()
ax.plot(months, sales, marker="o")

ax.set_title("Monthly Sales")
ax.set_xlabel("Monthly")
ax.set_ylabel("Sales")
plt.show()"""





"""# 25. Write a program to create two subplots using plt.subplots().
"   plt.subplots() can create multiple axes in a single figure.  "
months = ["Jan","Feb","Mar","Apr"]
sales = [100, 150, 120, 180]
profit = [20,40,25,50]
fig, ax = plt.subplots(1, 2)
ax[0].plot(months, sales)
ax[0].set_title("Sales")

ax[1].plot(months, profit)
ax[1].set_title("Profit")
plt.show()"""






"""# 26. write a program to create a histogram with a specified number of bins.
"  The bins parameter controls how numerical values are grouped in a histogram.  "
marks = [45, 50, 52, 55, 60, 62, 65, 70, 72, 75, 80, 85, 90]
plt.hist(marks, bins=4)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
"""




"""# 27. Write a program to create a scatter plot and identify an outlier.
"  Scatter plots can help visually identify observations that are far away from the general pattern.  "
experience = [1,2,3,4,5,6]
salary = [25000, 28000, 32000, 35000, 40000, 1000000]
plt.scatter(experience, salary)
plt.title("Experience VS Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.show()"""




"""
# 28. write a program to create a line chart with a horizontal reference line.
"    Use plt.axhline() to add a horizontal reference line, such as a target or average.  "
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 120, 180]
plt.plot(months, sales, marker="o")

plt.axhline(y=140, linestyle="--")

plt.title("Sales Vs Target")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()"""





"""# 29. Write a program to rotate x-axis labels.
"   Use plt.xticks(rotation = ...) when category names are long or overlap.   "
product = ["Laptop", "Smartphone", "Headphones", "Smart Watch"]
sales = [50, 80, 60, 40]
plt.bar(product, sales)
plt.xticks(rotation=45)
plt.title("Product sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()"""





# 30. Write a program to create a complete data analysis chart with title, labels, grid, legend and markers.
"   Combine common matplotlib features to create an interview ready visualization.   "
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 130, 180, 200]
profit = [20, 35, 30, 45, 50]
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", label="Sales")

plt.plot(months, profit, marker="s", label="Profit")
plt.title("Monthly Sales and profit")
plt.xlabel("Month")
plt.ylabel("Amount")

plt.title("Monthly sales and profit")
plt.xlabel("Month")
plt.ylabel("Amount")

plt.grid(True)
plt.legend()
plt.show()