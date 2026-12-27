"""Write the one-line pancake recipe for make.fun."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")

RECIPE = "Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar, 1/2 tsp salt, 300ml milk and 1 egg; rest 10 min, fry on medium until bubbles pop, flip once, and fold in whipped egg white for height."


def encode_entry(recipe: str) -> bytes:
    """Encode one nonempty line with a single trailing LF."""
    if recipe.splitlines() != [recipe]:
        raise ValueError("The recipe must be one nonempty line without a line break.")

    return recipe.encode("utf-8") + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create the destination directory and overwrite any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Produce the fixed entry without reading stdin or printing it."""
    content = encode_entry(RECIPE)
    write_entry(ENTRY_PATH, content)


if __name__ == "__main__":
    main()
