// Quiz Game Project
//ctrl + ` --> this is to show or hide the terminal
// 1. Install, npm install prompt-sync. This is similare to input() in python.
// Question 1
const promt = require("prompt-sync")(); // 
// it allows user to input the information.
console.log("Welocome to QUIZ GAME!!!"); // console.log is similare to print in python.
let correctAnswers = 0;
let totalQuestions = 3;
const answer1 = promt("What is the brain of the computer? "); // When declaring a variable, we can use the keyword 'let' or 'const'.
// let allow us to update or reassign the variable while const does not not allow to update the value of variable.

const correct_answer1 = "CPU";

if (answer1.toUpperCase() === correct_answer1) {
    console.log("You got it correct!");
    correctAnswers ++;
} else {
    console.log("You got it wrong...");
}

// Question 2
const answer2 = promt("Who is the spaceX Founder? "); // When declaring a variable, we can use the keyword 'let' or 'const'.
// let allow us to update or reassign the variable while const does not not allow to update the value of variable.

const correct_answer2 = "ELON";

if (answer2.toUpperCase() === correct_answer2) {
    console.log("You got it correct!");
    correctAnswers ++; // or coreectAnswer += 1; this is increment 1 and update the current value of correctAnswers variable
} else {
    console.log("You got it wrong...");
}

// Question 3
const answer3 = promt("Which python libary used to create dataframe? "); // When declaring a variable, we can use the keyword 'let' or 'const'.
// let allow us to update or reassign the variable while const does not not allow to update the value of variable.
// note ";" at the end of the code mean "line break". It lets the program know an exact statement of stop the statment.
// ";" is not neccarily need to run the program.
const correct_answer3 = "PANDAS";

if (answer3.toUpperCase() === correct_answer3) {
    console.log("You got it correct!");
    correctAnswers ++;
} else {
    console.log("You got it wrong...");
}

const percent = Math.round((correctAnswers / totalQuestions) * 100)
console.log("You got", correctAnswers, "questions correct!");
console.log("You got", percent.toString() + "%");




