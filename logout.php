<?php
require_once 'config/config.php';
require_once 'classes/Database.php';
require_once 'classes/User.php';

$user = new User();
$user->logout();

// Redirigir a login con mensaje
header('Location: login.php?logged_out=1');
exit();
