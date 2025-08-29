Buatlah sebuah fungsi bernama "minimal" dengan ketentuan berikut.
- Menerima dua buah argumen berupa number, yaitu a dan b.
- Mengembalikan nilai terkecil antara a atau b.
- Bila nilai keduanya sama, kembalikan dengan nilai a.

def minimal(a: float, b: float) -> float:
    """Mengembalikan nilai terkecil antara a dan b.
    
    Jika nilainya sama, fungsi mengembalikan nilai a.
    
    Args:
        a (float): Angka pertama.
        b (float): Angka kedua.
        
    Returns:
        float: Nilai terkecil antara a dan b, atau a jika keduanya sama.
    """
    return a if a <= b else b

print(minimal(5, 10))
print(minimal(3, 3))
print(minimal(7, 2))   




# Kusi Object-Oriented Progamming (OOP)
class Animal:
    def __init__(self,name, age, species):
        """

        Class Animal
        :param name: string, nama hewan
        :param age: int, umur hewan
        :param species: string, spesies hewan
        """
        self.name = name
        self.age = age
        self.species = species
class Cat(Animal):
    def deskripsi( self):
        """
        Method mendapatkan deskripsi kucing
        :return: string deskripsi kucing
        """
        return f"{self.name} adalah kucing berjenis {self.species} yang sudah berumur {self.age} tahun"
    def suara(self):
        """
        Mendapatkan suara kucing
        :return: string "meow!"
        """
        return "meow!"
myCat = Cat(name = "Neko", age=3, species="Persian")