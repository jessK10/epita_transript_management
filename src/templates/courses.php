// templates/courses.php
<?php
include '../includes/session_check.php';
include '../Database/db.php';

$sql = "SELECT * FROM courses";
$result = $conn->query($sql);
?>

<h1>Courses</h1>
<ul>
    <?php while ($row = $result->fetch_assoc()): ?>
        <li><?php echo $row['course_name']; ?> - <?php echo $row['course_description']; ?></li>
    <?php endwhile; ?>
</ul>
