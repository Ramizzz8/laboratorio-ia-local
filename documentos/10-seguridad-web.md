# Seguridad en aplicaciones web

La inyección SQL ocurre cuando el texto que escribe el usuario se concatena directamente en una consulta. Un atacante puede escribir algo como `' OR '1'='1` para saltarse un login o incluso borrar tablas. La solución es usar siempre consultas preparadas con parámetros, como PDO en PHP o los marcadores `%s` en Python, para que la base de datos trate los datos como datos y nunca como código.

El XSS (cross-site scripting) consiste en conseguir que una página muestre código JavaScript introducido por un atacante, por ejemplo en un comentario. Se evita escapando toda salida con funciones como `htmlspecialchars` en PHP; los motores de plantillas modernos lo hacen por defecto.

El CSRF engaña al navegador de un usuario autenticado para que envíe un formulario sin que lo sepa. Se previene con un token aleatorio en cada formulario que el servidor comprueba. Las contraseñas nunca se guardan en texto plano: se almacena un hash lento y con sal, como bcrypt mediante `password_hash`. Otras buenas prácticas son usar HTTPS, regenerar el identificador de sesión al iniciar sesión, validar los archivos subidos por su contenido real y dar a cada usuario de la base de datos solo los permisos que necesita.
