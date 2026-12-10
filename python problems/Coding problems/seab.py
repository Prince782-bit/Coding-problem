# 1. create a basic line plot using seaborn.
"   Use sns.lineplot() to show trends between two numerical variables.  "
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

"""
days = [1,2,3,4,5]
sales = [100, 150, 120, 180, 200]
sns.lineplot(x = days, y = sales)
plt.title("Daily Sales")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.show()
"""




"""
# 2. create a scatter plot using seaborn.
" use sns.scatterplot() to show the relationship between two numerical variables.  "
hours = [1, 2, 3, 4, 5]
marks = [40, 50, 60, 70, 85]
sns.scatterplot(x = hours, y = marks)
plt.title("Study Hours VS Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
"""




"""# 3. create a bar plot using seaborn.
"  use sns.barplot() to compare values across categories.  "
products = ["A", "B", "C", "D"]
sales = [100, 150, 80, 200]
sns.barplot(x=products, y=sales)

plt.title("Product sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()"""





"""# 4. Create a histogram using seaborn.
" Use sns.histplot() to understand the distribution of numerical data.  "
marks = [45, 50, 55, 60, 65, 70, 75, 80, 85]
sns.histplot(marks, bins = 5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()"""






"""# 5. create a box plot using seaborn.
"  Use sns.boxplot() to identify the spread of data and possible outliers.  "
salary = [25000, 28000, 30000, 32000, 35000, 38000, 40000, 100000]
sns.boxplot(y = salary)
plt.title("Salary Distribution")
plt.ylabel("Salary")
plt.show()"""




"""
# 6. create a count plot using seaborn.
" Use sns.countplot() to count the number of observations in each category.  "
department = ["IT", "HR", "IT", "Sales", "HR", "IT", "Sales"]
sns.countplot(x=department)
plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.show()"""




"""# 7. create a heatmap using seaborn.
"   use sns.heatmap() to visually represent values in a matrix.  "
data = [
    [10, 20, 30],
    [20,40,60],
    [30, 60, 90]
]
sns.heatmap(data, annot=True)
plt.title("Sales Heatmap")
plt.show()"""





"""# 8. Create a correlation heatmap.
"  Use sns.heatmap() with a correlation matrix to understand relationships between numerical variable.  "
data = {
    "Hours":[1,2,3,4,5],
    "Marks": [20,40,60,80,100],
    "Sleep": [8, 7, 6, 5, 4]
}
df = pd.DataFrame(data)
correlation = df.corr()
sns.heatmap(correlation, annot=True)
plt.title("Correlation Heatmap")
plt.show()"""






"""# 9. Create a pair plot using Seaborn.
"   Use sns.pairplot() to visualize relationships between multiple numerical columns at onces.  "
data = {
    "Age": [20, 25, 30, 35, 40],
    "Salary": [25000, 35000, 45000, 55000, 65000],
    "Experience": [1, 2, 4, 6, 8]
}
df = pd.DataFrame(data)
sns.pairplot(df)
plt.show()"""





# 10. Create a categorical plot using seaborn.
"  Use sns.catplot() to visualize relationships involving categorical variable.  "
data = {
    "Department": ["IT", "IT", "HR", "HR", "Sales", "Sales"],
    "Salary": [40000, 50000, 30000, 35000, 45000, 55000]
}
sns.catplot(x = "Department", y= "Salary", data = data, kind="bar")
plt.show()