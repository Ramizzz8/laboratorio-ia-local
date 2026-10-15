# HTTP y APIs REST

HTTP es el protocolo con el que el navegador y el servidor se comunican. El cliente envía una petición con un método, una URL, cabeceras y, a veces, un cuerpo; el servidor contesta con un código de estado, cabeceras y un cuerpo. Los métodos principales son GET para leer, POST para crear, PUT o PATCH para modificar y DELETE para borrar.

Los códigos de estado indican qué ha pasado: los 200 son éxito (200 OK, 201 Created), los 300 redirecciones, los 400 errores del cliente (400 petición incorrecta, 401 no autenticado, 403 prohibido, 404 no encontrado) y los 500 errores del servidor.

Una API REST organiza los datos como recursos con URLs claras: `GET /productos` lista productos, `GET /productos/7` devuelve uno, `POST /productos` crea uno nuevo y `DELETE /productos/7` lo elimina. Los datos suelen viajar en formato JSON. Una API REST no guarda estado entre peticiones: cada petición lleva todo lo necesario, por ejemplo un token de autenticación en la cabecera `Authorization`. CORS es el mecanismo del navegador que decide si una web de un dominio puede llamar a una API de otro dominio.
