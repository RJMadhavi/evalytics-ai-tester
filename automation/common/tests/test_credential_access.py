from dataclasses import replace
import unittest

from common.credential_access import (
    AccessPolicyConfig,
    AccountRecord,
    CredentialAccessDenied,
    CredentialAccessPolicy,
    CredentialProviderUnavailable,
    ExecutionIdentity,
    UserRepositoryGrant,
)


TENANT = "fixture-academy"
OWNER = AccountRecord(
    tenant_id=TENANT,
    account_ref="owner-admin-001",
    role="owner_admin",
    synthetic_alias="QA_OWNER_ADMIN_001",
    lifecycle_status="active",
    vault_secret_ref="fixture-vault/owner-admin-001",
    allowed_suite_ids=frozenset({"account-provisioning"}),
)
TEACHER = AccountRecord(
    tenant_id=TENANT,
    account_ref="teacher-001",
    role="teacher",
    synthetic_alias="QA_TEACHER_001",
    lifecycle_status="active",
    vault_secret_ref="fixture-vault/teacher-001",
    allowed_suite_ids=frozenset({"teacher-login"}),
)
STUDENT = AccountRecord(
    tenant_id=TENANT,
    account_ref="student-001",
    role="student",
    synthetic_alias="QA_STUDENT_001",
    lifecycle_status="active",
    vault_secret_ref="fixture-vault/student-001",
    allowed_suite_ids=frozenset({"student-login"}),
)
STUDENT_2 = AccountRecord(
    tenant_id=TENANT,
    account_ref="student-002",
    role="student",
    synthetic_alias="QA_STUDENT_002",
    lifecycle_status="pending",
    vault_secret_ref="fixture-vault/student-002",
    allowed_suite_ids=frozenset({"student-login"}),
)


def identity(surface="github_actions", subject="official-workflow", **overrides):
    values = {
        "surface": surface,
        "subject": subject,
        "verified": True,
        "repository": "RJMadhavi/evalytics-ai-tester",
        "repository_id": "fixture-official-repo-id",
        "ref": "refs/heads/main",
        "workflow": "tests/functional.yml",
        "environment": "evalytics",
        "mfa_verified": False,
    }
    values.update(overrides)
    return ExecutionIdentity(**values)


OFFICIAL = identity()
PROVISIONER = identity(
    subject="official-provisioner",
    workflow="tests/provisioner.yml",
)
USER_REPO = identity(
    subject="user-workflow",
    repository="example/consumer-qa",
    repository_id="fixture-user-repo-id",
    workflow="tests/user-functional.yml",
    environment="evalytics-user",
)
LOCAL = identity(
    surface="local",
    subject="qa.engineer@example.test",
    repository="",
    repository_id="",
    ref="",
    workflow="",
    environment="",
    mfa_verified=True,
)


def make_policy():
    config = AccessPolicyConfig(
        official_repository="RJMadhavi/evalytics-ai-tester",
        official_repository_id="fixture-official-repo-id",
        official_ref="refs/heads/main",
        official_environment="evalytics",
        official_workflows=frozenset({
            "tests/functional.yml",
            "tests/provisioner.yml",
        }),
        provisioner_workflow="tests/provisioner.yml",
        user_repositories={
            "example/consumer-qa": UserRepositoryGrant(
                repository_id="fixture-user-repo-id",
                ref="refs/heads/main",
                workflow="tests/user-functional.yml",
                environment="evalytics-user",
                account_refs=frozenset({"student-001"}),
                suite_ids=frozenset({"student-login"}),
            )
        },
        local_account_refs={
            "qa.engineer@example.test": frozenset({"teacher-001"}),
        },
    )
    return CredentialAccessPolicy(config)


class InMemoryFakeVault:
    """Test-only fake. It never persists credentials outside this process."""

    def __init__(self, policy, accounts, values):
        self.policy = policy
        self.accounts = {account.account_ref: account for account in accounts}
        self.values = {key: dict(value) for key, value in values.items()}
        self.audit = []
        self.available = True

    def _require_available(self):
        if not self.available:
            raise CredentialProviderUnavailable("Fictional vault unavailable")

    def get_account_credential(self, identity, tenant_id, account, suite_id, field):
        self._require_available()
        self.policy.authorize_read(identity, tenant_id, account, suite_id)
        if field not in {"username", "password"}:
            raise CredentialAccessDenied("Credential field is not allowed")
        try:
            value = self.values[account.account_ref][field]
        except KeyError as exc:
            raise CredentialProviderUnavailable("Fictional credential value is unavailable") from exc
        self.audit.append({
            "operation": "read",
            "account_ref": account.account_ref,
            "field": field,
        })
        return value

    def create_pending_account_credential(self, identity, tenant_id, account, suite_id, values):
        self._require_available()
        self.policy.authorize_create_pending(identity, tenant_id, account, suite_id)
        if set(values) != {"username", "password"} or any(not values[key] for key in values):
            raise CredentialAccessDenied("Only non-empty username/password values are accepted")
        if account.account_ref in self.accounts or account.account_ref in self.values:
            raise CredentialAccessDenied("Existing account references cannot be overwritten")
        self.accounts[account.account_ref] = account
        self.values[account.account_ref] = dict(values)
        self.audit.append({"operation": "create_pending", "account_ref": account.account_ref})

    def activate_account_credential(self, identity, tenant_id, account, suite_id):
        self._require_available()
        current = self.accounts.get(account.account_ref)
        if current is None:
            raise CredentialProviderUnavailable("Pending account reference is unavailable")
        self.policy.authorize_activate(identity, tenant_id, current, suite_id)
        self.accounts[account.account_ref] = replace(current, lifecycle_status="active")
        self.audit.append({"operation": "activate", "account_ref": account.account_ref})

    def rotate_account_credential(self, identity, tenant_id, account, suite_id, field, value):
        self._require_available()
        self.policy.authorize_rotate(identity, tenant_id, account)
        if field not in {"username", "password"} or not value:
            raise CredentialAccessDenied("Credential rotation field/value is invalid")
        self.values[account.account_ref][field] = value
        self.audit.append({
            "operation": "rotate",
            "account_ref": account.account_ref,
            "field": field,
        })

    def revoke_account_credential(self, identity, tenant_id, account, reason):
        self._require_available()
        self.policy.authorize_revoke(identity, tenant_id, account)
        self.accounts[account.account_ref] = replace(account, lifecycle_status="revoked")
        self.values.pop(account.account_ref, None)
        self.audit.append({
            "operation": "revoke",
            "account_ref": account.account_ref,
            "reason": reason,
        })


class CredentialAccessTests(unittest.TestCase):
    def setUp(self):
        self.policy = make_policy()
        self.vault = InMemoryFakeVault(
            self.policy,
            (OWNER, TEACHER, STUDENT),
            {
                OWNER.account_ref: {
                    "username": "fictional-owner-login",
                    "password": "fictional-owner-password",
                },
                TEACHER.account_ref: {
                    "username": "fictional-teacher-login",
                    "password": "fictional-teacher-password",
                },
                STUDENT.account_ref: {
                    "username": "fictional-student-login",
                    "password": "fictional-student-password",
                },
            },
        )

    def test_official_workflow_reads_one_requested_student_field(self):
        self.assertEqual(
            self.vault.get_account_credential(
                OFFICIAL, TENANT, STUDENT, "student-login", "username"
            ),
            "fictional-student-login",
        )
        self.assertEqual(self.vault.audit[-1], {
            "operation": "read",
            "account_ref": "student-001",
            "field": "username",
        })

    def test_official_functional_workflow_cannot_read_owner_admin(self):
        with self.assertRaises(CredentialAccessDenied):
            self.vault.get_account_credential(
                OFFICIAL, TENANT, OWNER, "account-provisioning", "password"
            )

    def test_official_provisioner_can_read_owner_admin(self):
        self.assertEqual(
            self.vault.get_account_credential(
                PROVISIONER, TENANT, OWNER, "account-provisioning", "username"
            ),
            "fictional-owner-login",
        )

    def test_user_owned_repo_reads_only_its_assigned_student(self):
        self.assertEqual(
            self.vault.get_account_credential(
                USER_REPO, TENANT, STUDENT, "student-login", "password"
            ),
            "fictional-student-password",
        )

    def test_user_owned_repo_cannot_read_teacher_or_owner_admin(self):
        with self.assertRaises(CredentialAccessDenied):
            self.vault.get_account_credential(
                USER_REPO, TENANT, TEACHER, "teacher-login", "username"
            )
        with self.assertRaises(CredentialAccessDenied):
            self.vault.get_account_credential(
                USER_REPO, TENANT, OWNER, "account-provisioning", "password"
            )

    def test_unregistered_user_repository_is_denied(self):
        unregistered = identity(
            subject="unregistered",
            repository="unknown/clone",
            repository_id="unknown-repo-id",
            workflow="tests/user-functional.yml",
            environment="evalytics-user",
        )
        with self.assertRaisesRegex(CredentialAccessDenied, "not registered"):
            self.vault.get_account_credential(
                unregistered, TENANT, STUDENT, "student-login", "username"
            )

    def test_user_repo_identity_claim_mismatch_is_denied(self):
        mismatch = identity(
            subject="mismatched",
            repository="example/consumer-qa",
            repository_id="different-repo-id",
            workflow="tests/user-functional.yml",
            environment="evalytics-user",
        )
        with self.assertRaisesRegex(CredentialAccessDenied, "does not match"):
            self.vault.get_account_credential(
                mismatch, TENANT, STUDENT, "student-login", "username"
            )

    def test_local_mfa_operator_reads_only_assigned_teacher(self):
        self.assertEqual(
            self.vault.get_account_credential(
                LOCAL, TENANT, TEACHER, "teacher-login", "username"
            ),
            "fictional-teacher-login",
        )

    def test_local_access_without_mfa_is_denied(self):
        no_mfa = replace(LOCAL, mfa_verified=False)
        with self.assertRaisesRegex(CredentialAccessDenied, "MFA"):
            self.vault.get_account_credential(
                no_mfa, TENANT, TEACHER, "teacher-login", "username"
            )

    def test_local_operator_cannot_read_unassigned_student(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "not assigned"):
            self.vault.get_account_credential(
                LOCAL, TENANT, STUDENT, "student-login", "username"
            )

    def test_unverified_identity_is_denied(self):
        unverified = replace(OFFICIAL, verified=False)
        with self.assertRaisesRegex(CredentialAccessDenied, "not verified"):
            self.vault.get_account_credential(
                unverified, TENANT, STUDENT, "student-login", "username"
            )

    def test_wrong_tenant_is_denied(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "requested tenant"):
            self.vault.get_account_credential(
                OFFICIAL, "other-tenant", STUDENT, "student-login", "username"
            )

    def test_inactive_account_is_denied(self):
        inactive = replace(STUDENT, lifecycle_status="suspended")
        with self.assertRaisesRegex(CredentialAccessDenied, "not active"):
            self.vault.get_account_credential(
                OFFICIAL, TENANT, inactive, "student-login", "username"
            )

    def test_suite_mismatch_is_denied(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "Suite is not authorized"):
            self.vault.get_account_credential(
                OFFICIAL, TENANT, STUDENT, "teacher-login", "username"
            )

    def test_unknown_credential_field_is_denied(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "field is not allowed"):
            self.vault.get_account_credential(
                OFFICIAL, TENANT, STUDENT, "student-login", "all"
            )

    def test_only_official_provisioner_can_create_pending_qa_account(self):
        self.vault.create_pending_account_credential(
            PROVISIONER, TENANT, STUDENT_2, "account-provisioning",
            {
                "username": "fictional-student-002",
                "password": "fictional-generated-password",
            },
        )
        self.assertIn("student-002", self.vault.accounts)
        self.assertEqual(self.vault.accounts["student-002"].lifecycle_status, "pending")

    def test_non_qa_alias_cannot_be_provisioned(self):
        non_qa = replace(STUDENT_2, synthetic_alias="Student 002")
        with self.assertRaisesRegex(CredentialAccessDenied, "QA_ prefix"):
            self.vault.create_pending_account_credential(
                PROVISIONER, TENANT, non_qa, "account-provisioning",
                {"username": "fictional-user", "password": "fictional-password"},
            )

    def test_owner_admin_account_cannot_be_created_by_provisioner(self):
        new_admin = replace(OWNER, account_ref="owner-admin-002", lifecycle_status="pending")
        with self.assertRaisesRegex(CredentialAccessDenied, "teacher/student"):
            self.vault.create_pending_account_credential(
                PROVISIONER, TENANT, new_admin, "account-provisioning",
                {"username": "fictional-admin", "password": "fictional-password"},
            )

    def test_user_owned_repo_cannot_create_account_credentials(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "official provisioner"):
            self.vault.create_pending_account_credential(
                USER_REPO, TENANT, STUDENT_2, "account-provisioning",
                {"username": "fictional-student-002", "password": "fictional-password"},
            )

    def test_existing_account_reference_cannot_be_overwritten(self):
        duplicate = replace(STUDENT, lifecycle_status="pending")
        with self.assertRaisesRegex(CredentialAccessDenied, "cannot be overwritten"):
            self.vault.create_pending_account_credential(
                PROVISIONER, TENANT, duplicate, "account-provisioning",
                {"username": "replacement-user", "password": "replacement-password"},
            )

    def test_pending_account_can_be_activated_by_official_provisioner(self):
        self.vault.create_pending_account_credential(
            PROVISIONER, TENANT, STUDENT_2, "account-provisioning",
            {"username": "fictional-student-002", "password": "fictional-password"},
        )
        self.vault.activate_account_credential(
            PROVISIONER, TENANT, STUDENT_2, "account-provisioning"
        )
        self.assertEqual(self.vault.accounts["student-002"].lifecycle_status, "active")

    def test_active_account_cannot_be_activated_again(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "Only pending"):
            self.policy.authorize_activate(
                PROVISIONER, TENANT, STUDENT, "account-provisioning"
            )

    def test_only_official_provisioner_can_rotate_credentials(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "official provisioner"):
            self.vault.rotate_account_credential(
                USER_REPO, TENANT, STUDENT, "student-login",
                "password", "fictional-rotated-password",
            )
        self.vault.rotate_account_credential(
            PROVISIONER, TENANT, STUDENT, "account-provisioning",
            "password", "fictional-rotated-password",
        )
        self.assertEqual(
            self.vault.values[STUDENT.account_ref]["password"],
            "fictional-rotated-password",
        )

    def test_only_official_provisioner_can_revoke_credentials(self):
        with self.assertRaisesRegex(CredentialAccessDenied, "official provisioner"):
            self.vault.revoke_account_credential(
                USER_REPO, TENANT, STUDENT, "fixture revoke"
            )
        self.vault.revoke_account_credential(
            PROVISIONER, TENANT, STUDENT, "fixture revoke"
        )
        self.assertEqual(self.vault.accounts[STUDENT.account_ref].lifecycle_status, "revoked")
        self.assertNotIn(STUDENT.account_ref, self.vault.values)

    def test_provider_outage_fails_closed(self):
        self.vault.available = False
        with self.assertRaises(CredentialProviderUnavailable):
            self.vault.get_account_credential(
                OFFICIAL, TENANT, STUDENT, "student-login", "username"
            )

    def test_audit_records_never_include_secret_values(self):
        self.vault.get_account_credential(
            OFFICIAL, TENANT, STUDENT, "student-login", "password"
        )
        serialized = repr(self.vault.audit)
        self.assertNotIn("fictional-student-password", serialized)
        self.assertNotIn("fictional-owner-password", serialized)

    def test_no_bulk_list_or_export_method_is_exposed(self):
        self.assertFalse(hasattr(self.vault, "list_all_credentials"))
        self.assertFalse(hasattr(self.vault, "export_credentials"))



    def test_official_workload_repository_identity_mismatch_is_denied(self):
        mismatch = replace(OFFICIAL, repository_id="wrong-official-repo-id")
        with self.assertRaises(CredentialAccessDenied):
            self.vault.get_account_credential(
                mismatch, TENANT, STUDENT, "student-login", "username"
            )

    def test_account_pool_supports_at_least_300_student_references(self):
        accounts = [
            AccountRecord(
                tenant_id=TENANT,
                account_ref=f"student-{number:03d}",
                role="student",
                synthetic_alias=f"QA_STUDENT_{number:03d}",
                lifecycle_status="active",
                vault_secret_ref=f"fixture-vault/student-{number:03d}",
                allowed_suite_ids=frozenset({"student-login"}),
            )
            for number in range(1, 301)
        ]
        values = {
            account.account_ref: {
                "username": f"fixture-student-{number:03d}",
                "password": f"fictional-password-{number:03d}",
            }
            for number, account in enumerate(accounts, start=1)
        }
        pool = InMemoryFakeVault(self.policy, accounts, values)
        self.assertEqual(len(pool.accounts), 300)
        self.assertEqual(
            pool.get_account_credential(
                OFFICIAL, TENANT, accounts[-1], "student-login", "username"
            ),
            "fixture-student-300",
        )


if __name__ == "__main__":
    unittest.main()
