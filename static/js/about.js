// Heading Color Change

let heading = document.querySelector("h1");

heading.addEventListener("mouseover", function() {
    heading.style.color = "#9333ea";
});

heading.addEventListener("mouseout", function() {
    heading.style.color = "#4b0082";
});


// Feature Card Hover Effect

let cards = document.querySelectorAll(".feature-card");

cards.forEach(function(card) {

    card.addEventListener("mouseover", function() {
        card.style.borderColor = "#a78bfa";
    });

    card.addEventListener("mouseout", function() {
        card.style.borderColor = "#e9d5ff";
    });

});