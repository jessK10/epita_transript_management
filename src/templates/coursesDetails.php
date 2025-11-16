<?php
require_once 'db_connection.php';

$search = $_GET['search'] ?? '';

$query = "SELECT * FROM Courses WHERE course_code LIKE ? OR course_name LIKE ?";
$stmt = $conn->prepare($query);
$searchTerm = "%{$search}%";
$stmt->bind_param("ss", $searchTerm, $searchTerm);
$stmt->execute();
$result = $stmt->get_result();

$courses = $result->fetch_all(MYSQLI_ASSOC);

?>

<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Head Content -->
</head>
<body>
    <!-- Courses Details Page Content -->
    <div class="coursesDetails-main-cont">
        <div class="top-buttons">
            <!-- Search Form -->
        </div>

        <div class="left-cont-data-table" id="pdfContainer">
            <h3 id="tableTitle">Search Results</h3>
            <table id="dataTable">
                <!-- Render Search Results -->
                <?php foreach ($courses as $course): ?>
                    <tr>
                        <td><?php echo $course['course_code']; ?></td>
                        <td><?php echo $course['course_name']; ?></td>
                        <!-- Other Columns -->
                    </tr>
                <?php endforeach; ?>
            </table>
        </div>
    </div>
</body>
</html>
