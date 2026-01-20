// Choose your own adventure
const prompt = require("prompt-sync")();
const answer = prompt("Would you like to play (y/n)? ");
if (answer.toLowerCase() === "y") {
    const answer2 = prompt("Would you like to go left or go right?");
    if (answer2 === "left") {
        console.log("Opops, you go left and fall of a brid! You lost");
    } else {
        // right
        console.log("Nice! You go right and approach a bridge....");
        const answer3 = prompt("Would you like to cross the bridge, or turn a round and find another way (cross/turn)?");
        
        if (answer === 'cross') {
            console.log("You cross the bridge and reach the end of the game!")
        } else {
            console.log("You turn back and trip on a log and hurt your leg. you lost ")
            }
    
         }
} else {
    console.log("That's too bad!")
}