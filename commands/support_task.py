from odev.common.commands import Command
from odev.common.connectors.rpc import RpcConnector
from odev.common.databases.remote import RemoteDatabase
from odev.common.logging import logging


logger = logging.getLogger(__name__)


class SupportCommand(Command):

    _name = "support-task"
    _aliases = ["spt"]
    rolling_strategy: Strategy

    def _get_rpc_connection(self, url, database) -> RpcConnector:
        return RpcConnector(RemoteDatabase(url, database))

    def _setup_run_conf(self):
        logger.info("Loading Configuration")
        support_config = self.store.support_config

        odoo_rpc = self._get_rpc_connection(support_config.get("odoo_url"), support_config.get("odoo_database_name"))

    def run(self):
        self._setup_run_conf()