Create database Final_Projects
use Final_Projects
drop table Employee_Performance
select* from Employee_Performance
SHOW COLUMNS FROM Employee_Performance;
SELECT *
FROM (
    SELECT 
        e.*,

        CASE 
            WHEN e.`Absenteeism (days/year)` < 5 
            THEN 'Star_of_the_company'
            ELSE 'Get_improved'
        END AS Attendance_Status,

        CASE
            WHEN e.`Performance Score` = 5 THEN 'Excellent_Performance'
            WHEN e.`Performance Score` = 4 THEN 'Good_Performance'
            WHEN e.`Performance Score` = 3 THEN 'Moderate_Performance'
            WHEN e.`Performance Score` = 2 THEN 'Need_Expectation'
            ELSE 'Poor_Performance'
        END AS Performance_Report,
        
        ROUND(SUM(e.Salary) OVER (), 0) AS Total_Company_Salary,

        COUNT(*) OVER (PARTITION BY e.Department) AS Count_Dept_Wise,

        ROW_NUMBER() OVER (
            PARTITION BY e.Department 
            ORDER BY e.Salary DESC
        ) AS rn

    FROM Employee_Performance e
) x
WHERE x.rn <= 5
ORDER BY x.Department, x.Salary DESC;