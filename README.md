# Instrucciones
¡Ahora tienes la oportunidad de crear un menú de platos típicos de nuestro país! Puedes estructurar tu menú como prefieras.

Primero, vamos a separar nuestra lógica *interactiva* en la función `main()`, de la siguiente manera:

```
def main():
print("¡Hola, estudiantes!")

if __name__=="__main__":
main()
```

Se trata de un patrón común en Python; este código solo se ejecutará cuando alguien inicie el programa. Todo tu código debe estar contenido dentro de una función, ya sea esta función `main()` (donde puedes incluir elementos como instrucciones de entrada de datos) u otra función distinta.

La calificación automática se basará en la funcionalidad de la siguiente función (que debe estar integrada en tu programa):
* `dish_fetch(num)`: Esta función debe existir en tu programa. Debe recibir un número como entrada y generar un diccionario con la información del plato asociado a dicho número.

**Recuerda**: Este proyecto será evaluado de forma automática, ¡y las computadoras son muy literales! 
**Nota:** ¡Utiliza las pruebas! No hay nada de malo en repetirlas hasta que las superes. ¡No es hacer trampa!