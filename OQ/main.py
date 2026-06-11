from app.database.init_db import init_db
from app.services.memory_service import add_memory, get_all_memories


def main() -> None:
    """Demonstrate storing and retrieving memories."""
    init_db()

    add_memory("First memory for OQ", "demo")
    add_memory("Second memory for OQ", "demo")

    memories = get_all_memories()

    print("Stored memories:")
    for memory in memories:
        print(f"- ID: {memory.id}, Content: {memory.content}, Source: {memory.source}, Timestamp: {memory.timestamp}")


if __name__ == "__main__":
    main()
