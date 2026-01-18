// Project-Guest Random Number

const prompt = require("prompt-sync")(); // This function used for reading user input.

const target = 10 +Math.round(Math.random() * 90); // Generate radom number between 10 to 90.
console.log(target);

let guesses = 0;

while (true) {
    guesses ++;
    const guess = Number(prompt("Guess the number (0-100): ")); // prompt() reurn the string. Number() convert the string to number.
    if (guess > target) { 
        console.log("Your guess is too high.");
    } else if(guess < target) {
        console.log("Your guess is too low.");
    } else {
        console.log("You guested it!");
        break // break is a keyword to exit the loop, while continue is a keyword to restart the loop.
    }
}

console.log("You guessed the number in", guesses,"tries!");