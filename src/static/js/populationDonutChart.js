document.addEventListener('DOMContentLoaded', function () {
    // Retrieve pie chart data from the data attribute
    let donutChartDataElement = document.getElementById('donutChartData');
    let rawJSONData = donutChartDataElement.getAttribute('data-donut-chart');

    if (rawJSONData) {
        try {
            // Attempt to parse the JSON data
            let donutChartData = JSON.parse(rawJSONData);
            console.log('Parsed JSON data:', donutChartData);

            // Use the retrieved pie chart data to create the chart
            let pieCtx = document.getElementById('donutChart').getContext('2d');
            new Chart(pieCtx, {
                type: 'doughnut',
                data: {
                    labels: donutChartData.map(item => item.label),
                    datasets: [{
                        data: donutChartData.map(item => item.value),
                        borderWidth: 1,
                        borderJoinStyle: 'round',
                        borderRadius: 8,
                        spacing: 5,
                        offset: 3,
                        backgroundColor: [
                            'rgba(255, 99, 132, 0.7)',
                            'rgba(54, 162, 235, 0.7)',
                            'rgba(255, 206, 86, 0.7)',
                            'rgba(75, 192, 192, 0.7)',
                            'rgba(153, 102, 255, 0.7)',
                            'rgba(255, 159, 64, 0.7)'
                        ],
                    }],
                },
                options: {
                    responsive: true,                // make the chart resizable
                    plugins: {
                        datalabels: {
                            formatter: (value, context) => {
                                return value;       // Displaying value as the label
                            },
                            color: 'white',         // Label color
                            anchor: 'end',          // Label Position
                            align: 'start',         // Label alignment
                        },
                        legend: {
                            display: true,          // show legends
                            position: 'right',      // legend bar position  
                            align: 'bottom',        // legend bar alignment
                            labels:{                // legend label config
                                boxWidth: 15,       // label color box width
                                color: '#fff'       // label text color
                            }
                        }
                    },
                },
            });
        } catch (error) {
            console.error('Error parsing JSON data:', error);
        }
    } else {
        console.error('Data-pie-chart attribute is not set or is null.');
    }
});
