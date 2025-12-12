let numbers = [];
let input;
let duplicateFound = false;

while (!duplicateFound) {
    input = Number(prompt("Enter a number:"));

    let i = 0;
    while (i < numbers.length) {
        if (numbers[i] === input) {
            duplicateFound = true;
            console.log("The number has already been given.");
            break;
        }
        i++;
    }

    if (!duplicateFound) {
        numbers.push(input);
    }
}

numbers.sort(function (a, b) {
    return a - b;
});

console.log("Given numbers in ascending order:");
console.log(numbers);
