// function down() {
//     document.body.style.background = "linear-gradient(purple, black)";
//     document.body.style.height = "100vh";
// }

// function up() {
//     document.body.style.background = "linear-gradient(black, purple)";
//     document.body.style.height = "100vh";
// }


// Background Color Change
function down() {
    document.body.style.background =
        "linear-gradient(to right, #e9d5ff, #d8b4fe, #ffffff)";
}

function up() {
    document.body.style.background =
        "linear-gradient(to right, #f3e8ff, #ffffff)";
}


// Heading Color Change

function down() {
    document.body.style.background =
        "linear-gradient(135deg, #ede9fe, #ddd6fe)";
}

function up() {
    document.body.style.background =
        "linear-gradient(135deg, #f3e8ff, #ffffff)";
}
// Image Effect
function imageDown() {
    document.querySelector("img").style.transform = "scale(1.05)";
    document.querySelector("img").style.boxShadow =
        "0 8px 25px rgba(126, 34, 206, 0.35)";
}

function imageUp() {
    document.querySelector("img").style.transform = "scale(1)";
    document.querySelector("img").style.boxShadow =
        "0 5px 18px rgba(75, 0, 130, 0.25)";
}