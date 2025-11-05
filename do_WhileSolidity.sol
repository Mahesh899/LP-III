// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract PassStudentMarks {
    uint8[10] public marks;
    uint8 public count = 0;

    function addMarks(uint8 mark) public {
        require(count < 10, "Array full");
        uint8 temp = mark;
        uint8 i = 0;

        do {
            if (temp > 40) {
                marks[count] = temp;
                count++;
            }
            i++;
        } while (i < 1);
    }

    function getMarks() public view returns (uint8[10] memory) {
        return marks;
    }

    function getCount() public view returns (uint8) {
        return count;
    }
}
