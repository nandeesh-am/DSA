select d.name as Department,
       e.name as  Employee, 
       e.salary as Salary
from Department as d
left join Employee as e
on e.departmentId = d.id
where (e.departmentId,e.salary) in (
     select departmentId,max(salary)
     from Employee
     group by departmentId
);




