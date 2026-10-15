# Aplicaciones web con Flask

Flask es un microframework de Python para crear aplicaciones web. Una aplicación mínima crea un objeto `Flask` y define rutas con el decorador `@app.route`. Cada ruta es una función que devuelve la respuesta: texto, HTML o JSON. Con `methods=['POST']` una ruta acepta envíos de formularios o peticiones con datos.

Las plantillas se escriben con Jinja2 y se guardan en la carpeta `templates`. La función `render_template('pagina.html', productos=lista)` rellena la plantilla con los datos. Dentro de la plantilla, las dobles llaves imprimen un valor ya escapado contra ataques XSS y los bloques `for` recorren listas. Con la herencia de plantillas (`extends 'base.html'`) se reutilizan la cabecera y el pie en todas las páginas.

Los datos de la petición están en el objeto `request`: `request.form` para formularios, `request.args` para parámetros de la URL y `request.get_json()` para JSON. Para crear una API se devuelve `jsonify(datos)`. Los archivos estáticos como CSS, JavaScript o imágenes van en la carpeta `static`. En desarrollo se arranca con `app.run(debug=True)`, que recarga el servidor al guardar cambios; en producción se usa un servidor como Gunicorn detrás de Nginx.
