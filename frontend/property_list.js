async function loadProperties() {
    try {
        const state = document.getElementById('stateFilter').value;
        const authority = document.getElementById('authorityFilter').value;

        let url = "http://127.0.0.1:8000/properties";

        const response = await fetch(url);
        const data = await response.json();

        let filtered = data;

        if (state) {
            filtered = filtered.filter(p => p.state === state);
        }

        if (authority) {
            filtered = filtered.filter(p => p.authority === authority);
        }

        const container = document.getElementById("property-container");
        container.innerHTML = "";

        if (filtered.length === 0) {
            container.innerHTML = "<p>No properties found for selected filters</p>";
            return;
        }

        filtered.forEach(p => {
            const div = document.createElement("div");
            div.className = "property-card";

            div.innerHTML = `
                <h3>${p.title}</h3>
                <p><b>Authority:</b> ${p.authority}</p>
                <p><b>State:</b> ${p.state}</p>
                <p><b>City:</b> ${p.city}</p>
                <p><b>Type:</b> ${p.property_type}</p>
                <p><b>Location:</b> ${p.location}</p>
                <p><b>Details:</b> <a href="${p.details_url}" target="_blank">View More</a></p>
            `;

            container.appendChild(div);
        });

        updateLastUpdatedTime();

    } catch (err) {
        console.error("Error loading properties", err);
    }
}

// Show LAST UPDATED TIME
function updateLastUpdatedTime() {
    const now = new Date();
    const timeString = now.toLocaleString();

    const display = document.getElementById("lastUpdated");
    display.innerHTML = `Last Updated On: <b>${timeString}</b>`;
}

// Auto load when page opens
window.onload = function () {
    loadProperties();
};
