
async function voteForCoffee(coffeeId, button) {

    const message = document.getElementById("message");

    button.disabled = true;

    try {

        const response = await fetch(
            `/vote/${coffeeId}`,
            {
                method: "POST"
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        document.getElementById(
            `count-${coffeeId}`
        ).textContent = `Votes: ${result.votes}`;

        message.textContent = "Your vote has been saved!";

    } catch (error) {

        message.textContent = "Error: " + error.message;

    } finally {

        button.disabled = false;

    }
}
