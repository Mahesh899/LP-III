// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ArithmeticOperations {
    uint public num1;
    uint public num2;

    function setValues(uint _num1, uint _num2) public {
        num1 = _num1;
        num2 = _num2;
    }

    function addition() public view returns (uint) {
        return num1 + num2;
    }

    function subtraction() public view returns (uint) {
        require(num1 >= num2, "num1 must be greater");
        return num1 - num2;
    }

    function multiplication() public view returns (uint) {
        return num1 * num2;
    }

    function division() public view returns (uint) {
        require(num2 != 0, "Division by zero not allowed");
        return num1 / num2;
    }
}
