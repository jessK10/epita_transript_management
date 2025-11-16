// Function to convert the table of Student PopulationDetails

document.getElementById('exportPdfButton').addEventListener('click', function() {
    exportTableToPdf();
});

function exportTableToPdf() {
    let element = document.getElementById('pdfContainer');
    let opt = {
        margin: 10,
        filename: 'Details.pdf',
        image: { type: 'jpeg', quality: 1 },
        html2canvas: { scale: 1 },
        jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
    };
    html2pdf().from(element).set(opt).save();
}