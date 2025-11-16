<?php
require_once 'db_connection.php';

$search = $_GET['search'] ?? '';

$query = "SELECT * FROM Students WHERE first_name LIKE ? OR last_name LIKE ? OR email LIKE ?";
$stmt = $conn->prepare($query);
$searchTerm = "%{$search}%";
$stmt->bind_param("sss", $searchTerm, $searchTerm, $searchTerm);
$stmt->execute();
$result = $stmt->get_result();

$students = $result->fetch_all(MYSQLI_ASSOC);

?>

<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Head Content -->
</head>
<body>
    <!-- Population Details Page Content -->
    <div class="populationDetails-main-cont">
        <div class="top-buttons">
            <!-- Search Form -->
        </div>

        <div class="left-cont-data-table" id="pdfContainer">
            <h3 id="tableTitle">Search Results</h3>
            <table id="dataTable">
                <!-- Render Search Results -->
                <?php foreach ($students as $student): ?>
                    <tr>
                        <td><?php echo $student['first_name']; ?></td>
                        <td><?php echo $student['last_name']; ?></td>
                        <td><?php echo $student['email']; ?></td>
                        <!-- Other Columns -->
                    </tr>
                <?php endforeach; ?>
            </table>
        </div>
    </div>
</body>
</html>
