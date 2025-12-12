let year = parseInt(prompt("Enter a year:"), 10);

if (year % 400 === 0) {
    document.write(year + " is a leap year.");
} else if (year % 100 === 0) {
    document.write(year + " is not a leap year.");
} else if (year % 4 === 0) {
    document.write(year + " is a leap year :)");
} else {
    document.write(year + " is not a leap year.");
}
