const MAX_POINTS = 20;
const labels = [];
const actualData = [];
const lrData = [];
const rfData = [];

const memoryChart = new Chart(document.getElementById("memoryChart"), {
    type: "line",
    data: {
        labels,
        datasets: [
            { label: "Actual Memory %", data: actualData, borderColor: "#28a745", tension: 0.3, fill: false },
            { label: "LR Predicted %", data: lrData, borderColor: "#007bff", borderDash: [5,5], tension: 0.3, fill: false },
            { label: "RF Predicted %", data: rfData, borderColor: "#ff6600", borderDash: [5,5], tension: 0.3, fill: false }
        ]
    },
    options: {
        animation: false,
        scales: {
            y: { min: 0, max: 100, title: { display: true, text: "Memory %" } }
        }
    }
});

const accuracyChart = new Chart(document.getElementById("accuracyChart"), {
    type: "bar",
    data: {
        labels: ["Linear Regression", "Random Forest"],
        datasets: [{
            label: "R² Accuracy %",
            data: [0, 0],
            backgroundColor: ["#007bff", "#ff6600"]
        }]
    },
    options: {
        animation: false,
        scales: {
            y: { min: 0, max: 100, title: { display: true, text: "Accuracy %" } }
        }
    }
});

function renderServers(servers, decision) {
    const row = document.getElementById("servers-row");
    row.innerHTML = "";
    servers.forEach(server => {
        const div = document.createElement("div");
        const isActive = decision.includes(server);
        div.className = "server-box " + (isActive ? "active" : "inactive");
        div.textContent = server;
        row.appendChild(div);
    });
}

async function fetchMetrics() {
    try {
        const res = await fetch("http://localhost:5000/metrics");
        const data = await res.json();

        document.getElementById("cpu").textContent = data.cpu;
        document.getElementById("memory").textContent = data.memory;
        document.getElementById("lr_predicted").textContent = data.lr_predicted ?? "--";
        document.getElementById("rf_predicted").textContent = data.rf_predicted ?? "--";
        document.getElementById("decision").textContent = data.decision;

        if (data.servers) renderServers(data.servers, data.decision);

        const time = new Date().toLocaleTimeString();
        labels.push(time);
        actualData.push(data.memory);
        lrData.push(data.lr_predicted);
        rfData.push(data.rf_predicted);

        if (labels.length > MAX_POINTS) {
            labels.shift(); actualData.shift(); lrData.shift(); rfData.shift();
        }

        memoryChart.update();

        if (data.lr_accuracy !== null && data.rf_accuracy !== null) {
            accuracyChart.data.datasets[0].data = [data.lr_accuracy, data.rf_accuracy];
            accuracyChart.update();
        }

    } catch (err) {
        console.error("Failed to fetch metrics:", err);
    }
}

fetchMetrics();
setInterval(fetchMetrics, 5000);
