# Maquetación con Flexbox y Grid

Flexbox y CSS Grid son los dos sistemas modernos para colocar elementos en CSS. Flexbox trabaja en una sola dimensión: una fila o una columna. Es ideal para barras de navegación, alinear un icono con un texto o repartir botones. Se activa con `display: flex` en el contenedor; `justify-content` reparte los elementos en el eje principal y `align-items` los alinea en el eje cruzado. La propiedad `gap` deja espacio entre elementos sin necesidad de márgenes.

Grid trabaja en dos dimensiones a la vez: filas y columnas. Es perfecto para la estructura general de una página o para galerías de tarjetas. Con `grid-template-columns: repeat(auto-fill, minmax(250px, 1fr))` se consigue una rejilla que se adapta sola al ancho de la pantalla, sin media queries: caben tantas columnas de al menos 250 píxeles como sea posible.

Una regla práctica: si piensas en una línea de cosas, usa Flexbox; si piensas en una cuadrícula, usa Grid. Se combinan sin problema: una página en Grid cuyas tarjetas usan Flexbox por dentro. Para centrar algo vertical y horizontalmente basta con `display: grid; place-items: center;` en el contenedor.
