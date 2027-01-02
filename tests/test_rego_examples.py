"""Evaluate the Rego examples in the guide. Skipped when ``opa`` is not installed."""

import json
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
OPA = shutil.which("opa")
REGO_BLOCK_RE = re.compile(r"^ *```rego\n(?P<code>.*?)^ *```$", re.M | re.S)

PIPELINE = "infrastructure-as-code/how-do-you-run-terraform-through-a-ci-cd-pipeline.md"
TAGS = "devsecops/how-do-you-scan-infrastructure-as-code-before-it-is-applied.md"
ENCRYPTION = (
    "security-and-compliance/what-are-soc-2-iso-27001-and-hipaa-compliance-frameworks"
    "-and-how-is-compliance-as-code-implemented.md"
)
POD = "security-and-compliance/what-is-compliance-as-code.md"


def deny(page: str, document: dict) -> list[str]:
    """Return the messages of the ``deny`` rule in the page's Rego example."""
    (code,) = REGO_BLOCK_RE.findall((REPO_ROOT / page).read_text(encoding="utf-8"))
    package = re.search(r"^ *package (\S+)", code, re.M)[1]
    with tempfile.TemporaryDirectory() as directory:
        policy = Path(directory) / "policy.rego"
        policy.write_text(textwrap.dedent(code), encoding="utf-8")
        result = subprocess.run(
            [OPA, "eval", "--format=json", "--stdin-input", "--data", str(policy), f"data.{package}.deny"],
            input=json.dumps(document),
            capture_output=True,
            text=True,
            check=True,
        )
    return json.loads(result.stdout)["result"][0]["expressions"][0]["value"]


def plan(address: str, actions: list[str], after: dict | None) -> dict:
    """Return a Terraform plan with one change."""
    resource_type = address.split(".")[-2]
    change = {"address": address, "type": resource_type, "change": {"actions": actions, "after": after}}
    return {"resource_changes": [change]}


@unittest.skipIf(OPA is None, "opa is not installed")
class RegoExamplesTest(unittest.TestCase):
    def test_database_deletion_is_denied(self) -> None:
        for address in ("aws_db_instance.root", "module.orders.aws_db_instance.this", "aws_rds_cluster.main"):
            for actions, after in ((["delete"], None), (["delete", "create"], {}), (["create", "delete"], {})):
                with self.subTest(address=address, actions=actions):
                    message = f"refusing to delete a database: {address}"
                    self.assertEqual(deny(PIPELINE, plan(address, actions, after)), [message])
        self.assertEqual(deny(PIPELINE, plan("aws_db_instance.root", ["update"], {})), [])
        self.assertEqual(deny(PIPELINE, plan("aws_instance.web", ["delete"], None)), [])

    def test_ssh_open_to_the_world_is_denied(self) -> None:
        for protocol, first, last, kind, cidr, denied in (
            ("tcp", 22, 22, "ingress", "0.0.0.0/0", True),
            ("tcp", 0, 65535, "ingress", "0.0.0.0/0", True),
            ("tcp", 443, 443, "ingress", "0.0.0.0/0", False),
            ("tcp", 22, 22, "ingress", "10.0.0.0/8", False),
            ("tcp", 0, 65535, "egress", "0.0.0.0/0", False),
            ("-1", 0, 0, "ingress", "0.0.0.0/0", True),
            ("-1", 0, 0, "ingress", "10.0.0.0/8", False),
            ("-1", 0, 0, "egress", "0.0.0.0/0", False),
        ):
            with self.subTest(protocol=protocol, first=first, last=last, kind=kind, cidr=cidr):
                after = {
                    "type": kind,
                    "protocol": protocol,
                    "from_port": first,
                    "to_port": last,
                    "cidr_blocks": [cidr],
                }
                result = deny(PIPELINE, plan("aws_security_group_rule.r", ["create"], after))
                self.assertEqual(bool(result), denied)

    def test_only_taggable_resources_need_tags(self) -> None:
        self.assertEqual(deny(TAGS, plan("aws_route.r", ["create"], {"route_table_id": "rtb-1"})), [])
        self.assertEqual(len(deny(TAGS, plan("aws_instance.web", ["create"], {"tags": None}))), 1)
        self.assertEqual(len(deny(TAGS, plan("aws_instance.web", ["create"], {"tags": {"owner": "a"}}))), 1)
        tags = {"owner": "a", "cost_center": "b", "data_classification": "c"}
        self.assertEqual(deny(TAGS, plan("aws_instance.web", ["create"], {"tags": tags})), [])

    def test_encryption_is_not_checked_on_deletion(self) -> None:
        self.assertEqual(deny(ENCRYPTION, plan("aws_db_instance.db", ["delete"], None)), [])
        for actions in (["create"], ["update"], ["delete", "create"]):
            with self.subTest(actions=actions):
                after = {"storage_encrypted": False}
                self.assertEqual(len(deny(ENCRYPTION, plan("aws_db_instance.db", actions, after))), 1)
                after = {"storage_encrypted": True}
                self.assertEqual(deny(ENCRYPTION, plan("aws_db_instance.db", actions, after)), [])

    def test_pod_level_setting_and_init_containers(self) -> None:
        def denied(pod: bool | None, container: bool | None, field: str = "containers") -> bool:
            def context(value: bool | None) -> dict:
                return {} if value is None else {"securityContext": {"runAsNonRoot": value}}

            spec = {"containers": [], field: [{"name": "app", **context(container)}], **context(pod)}
            request = {"kind": {"kind": "Pod"}, "object": {"spec": spec}}
            return bool(deny(POD, {"request": request}))

        for field in ("containers", "initContainers"):
            for pod, container, expected in (
                (None, None, True),
                (None, True, False),
                (None, False, True),
                (True, None, False),
                (True, False, True),
                (False, True, False),
            ):
                with self.subTest(field=field, pod=pod, container=container):
                    self.assertEqual(denied(pod, container, field), expected)


if __name__ == "__main__":
    unittest.main()
