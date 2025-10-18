    document.addEventListener("DOMContentLoaded", () => {
        const floor = document.querySelector(".floor");
        const saveBtn = document.querySelector(".save-btn");
        const csrfToken = document.getElementById("csrf-token").value;

        let mode = "prostor";
        let nextTableNumber = 1;

        document.querySelectorAll(".table").forEach(cell => {
            const num = parseInt(cell.textContent.trim());
            if (!isNaN(num) && num >= nextTableNumber) {
                nextTableNumber = num + 1;
            }
        });

        document.querySelectorAll('input[name="rezim"]').forEach(radio => {
            radio.addEventListener("change", e => mode = e.target.value);
        });

        const state = {};
        document.querySelectorAll(".cell").forEach(cell => {
            const x = cell.dataset.x;
            const y = cell.dataset.y;
            state[`${x}_${y}`] = {
                x: parseInt(x),
                y: parseInt(y),
                sto: cell.classList.contains("table"),
                blocked: cell.classList.contains("blocked-cell"),
                broj_stola: cell.classList.contains("table") ? parseInt(cell.textContent.trim()) || null : null
            };
        });

        floor.addEventListener("click", e => {
            const cell = e.target;
            if (!cell.classList.contains("cell")) return;

            const x = cell.dataset.x;
            const y = cell.dataset.y;
            const key = `${x}_${y}`;
            if (!state[key]) {
                state[key] = { x: parseInt(x), y: parseInt(y), sto: false, blocked: false, broj_stola: null };
            }

            if (mode === "prostor") {
                cell.classList.remove("table", "round", "empty-cell");

                if (cell.classList.contains("blocked-cell")) {
                    cell.classList.remove("blocked-cell");
                    state[key].blocked = false;
                } else {
                    cell.classList.add("blocked-cell");
                    state[key].blocked = true;
                    state[key].sto = false;
                    state[key].broj_stola = null;
                    cell.textContent = "";
                }
            } else if (mode === "stolovi") {
                if (cell.classList.contains("table")) {
                    cell.classList.remove("table");
                    state[key].sto = false;
                    state[key].broj_stola = null;
                    cell.textContent = "";
                } else {
                    cell.classList.remove("blocked-cell");
                    cell.classList.add("table", "round");
                    state[key].sto = true;
                    state[key].blocked = false;
                    cell.textContent = nextTableNumber;
                    state[key].broj_stola = nextTableNumber;
                    nextTableNumber++;
                }
            }
        });

        saveBtn.addEventListener("click", async () => {
            try {
                const cells = Object.values(state);
                const response = await fetch(window.location.pathname, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": csrfToken
                    },
                    body: JSON.stringify({ cells })
                });
            } catch (err) {
                console.error(err);
                alert("⚠️ Greška pri komunikaciji sa serverom.");
            }
        });
    });
