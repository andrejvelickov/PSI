// Lazar Stanivukovic 0590/2022
function getCSRFToken() {
    const name = 'csrftoken=';
    const cookies = document.cookie.split(';');
    for (let c of cookies) {
        c = c.trim();
        if (c.startsWith(name)) return c.substring(name.length);
    }
    return '';
}

// Send update to the SAME URL as the page
function updateStatus(id, newStatus) {
    fetch("", { // empty string = current URL
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken(),
            "X-Requested-With": "XMLHttpRequest"
        },
        body: JSON.stringify({ id: id, status: newStatus })
    }).then(response => {
        if (!response.ok) {
            alert("Greška pri ažuriranju statusa.");
        } else {
            // Optional: remove the row if the reservation is no longer active
            if (newStatus !== "U TOKU") {
                document.getElementById("rezervacija-" + id).remove();
            }
        }
    }).catch(err => alert("Greška u mreži: " + err));
}