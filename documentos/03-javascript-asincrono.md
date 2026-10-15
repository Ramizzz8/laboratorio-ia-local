# JavaScript asíncrono: promesas, async y await

JavaScript ejecuta el código en un solo hilo, así que las operaciones lentas, como pedir datos a un servidor, no pueden bloquear la página. Para eso existe la programación asíncrona: se lanza la operación y el resultado llega más tarde.

Una promesa (`Promise`) representa un valor que todavía no existe. Puede estar pendiente, cumplida o rechazada. Con `.then()` se indica qué hacer cuando se cumple y con `.catch()` qué hacer si falla. La función `fetch(url)` devuelve una promesa con la respuesta HTTP; después `respuesta.json()` devuelve otra promesa con los datos ya convertidos.

La sintaxis `async` y `await` hace lo mismo pero se lee como código normal. Dentro de una función marcada con `async`, la palabra `await` espera a que la promesa se resuelva. Los errores se gestionan con `try` y `catch`. Por ejemplo: `const respuesta = await fetch('/api/productos'); const productos = await respuesta.json();`.

Un error frecuente es olvidar que `fetch` no lanza error cuando el servidor responde 404 o 500: hay que comprobar `respuesta.ok`. Para lanzar varias peticiones en paralelo y esperar a todas se usa `Promise.all`.
