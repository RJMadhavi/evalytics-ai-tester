"""Provider-neutral account credential access policy.

This module defines normalized caller/account claims and a fail-closed policy.
It does not verify GitHub OIDC tokens or human identity itself; a production
adapter must authenticate those identities before constructing the claims.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Protocol


class CredentialAccessDenied(RuntimeError):
    """Raised when an identity is not allowed to access an account credential."""


class CredentialProviderUnavailable(RuntimeError):
    """Raised when the credential provider cannot make a reliable decision."""


@dataclass(frozen=True)
class ExecutionIdentity:
    surface: str
    subject: str
    verified: bool
    repository: str = ""
    repository_id: str = ""
    ref: str = ""
    workflow: str = ""
    environment: str = ""
    mfa_verified: bool = False


@dataclass(frozen=True)
class AccountRecord:
    tenant_id: str
    account_ref: str
    role: str
    synthetic_alias: str
    lifecycle_status: str
    vault_secret_ref: str
    allowed_suite_ids: frozenset[str]


@dataclass(frozen=True)
class UserRepositoryGrant:
    repository_id: str
    ref: str
    workflow: str
    environment: str
    account_refs: frozenset[str]
    suite_ids: frozenset[str]


@dataclass(frozen=True)
class AccessPolicyConfig:
    official_repository: str
    official_repository_id: str
    official_ref: str
    official_environment: str
    official_workflows: frozenset[str]
    provisioner_workflow: str
    user_repositories: Mapping[str, UserRepositoryGrant]
    local_account_refs: Mapping[str, frozenset[str]]


class CredentialAccessPolicy:
    """Authorize one account/field operation; never authorizes bulk listing."""

    def __init__(self, config: AccessPolicyConfig):
        self._config = config

    @staticmethod
    def _deny(reason: str):
        raise CredentialAccessDenied(reason)

    def _require_verified(self, identity: ExecutionIdentity):
        if not isinstance(identity, ExecutionIdentity) or not identity.verified:
            self._deny("Execution identity is missing or not verified")
        if not identity.subject:
            self._deny("Execution identity subject is missing")

    def _is_official_workload(self, identity: ExecutionIdentity) -> bool:
        return (
            identity.surface == "github_actions"
            and identity.repository == self._config.official_repository
            and identity.repository_id == self._config.official_repository_id
            and identity.ref == self._config.official_ref
            and identity.environment == self._config.official_environment
            and identity.workflow in self._config.official_workflows
        )

    def _is_official_provisioner(self, identity: ExecutionIdentity) -> bool:
        return (
            self._is_official_workload(identity)
            and identity.workflow == self._config.provisioner_workflow
        )

    def _require_account(self, tenant_id: str, account: AccountRecord):
        if not tenant_id or tenant_id != account.tenant_id:
            self._deny("Account does not belong to the requested tenant")
        if not account.account_ref or not account.vault_secret_ref:
            self._deny("Account reference is incomplete")
        if account.lifecycle_status != "active":
            self._deny("Account is not active")
        if account.role not in {"owner_admin", "teacher", "student"}:
            self._deny("Account role is not recognized")

    def authorize_read(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
    ) -> None:
        self._require_verified(identity)
        self._require_account(tenant_id, account)
        if not suite_id or suite_id not in account.allowed_suite_ids:
            self._deny("Suite is not authorized for this account")

        # The privileged owner/admin application account is never available to
        # ordinary functional suites, user-owned repositories, or local users.
        if account.role == "owner_admin":
            if not self._is_official_provisioner(identity) or suite_id != "account-provisioning":
                self._deny("Owner/admin credentials are restricted to the official provisioner")
            return

        if self._is_official_workload(identity):
            return

        if identity.surface == "github_actions":
            grant = self._config.user_repositories.get(identity.repository)
            if grant is None:
                self._deny("User-owned repository is not registered")
            if (
                identity.repository_id != grant.repository_id
                or identity.ref != grant.ref
                or identity.workflow != grant.workflow
                or identity.environment != grant.environment
            ):
                self._deny("User-owned workflow identity does not match its registered policy")
            if account.account_ref not in grant.account_refs or suite_id not in grant.suite_ids:
                self._deny("User-owned repository is not assigned this account and suite")
            return

        if identity.surface == "local":
            if not identity.mfa_verified:
                self._deny("Local vault access requires verified MFA")
            assigned = self._config.local_account_refs.get(identity.subject, frozenset())
            if account.account_ref not in assigned:
                self._deny("Local operator is not assigned this account")
            return

        self._deny("Execution surface is not supported")

    def authorize_create_pending(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
    ) -> None:
        self._require_verified(identity)
        if not self._is_official_provisioner(identity):
            self._deny("Only the official provisioner may create account credentials")
        if suite_id != "account-provisioning":
            self._deny("Account credential creation requires the provisioning suite")
        if tenant_id != account.tenant_id:
            self._deny("Account does not belong to the requested tenant")
        if account.role not in {"teacher", "student"}:
            self._deny("Only teacher/student synthetic accounts may be provisioned")
        if not account.synthetic_alias.startswith("QA_"):
            self._deny("Synthetic account alias must use the QA_ prefix")
        if account.lifecycle_status != "pending":
            self._deny("New account credential must start in pending state")
        if not account.account_ref or not account.vault_secret_ref:
            self._deny("New account reference is incomplete")

    def authorize_activate(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
    ) -> None:
        self._require_verified(identity)
        if not self._is_official_provisioner(identity):
            self._deny("Only the official provisioner may activate account credentials")
        if suite_id != "account-provisioning":
            self._deny("Credential activation requires the provisioning suite")
        if tenant_id != account.tenant_id:
            self._deny("Account does not belong to the requested tenant")
        if account.role not in {"teacher", "student"}:
            self._deny("Only teacher/student synthetic accounts may be activated")
        if not account.synthetic_alias.startswith("QA_"):
            self._deny("Synthetic account alias must use the QA_ prefix")
        if account.lifecycle_status != "pending":
            self._deny("Only pending account credentials may be activated")

    def authorize_rotate(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
    ) -> None:
        self._require_verified(identity)
        if not self._is_official_provisioner(identity):
            self._deny("Only the official provisioner may rotate account credentials")
        if tenant_id != account.tenant_id:
            self._deny("Account does not belong to the requested tenant")
        if account.role not in {"owner_admin", "teacher", "student"}:
            self._deny("Account role is not recognized")
        if account.lifecycle_status not in {"active", "rotation_pending"}:
            self._deny("Only active or rotation-pending credentials may be rotated")

    def authorize_revoke(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
    ) -> None:
        self._require_verified(identity)
        if not self._is_official_provisioner(identity):
            self._deny("Only the official provisioner may revoke account credentials")
        if tenant_id != account.tenant_id:
            self._deny("Account does not belong to the requested tenant")
        if account.role not in {"owner_admin", "teacher", "student"}:
            self._deny("Account role is not recognized")
        if account.lifecycle_status in {"revoked", "retired"}:
            self._deny("Account credential is already revoked or retired")


class CredentialProvider(Protocol):
    """Provider-neutral contract; production adapters implement these methods.

    Deliberately no list/export operation is defined. Reads are account- and
    field-specific. Implementations must apply policy and audit every operation.
    """

    def get_account_credential(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
        field: str,
    ) -> str: ...

    def create_pending_account_credential(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
        values: Mapping[str, str],
    ) -> None: ...

    def activate_account_credential(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
    ) -> None: ...

    def rotate_account_credential(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        suite_id: str,
        field: str,
        value: str,
    ) -> None: ...

    def revoke_account_credential(
        self,
        identity: ExecutionIdentity,
        tenant_id: str,
        account: AccountRecord,
        reason: str,
    ) -> None: ...
