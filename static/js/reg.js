document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("registrationForm");

    const button = document.getElementById("registerBtn");

    form.addEventListener("submit", function (event) {

        const fullname = document.querySelector(
            "input[name='fullname']"
        ).value.trim();

        const city = document.querySelector(
            "input[name='city']"
        ).value.trim();

        if (fullname === "" || city === "") {

            event.preventDefault();

            alert("Please fill all required fields.");

            return;
        }

        button.innerText = "Submitting...";

    });

});