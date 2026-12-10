CREATE DATABASE company_db1;
USE company_db1;

CREATE TABLE employees(
emp_id INT PRIMARY KEY,
first_name VARCHAR(50),
last_name VARCHAR(50),
gender VARCHAR(10),
email VARCHAR(100),
department VARCHAR(50),
job_title VARCHAR(100),
salary DECIMAL(10,2),
city VARCHAR(50)
);


INSERT INTO employees
(emp_id, first_name, last_name, gender, email, department, job_title, salary, city)
VALUES
(1,'Amit','Sharma','Male','amit@gmail.com','IT','Data Analyst',50000,'Delhi'),
(2,'Neha','Verma','Female','neha@gmail.com','HR','HR Executive',42000,'Noida'),
(3,'Rahul','Singh','Male','rahul@gmail.com','Sales','Sales Manager',65000,'Lucknow'),
(4,'Priya','Gupta','Female','priya@gmail.com','IT','Python Developer',70000,'Gurugram'),
(5,'Rohit','Yadav','Male','rohit@gmail.com','Finance','Accountant',48000,'Kanpur'),
(6,'Anjali','Mishra','Female','anjali@gmail.com','IT','Data Scientist',90000,'Delhi'),
(7,'Vikas','Kumar','Male','vikas@gmail.com','Marketing','SEO Executive',45000,'Jaipur'),
(8,'Pooja','Patel','Female','pooja@gmail.com','Sales','Sales Executive',40000,'Indore'),
(9,'Karan','Mehta','Male','karan@gmail.com','IT','Software Engineer',80000,'Pune'),
(10,'Sneha','Joshi','Female','sneha@gmail.com','HR','Recruiter',43000,'Bhopal');



-- 1. write a query to display all records from the employees table.
-- Use SELECT * to retrieve all columns and all rows from a table.
SELECT * FROM  employees;

-- 2. write a query to display only employee first names and departments.
-- specify only the required column names after SELECT.
SELECT first_name, department FROM employees;


-- 3. Write a query to display all unique departments from the employees table.
-- Use the DISTINCT keyword to remove duplicate values.
SELECT DISTINCT department FROM employees;

-- 4. Write a query to display all employees who work in the IT department.
-- Use the WHERE clause to filter records based on a condtion.
SELECT * FROM employees WHERE department = "IT";


-- 5. Write a query to display employees whose salary is greater than 50,000.
-- Use comparison operators(>,<,>=,<=,=) with the WHERE clause.
SELECT * FROM employees WHERE salary > 50000;


-- 6. Write a query to display all employees whose city is DELHI.
-- Use the WHERE clause with string values.
SELECT * FROM employees WHERE city = "Delhi";


-- 7. Write a query to display all employees sorted by salary in ascending order.
-- Use the ORDER BY clause with ASC(ascending).
SELECT first_name, department, salary FROM employees
ORDER BY salary ASC;

-- 8. write a query to display employees with the highest salary first.
-- use ORDER BY with DESC(descending).
SELECT first_name, department, salary FROM employees 
ORDER BY salary DESC;


-- 9. write a query to display employees whose salary is between 45000 and 70000.
-- Use the BETWEEN operator.
SELECT first_name, department, salary FROM employees
WHERE salary BETWEEN 45000 AND 70000;

-- 10. write a query to display employees who belong to the IT or HR department.
-- Use the in operator to match multiple values.
SELECT first_name, department, salary FROM em ployees
-- WHERE department IN ("IT","HR");
WHERE department = "IT" OR department = "HR";

-- 11. Write a query to display employees whose first name starts with the letter "A".
-- Use the LIKE operation with the % wildcard.
SELECT first_name, department, salary FROM employees
WHERE first_name LIKE "A%";


-- 12. write a query to display employees whose first name ends with the letter "a".
-- Use % before the character.
SELECT first_name, department, salary FROM employees
WHERE first_name LIKE "%a";

-- 13. write a query to display employees whose first name contains "ra".
-- use % on both side of the text.
SELECT first_name, department, salary FROM employees
WHERE first_name LIKE '%ra%';

-- 14. Write a query to display only the first 5 employees.
-- use the LIMIT clause.
SELECT * FROM employees LIMIT 5;

-- 15. write a query to count the total number of employees.
-- use the COUNT() aggregate function.
SELECT COUNT(*) AS total_employees FROM employees;

-- 16. Write a query to display the highest salary.
-- Use the max() function.
SELECT MAX(salary) AS highest_salary FROM employees;

-- 17. write a query to display the lowest salary.
-- Use the MIN() function.
SELECT MIN(salary) AS lowest_salary FROM employees;

-- 18. Write a query to calculate the average salary of employees.
-- Use the AVG() function.
SELECT AVG(salary) AS average_salary FROM employees;

-- 19. Write a query to calculate the total salary of all employees.
-- Use the SUM() function.
SELECT SUM(salary) AS total_salary FROM employees;

-- 20. write a query to display employees names with the column heading Employees_Name.
-- Use AS to create a column alias.
SELECT first_name AS Employee_Name FROM employees;

-- 21. Write a query to count the number of employees in each department.
-- Use GROUP BY to create groups and COUNT() to count rows in each group.
SELECT department, COUNT(*) AS total_employees FROM employees
GROUP BY department;

-- 22. Write a query to display the highest salary in each department.
-- Use GROUP BY with MAX().
SELECT department, MAX(salary) AS highest_salary FROM employees
GROUP BY department;

-- 23. Write a query to display the average salary of each department.
-- Use AVG() with GROUP BY
SELECT department, AVG(salary) AS average_salary FROM employees
GROUP BY department;

-- 24. Write a query to display departments that have more than 2 employees.
-- Use HAVING to filter grouped data.
SELECT department, COUNT(*) AS total_employees FROM employees
GROUP BY department 
HAVING COUNT(*) > 2;


-- 25. Write a query to display IT employees whose salary is greater than 50000.
-- Use multiple conditions with AND.
SELECT first_name, department, salary FROM employees
WHERE department = "IT" AND salary > 50000;

-- 26. Write a query to display employees who belong to HR or finance.
-- Use the OR operator.
SELECT first_name, department FROM employees
WHERE department = "HR"
OR department = "Finance";

-- 27. Write a query to display employees who are not in the IT department.
-- Use the NOT operator.
SELECT first_name, department FROM employees
WHERE NOT department = "IT";

-- 28. Write a query to display employees whose salary is less than or equal to 45000.
-- Use the <= comparison operator.
SELECT first_name, salary FROM employees
WHERE salary <= 45000;

-- 29. Write a query to sort employees by department in asc and then by salary in descensing order.
-- use multiple columns in ORDER BY.
SELECT first_name, department, salary FROM employees
ORDER BY department ASC, salary DESC;

-- 30. Write a query to display the top 3 highest paid employees.
-- Use ORDER BY with DESC and LIMIT
SELECT first_name, department, salary FROM employees
ORDER BY salary DESC
LIMIT 3;


-- 31. Write a query to insert a new employee into the employees table.
-- Use the INSERT INTO statement to add a new row.
INSERT INTO employees
(emp_id, first_name, last_name, gender, email, department, job_title, salary, city)
VALUES
(11, "Arjun", "Malhotrea", "Male", "arhun@gmail.com", "IT", "Data Engineer", 75000, "Chandigarh");



-- 32. Write a query to increase Amit's salary to 55,000.
-- Use the UPDATE statement with the WHERE clause.
UPDATE employees SET salary = 55000
WHERE first_name = "Amit";
SET SQL_SAFE_UPDATES = 0;


-- 33. write a program to change Rahul's city to mumbai.
-- Use UPDATE to modify a specific column.
UPDATE employees SET city = "Mumbhai"
where first_name = "Rahul";


-- 34. Write a program to delete the employees named Pooja.
-- Use the DELETE statement.
DELETE FROM employees
WHERE first_name = "Pooja";


-- 35. Write a program to display employees whose salary is greater thqan or equal to 55000.
-- Use >= with the WHERE clause.
SELECT first_name, department, salary FROM employees 
WHERE salary >= 55000;
 

-- 36. Write a program to rename the salary column to monthly_salary;
-- USe the ALTER TABLE statement.
ALTER TABLE employees RENAME COLUMN salary TO monthly_salary;


-- 37. Write a program to add an age column.
-- Use ALTER TABLE ADD COLUMN.
ALTER TABLE employees ADD age INT;


-- 38. Write a proggram to set Amit's age to 25.
-- Use UPDATE to fill values in the new column.
UPDATE employees SET age = 25
WHERE first_name = "Amit";


-- 39. Write a program to display employees whose age is NULL.
-- use the IS NULL  operator.
SELECT first_name, age FROM employees
WHERE age IS NULL;

-- 40. Write a program to display whose age is available.
-- Use the IS NOT NULL operator.
SELECT first_name, age FROM employees
WHERE  age IS NOT NULL;

 
-- 41. Write a program to display employees with a salary category.
-- Use the CASE statement to apply conditional logic.
SELECT first_name, monthly_salary,
CASE
WHEN monthly_salary >= 70000 THEN "High"
WHEN monthly_salary >= 50000 THEN "Medium"
ELSE "Low"
END AS saley_category FROM employees;


-- 42. Write a program to display employees ages. if age is NULL, show 0.
-- Use COALESCE()  to replace NULL values.
SELECT first_name, COALESCE(age, 0) AS age FROM employees;


-- 43. Write a program to display employee names in uppercase.
-- Use the UPPER() string function.
SELECT UPPER(first_name) AS employee_name FROM employees;

-- 44. Write a program to display employee names in lowercase.
-- Use the LOWER() string function.
SELECT LOWER(first_name) AS employee_name FROM employees;

-- 45. Write a proggram to display the employees's full name.
-- Use the CONCAT() function to join strings.
SELECT CONCAT(first_name, " ", last_name) AS full_name FROM employees;

-- 46. Write a program to count the number of characters in each employees's first name.
-- Use the LENGTH() function.
SELECT first_name, LENGTH(first_name) AS total_characters FROM employees;

-- 47. Write a program to round the salary to the nearest thousand.
-- Use the ROUND() function.
SELECT first_name, monthly_salary, ROUND(monthly_salary, -3) AS rounded_salary FROM employees;


-- 48. Write a program to find the remaider after dividing the salary by 1000.
-- use the MOD() function.
SELECT first_name, monthly_salary, MOD(monthly_salary, 1000) AS remainder FROM employees;

-- 49. Write a program to display the current date.
-- Use the Concate() function.
SELECT CURDATE() AS today;

-- 50. Write a program to display the current date and time.
-- Use the NOW() function.
SELECT NOW() AS current_datetime;




--  CREATE DEPARTMENT TABLE
-- A join require at least two tables. we will create a departments table and relate it to the employees table using the department column.
CREATE TABLE departments(
department VARCHAR(50) PRIMARY KEY,
manager_name VARCHAR(50),
location VARCHAR(50)
);

-- INSERT DATA
INSERT INTO departments (department, manager_name, location)
VALUES
("IT", "Rajesh Kumar", "Gurugram"),
("HR", "Meena Sharma", "Noida"),
("Sales", "Anil Verma", "Mumbai"),
("Finance", "Pooja Singh", "Delhi"),
("Marketing", "Rohit Gupta", "Bengaluru");


-- 51. Write a program to display employees name, department, manager name, and loaction.
-- INNER JOIN returns only the matching records from both tables.
SELECT e.first_name, e.department, d.manager_name, d.location FROM employees e
INNER JOIN departments d
ON e.department = d.department;


-- 52. Write a program to display all amployees along with their department information.
-- LEFT JOIN returns all records from the left table(employees) and matching records from the right table(departments).
SELECT e.first_name, e.department, d.manager_name, d.location 
FROM employees e
LEFT JOIN departments d ON e.department = d.department;


-- 53. Write a program to display all departments, even if no employee belongs to them.
-- RIGHT JOIN returns all rows from the right table.
SELECT e.first_name, d.department, d.manager_name FROM employees e
RIGHT JOIN departments d
ON e.department = d.department;


-- 54. write a program to display employees whose department location is Gurugram.
-- filter data after performing a JOIN.
SELECT  e.first_name, e.department, d.location FROM employees e
INNER JOIN departments d
ON e.department = d.department 
WHERE d.location = "Gurugram";


-- 55. Write a program to count employees in every department.
-- Use JOIN with GROUP By.
SELECT d.department, COUNT(e.emp_id) AS total_employees FROM departments d
LEFT JOIN employees e 
ON d.department = e.department 
GROUP BY d.department;



-- NOTE: our current employees table does not have a manager_id column. first, let's add it so we can practice SELF JOIN.
-- Add manager Id column.
ALTER TABLE employees ADD manager_id INt;

-- Update Manager IDs.
UPDATE employees SET manager_id = NULL
WHERE emp_id = 6;

UPDATE employees SET manager_id = 6
WHERE emp_id = 1;

UPDATE employees SET manager_id = 6
WHERE emp_id = 4;

UPDATE employees SET manager_id = 6
WHERE emp_id = 9;

UPDATE employees SET manager_id = 6
WHERE emp_id = 11;

UPDATE employees SET manager_id = 6
WHERE emp_id = 10;

UPDATE employees SET manager_id = 6
WHERE emp_id = 8;

UPDATE employees SET manager_id = 6
WHERE emp_id = 7;


-- 56. write a proram to display each employee along with their manager's name.
-- A SELF JOIN joins a table with itself.
SELECT e.first_name AS EMployee, m.first_name AS Manager FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.emp_id;


-- 57. Write a program to display every employee with every department.
-- CROSS JOIN returns the cartesian product.
SELECT e.first_name, d.department FROM employees e
CROSS JOIN departments d;


-- 58. Write a program to display the average salary of each department.
-- Use JOIN with GROUP BY and AVG().
SELECT d.department, AVG(e.monthly_salary) AS average_salary FROM departments d
INNER JOIN employees e
ON d.department = e.department
GROUP BY d.department;


-- 59. Write a program to display employees whose manager is Rajesh Kumar.
-- Filter records after joining tables.
SELECT e.first_name, d.manager_name FROM employees e
INNER JOIN departments d ON e.department = d.department
WHERE d.manager_name = "Rajesh Kumar";


-- 60. Write a program to display employees name, department, and department location.
-- Basic interview-level INNER JOIN.
SELECT e.first_name, d.department, d.location FROM employees e
INNER JOIN departments d
ON e.department = d.department;



-- 61. write a program to display employees whose salary is greater than the average salary.
-- use a single row subquery. the inner query calculates the average salary, and the outer query compares each employees's salary with it.
SELECT first_name, department, monthly_salary FROM employees
WHERE monthly_salary > (
SELECT AVG(monthly_salary) FROM employees
);


-- 62. write a query to display employees who work in departments located in Gurugram.
-- use the IN operator with a subquery.
SELECT first_name, department FROM employees
WHERE department IN 
(
SELECT department FROM departments
WHERE location = "Gurugram"
);

-- 63. Write a program to display the employees with the highest salary.
-- Use MAX() in subquery.
SELECT first_name, monthly_salary
FROM employees
WHERE monthly_salary = (
    SELECT MAX(monthly_salary)
    FROM employees
);


-- 64. Write a program to display the employees with the lowest salary.
-- Use MIN() in a subquery.
SELECT first_name, monthly_salary FROM employees
WHERE monthly_salary = 
(
SELECT MIN(monthly_salary)
FROM employees
);


-- 65. Write a program to display employees who belong to departments with more than 2 employees.
-- Use a subquery with GROUP BY and HAVING.
SELECT first_name, department FROM employees
WHERE department IN
(
SELECT department FROM employees
GROUP BY department
HAVING COUNT(*) > 2
);


-- 66. Write a program to display employees whose department exists in the departments table.
-- use the EXISTS operator.
SELECT first_name, department FROM employees e
WHERE EXISTS
(
SELECT 1
FROM departments d
WHERE d.department = e.department
);



-- 67. Write a program to display departments that have at least one employees.
-- Use EXISTS with the departments table.
SELECT department FROM departments d
WHERE EXISTS
(
SELECT 1 FROM employees e
WHERE e.department = d.department
);

-- 68. Write a program using the ANY operator.
-- ANY compares a value with any value returned by the subquery.
SELECT first_name, monthly_salary FROM employees
WHERE monthly_salary = ANY
(
SELECT monthly_salary FROM employees
WHERE department = "IT"
);


-- 69. Write a program using the ALL operator.
-- ALL compares a value with every value returned by the subquery.
SELECT first_name, monthly_salary FROM employees
WHERE monthly_salary > ALL
(
SELECT monthly_salary FROM employees
WHERE department = "HR"
);


-- 70. Write a program to using the NOT IN operator.
-- use NOT IN with a subquery.
SELECT first_name, department FROM employees
WHERE department NOT IN 
(
SELECT department FROM departments
WHERE department = "HR"
);


-- 71. Write a query to create a view that displays employee name, department, and salary.
-- A VIEW is a virtual table created from one or more tables.
CREATE VIEW employee_view AS SELECT first_name, department, monthly_salary 
FROM employees;


-- 72. Write a program to display all records from employee_view.
-- A VIEW behaves like a table.
SELECT * FROM employee_view;


-- 73. Write a program to create an index on the department column.
-- An INDEX improves the speed of searching data.
CREATE INDEX idx_department ON employees(department);


-- 74. Write a program to remove the index.
-- Use DROP INDEX
DROP INDEX idx_department ON employees;


-- 75. Write a program to make the email column unique.
-- A UNIQUE constraint prevents duplicate values.
ALTER TABLE employees ADD CONSTRAINT unique_email UNIQUE (email);

-- 76. Write a program to ensure salary is greater than zero.
-- A CHECK constraint validates data.
ALTER TABLE employees ADD CONSTRAINT chk_salary CHECK (monthly_salary > 0);



-- 77. Write a program to set the default city as Delhi.
-- A DEFAULT constraint assigns a value automatically.
ALTER TABLE employees ALTER city SET DEFAULT "Delhi";


-- 78. Write a program to display departments having more than one employee.
-- use GROUP BY with HAVING
SELECT department, COUNT(*) AS total_employees FROM employees
GROUP BY department HAVING COUNT(*) > 1;


-- 79. Write a program to find the second highest salary.
-- Use MAX() with a subquery.
SELECT MAX(monthly_salary) AS second_highest_salary FROM employees
WHERE monthly_salary < 
(
SELECT MAX(monthly_salary)
FROM employees
);


-- 80. Write a program to find the third highest salary.
-- Use ORDER BY with LIMIT.
SELECT DISTINCT monthly_salary 
FROM employees
ORDER BY monthly_salary DESC 
LIMIT 1 OFFSET 2;




-- 81. Write a program to assign a unique row number to each emplouyee based on salary from highest to lowest.
-- Use ROW_NUMBER() to assign a unique sequential number to each row.
SELECT first_name, department, monthly_salary, ROW_NUMBER() OVER 
(ORDER BY monthly_salary DESC) 
AS row_num FROM employees;



-- 82. Write a program to query to rank employees according to their salary.
-- Use RANK() to assign ranking.
SELECT first_name, department, monthly_salary, RANK() OVER 
(ORDER BY monthly_salary DESC)
AS salary_rank FROM employees;




-- 83. Write a program to rank employees using DENSE_RANK().
-- DENSE_RANK() is similar to RANK(), but it does not skip ranking after ties.
SELECT first_name, department, monthly_salary, DENSE_RANK() OVER 
(ORDER BY monthly_salary DESC) 
AS salary_rank FROM employees;



-- 84. write a program to rank employees by salary within each department.
-- Use PARTITION BY with RANK().
SELECT first_name, department, monthly_salary, RANK() OVER
(PARTITION BY department ORDER BY monthly_salary DESC)
AS department_rank FROM employees;





-- 85. write a program to find the highest-paid employees from each department.
-- Use ROW_NUMBERS() with PARTITION BY, then filter for row number 1.
SELECT first_name, department, monthly_salary FROM 
( SELECT first_name, department, monthly_salary, ROW_NUMBER() OVER
(PARTITION BY department ORDER BY monthly_salary DESC)
AS rn FROM employees)
AS ranked_employees WHERE rn = 1;


-- 86.  write a program to find the second highest salary in each department.
-- Use DENSE_RANK() with PARTITION BY.
SELECT first_name, department, monthly_salary
FROM (
    SELECT first_name, department, monthly_salary,
           DENSE_RANK() OVER (
               PARTITION BY department
               ORDER BY monthly_salary DESC
           ) AS salary_rank
    FROM employees
) AS ranked_employees
WHERE salary_rank = 2;



-- 87. write a program to calculate the runing total of employees salaries.
-- Use sum() as a window function.
SELECT first_name, monthly_salary, SUM(monthly_salary) OVER
( ORDER BY emp_id )
AS running_total FROM employees;



-- 88. write a program to display the previous employee's salary.
-- Use the LAG() window function.
SELECT first_name, monthly_salary, LAG(monthly_salary) OVER
( ORDER BY emp_id )
AS previous_salary FROM employees;



-- 89. Write a program to display the next employee's salary.
-- Use the LEAD() window function.
SELECT first_name, monthly_salary, LEAD(monthly_Salary) OVER
( ORDER BY emp_id )
AS next_salary FROM employees;




-- 90. write a program to display the top 2 highest-paid employees from each department.
-- Use ROW_NUMBER() with PARTITION BY and filter the result.
SELECT first_name, department, monthly_salary FROM 
( SELECT first_name, department, monthly_salary, ROW_NUMBER() OVER
( PARTITION BY department ORDER BY monthly_salary DESC )
AS rn FROM employees )
AS ranked_employees WHERE rn <= 2;




-- 91. write a program to find the employees whose salary is greater than the average salary of their own department.
-- Use CTE with GROUP BY, then join it with the employees table.
WITH department_avg AS ( SELECT department, AVG(monthly_salary) AS avg_salary FROM employees 
GROUP BY department )
SELECt e.first_name, e.department, e.monthly_salary, d.avg_salary FROM employees e
JOIN department_avg d ON e.department = d.department 
WHERE e.monthly_salary > d.avg_salary;



-- 92. write a program to find the duplicate email address.
-- USe GROUP BY and HAVING COUNT(*) > 1.
SELECT email, COUNt(*) AS total FROM employees GROUP BY email 
HAVING COUNT(*) > 1;



-- 93. write a program to find the occur more than once.
-- Group records by name and use HAVING.
SELECT first_name, COUNT(*) AS total FROM employees 
GROUP BY first_name HAVING COUNT(*) > 1;



-- 94. write a program to find the department having the highest average salary.
-- first calculate the average salary for each department, then sort the result and select the top one.
SELECT department, AVG(monthly_salary) AS average_salary FROM employees
GROUP BY department ORDER BY average_salary DESC
LIMIT 1;



-- 96. write a program to find all employees working in the same department as anjali.
-- Use a subquery to find  Anjali's department.
SELECT first_name, department FROM employees
WHERE department = (
SELECT department FROM employees WHERE first_name = "Anjali"
);



-- 97. write a program to display employees earning more than the overall company average salary.
-- use an aggregate function inside a subquery.
SELECT first_name, department, monthly_salary FROM employees
WHERE monthly_salary > ( 
SELECT AVG(monthly_salary) FROM employees );



-- 98. write a program to find the top 3 distinct salary salaries.
-- use DISTINCT, ORDER BY, and LIMIT.
SELECT DISTINCT monthly_salary FROM employees
ORDER BY monthly_salary DESC LIMIT 3;




-- 100. write a program to find the department having the highest number of employees.
-- use GROUP BY, COUNT(), ORDER BY, and LIMIT.
SELECT department, COUNT(*) AS total_employees FROM employees
GROUP BY department ORDER BY total_employees DESC LIMIT 1;

