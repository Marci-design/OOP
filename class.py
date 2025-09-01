class Superhero:
    def __init__(self, name, secret_identity, superpower):
        self.name = name
        self.secret_identity = secret_identity
        self.superpower = superpower

    def display_info(self):
        print(f"Hero Name: {self.name}")
        print(f"Secret Identity: {self.secret_identity}")
        print(f"Superpower: {self.superpower}")

 # Creating a  superhero
captain_power = Superhero("Captain Power", "Steve Strong", "Super Strength")
captain_power.display_info()
print("-" * 20)
