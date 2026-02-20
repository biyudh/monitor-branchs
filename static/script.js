function loadStatus(bank) {
    fetch(`/api/status/${bank}`)
        .then(r => r.json())
        .then(data => {
            let tbody = document.querySelector("#branchTable tbody");
            tbody.innerHTML = "";

            data.forEach(row => {
                let tr = document.createElement("tr");
                tr.innerHTML = `
                    <td>${row.branch}</td>
                    <td>${row.ip}</td>
                    <td class="${row.status}">${row.status}</td>
                    <td>${row.latency || "-"}</td>
                    <td>${row.last_down || "-"}</td>
                `;
                tbody.appendChild(tr);
            });
        })
        .catch(err => console.error('Error loading status:', err));
}
