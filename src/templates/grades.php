// templates/grades.php
<?php
include '../includes/session_check.php';
include '../Database/db.php';

$sql = "SELECT students.name AS student_name, courses.course_name, grades.grade
        FROM grades
        JOIN students ON grades.student_id = students.id
        JOIN courses ON grades.course_id = courses.id";
$result = $conn->query($sql);
?>

<h1>Grades</h1>
<ul>
    <?php while ($row = $result->fetch_assoc()): ?>
        <li><?php echo $row['student_name']; ?> - <?php echo $row['course_name']; ?> - <?php echo $row['grade']; ?></li>
    <?php endwhile; ?>
</ul>
