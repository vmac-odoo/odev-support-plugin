from typing import (
    Any,
    Callable,
    Generic,
    List,
    Optional,
    Type,
    TypeVar,
    Union
)

from typing_extensions import Self

from odev.common.connectors.rpc import Model, RpcConnector

from odev.plugins.odev_support_plugin.utils.osv import AND, OR


T = TypeVar("T")


class Service(Generic[T]):

    # to avoid TypeVar issue
    model_class: Optional[Type[T]] = None

    odoo_rpc: RpcConnector
    upgrade_rpc: Optional[RpcConnector]
    model_name: str = None
    domain: List[Any] = []
    fields: List[str] = ["id"]
    limit: int

    def __init__(self, odoo_rpc: RpcConnector) -> None:
        
        if not self.model_name:
            raise ValueError("No model defined on Service")

        if not self.model_class:
            raise ValueError("No concrete model class specified")
        self.odoo_rpc = odoo_rpc

    def _get_model(self, model: str) -> Model:
        return Model(self.odoo_rpc, model)

    def expand_domain(self, domain: List[Any], operator: Union[AND, OR]) -> Self:
        self.domain = operator([self.domain, domain]) if len(self.domain) else domain
        return self

    def add_fields(self, fields: List[str]) -> Self:
        self.fields.extend(fields)
        return self

    def with_limit(self, limit: int) -> Self:
        self.limit = limit
        return self

    def clean_for_model(self, response: List[dict]) -> List[dict]:
        # This could be override to allow response be adapted to object
        return response

    def _add_response(self, response: dict) -> dict:
        # This could be override to allow add more custom data
        return response

    def search_read(self, **kwargs) -> List[T]:
        response: List[dict] = self.clean_for_model(
            self._get_model(self.model_name).search_read(
                domain=self.domain, fields=self.fields, limit=self.limit, **kwargs
            )
        )
        return [self.model_class(**self._add_response(row)) for row in response]

    def read_group(self, group_by: List[str], union_wrapper: Optional[Callable] = None, **kwargs):
        return self._get_model(self.model_name).read_group(
            domain=self.domain,
            groupby=group_by,
            limit=self.limit,
            **kwargs
        )
