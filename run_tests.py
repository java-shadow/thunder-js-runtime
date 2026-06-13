#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "jsruntime.py"


TESTS = [
    (
        "odd_even",
        """let num = 7;
if (num % 2 === 0) {
    console.log(num + " is Even");
} else {
    console.log(num + " is Odd");
}
""",
        "7 is Odd\n",
    ),
    (
        "triangle",
        """for (let i = 1; i <= 5; i++) {
    let row = "";

    for (let j = 1; j <= i; j++) {
        row += "*";
    }

    console.log(row);
}
""",
        "*\n**\n***\n****\n*****\n",
    ),
    (
        "armstrong",
        """function isArmstrong(num) {
    let temp = num;
    let sum = 0;

    while (temp > 0) {
        let digit = temp % 10;
        sum += digit ** 3;
        temp = Math.floor(temp / 10);
    }

    return sum === num;
}

console.log(isArmstrong(153));
console.log(isArmstrong(123));
""",
        "true\nfalse\n",
    ),
    (
        "array_reverse",
        """let arr = [1, 2, 3, 4, 5];
let reversed = [...arr].reverse();
console.log("Original: " + arr.join(", "));
console.log("Reversed: " + reversed.join(", "));
""",
        "Original: 1, 2, 3, 4, 5\nReversed: 5, 4, 3, 2, 1\n",
    ),
    (
        "palindrome",
        """let str = "racecar";
let reversed = str.split("").reverse().join("");
if (str === reversed) {
    console.log(str + " is a Palindrome");
} else {
    console.log(str + " is not a Palindrome");
}
""",
        "racecar is a Palindrome\n",
    ),
]


def main() -> int:
    passed = 0
    for name, code, expected in TESTS:
        result = subprocess.run(
            [sys.executable, str(RUNTIME), "--code", code],
            text=True,
            capture_output=True,
            check=False,
        )

        if result.returncode == 0 and result.stdout == expected:
            print(f"PASS {name}")
            passed += 1
        else:
            print(f"FAIL {name}")
            print("Expected:")
            print(repr(expected))
            print("Got:")
            print(repr(result.stdout))
            if result.stderr:
                print("stderr:")
                print(result.stderr)

    print(f"{passed}/{len(TESTS)} tests passed")
    return 0 if passed == len(TESTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
