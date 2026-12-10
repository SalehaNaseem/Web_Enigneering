CREATE TABLE Saleha_Employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    department VARCHAR(50),
    salary DECIMAL(10, 2)
);

INSERT INTO Saleha_Employees (employee_id, first_name, last_name, department, salary) VALUES
(1, 'Saleha', 'Ahmed', 'IT', 75000.00),
(2, 'John', 'Doe', 'HR', 60000.00),
(3, 'Jane', 'Smith', 'IT', 85000.00),
(4, 'Bob', 'Johnson', 'Finance', 70000.00);

SELECT * FROM Saleha_Employees;

SELECT first_name, last_name, salary 
FROM Saleha_Employees 
WHERE department = 'IT';

SELECT * FROM Saleha_Employees 
WHERE salary > 65000 
ORDER BY salary DESC;

UPDATE Saleha_Employees 
SET salary = 80000.00 
WHERE first_name = 'Saleha';

SELECT * FROM Saleha_Employees WHERE first_name = 'Saleha';

DELETE FROM Saleha_Employees 
WHERE employee_id = 4;

SELECT * FROM Saleha_Employees;

SELECT department, COUNT(*) as total_employees 
FROM Saleha_Employees 
GROUP BY department;

SELECT MAX(salary) as highest_salary FROM Saleha_Employees;
