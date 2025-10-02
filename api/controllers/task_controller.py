from odev.common.connectors.rpc import RpcConnector
from odev.plugins.odev_support_plugin.api.services.task_service import TaskService
from odev.plugins.odev_support_plugin.utils.osv import AND, OR


class TaskController:
    
    def __init__(self, rpc_connector: RpcConnector):
        self.rpc_connector = rpc_connector
    
    def get_all_tasks(self, domain):
        task_service = TaskService(self.rpc_connector)
        data = (
            task_service
            .expand_domain(domain, AND)
            .with_limit(80)
            .search_read()
        )
        print(data)