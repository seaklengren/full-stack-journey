const input = document.getElementById("input")

function check(str) {
    const value = input.value;
    const cleaned = value.replace(/[^A-Za-z0-9]/g, "").toLowerCase();
    return cleaned };

function reverseString(str) {
    return str.split("").reverse().join("")};