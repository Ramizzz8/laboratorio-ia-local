# Consultas SQL: JOIN, GROUP BY y subconsultas

SQL es el lenguaje para consultar bases de datos relacionales. La consulta básica es `SELECT columnas FROM tabla WHERE condición ORDER BY columna`. Para combinar tablas relacionadas se usa JOIN. `INNER JOIN` devuelve solo las filas que tienen coincidencia en ambas tablas. `LEFT JOIN` devuelve todas las filas de la tabla de la izquierda aunque no tengan pareja; en ese caso las columnas de la derecha salen como NULL. Es útil, por ejemplo, para listar todos los clientes incluidos los que nunca han hecho un pedido.

Las funciones de agregado resumen muchos registros en uno: `COUNT`, `SUM`, `AVG`, `MIN` y `MAX`. Con `GROUP BY` se calculan por grupos, como el total vendido por cada categoría. Para filtrar sobre el resultado de un agregado no sirve WHERE, hay que usar `HAVING`, por ejemplo `HAVING COUNT(*) > 5`.

Una subconsulta es una consulta dentro de otra: `SELECT nombre FROM productos WHERE precio > (SELECT AVG(precio) FROM productos)`. Las vistas (`CREATE VIEW`) guardan una consulta con nombre para reutilizarla como si fuera una tabla. Los índices aceleran las búsquedas sobre columnas que se filtran a menudo, a cambio de ocupar espacio y ralentizar un poco las inserciones.
