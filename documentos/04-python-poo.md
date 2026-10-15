# Programación orientada a objetos en Python

La programación orientada a objetos organiza el código en clases y objetos. Una clase es un molde que define atributos (datos) y métodos (comportamiento). Un objeto es una instancia concreta de esa clase. En Python, el método `__init__` es el constructor: se ejecuta al crear el objeto y recibe `self`, que es la referencia al propio objeto.

La herencia permite crear una clase a partir de otra. Si `Perro` hereda de `Animal`, obtiene todos sus atributos y métodos y puede añadir los suyos o sobrescribirlos. Con `super().__init__()` se llama al constructor de la clase padre. El polimorfismo consiste en que objetos de clases distintas respondan al mismo método de forma diferente: `perro.hablar()` devuelve un ladrido y `gato.hablar()` un maullido.

La encapsulación protege los datos internos. Por convención, un atributo que empieza por guion bajo, como `_saldo`, no debería usarse desde fuera de la clase. Con el decorador `@property` se crean atributos calculados o con validación. Las clases abstractas, del módulo `abc`, definen métodos que las subclases están obligadas a implementar. La composición, que un objeto contenga a otros, suele ser más flexible que encadenar muchas herencias.
