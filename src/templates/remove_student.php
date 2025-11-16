<?php
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $student_email = $_POST["email"];
    
    // Here you would typically remove the student from the database
    // For demonstration, we'll just return a success message
    
    $response = array("success" => true, "message" => "Student removed successfully");
    echo json_encode($response);
} else {
    $response = array("success" => false, "message" => "Invalid request method");
    echo json_encode($response);
}
?>