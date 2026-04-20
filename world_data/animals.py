from .utils import random_item, search_items, starts_with

animals = [
    "Aardvark", "Albatross", "Alligator", "Alpaca", "Ant", "Anteater", "Antelope", "Ape",
    "Armadillo", "Baboon", "Badger", "Barracuda", "Bat", "Bear", "Beaver", "Bee", "Bison",
    "Boar", "Buffalo", "Butterfly", "Camel", "Capybara", "Caribou", "Cassowary", "Cat",
    "Caterpillar", "Cattle", "Cheetah", "Chicken", "Chimpanzee", "Chinchilla", "Cobra", "Cockroach",
    "Cougar", "Cow", "Coyote", "Crab", "Crocodile", "Crow", "Deer", "Dingo", "Dog", "Dolphin",
    "Donkey", "Dove", "Dragonfly", "Duck", "Eagle", "Echidna", "Eel", "Elephant", "Elk",
    "Falcon", "Ferret", "Finch", "Flamingo", "Fly", "Fox", "Frog", "Gazelle", "Gecko",
    "Gerbil", "Giraffe", "Goat", "Goose", "Gorilla", "Grasshopper", "Hamster", "Hare", "Hawk",
    "Hedgehog", "Hippopotamus", "Horse", "Hyena", "Iguana", "Jackal", "Jaguar", "Jellyfish",
    "Kangaroo", "Koala", "Komodo Dragon", "Lemur", "Leopard", "Lion", "Lizard", "Llama",
    "Lobster", "Lynx", "Macaw", "Magpie", "Manatee", "Meerkat", "Mink", "Mole", "Monkey",
    "Moose", "Mosquito", "Mouse", "Mule", "Octopus", "Opossum", "Orangutan", "Ostrich", "Otter",
    "Owl", "Ox", "Panda", "Panther", "Parrot", "Peacock", "Pelican", "Penguin", "Pig",
    "Pigeon", "Polar Bear", "Pony", "Porcupine", "Porpoise", "Possum", "Puma", "Quail",
    "Rabbit", "Raccoon", "Ram", "Rat", "Raven", "Reindeer", "Rhinoceros", "Salamander",
    "Scorpion", "Sea Lion", "Seal", "Shark", "Sheep", "Skunk", "Sloth", "Snail", "Snake",
    "Sparrow", "Spider", "Squirrel", "Swan", "Tiger", "Toad", "Turkey", "Turtle", "Vulture",
    "Walrus", "Wasp", "Weasel", "Whale", "Wolf", "Wombat", "Woodpecker", "Yak", "Zebra"
]


def get_animals() -> list[str]:
    return animals.copy()


def random_animal() -> str:
    return random_item(animals)


def search_animals(keyword: str) -> list[str]:
    return search_items(animals, keyword)


def animals_starting_with(letter: str) -> list[str]:
    return starts_with(animals, letter)