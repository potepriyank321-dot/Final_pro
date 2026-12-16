// Background Color Change

function down() {
    document.body.style.background =
        "linear-gradient(135deg, #ede9fe, #ddd6fe)";
}

function up() {
    document.body.style.background =
        "linear-gradient(135deg, #f3e8ff, #ffffff)";
}


// Heading Color Change

function headingDown() {
    document.querySelectorAll("h1").forEach(function (heading) {
        heading.style.color = "#9333ea";
    });
}

function headingUp() {
    document.querySelectorAll("h1").forEach(function (heading) {
        heading.style.color = "#4b0082";
    });
}


// Image Effect

function imageDown() {
    document.querySelector("#aiImage").style.transform = "scale(1.05)";
}

function imageUp() {
    document.querySelector("#aiImage").style.transform = "scale(1)";
}


// Gemini AI Image Recognition

document.addEventListener("DOMContentLoaded", function () {

    const aiImage = document.getElementById("aiImage");
    const aiDescription = document.getElementById("aiDescription");
    const aiText = document.getElementById("aiText");

    console.log("JavaScript loaded!");

    aiImage.addEventListener("mouseenter", function () {

        console.log("Image hovered!");

        aiDescription.classList.add("show");

        aiText.innerText = "Gemini AI is analysing...";

        fetch("/image-analysis/?image=IT.jpg")

            .then(response => {
                console.log("API Status:", response.status);

                if (!response.ok) {
                    throw new Error("API Error: " + response.status);
                }

                return response.json();
            })

            .then(data => {

                console.log("Gemini Response:", data);

                aiText.innerText = data.description;

            })

            .catch(error => {

                console.error("Error:", error);

                aiText.innerText = "Error: " + error.message;

            });

    });

});