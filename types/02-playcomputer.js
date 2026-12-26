import process from "node:process";
import readline from "node:readline";

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
});

rl.question("What URL should we fetch?\n> ", async (url) => {
  const response = await fetch(url);
  if (!response.ok) {
    // Error: response.body is a stream, not a string.
    // It has no toLowerCase(), so the program crashes.
    if (response.body.toLowerCase().includes("permission")) {
      console.error("You didn't have permission to get that URL");
    } else {
      // Error: this prints [object ReadableStream], not the real text,
      // because response.body is a stream.
      console.error(`The request failed - body: ${response.body}`);
    }
    process.exit(1);
  }
  // Possible error: this only works with JSON.
  // If the page is HTML, the program crashes.
  const contents = await response.json();

  console.log(contents);

  rl.close();
});

// TASK 2
// Read through this file and predict what it does.
// Prediction: The program asks for a URL and fetches it.
// If everything is OK, it prints the JSON content.
// If not, it prints an error message.

// Leave a comment on any lines if you spot any errors, offering an explanation of the problem.
