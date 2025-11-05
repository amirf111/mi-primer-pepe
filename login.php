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

// Mensaje de registro exitoso
if (isset($_GET['registered']) && $_GET['registered'] == 1) {
    $success = 'Registro exitoso. Por favor, inicia sesión.';
}

// Mensaje de logout
if (isset($_GET['logged_out']) && $_GET['logged_out'] == 1) {
    $success = 'Has cerrado sesión exitosamente.';
}

// Procesar el formulario
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $username = trim($_POST['username'] ?? '');
    $password = $_POST['password'] ?? '';

    if (empty($username) || empty($password)) {
        $error = 'Por favor, ingresa tu usuario y contraseña';
    } else {
        $result = $user->login($username, $password);
        if ($result['success']) {
            header('Location: dashboard.php');
            exit();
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
    <title>Iniciar Sesión - <?php echo SITE_NAME; ?></title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <div class="container">
        <div class="form-wrapper">
            <h1>Iniciar Sesión</h1>

            <?php if ($error): ?>
                <div class="alert alert-error">
                    <?php echo htmlspecialchars($error); ?>
                </div>
            <?php endif; ?>

            <?php if ($success): ?>
                <div class="alert alert-success">
                    <?php echo htmlspecialchars($success); ?>
                </div>
            <?php endif; ?>

            <form method="POST" action="" class="form">
                <div class="form-group">
                    <label for="username">Usuario o Email:</label>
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
                    <label for="password">Contraseña:</label>
                    <input
                        type="password"
                        id="password"
                        name="password"
                        required
                        autocomplete="current-password"
                    >
                </div>

                <button type="submit" class="btn btn-primary">Iniciar Sesión</button>
            </form>

            <p class="text-center">
                ¿No tienes una cuenta? <a href="register.php">Regístrate aquí</a>
            </p>

            <p class="text-center">
                <a href="index.html">Volver al inicio</a>
            </p>
        </div>
    </div>
</body>
</html>
