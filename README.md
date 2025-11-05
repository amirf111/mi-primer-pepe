# Sistema de Login con PDO - Genérico

Sistema completo de autenticación y registro de usuarios utilizando PHP, PDO y MySQL.

## Características

- ✅ Registro de usuarios con validación
- ✅ Sistema de login/logout
- ✅ Autenticación segura con contraseñas hasheadas (bcrypt)
- ✅ Protección contra inyección SQL usando PDO y prepared statements
- ✅ Gestión de sesiones
- ✅ Dashboard protegido
- ✅ Diseño responsive y moderno
- ✅ Arquitectura orientada a objetos
- ✅ Patrón Singleton para conexión a base de datos

## Estructura del Proyecto

```
mi-primer-pepe/
├── classes/
│   ├── Database.php      # Clase para conexión PDO (Singleton)
│   └── User.php          # Clase para gestión de usuarios
├── config/
│   └── config.php        # Configuración de la aplicación
├── css/
│   └── style.css         # Estilos del sistema
├── database.sql          # Script SQL para crear la base de datos
├── index.html            # Página de inicio
├── login.php             # Página de inicio de sesión
├── register.php          # Página de registro
├── logout.php            # Script de cierre de sesión
├── dashboard.php         # Panel de control protegido
└── README.md             # Este archivo
```

## Instalación

### Requisitos

- PHP 7.4 o superior
- MySQL 5.7 o superior / MariaDB
- Servidor web (Apache, Nginx, etc.)
- Extensión PDO de PHP habilitada

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   git clone https://github.com/amirf111/mi-primer-pepe.git
   cd mi-primer-pepe
   ```

2. **Crear la base de datos**

   Ejecutar el archivo `database.sql` en tu servidor MySQL:
   ```bash
   mysql -u root -p < database.sql
   ```

   O importarlo manualmente desde phpMyAdmin o MySQL Workbench.

3. **Configurar la conexión a la base de datos**

   Editar el archivo `config/config.php` con tus credenciales:
   ```php
   define('DB_HOST', 'localhost');
   define('DB_NAME', 'login_system');
   define('DB_USER', 'tu_usuario');
   define('DB_PASS', 'tu_contraseña');
   ```

4. **Configurar el servidor web**

   Apuntar el servidor web al directorio del proyecto.

   Para desarrollo local con PHP:
   ```bash
   php -S localhost:8000
   ```

5. **Acceder al sistema**

   Abrir en el navegador:
   ```
   http://localhost:8000
   ```

## Uso

### Registro de Usuario

1. Acceder a `register.php`
2. Llenar el formulario con:
   - Nombre de usuario (único)
   - Email (único y válido)
   - Contraseña (mínimo 8 caracteres)
   - Confirmación de contraseña
3. Hacer clic en "Registrarse"

### Iniciar Sesión

1. Acceder a `login.php`
2. Ingresar usuario/email y contraseña
3. Hacer clic en "Iniciar Sesión"
4. Serás redirigido al dashboard

### Dashboard

El dashboard es un área protegida que muestra:
- Información del usuario actual
- Fecha de registro
- Último acceso
- Características del sistema

### Cerrar Sesión

Hacer clic en "Cerrar Sesión" en el dashboard o acceder directamente a `logout.php`

## Seguridad

El sistema implementa las siguientes medidas de seguridad:

- **Contraseñas Hasheadas**: Uso de `password_hash()` con bcrypt
- **Prepared Statements**: Protección contra inyección SQL
- **Validación de Email**: Filtro con `FILTER_VALIDATE_EMAIL`
- **Longitud Mínima de Contraseña**: Configurable (default: 8 caracteres)
- **Gestión de Sesiones**: Control de tiempo de sesión
- **Sanitización de Salidas**: Uso de `htmlspecialchars()` para prevenir XSS

## Configuración Avanzada

### Cambiar Tiempo de Sesión

En `config/config.php`:
```php
define('SESSION_LIFETIME', 3600); // en segundos (3600 = 1 hora)
```

### Cambiar Longitud Mínima de Contraseña

En `config/config.php`:
```php
define('PASSWORD_MIN_LENGTH', 8); // caracteres mínimos
```

### Cambiar Zona Horaria

En `config/config.php`:
```php
date_default_timezone_set('America/Mexico_City');
```

## Base de Datos

### Tabla: users

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INT | ID único del usuario (Primary Key) |
| username | VARCHAR(50) | Nombre de usuario único |
| email | VARCHAR(100) | Email único |
| password | VARCHAR(255) | Contraseña hasheada |
| created_at | TIMESTAMP | Fecha de registro |
| updated_at | TIMESTAMP | Última actualización |
| last_login | TIMESTAMP | Último inicio de sesión |
| is_active | TINYINT(1) | Estado de la cuenta (1=activa, 0=inactiva) |

### Tabla: sessions (Opcional)

Para mayor seguridad, el sistema incluye una tabla de sesiones que puede ser utilizada para implementar un sistema más robusto de gestión de sesiones.

## Personalización

### Cambiar Colores

Editar `css/style.css` y modificar los gradientes y colores principales:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Agregar Campos al Registro

1. Modificar la tabla `users` en `database.sql`
2. Actualizar `register.php` para incluir los nuevos campos
3. Modificar `User.php` método `register()` para procesar los nuevos campos

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Soporte

Para reportar bugs o solicitar features, por favor abre un issue en el repositorio de GitHub.

## Autor

Sistema creado como proyecto educativo para demostrar implementación de autenticación con PDO en PHP.
