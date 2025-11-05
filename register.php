<?php
require_once 'config/config.php';
require_once 'classes/Database.php';
require_once 'classes/User.php';

$user = new User();
$error = '';
$success = '';

// Redirigir si ya está logueado
if ($user->isLoggedIn()) {
    header('Location: dashboard.php');
    exit();
}

// Procesar el formulario
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $username = trim($_POST['username'] ?? '');
    $email = trim($_POST['email'] ?? '');
    $password = $_POST['password'] ?? '';
    $confirmPassword = $_POST['confirm_password'] ?? '';

    // Validaciones
    if (empty($username) || empty($email) || empty($password) || empty($confirmPassword)) {
        $error = 'Todos los campos son obligatorios';
    } elseif ($password !== $confirmPassword) {
        $error = 'Las contraseñas no coinciden';
    } else {
        $result = $user->register($username, $email, $password);
        if ($result['success']) {
            $success = $result['message'];
            // Opcional: Auto-login después del registro
            // header('Location: login.php?registered=1');
        } else {
            $error = $result['message'];
        }
    }
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Registro - <?php echo SITE_NAME; ?></title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <div class="container">
        <div class="form-wrapper">
            <h1>Registro de Usuario</h1>

            <?php if ($error): ?>
                <div class="alert alert-error">
                    <?php echo htmlspecialchars($error); ?>
                </div>
            <?php endif; ?>

            <?php if ($success): ?>
                <div class="alert alert-success">
                    <?php echo htmlspecialchars($success); ?>
                    <p><a href="login.php">Ir a iniciar sesión</a></p>
                </div>
            <?php else: ?>
                <form method="POST" action="" class="form">
                    <div class="form-group">
                        <label for="username">Nombre de usuario:</label>
                        <input
                            type="text"
                            id="username"
                            name="username"
                            required
                            value="<?php echo htmlspecialchars($_POST['username'] ?? ''); ?>"
                            autocomplete="username"
                        >
                    </div>

                    <div class="form-group">
                        <label for="email">Email:</label>
                        <input
                            type="email"
                            id="email"
                            name="email"
                            required
                            value="<?php echo htmlspecialchars($_POST['email'] ?? ''); ?>"
                            autocomplete="email"
                        >
                    </div>

                    <div class="form-group">
                        <label for="password">Contraseña:</label>
                        <input
                            type="password"
                            id="password"
                            name="password"
                            required
                            autocomplete="new-password"
                        >
                        <small>Mínimo <?php echo PASSWORD_MIN_LENGTH; ?> caracteres</small>
                    </div>

                    <div class="form-group">
                        <label for="confirm_password">Confirmar contraseña:</label>
                        <input
                            type="password"
                            id="confirm_password"
                            name="confirm_password"
                            required
                            autocomplete="new-password"
                        >
                    </div>

                    <button type="submit" class="btn btn-primary">Registrarse</button>
                </form>

                <p class="text-center">
                    ¿Ya tienes una cuenta? <a href="login.php">Inicia sesión aquí</a>
                </p>
            <?php endif; ?>

            <p class="text-center">
                <a href="index.html">Volver al inicio</a>
            </p>
        </div>
    </div>
</body>
</html>
