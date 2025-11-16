document.addEventListener('DOMContentLoaded', function() {
    // Function to sort the table
    window.sortTable = function(tableID, columnIndex) {
        const table = document.getElementById(tableID);
        let switching = true;
        let direction = "ascending"; 
        let switchCount = 0;

        while (switching) {
            switching = false;
            const rows = table.rows;
            for (let i = 1; i < rows.length - 1; i++) {
                let shouldSwitch = false;
                const x = rows[i].getElementsByTagName("TD")[columnIndex];
                const y = rows[i + 1].getElementsByTagName("TD")[columnIndex];

                if (direction === "ascending") {
                    if (x.innerHTML.toLowerCase() > y.innerHTML.toLowerCase()) {
                        shouldSwitch = true;
                        break;
                    }
                } else if (direction === "descending") {
                    if (x.innerHTML.toLowerCase() < y.innerHTML.toLowerCase()) {
                        shouldSwitch = true;
                        break;
                    }
                }
            }
            if (shouldSwitch) {
                rows[i].parentNode.insertBefore(rows[i + 1], rows[i]);
                switching = true;
                switchCount++;
            } else {
                if (switchCount === 0 && direction === "ascending") {
                    direction = "descending";
                    switching = true;
                }
            }
        }
    };

    // Function to filter the table
    window.filterTable = function(inputID, tableID) {
        const input = document.getElementById(inputID);
        const filter = input.value.toUpperCase();
        const table = document.getElementById(tableID);
        const tr = table.getElementsByTagName("tr");

        for (let i = 1; i < tr.length; i++) {
            let td = tr[i].getElementsByTagName("td")[0];
            if (td) {
                let txtValue = td.textContent || td.innerText;
                if (txtValue.toUpperCase().indexOf(filter) > -1) {
                    tr[i].style.display = "";
                } else {
                    tr[i].style.display = "none";
                }
            }
        }
    };
});
