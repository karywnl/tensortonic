-- Returns: name, salary, dept_name.

SELECT
    e.name, e.salary, d.dept_name
FROM employees e, departments d
WHERE e.dept_id == d.id
ORDER BY e.name;