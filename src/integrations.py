# Copyright 2025 Canonical Ltd.
# See LICENSE file for licensing details.

"""Helper classes for managing the charm's integrations."""

import json
import logging
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional
from urllib.parse import urlparse

from charms.certificate_transfer_interface.v1.certificate_transfer import (
    CertificateTransferRequires,
)
from charms.data_platform_libs.v0.data_interfaces import DatabaseRequires
from charms.hook_service.v0.groups_api import GroupsApiProvider
from charms.hydra.v0.hydra_token_hook import (
    AuthIn,
    HydraHookProvider,
    ProviderData,
)
from charms.hydra.v0.oauth import ClientConfig, OAuthRequirer
from charms.openfga_k8s.v1.openfga import OpenFGARequires
from charms.tempo_coordinator_k8s.v0.tracing import TracingEndpointRequirer
from charms.traefik_k8s.v0.traefik_route import TraefikRouteRequirer
from jinja2 import Template
from ops import CharmBase, Relation
from ops.model import Model
from pydantic import AnyHttpUrl

from constants import (
    CERTIFICATE_TRANSFER_INTEGRATION_NAME,
    GRPC_PORT,
    GRPC_ROUTE_INTEGRATION_NAME,
    HYDRA_TOKEN_HOOK_INTEGRATION_NAME,
    INTERNAL_ROUTE_INTEGRATION_NAME,
    OAUTH_GRANT_TYPES,
    OAUTH_SCOPES,
    OPENFGA_MODEL_ID,
    PEER_INTEGRATION_NAME,
    PORT,
    POSTGRESQL_DSN_TEMPLATE,
    TENANT_SERVICE_INFO_INTEGRATION_NAME,
)
from env_vars import EnvVars

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class InternalIngressData:
    """The data source from the internal-ingress integration."""

    url: Optional[AnyHttpUrl] = None
    config: dict = field(default_factory=dict)

    @classmethod
    def _external_host(cls, requirer: TraefikRouteRequirer) -> Optional[str]:
        if not (relation := requirer._charm.model.get_relation(INTERNAL_ROUTE_INTEGRATION_NAME)):
            return
        if not relation.app:
            return
        return relation.data[relation.app].get("external_host", "")

    @classmethod
    def _scheme(cls, requirer: TraefikRouteRequirer) -> Optional[str]:
        if not (relation := requirer._charm.model.get_relation(INTERNAL_ROUTE_INTEGRATION_NAME)):
            return
        if not relation.app:
            return
        return relation.data[relation.app].get("scheme", "")

    @classmethod
    def load(cls, requirer: TraefikRouteRequirer) -> "InternalIngressData":
        model, app = requirer._charm.model.name, requirer._charm.app.name
        external_host = cls._external_host(requirer)
        scheme = cls._scheme(requirer)

        external_endpoint = f"{scheme}://{external_host}/{model}-{app}"
        with open("templates/internal-route.json.j2", "r") as file:
            template = Template(file.read())

        ingress_config = json.loads(
            template.render(
                model=model,
                app=app,
                port=PORT,
                external_host=external_host,
            )
        )

        if not external_host:
            logger.error("External hostname is not set on the ingress provider")
            return cls()

        return cls(
            url=AnyHttpUrl(external_endpoint),
            config=ingress_config,
        )

    @property
    def secured(self) -> bool:
        return self.url is not None and self.url.scheme == "https"


class GrpcRouteIntegration:
    """Manage the grpc-route Traefik integration."""

    STATIC_CONFIG: dict[str, Any] = {
        "entryPoints": {
            "grpc": {
                "address": f":{GRPC_PORT}",
            }
        }
    }

    def __init__(
        self,
        charm: CharmBase,
        requirer: Optional[TraefikRouteRequirer] = None,
    ) -> None:
        self._charm = charm
        self.requirer = requirer or TraefikRouteRequirer(
            charm,
            charm.model.get_relation(GRPC_ROUTE_INTEGRATION_NAME),  # type: ignore[arg-type]
            GRPC_ROUTE_INTEGRATION_NAME,
            raw=False,
        )

    def set_relation(self, relation: Relation) -> None:
        """Sync the underlying TraefikRouteRequirer relation reference."""
        self.requirer._relation = relation

    def is_ready(self) -> bool:
        """Check whether an active grpc-route relation is present."""
        if not self.requirer.is_ready():
            return False
        relation = self.requirer._relation
        return bool(relation and relation.active and relation.app is not None)

    def _load_config(self) -> dict[str, Any]:
        with open("templates/grpc-route.json.j2", "r") as file:
            template = Template(file.read())

        return json.loads(
            template.render(
                model=self._charm.model.name,
                app=self._charm.app.name,
                port=GRPC_PORT,
            )
        )

    def submit_to_traefik(self) -> None:
        """Publish static entrypoint and dynamic TCP config to Traefik from the leader unit."""
        if not self._charm.unit.is_leader() or not self.is_ready():
            return

        self.requirer.submit_to_traefik(
            config=self._load_config(),
            static=self.STATIC_CONFIG,
        )


@dataclass(frozen=True, slots=True)
class GrpcEndpointData:
    """Resolved gRPC endpoint target and TLS setting."""

    grpc_address: str
    tls_enabled: bool


class GroupsApiIntegration:
    """Manage the groups-api provider integration."""

    def __init__(self, provider: GroupsApiProvider) -> None:
        self._provider = provider

    @property
    def active_relations(self) -> list[Relation]:
        """Active groups-api relations."""
        return self._provider.active_relations

    def is_active(self) -> bool:
        """Check whether at least one active groups-api relation exists."""
        return bool(self._provider.active_relations)

    def get_allowed_subjects(self) -> list[str]:
        """Collect sorted, deduplicated consumer OIDC subjects."""
        return self._provider.get_allowed_subjects()

    def resolve_grpc_endpoint(self) -> Optional[GrpcEndpointData]:
        """Resolve gRPC target address and TLS mode from grpc-route presence."""
        charm = self._provider._charm
        grpc_route = charm.model.get_relation(GRPC_ROUTE_INTEGRATION_NAME)
        if grpc_route and grpc_route.active and grpc_route.app:
            external_host = grpc_route.data[grpc_route.app].get("external_host", "").strip()
            if not external_host:
                return None
            return GrpcEndpointData(
                grpc_address=f"{external_host}:{GRPC_PORT}",
                tls_enabled=True,
            )

        return GrpcEndpointData(
            grpc_address=f"{charm.app.name}.{charm.model.name}.svc.cluster.local:{GRPC_PORT}",
            tls_enabled=False,
        )

    def update_relation_data(self, *, auth_ready: bool = True) -> bool:
        """Publish resolved gRPC endpoint data to active consumers from leader."""
        if not self.is_active():
            return True

        if not auth_ready or not (endpoint := self.resolve_grpc_endpoint()):
            self._provider.clear_relations_app_data()
            return False

        self._provider.update_relations_app_data(
            grpc_address=endpoint.grpc_address,
            tls_enabled=endpoint.tls_enabled,
        )
        return True


@dataclass(frozen=True)
class TracingData:
    """The data source from the tracing integration."""

    is_ready: bool = False
    http_endpoint: str = ""

    def to_env_vars(self) -> EnvVars:
        """Get tracing env vars."""
        return {
            "TRACING_ENABLED": self.is_ready,
            "OTEL_HTTP_ENDPOINT": self.http_endpoint,
        }

    @classmethod
    def load(cls, requirer: TracingEndpointRequirer) -> "TracingData":
        """Load the tracing data."""
        if not (is_ready := requirer.is_ready()):
            return TracingData()

        http_endpoint = urlparse(requirer.get_endpoint("otlp_http"))

        return TracingData(
            is_ready=is_ready,
            http_endpoint=http_endpoint.geturl().replace(f"{http_endpoint.scheme}://", "", 1),  # type: ignore[arg-type]
        )


class HydraHookIntegration:
    def __init__(self, provider: HydraHookProvider) -> None:
        self._provider = provider

    def is_ready(self) -> bool:
        rel = self._provider._charm.model.get_relation(HYDRA_TOKEN_HOOK_INTEGRATION_NAME)
        return bool(rel and rel.active)

    def update_relation_data(
        self, hook_url: str, api_token: str, tenant_service_ready: bool = False
    ) -> None:
        claims = ["groups"]
        if tenant_service_ready:
            claims.append("tenant_id")

        self._provider.update_relations_app_data(
            ProviderData(
                url=hook_url,
                auth_config_name="Authorization",
                auth_config_value=api_token,
                auth_config_in=AuthIn.header,
                enabled_claims=claims,
            )
        )


@dataclass(frozen=True, slots=True)
class DatabaseConfig:
    """The data source from the database integration."""

    endpoint: str = ""
    database: str = ""
    username: str = ""
    password: str = ""

    @property
    def dsn(self) -> str:
        return POSTGRESQL_DSN_TEMPLATE.substitute(
            username=self.username,
            password=self.password,
            endpoint=self.endpoint,
            database=self.database,
        )

    def to_env_vars(self) -> EnvVars:
        return {
            "DSN": self.dsn,
        }

    @classmethod
    def load(cls, requirer: DatabaseRequires) -> "DatabaseConfig":
        if not (database_integrations := requirer.relations):
            return cls()

        integration_id = database_integrations[0].id
        integration_data: dict[str, str] = requirer.fetch_relation_data()[integration_id]

        return cls(
            endpoint=integration_data.get("endpoints", "").split(",")[0],
            database=requirer.database,
            username=integration_data.get("username", ""),
            password=integration_data.get("password", ""),
        )


@dataclass(frozen=True)
class OpenFGAModelData:
    """The data source of the OpenFGA model."""

    model_id: str = ""

    def to_env_vars(self) -> EnvVars:
        return {
            "OPENFGA_AUTHORIZATION_MODEL_ID": self.model_id,
        }

    @classmethod
    def load(cls, source: dict) -> "OpenFGAModelData":
        return OpenFGAModelData(
            model_id=source.get(OPENFGA_MODEL_ID, ""),
        )


@dataclass(frozen=True)
class OpenFGAIntegrationData:
    """The data source from the OpenFGA integration."""

    url: str = ""
    api_token: str = ""
    store_id: str = ""

    @property
    def api_scheme(self) -> str:
        return urlparse(self.url).scheme

    @property
    def api_host(self) -> str:
        return urlparse(self.url).netloc

    def to_env_vars(self) -> EnvVars:
        return {
            "OPENFGA_STORE_ID": self.store_id,
            "OPENFGA_API_TOKEN": self.api_token,
            "OPENFGA_API_SCHEME": self.api_scheme,
            "OPENFGA_API_HOST": self.api_host,
        }


class OpenFGAIntegration:
    def __init__(self, integration_requirer: "OpenFGARequires") -> None:
        self._openfga_requirer = integration_requirer

    def is_store_ready(self) -> bool:
        provider_data = self._openfga_requirer.get_store_info()
        return provider_data is not None and provider_data.store_id is not None

    @property
    def openfga_integration_data(self) -> OpenFGAIntegrationData:
        if not (provider_data := self._openfga_requirer.get_store_info()):
            return OpenFGAIntegrationData()

        if not provider_data.store_id or not provider_data.token:
            return OpenFGAIntegrationData()

        return OpenFGAIntegrationData(
            url=provider_data.http_api_url,
            api_token=provider_data.token,
            store_id=provider_data.store_id,
        )


class PeerData:
    def __init__(self, model: "Model") -> None:
        self._model = model
        self._app = model.app

    def __getitem__(self, key: str) -> dict[str, str] | str:
        if not (peers := self._model.get_relation(PEER_INTEGRATION_NAME)):
            return {}

        value = peers.data[self._app].get(key)
        return json.loads(value) if value else {}

    def __setitem__(self, key: str, value: Any) -> None:
        if not (peers := self._model.get_relation(PEER_INTEGRATION_NAME)):
            return

        peers.data[self._app][key] = json.dumps(value)

    def pop(self, key: str) -> dict[str, str] | str:
        if not (peers := self._model.get_relation(PEER_INTEGRATION_NAME)):
            return {}

        data = peers.data[self._app].pop(key, None)
        return json.loads(data) if data else {}


@dataclass(frozen=True)
class OAuthProviderData:
    """The data source from the oauth integration."""

    auth_enabled: bool = False
    oidc_issuer_url: str = ""
    allowed_subjects: str = ""
    allowed_scope: str = ""
    jwks_url: str = ""
    token_endpoint: str = ""
    client_id: str = ""
    client_secret: str = ""
    extra_subjects: tuple[str, ...] = ()

    def to_env_vars(self) -> EnvVars:
        additional_subjects = {s.strip() for s in self.allowed_subjects.split(",") if s.strip()}
        if self.client_id:
            additional_subjects.add(self.client_id.strip())
        for subject in self.extra_subjects:
            if stripped := subject.strip():
                additional_subjects.add(stripped)

        return {
            "AUTHENTICATION_ENABLED": self.auth_enabled,
            "AUTHENTICATION_ISSUER": self.oidc_issuer_url,
            "AUTHENTICATION_ALLOWED_SUBJECTS": ",".join(sorted(additional_subjects)),
            "AUTHENTICATION_REQUIRED_SCOPE": self.allowed_scope,
            "AUTHENTICATION_JWKS_URL": self.jwks_url,
        }


class OAuthIntegration:
    def __init__(self, requirer: OAuthRequirer) -> None:
        self._requirer = requirer
        self._requirer.update_client_config(self.oauth_client_config)

    def is_ready(self) -> bool:
        return True if self._requirer.is_client_created() else False

    def get_oauth_provider_data(
        self,
        allowed_subjects: str = "",
        allowed_scope: str = "",
        jwks_url: str = "",
        issuer: str = "",
        extra_subjects: Iterable[str] = (),
    ) -> OAuthProviderData:
        """Get the OAuth provider data."""
        merged_extra = tuple(extra_subjects)
        if self._requirer.is_client_created() and (info := self._requirer.get_provider_info()):
            return OAuthProviderData(
                auth_enabled=True,
                oidc_issuer_url=info.issuer_url,
                allowed_subjects=allowed_subjects,
                allowed_scope=allowed_scope,
                token_endpoint=info.token_endpoint,
                client_id=info.client_id,
                client_secret=info.client_secret,
                extra_subjects=merged_extra,
            )

        if issuer:
            return OAuthProviderData(
                auth_enabled=True,
                oidc_issuer_url=issuer,
                jwks_url=jwks_url,
                allowed_subjects=allowed_subjects,
                allowed_scope=allowed_scope,
                extra_subjects=merged_extra,
            )

        return OAuthProviderData()

    @property
    def oauth_client_config(self) -> ClientConfig:
        client = ClientConfig(
            redirect_uri="https://example.com",
            scope=OAUTH_SCOPES,
            grant_types=OAUTH_GRANT_TYPES,
        )

        return client


@dataclass(frozen=True)
class TenantServiceInfoData:
    """The data source from the tenant-service-info integration."""

    grpc_url: str = ""

    def to_env_vars(self) -> EnvVars:
        """Get tenant service env vars."""
        parsed = urlparse(self.grpc_url) if self.grpc_url else None
        return {
            "TENANT_SERVICE_GRPC_ADDRESS": (
                parsed.netloc if parsed and parsed.netloc else self.grpc_url
            ),
            "TENANT_SERVICE_TLS_ENABLED": bool(
                parsed and parsed.netloc and parsed.scheme == "https"
            ),
        }

    @classmethod
    def load(
        cls, charm_model: Model, integration_name: str = TENANT_SERVICE_INFO_INTEGRATION_NAME
    ) -> "TenantServiceInfoData":
        """Load tenant service info from the relation databag."""
        if not (relation := charm_model.get_relation(integration_name)):
            return cls()
        if not relation.app:
            return cls()
        return cls(grpc_url=relation.data[relation.app].get("grpc_url", ""))


@dataclass(frozen=True)
class TLSCertificates:
    ca_bundle: str

    @classmethod
    def load(cls, requirer: CertificateTransferRequires) -> "TLSCertificates":
        """Fetch the CA certificates from all "receive-ca-cert" integrations."""
        # deal with v1 relations
        ca_certs = requirer.get_all_certificates()

        # deal with v0 relations
        cert_transfer_integrations = requirer.charm.model.relations[
            CERTIFICATE_TRANSFER_INTEGRATION_NAME
        ]

        for integration in cert_transfer_integrations:
            ca = {
                integration.data[unit]["ca"]
                for unit in integration.units
                if "ca" in integration.data.get(unit, {})
            }
            ca_certs.update(ca)

        ca_bundle = "\n".join(sorted(ca_certs))

        return cls(ca_bundle=ca_bundle)
