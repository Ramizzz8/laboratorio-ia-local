# Diseño de bases de datos y normalización

Antes de crear tablas conviene diseñar el modelo entidad-relación: las entidades (cliente, pedido, producto), sus atributos y cómo se relacionan. Las relaciones pueden ser uno a uno, uno a muchos o muchos a muchos. Una relación muchos a muchos, como pedidos y productos, se resuelve con una tabla intermedia, por ejemplo `lineas_pedido`, que guarda la clave de cada lado y datos propios como la cantidad.

Cada tabla tiene una clave primaria que identifica cada fila de forma única. Las claves ajenas enlazan tablas y garantizan la integridad referencial: no puede existir un pedido de un cliente que no existe. Con `ON DELETE CASCADE` se borran automáticamente las filas dependientes; con `ON DELETE RESTRICT` se impide borrar el padre si tiene hijos.

La normalización elimina redundancias. La primera forma normal exige valores atómicos, sin listas dentro de una celda. La segunda exige que cada atributo dependa de toda la clave primaria y no solo de una parte. La tercera exige que no haya dependencias entre atributos que no son clave: si guardas el código postal y la ciudad, la ciudad depende del código postal y debería ir en otra tabla. Una base de datos normalizada evita incoherencias al actualizar datos.
