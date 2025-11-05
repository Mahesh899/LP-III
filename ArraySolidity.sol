// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ArrayOperations {
    uint[] public numbers;

    function addElement(uint num) public {
        numbers.push(num);
    }

    function getArray() public view returns (uint[] memory) {
        return numbers;
    }

    function getSum() public view returns (uint sum) {
        for (uint i = 0; i < numbers.length; i++) {
            sum += numbers[i];
        }
        return sum;
    }
}
