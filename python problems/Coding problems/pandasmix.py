# 1. Write a program to create pandas series from a list.
" A series is a one-dimensional labeled array in pandas. It can store numbers, string or other data types."
import pandas as pd
data = [10,20,30,40,50]
s = pd.Series(data)
print(s) 



# 2. Write a program to create a dataframe from a dictionary.
"      A dataframe is a two dimensional table with rows and columns          "
import pandas as pd
data = {
    "Name": ["Aman", "Rahul", "Priya"],
    "Age": [21,22,23]
}
df = pd.DataFrame(data)
print(df)




# 3. Write a program to display the first 2 rows and last 3rows of a dataframe.
"       head() return the first n rows of a DataFrame and  tail() returns the last n rows.      " 
import pandas as pd
data = {
    "Name": ["A","B","C","D"],
    "Marks": [80, 90, 75, 88]
} 
df = pd.DataFrame(data)
print(df.head(2))
print()
print(df.tail(3))




# 4. Write a program to display dataframe information.
" info() provide information about columns, data types and null values."
data = {
    "Name": ["Aman","Prince","Vikas"],
    "Age": [21,22,23]
}
df = pd.DataFrame(data)
df.info()



# 5. Write program to display summary statistics.
"  describe() returns statistical information for numberic columns.     "
data = {
    "Marks": [80, 75, 90, 85, 95]
}
df = pd.DataFrame(data)
print(df.describe())
print()




# 6. Write a program to select a single column.
"      A column can be selected using square brackets           "
data = {
    "Name": ["Aman","Rahul"],
    "Age": [21, 22]
}
df = pd.DataFrame(data)
print(df["Name"])
print()


# 7. Write a program to select multiple columns.
"    pass a list of column names inside double square brackets      "
data = {
    "Name": ["Prince","vikas","Om","Rishi"],
    "Age": [21, 22, 23, 24],
    "City": ["Delhi", "Mumbai", "Agra", "kanpur"]
}
df = pd.DataFrame(data)
print(df[["Name","City"]])
print()



# 8. Write a program to add a new column.
"   A new column can be added by assigning values to a new column name      "
data = {
    "Name": ["Prince", "Rishabh"],
    "Marks": [77, 88]
}
df = pd.DataFrame(data)
df["Result"] = ["Pass", "pass"]
print(df)



# 9. Write a program to delete a column.
"       drop() removes rows or columns from a DataFrame.         "
data = {
    "Name": ["Prince","vikas","Om","Rishi"],
    "Age": [21, 22, 23, 24],
    "City": ["Delhi", "Mumbai", "Agra", "kanpur"]
}
df = pd.DataFrame(data)
df = df.drop("City", axis=1)
print(df)
print()


# 11. Write a program t o filter rows based on a condition.
"   Boolean indexing is used to filter rows that satisfy a condtion."
data = {
    "Name": ["Aman","Rahul","Priya","Neha"],
    "Marks": [85,65,92,70]
}
df = pd.DataFrame(data)
print(df[df["Marks"] > 80])



# 12. Write a program to select rows using loc[] and  iloc[] . 
"  loc[] and iloc[] selects rows and columns using labels(indexing names). "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90]
}
df = pd.DataFrame(data)
print(df.loc[1])
print(df.iloc[2])



# 13. Write a program to select specific rows and columns using loc[].
"    loc[row_label, column_labels]  selects specific data.    "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90],
    "City": ["Delhi","Mumbhai", "Pune"]
}
df = pd.DataFrame(data)
print(df.loc[0:1, ["Name","Marks"]])



# 14. Write a program to select specific rows and columns using iloc[].
"    iloc[row_position, column_position] use integer positions  " 
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90],
    "City": ["Delhi","Mumbhai", "Pune"]
}
df = pd.DataFrame(data)
print(df.iloc[0:2, 0:2])


# 15. Write a proram to sort a df by one column.
"  sort_values() sorts rows based on column values"
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90],
}
df = pd.DataFrame(data)
print(df.sort_values(by="Marks"))



# 16. Write a program to sort a df in descending order.
"  use ascending=False with sort_values(). "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90]

}
df = pd.DataFrame(data)
print(df.sort_values(by="Marks", ascending=False))



# 17. Write a program to reset the index.
" reset_index() creates a new sequential index "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90]
}
df = pd.DataFrame(data)
df = df.sort_values("Marks")
print(df.reset_index(drop=True))


# 18. Write a program to rename a column.
"rename() changes column names. "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90]
}
df = pd.DataFrame(data)
df = pd.DataFrame(data)
df = df.rename(columns={"Marks": "Score"})
print(df)



# 19. Write a program to count the number of rows and columns.
"   shape returns the dimansion of a df.    "
data = {
    "Name": ["Aman", "Rahul","Priya"],
    "Marks": [85, 75, 90],
    "City": ["Delhi","Mumbhai", "Pune"]
}
df = pd.DataFrame(data)
print(df.shape)




# # 21. Write a program to read a csv file.
# "  read_csv() is used to load CSV data into a pandas DF   "
# df = pd.read_csv(r"C:\Users\mcr\Desktop\datasets\loan.csv")
# print(df)


# 22. Write a program to save a DF to a csv file.
" to_csv() wrtie a DF to a csv file      "
data  = {
    "Name": ["Aman","Rahul"],
    "Salary": [30000, 35000]
}
df = pd.DataFrame(data)
df.to_csv("employees.csv", index = False)
print("Csv file saved")



# 23. Write a program to check missing values.
"  isnull() identifies missing(NaN) values.   "
data = {
    "Name": ["Aman","Rahul",None],
    "Salary": [30000, None, 40000]
}
df = pd.DataFrame(data)
print(df.isnull())



# 24. write a program to count the missing values.
"    isnull().sum() counts missing values in each column.     "
data = {
    "Name": ["Aman",None, "Priya"],
    "Age": [30000, None, 40000]
}
df = pd.DataFrame(data)
print(df.isnull().sum())



# 25. Write a program to remove rows containing missing values.
"       dropna() removes rows with NaN       "
data = {
    "Name": ["Aman","None", "Priya"],
    "Age": [30000, None, 40000]
}
df = pd.DataFrame(data)
print(df.dropna())


# 26. Write a program to fill missing values.
"         fillna() replace missing values with a specified value."
data = {
    "Name": ["Aman","Rahul","Priya"],
    "Salary": [30000, None, 40000]
}
df = pd.DataFrame(data)
df["Salary"] = df["Salary"].fillna(35000)
print(df)
print()



# 27. Write a program to check duplicate rows.
"     duplicated() identifies duplicate rows.     "
data = {
    "Name": ["Aman","Rahul", "Aman"],
    "Age": [30000, 35000, 30000]
}
df = pd.DataFrame(data)
print(df.duplicated())



# 28. Write a proggram to remove duplicate rows.
" drop_duplicates() removes duplicate rows.  "
data = {
    "Name": ["Aman","Rahul", "Aman"],
    "Age": [30000, 35000, 30000]
}
df = pd.DataFrame(data)
print(df.drop_duplicates())




# 29. Write a program to count unique values in a column.
"        value_counts() counts the occurences of each unique value.        "
data = {
    "Department": ["HR", "IT", "HR", "Sales", "IT"]
}
df = pd.DataFrame(data)
print(df["Department"].value_counts())



# 30. Write a program to display unique values from a column.
"       unique() returns all distinct values in a column. "
data = {
    "Department": ["HR", "IT", "HR", "Sales", "IT"]
}
df = pd.DataFrame(data)
print(df["Department"].unique())



# 31. Write a program to filter rows using multiple conditions.
"  use &(ANd) and | (OR) to combine multiple conditions.  "
data = {
    "Name": ["Aman","Rahul","Priya", "Neha"],
    "Age": [22,25,21,24],
    "Salary": [30000, 45000,35000, 50000]
}
df = pd.DataFrame(data)
print(df[(df["Age"] > 21) & (df["Salary"] > 35000)])





# 32. Write a program to filter data using query().
" query() filter rowws using SQL-like expressions.  "
data = {
    "Name": ["Aman","Rahul","Priya"],
    "Marks": [85,70,92]
}
df = pd.DataFrame(data)
print(df.query("Marks > 80"))



# 33. Write a program to filter values using isin().
"  isin() checks whether values exist in a given list.      "
data = {
    "Department": ["HR", "IT", "Sales", "Finance"]
}
df = pd.DataFrame(data)
print(df[df["Department"].isin(["HR", "IT"])])



# 34. Write a program to filter values using between().
" between() checks whether values lie within a range. "
data = {
    "Salary": [25000, 30000, 40000, 50000]
}
df = pd.DataFrame(data)
print(df[df["Salary"].between(30000, 45000)])



# 35. Write a program to convert a column to uppercase.
"       string methods are accessed using .str.   "
data = {
    "Name": ["aman", "rahul", "priya"]
}
df = pd.DataFrame(data)
df["Name"] = df["Name"].str.upper()
print(df)



# 36. Write a program to replace values in a column.
"   replace() substitutes old values with new ones.       "
data = {
    "Department": ["HR","IT","HR"]
}
df = pd.DataFrame(data)
df["Department"] = df["Department"].replace("HR", "Human Resource")
print(df)



# 37. Write a program to apply a function to a column.
"  apply() applies a function to every value in a series.  "
data = {
    "Salary": [30000, 40000, 50000]
}
df = pd.DataFrame(data)
df["Bonus"] = df["Salary"].apply(lambda x: x * 0.10)
print(df)



#  38. write a program to map values.
"   map() replace values usinng a dictionary      "
data = {
    "Grade": ["A","B","A","C"]
}
df = pd.DataFrame(data)
grade_map = {
    "A": "Excellent",
    "B": "Good",
    "C": "Average"
}
df["Grade"] = df["Grade"].map(grade_map)
print(df)



# 39. Write a proggram to change the data type of a column.
"    astype() converts one data type into another.     "
data = {
    "Age": ["21", "22", "23"]
}
df = pd.DataFrame(data)
df["Age"] = df["Age"].astype(int)
print(df.dtypes)



# 40. write a program to create a new column using existing columns.
"  new columns can be created using arithmetic operations on existing columns.   "
data = {
    "Price": [100, 200, 300],
    "Quantity": [2,3,4]
}
df = pd.DataFrame(data)
df["Total"] = df["Price"] * df["Quantity"]
print(df) 



# 41. Write a program to calculate the sum of salary department-wise using groupby().
"     groupby groups similar values and performs operations like sum(), mean() etc.  "
data = {
    "Department": ["HR","IT","HR","IT"],
    "Salary": [30000, 40000, 35000, 45000]
}
df = pd.DataFrame(data)
print(df.groupby("Department")["Salary"].sum())



# 42. write a program to calculate the average salary department-wise.
" mean() calculate the average value for each group   "
data = {
    "Department": ["HR","IT","HR","IT"],
    "Salary": [30000, 40000, 35000, 45000]
}
df = pd.DataFrame(data)
print(df.groupby("Department")["Salary"].mean())



# 43. Write a program to calculate multiple aggregation using agg().
"agg() perform mulitple aggregate functions together.  "
data = {
    "Department": ["HR","IT","HR","IT"],
    "Salary": [30000, 40000, 35000, 45000]
}
df = pd.DataFrame(data)
print(df.groupby("Department")["Salary"].agg(["sum","mean","max"]))



# 44. write a program to count employees in each department.
" count() counts non-null values in each group. "
data = {
    "Department": ["HR","IT","HR", "Sales", "IT"],
    "Employee": ["A","B","c","D","E"]
}
df = pd.DataFrame(data)
print(df.groupby("Department").count())



# 45. Write a program to sort by multiple columns.
"   sort_values() accepts a list of column names.    "
data = {
    "Department": ["IT", "HR", "IT", "HR"],
    "Salary": [40000, 30000, 35000, 45000]
}
df = pd.DataFrame(data)
print(df.sort_values(by=["Department", "Salary"]))



# 46. Write a program to merge two dataframes.
"   merge() joins DF using a common column (similar to SQL join)    "
emp = pd.DataFrame({
    "ID": [1,2,3],
    "Name": ["Aman", "Rahul","Priya"]
})
salary = pd.DataFrame({
    "ID": [1,2,3],
    "Salary": [30000, 35000, 40000]
})
print(pd.merge(emp, salary, on="ID"))



# 47. Write program to concatenate two DF.
" concat() combines multiple datframes   "
df1 = pd.DataFrame({"Name": ["Aman","Rahul"]})
df2 = pd.DataFrame({"Name": ["Priya","Neha"]})
print(pd.concat([df1, df2], ignore_index=True))




# 48. Write a program to insert a new column at a specific position.
"    insert() adds a column at a specified index    "
df = pd.DataFrame({
    "Name": ["Aman", "Rahul"],
    "Salary": [30000, 35000]
})
df.insert(1, "Age", [22,24])
print(df)



# 49. Write a program to delete a row.
"   drop() removes rows using their index    "
df = pd.DataFrame({
    "Name": ["Aman", "Rahul", "Priya"],
    "Salary": [30000, 35000, 40000]
})
df = df.drop(1)
print(df)



# 50. Write a program to display a random sample of rows.
"  sample() returns random rows from a DataFrame.        "
df = pd.DataFrame({
    "Name": ["Aman", "Rahul", "Priya", "Neha"],
    "Salary": [30000, 35000, 40000, 45000]
})
print(df.sample(2)) 