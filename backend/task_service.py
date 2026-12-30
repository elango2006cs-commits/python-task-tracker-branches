from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class Task:
    id: int
    title: str
    completed: bool = False


class TaskService:
    """Simple JSON-backed task manager."""

    def __init__(self, storage_path: str | Path = "backend/storage.json") -> None:
        self.storage_path = Path(storage_path)
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.storage_path.exists():
            self._write_tasks([])

    def _read_tasks(self) -> list[Task]:
        raw = json.loads(self.storage_path.read_text(encoding="utf-8"))
        return [Task(**item) for item in raw]

    def _write_tasks(self, tasks: list[Task]) -> None:
        payload = [asdict(task) for task in tasks]
        self.storage_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def list_tasks(self) -> list[Task]:
        return self._read_tasks()

    def add_task(self, title: str) -> Task:
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty.")
        tasks = self._read_tasks()
        next_id = max((t.id for t in tasks), default=0) + 1
        new_task = Task(id=next_id, title=cleaned, completed=False)
        tasks.append(new_task)
        self._write_tasks(tasks)
        return new_task

    def toggle_task(self, task_id: int) -> Task:
        tasks = self._read_tasks()
        for task in tasks:
            if task.id == task_id:
                task.completed = not task.completed
                self._write_tasks(tasks)
                return task
        raise KeyError(f"Task {task_id} not found.")

    def delete_task(self, task_id: int) -> None:
        tasks = self._read_tasks()
        updated = [t for t in tasks if t.id != task_id]
        if len(updated) == len(tasks):
            raise KeyError(f"Task {task_id} not found.")
        self._write_tasks(updated)
