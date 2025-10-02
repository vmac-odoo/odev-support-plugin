from typing_extensions import Self

from odev.plugins.odev_support_plugin.api.dtos.Task import Task
from odev.plugins.odev_support_plugin.api.services.service_abstract import Service


class TaskService(Service[Task]):
    model_name = "project.task"
    model_class = Task
    fields: List[str] = ["id", "name"]