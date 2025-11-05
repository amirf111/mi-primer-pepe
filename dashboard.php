<?php
require_once 'config/config.php';
require_once 'classes/Database.php';
require_once 'classes/User.php';

$user = new User();

// Verificar si está logueado
if (!$user->isLoggedIn()) {
    header('Location: login.php');
    exit();
}

// Obtener información del usuario
$currentUser = $user->getCurrentUser();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard - <?php echo SITE_NAME; ?></title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <div class="dashboard">
        <nav class="navbar">
            <div class="navbar-content">
                <h2><?php echo SITE_NAME; ?></h2>
                <div class="navbar-user">
                    <span>Hola, <?php echo htmlspecialchars($currentUser['username']); ?></span>
                    <a href="logout.php" class="btn btn-secondary">Cerrar Sesión</a>
                </div>
            </div>
        </nav>

        <div class="container">
            <div class="dashboard-content">
                <h1>Panel de Control</h1>

                <div class="card">
                    <h2>Información de tu cuenta</h2>
                    <table class="info-table">
                        <tr>
                            <th>Usuario:</th>
                            <td><?php echo htmlspecialchars($currentUser['username']); ?></td>
                        </tr>
                        <tr>
                            <th>Email:</th>
                            <td><?php echo htmlspecialchars($currentUser['email']); ?></td>
                        </tr>
                        <tr>
                            <th>Miembro desde:</th>
                            <td><?php echo date('d/m/Y H:i', strtotime($currentUser['created_at'])); ?></td>
                        </tr>
                        <tr>
                            <th>Último acceso:</th>
                            <td>
                                <?php
                                    if ($currentUser['last_login']) {
                                        echo date('d/m/Y H:i', strtotime($currentUser['last_login']));
                                    } else {
                                        echo 'Primera vez';
                                    }
                                ?>
                            </td>
                        </tr>
                    </table>
                </div>

                <div class="card">
                    <h2>Bienvenido al Sistema</h2>
                    <p>Has iniciado sesión exitosamente. Esta es un área protegida que solo pueden ver los usuarios autenticados.</p>

                    <h3>Características del sistema:</h3>
                    <ul>
                        <li>Autenticación segura con contraseñas hasheadas (bcrypt)</li>
                        <li>Conexión a base de datos usando PDO</li>
                        <li>Protección contra inyección SQL mediante prepared statements</li>
                        <li>Validación de formularios</li>
                        <li>Gestión de sesiones</li>
                        <li>Arquitectura orientada a objetos</li>
                    </ul>
                </div>

                <div class="text-center">
                    <a href="index.html" class="btn btn-primary">Ir al Inicio</a>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
