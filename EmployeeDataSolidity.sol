// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract EmployeeDetails {
    struct Employee {
        uint256 empId;
        string name;
        uint256 salary;
        string joiningDate;
    }

    Employee[] public employees;

    event EmployeeAdded(uint256 empId, string name, uint256 salary, string joiningDate);

    function addEmployee(
        uint256 _empId,
        string memory _name,
        uint256 _salary,
        string memory _joiningDate
    ) public {
        employees.push(Employee(_empId, _name, _salary, _joiningDate));
        emit EmployeeAdded(_empId, _name, _salary, _joiningDate);
    }

    function getEmployee(uint index)
        public
        view
        returns (
            uint256 empId,
            string memory name,
            uint256 salary,
            string memory joiningDate
        )
    {
        require(index < employees.length, "Invalid index");
        Employee memory emp = employees[index];
        return (emp.empId, emp.name, emp.salary, emp.joiningDate);
    }

    function getTotalEmployees() public view returns (uint256) {
        return employees.length;
    }
}
