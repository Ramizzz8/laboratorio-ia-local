# Control de versiones con Git

Git guarda el historial de un proyecto como una serie de instantáneas llamadas commits. El flujo básico es: modificar archivos, añadirlos al área de preparación con `git add` y guardarlos con `git commit -m "mensaje"`. Un buen mensaje de commit explica qué cambia y por qué, en una línea corta.

Las ramas permiten trabajar en una funcionalidad sin tocar el código estable. `git switch -c nueva-funcion` crea una rama y se cambia a ella. Cuando el trabajo está listo, se integra en la rama principal con `git merge`. Si dos ramas modificaron las mismas líneas aparece un conflicto: Git marca las zonas en el archivo y hay que decidir qué versión queda.

GitHub aloja repositorios remotos. `git push` sube los commits y `git pull` descarga los cambios de los demás. En equipo se trabaja con pull requests: se propone una rama, los compañeros revisan el código y, si todo está bien, se fusiona. El archivo `.gitignore` indica qué no debe subirse nunca, como dependencias, archivos de configuración local o contraseñas. Si te equivocas, `git restore` descarta cambios sin guardar y `git revert` deshace un commit creando uno nuevo.
