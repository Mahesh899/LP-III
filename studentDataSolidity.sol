// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract StudentData {
    struct Student {
        uint256 rollNo;
        string name;
        uint8 age;
        string course;
    }

    Student[] public students;
    address public owner;

    constructor() {
        owner = msg.sender;
    }

    event StudentAdded(uint256 rollNo, string name, string course);
    event EtherReceived(address indexed from, uint256 amount);

    function addStudent(uint256 rollNo, string memory name, uint8 age, string memory course) public {
        students.push(Student(rollNo, name, age, course));
        emit StudentAdded(rollNo, name, course);
    }

    function getStudent(uint index) public view returns (uint256, string memory, uint8, string memory) {
        require(index < students.length, "Invalid index");
        Student memory s = students[index];
        return (s.rollNo, s.name, s.age, s.course);
    }

    function getTotalStudents() public view returns (uint256) {
        return students.length;
    }

    fallback() external payable {
        emit EtherReceived(msg.sender, msg.value);
    }

    receive() external payable {
        emit EtherReceived(msg.sender, msg.value);
    }

    function getContractBalance() public view returns (uint256) {
        return address(this).balance;
    }
}
