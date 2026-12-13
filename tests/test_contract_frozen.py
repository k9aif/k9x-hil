"""k9x-hil 1.7.0 -- the task contract k9x.hil.task/v1 is frozen.

Property: from 1.7.0, the first stable release, a producer written against k9x.hil.task/v1 keeps working on every
later 1.x release. The published schema and the schema HIL enforces must stay exactly the v1 schema released in
1.6.0. A change that would break producers ships as a new contract (k9x.hil.task/v2) in a new file, never as an edit
to this one. The hash is of the canonical JSON (sorted keys, no whitespace), so reformatting the file passes and any
change to its meaning fails.

Test: change any keyword, type, required field or enum value in contract/k9x.hil.task.v1.schema.json and this fails.
"""

import hashlib
import json

from backend import routes, task_contract

V1_CANONICAL_SHA256 = "0ae2a8c30e0bfa7c1f59e93b0ea907e5ec2280a862478a0270cb0f0a8a0824d9"   # as released in 1.6.0


def _canonical_sha256(schema: dict) -> str:
    return hashlib.sha256(json.dumps(schema, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def test_published_v1_schema_is_unchanged():
    assert _canonical_sha256(json.loads(task_contract.SCHEMA_FILE.read_text())) == V1_CANONICAL_SHA256


def test_enforced_and_served_schema_is_the_frozen_v1():
    assert _canonical_sha256(task_contract.SCHEMA) == V1_CANONICAL_SHA256
    assert _canonical_sha256(routes.task_contract()) == V1_CANONICAL_SHA256
