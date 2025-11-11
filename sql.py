Leetcode
https://leetcode.com/problems/nth-highest-salary/
Write a solution to find the nth highest distinct salary from the Employee table. If there are less than n distinct salaries, return null.
  create function getNthHighestSalary(@n Int) returns int as
  begin declare @result int;
  with rankedSalary as (
      select salary, dense_rank() over (order by salary) as rnk from employee
  )
  select @result = salary from rankedSalary where rnk = @n;
  return @result;
  end;
  
second highest salary


check if num is in next 3 consucutive
https://leetcode.com/problems/consecutive-numbers/
  
  WITH CTE AS (
      SELECT NUM AS CURR, LEAD(NUM) OVER (ORDER BY ID) AS NEXT, LAG(NUM) OVER (ORDER BY ID) AS PREV FROM LOGS
  )
  SELECT DISTINCT CURR AS ConsecutiveNums 
  FROM CTE
  WHERE CURR = PREV AND CURR = NEXT; 

get manager salary 
  wrong need to understand  
  SELECT E.NAME AS Employee
  FROM EMPLOYEE M
  left JOIN EMPLOYEE E
  ON   M.MANAGERID = E.ID WHERE E.SALARY > M.SALARY

  SELECT E.NAME AS Employee
  FROM EMPLOYEE M
  left JOIN EMPLOYEE E
  ON   E.MANAGERID = M.ID WHERE E.SALARY > M.SALARY


select d.name as Department, e.name as Employee, e.Salary from (
select departmentId, name, salary, dense_rank() over(partition by departmentid order by salary desc) as deptRank
from employee ) e
join department d
on e.departmentId = d.id
where e.deptRank = 1
;


top three emp salary by department
  with cte as (
      select departmentId, name, salary, dense_rank() over (partition by departmentId order by salary desc) as rnk
      from Employee
  )
  select 
      d.name as Department,
      e.name as Employee,
      Salary
  From cte e
  join department d
  on d.id = e.departmentId
  where rnk <4;
      
  
delete repetetive emails keep only min id emails
  delete from person where id not in (
      select min(id) from person group by email
  );
  
  
