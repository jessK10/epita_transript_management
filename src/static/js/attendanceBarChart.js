document.addEventListener('DOMContentLoaded', function () {
    // Retrieve bar chart data from the data attribute
    let barChartDataElement = document.getElementById('barChartData');
    let rawJSONData = barChartDataElement.getAttribute('data-bar-chart');

    if (rawJSONData) {
        console.log('Raw JSON data:', rawJSONData);

        try {
            // Attempt to parse the JSON data
            let barChartData = JSON.parse(rawJSONData);
            console.log('Parsed JSON data:', barChartData);

            // Extract labels and values from the data
            let labels = barChartData.map(item => item.label);
            let values = barChartData.map(item => item.value);

            // Use the retrieved bar chart data to create the chart
            let barCtx = document.getElementById('barChart').getContext('2d');
            
            new Chart(barCtx, {
                type: 'bar',
                data: {
                    labels: labels,
                    datasets: [{
                        data: values,
                        barThickness: 30,
                        borderRadius: 5,
                        borderColor: '#fff',
                        grouped: true,
                        backgroundColor: [
                            'rgba(75, 192, 192, 0.4)',      // AIs - 2020
                            'rgba(75, 192, 192, 1)',        // AIs - 2021
                            'rgba(54, 162, 235, 0.4)',      // CS - 2020
                            'rgba(54, 162, 235, 1)',        // CS - 2021
                            'rgba(255, 99, 132, 0.4)',      // DSA - 2020
                            'rgba(255, 99, 132, 1)',        // DSA - 2021
                            'rgba(255, 206, 86, 0.4)',      // ISM - 2020
                            'rgba(255, 206, 86, 1)',        // ISM - 2021
                            'rgba(153, 102, 255, 0.4)',     // SE - 2020
                            'rgba(153, 102, 255, 1)'        // SE - 2021
                        ],
                    }],
                },
                options: {
                    scales: {
                        x: {
                            grid: { color: 'rgba(255, 255, 255, 0.1)' },
                            ticks: { color: 'white' },
                        },
                        y: {
                            grid: { color: 'rgba(255, 255, 255, 0.1)' },
                            ticks: { color: 'white' },
                        },
                    },
                    plugins: {
                        datalabels: {
                            formatter: (value, context) => {
                                return value.toFixed(1) + '%';
                            },
                            color: 'black',
                            anchor: 'end',
                            align: 'start',
                        },
                        legend: { display: false },
                    },
                },
            });
        } catch (error) {
            console.error('Error parsing JSON data:', error);
        }
    } else {
        console.error('Data-bar-chart attribute is not set or is null.');
    }
});