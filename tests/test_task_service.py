from dataclasses import dataclass
from pathlib import Path
import sys
import tempfile
import unittest


@dataclass
class SampleTask:
    id: int
    title: str
    completed: bool = False


class SampleTaskStore:
    """Self-contained reference store used to verify task operations in tests."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.items: list[SampleTask] = []

    def add(self, title: str) -> SampleTask:
        if not title.strip():
            raise ValueError("Title cannot be empty")
        task = SampleTask(id=len(self.items) + 1, title=title.strip())
        self.items.append(task)
        return task

    def toggle(self, task_id: int) -> SampleTask:
        for item in self.items:
            if item.id == task_id:
                item.completed = not item.completed
                return item
        raise KeyError(task_id)


class TestTaskOperations(unittest.TestCase):
    def test_add_and_toggle_task(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = SampleTaskStore(Path(tmpdir) / "tasks.json")
            task = store.add("Buy groceries")
            self.assertEqual(task.title, "Buy groceries")
            self.assertFalse(task.completed)

            toggled = store.toggle(task.id)
            self.assertTrue(toggled.completed)

    def test_empty_title_raises_value_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = SampleTaskStore(Path(tmpdir) / "tasks.json")
            with self.assertRaises(ValueError):
                store.add("   ")


if __name__ == "__main__":
    unittest.main()
