# HTML semántico

HTML semántico significa usar cada etiqueta para lo que significa y no solo por cómo se ve. En lugar de llenar la página de `div`, se usan elementos que describen el contenido: `header` para la cabecera, `nav` para la navegación, `main` para el contenido principal, `article` para piezas independientes como una noticia, `section` para agrupar contenido con un tema común, `aside` para información complementaria y `footer` para el pie.

Las ventajas son tres. Primero, la accesibilidad: los lectores de pantalla usan estas etiquetas para que una persona ciega pueda saltar directamente al menú o al contenido. Segundo, el SEO: los buscadores entienden mejor qué parte de la página es importante. Tercero, el mantenimiento: el código se lee mejor y otro desarrollador entiende la estructura de un vistazo.

Los encabezados `h1` a `h6` deben formar una jerarquía lógica, como el índice de un libro, sin saltarse niveles. Lo recomendable es un único `h1` por página. Las imágenes necesitan el atributo `alt` con una descripción; si son decorativas, `alt` debe ir vacío. Los formularios deben asociar cada `label` con su campo mediante el atributo `for`, de modo que al pulsar el texto se active el campo.
