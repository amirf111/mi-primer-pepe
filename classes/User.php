<?php
/**
 * Clase User - Maneja todas las operaciones relacionadas con usuarios
 */

class User {
    private $db;
    private $conn;

    public function __construct() {
        $this->db = Database::getInstance();
        $this->conn = $this->db->getConnection();
    }

    /**
     * Registra un nuevo usuario
     *
     * @param string $username Nombre de usuario
     * @param string $email Email del usuario
     * @param string $password Contraseña (será hasheada)
     * @return array Resultado de la operación
     */
    public function register($username, $email, $password) {
        try {
            // Validar longitud de contraseña
            if (strlen($password) < PASSWORD_MIN_LENGTH) {
                return [
                    'success' => false,
                    'message' => 'La contraseña debe tener al menos ' . PASSWORD_MIN_LENGTH . ' caracteres'
                ];
            }

            // Validar formato de email
            if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
                return [
                    'success' => false,
                    'message' => 'El formato del email no es válido'
                ];
            }

            // Verificar si el usuario ya existe
            if ($this->userExists($username, $email)) {
                return [
                    'success' => false,
                    'message' => 'El nombre de usuario o email ya está registrado'
                ];
            }

            // Hashear la contraseña
            $hashedPassword = password_hash($password, PASSWORD_DEFAULT);

            // Insertar usuario
            $sql = "INSERT INTO users (username, email, password) VALUES (:username, :email, :password)";
            $stmt = $this->conn->prepare($sql);
            $stmt->bindParam(':username', $username);
            $stmt->bindParam(':email', $email);
            $stmt->bindParam(':password', $hashedPassword);

            if ($stmt->execute()) {
                return [
                    'success' => true,
                    'message' => 'Usuario registrado exitosamente',
                    'user_id' => $this->conn->lastInsertId()
                ];
            } else {
                return [
                    'success' => false,
                    'message' => 'Error al registrar el usuario'
                ];
            }
        } catch (PDOException $e) {
            return [
                'success' => false,
                'message' => 'Error en la base de datos: ' . $e->getMessage()
            ];
        }
    }

    /**
     * Autentica un usuario
     *
     * @param string $username Nombre de usuario o email
     * @param string $password Contraseña
     * @return array Resultado de la operación
     */
    public function login($username, $password) {
        try {
            // Buscar usuario por username o email
            $sql = "SELECT * FROM users WHERE username = :username OR email = :username";
            $stmt = $this->conn->prepare($sql);
            $stmt->bindParam(':username', $username);
            $stmt->execute();

            $user = $stmt->fetch();

            if ($user && password_verify($password, $user['password'])) {
                // Verificar si el usuario está activo
                if ($user['is_active'] == 0) {
                    return [
                        'success' => false,
                        'message' => 'Tu cuenta ha sido desactivada'
                    ];
                }

                // Actualizar último login
                $this->updateLastLogin($user['id']);

                // Iniciar sesión
                $_SESSION['user_id'] = $user['id'];
                $_SESSION['username'] = $user['username'];
                $_SESSION['email'] = $user['email'];
                $_SESSION['login_time'] = time();

                return [
                    'success' => true,
                    'message' => 'Login exitoso',
                    'user' => [
                        'id' => $user['id'],
                        'username' => $user['username'],
                        'email' => $user['email']
                    ]
                ];
            } else {
                return [
                    'success' => false,
                    'message' => 'Usuario o contraseña incorrectos'
                ];
            }
        } catch (PDOException $e) {
            return [
                'success' => false,
                'message' => 'Error en la base de datos: ' . $e->getMessage()
            ];
        }
    }

    /**
     * Cierra la sesión del usuario
     */
    public function logout() {
        session_unset();
        session_destroy();
    }

    /**
     * Verifica si un usuario está logueado
     *
     * @return bool
     */
    public function isLoggedIn() {
        return isset($_SESSION['user_id']) && isset($_SESSION['login_time'])
            && (time() - $_SESSION['login_time']) < SESSION_LIFETIME;
    }

    /**
     * Verifica si un usuario o email ya existe
     *
     * @param string $username
     * @param string $email
     * @return bool
     */
    private function userExists($username, $email) {
        $sql = "SELECT id FROM users WHERE username = :username OR email = :email";
        $stmt = $this->conn->prepare($sql);
        $stmt->bindParam(':username', $username);
        $stmt->bindParam(':email', $email);
        $stmt->execute();
        return $stmt->rowCount() > 0;
    }

    /**
     * Actualiza la fecha del último login
     *
     * @param int $userId
     */
    private function updateLastLogin($userId) {
        $sql = "UPDATE users SET last_login = NOW() WHERE id = :user_id";
        $stmt = $this->conn->prepare($sql);
        $stmt->bindParam(':user_id', $userId);
        $stmt->execute();
    }

    /**
     * Obtiene información del usuario actual
     *
     * @return array|null
     */
    public function getCurrentUser() {
        if (!$this->isLoggedIn()) {
            return null;
        }

        $sql = "SELECT id, username, email, created_at, last_login FROM users WHERE id = :user_id";
        $stmt = $this->conn->prepare($sql);
        $stmt->bindParam(':user_id', $_SESSION['user_id']);
        $stmt->execute();
        return $stmt->fetch();
    }
}
