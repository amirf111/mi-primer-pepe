<?php
/**
 * Archivo de configuración para conexión a base de datos
 *
 * IMPORTANTE: Edita estos valores según tu configuración de servidor
 */

// Configuración de la base de datos
define('DB_HOST', 'localhost');
define('DB_NAME', 'login_system');
define('DB_USER', 'root');
define('DB_PASS', '');
define('DB_CHARSET', 'utf8mb4');

// Configuración de la aplicación
define('SITE_URL', 'http://localhost');
define('SITE_NAME', 'Sistema de Login');

// Configuración de seguridad
define('SESSION_LIFETIME', 3600); // 1 hora en segundos
define('PASSWORD_MIN_LENGTH', 8);

// Configuración de zona horaria
date_default_timezone_set('America/Mexico_City');

// Iniciar sesión si no está iniciada
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}
