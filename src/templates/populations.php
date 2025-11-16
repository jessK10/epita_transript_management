// templates/populations.php
<?php
include '../includes/session_check.php';
include '../Database/db.php';

$sql = "SELECT * FROM students";
$result = $conn->query($sql);
?>

<h1>Student Populations</h1>
<ul>
    <?php while ($row = $result->fetch_assoc()): ?>
        <li><?php echo $row['name']; ?> - <?php echo $row['age']; ?> - <?php echo $row['email']; ?></li>
    <?php endwhile; ?>
</ul>
