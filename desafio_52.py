class Libro:
    """
    Clase para representar un libro con atributos privados.
    
    Los atributos privados (__titulo, __autor, __isbn) se acceden y modifican
    únicamente a través de métodos públicos (getters y setters).
    """

    def __init__(self, titulo, autor, isbn):
        """
        Constructor de la clase Libro.
        Inicializa los atributos privados.
        """
        # Atributos privados, indicados por un doble guion bajo.
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn

    # Métodos Getter (para obtener el valor de los atributos)
    def get_titulo(self):
        """Devuelve el título del libro."""
        return self.__titulo

    def get_autor(self):
        """Devuelve el autor del libro."""
        return self.__autor

    def get_isbn(self):
        """Devuelve el ISBN del libro."""
        return self.__isbn

    # Métodos Setter (para modificar el valor de los atributos)
    def set_titulo(self, nuevo_titulo):
        """Establece un nuevo título para el libro."""
        if isinstance(nuevo_titulo, str) and len(nuevo_titulo.strip()) > 0:
            self.__titulo = nuevo_titulo
        else:
            print("Error: El título debe ser una cadena no vacía.")

    def set_autor(self, nuevo_autor):
        """Establece un nuevo autor para el libro."""
        if isinstance(nuevo_autor, str) and len(nuevo_autor.strip()) > 0:
            self.__autor = nuevo_autor
        else:
            print("Error: El autor debe ser una cadena no vacía.")

    def set_isbn(self, nuevo_isbn):
        """Establece un nuevo ISBN para el libro."""
        if isinstance(nuevo_isbn, str) and len(nuevo_isbn.strip()) == 13 and nuevo_isbn.isdigit():
            self.__isbn = nuevo_isbn
        else:
            print("Error: El ISBN debe ser una cadena de 13 dígitos.")

    def __str__(self):
        """Método de representación de cadena para la clase."""
        return f"Libro: '{self.__titulo}' por {self.__autor} (ISBN: {self.__isbn})"

# Ejemplo de uso de la clase Libro
if __name__ == "__main__":
    # 1. Creamos una instancia de la clase Libro
    mi_libro = Libro("Cien años de soledad", "Gabriel García Márquez", "9788490320473")
    print("--- Objeto inicializado ---")
    print(mi_libro)

    # 2. Usamos los métodos getter para obtener los valores
    print("\n--- Obteniendo valores con getters ---")
    print(f"Título: {mi_libro.get_titulo()}")
    print(f"Autor: {mi_libro.get_autor()}")
    print(f"ISBN: {mi_libro.get_isbn()}")

    # 3. Usamos los métodos setter para modificar los valores
    print("\n--- Modificando valores con setters ---")
    mi_libro.set_titulo("Crónica de una muerte anunciada")
    mi_libro.set_autor("Gabriel G. Márquez")
    mi_libro.set_isbn("9788437604925")

    # 4. Verificamos los nuevos valores
    print("\n--- Valores modificados ---")
    print(mi_libro)
    
    # 5. Intentamos establecer un valor no válido para ver la validación
    print("\n--- Intentando establecer valores no válidos ---")
    mi_libro.set_titulo("")
    mi_libro.set_isbn("12345")