

from services.task.src.TaskService import TaskService


class TestTaskService:
    def test_create_task_with_valid_data_should_return_task_with_valid_id_title_and_description(self):
        # Test creating a new task with valid data
        task_service = TaskService()
        created_task = task_service.create_task(
            title="Test Task", description="This is a test task.")
        assert created_task.id is not None
        assert created_task.title == "Test Task"
        assert created_task.description == "This is a test task."
