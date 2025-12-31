"""
This module is the main entry point for the Todo CLI application.

It wires together the dependencies and starts the CLI.
"""
from todo_app.repository.in_memory_repository import InMemoryRepository
from todo_app.presentation.cli import main

def run():
    """
    Initializes dependencies and runs the main CLI application.
    """
    # Initialize the repository (dependency)
    repository = InMemoryRepository()

    # Pass the dependency to the main application/CLI
    main(repo=repository)

if __name__ == "__main__":
    run()
