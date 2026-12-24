import { encodingForModel } from "js-tiktoken";

const enc = encodingForModel("gpt-4o");

const text = "Hey, there! My name is Saurabh";
const tokens = enc.encode(text);

// Tokens: [25216, 11, 1354, 0, 3673, 1308, 382, 336, 4178, 25482]
console.log("Tokens:", tokens);

const decoded = enc.decode([25216, 11, 1354, 0, 3673, 1308, 382, 336, 4178, 25482]);
console.log("Decoded:", decoded);
// Decoded: Hey, there! My name is Saurabh