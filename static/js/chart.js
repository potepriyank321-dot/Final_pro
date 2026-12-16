
let myChart = null;

function generateChart() {

    let type = document.getElementById("chartType").value;

    let chartUrl = document.querySelector(".main-container")
        .dataset.chartUrl;

    fetch(chartUrl)

    .then(response => {

        if (!response.ok) {
            throw new Error("Unable to fetch data");
        }

        return response.json();

    })

    .then(data => {

        if (myChart) {
            myChart.destroy();
        }

        // Professional Blue Shades

        let chartColors = [
            "#0D47A1",
            "#1565C0",
            "#1976D2",
            "#1E88E5",
            "#2196F3",
            "#42A5F5",
            "#64B5F6",
            "#90CAF9",
            "#BBDEFB"
        ];

        // Dataset Settings

        let dataset = {

            label: "Number of Students",

            data: data.values,

            borderWidth: 2,

            backgroundColor: type === "pie"
                ? chartColors
                : type === "bar"
                ? chartColors
                : "rgba(25, 118, 210, 0.15)",

            borderColor: type === "line"
                ? "#1565C0"
                : chartColors

        };

        // Line Graph Settings

        if (type === "line") {

            dataset.backgroundColor = "rgba(25, 118, 210, 0.15)";

            dataset.borderColor = "#1565C0";

            dataset.pointBackgroundColor = "#1976D2";

            dataset.pointBorderColor = "#ffffff";

            dataset.pointRadius = 5;

            dataset.pointHoverRadius = 8;

            dataset.fill = true;

            dataset.tension = 0.3;

        }

        // Create Chart

        myChart = new Chart(
            document.getElementById("myChart"),
            {
                type: type,

                data: {
                    labels: data.labels,
                    datasets: [dataset]
                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    plugins: {

                        legend: {

                            labels: {
                                color: "#174A7E",

                                font: {
                                    size: 13
                                }
                            }
                        }
                    },

                    scales: type === "pie" ? {} : {

                        x: {
                            ticks: {
                                color: "#456781"
                            },

                            grid: {
                                color: "rgba(21, 101, 192, 0.10)"
                            }
                        },

                        y: {
                            beginAtZero: true,

                            ticks: {
                                color: "#456781"
                            },

                            grid: {
                                color: "rgba(21, 101, 192, 0.10)"
                            }
                        }
                    }
                }
            }
        );

        // Student Table

        let table = document.getElementById("studentData");

        table.innerHTML = "";

        for (let i = 0; i < data.names.length; i++) {

            let row = document.createElement("tr");

            let values = [
                i + 1,
                data.names[i],
                data.emails[i],
                data.contacts[i],
                data.cities[i]
            ];

            values.forEach(value => {

                let cell = document.createElement("td");

                cell.textContent = value ?? "";

                row.appendChild(cell);

            });

            table.appendChild(row);

        }

    })

    .catch(error => {

        console.log(error);

        alert("Student data load nahi hua.");

    });

}

// Automatically Generate Chart

document.addEventListener("DOMContentLoaded", function () {

    generateChart();

});
