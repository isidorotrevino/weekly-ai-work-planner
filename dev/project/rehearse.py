# SPDX-License-Identifier: GPL-3.0-only
"""Exercise the fixed, reviewed project fixture on an isolated local Compose project."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import uuid

from dev.dev import JAVA, PG, ROOT, module
from source_ingest.offline import MemoryDrive, MemoryLab, MemoryPlane


HERE = Path(__file__).resolve().parent
PLAN_PIN = "ee1a8334ee44bd3994cb8155790c065c8d39da90b55679ca3964706778ff10f1"
BUSINESS_PIN = "d62803bb7620ce745ac02e08e730313caadb822255cda86a6310bec49baa6696"


def fixture_id(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:weekly-ai-planner:project-rehearsal:" + name))


def project_family(backlog, epic_id, epic, task_id, expected_task):
    """Apply the reviewed hierarchy to a snapshot of the synthetic destination."""
    task = backlog.get(task_id)
    if epic_id == task_id or task is None or any(task.get(k) != v for k, v in expected_task.items()):
        raise ValueError("Reviewed task differs from the destination.")
    if epic_id in backlog:
        if backlog[epic_id] == epic and task.get("parent_id") == epic_id:
            return backlog
        raise ValueError("The destination epic or parent link changed.")
    if task.get("parent_id") is not None:
        raise ValueError("Task already belongs to another epic.")
    return {**backlog, epic_id: dict(epic), task_id: dict(task, parent_id=epic_id)}


def reviewed_packet():
    plan = (HERE / "plan.md").read_bytes()
    business = (HERE / "business.md").read_bytes()
    if hashlib.sha256(plan).hexdigest() != PLAN_PIN or hashlib.sha256(business).hexdigest() != BUSINESS_PIN:
        raise ValueError("Source revision differs from the reviewed fixture.")
    ids = {key + "_id": fixture_id(key) for key in
           ("project", "document", "business_document", "revision", "business_revision",
            "requirement", "epic", "task")}
    plane = MemoryPlane(cas_supported=True)
    lab = MemoryLab(plane)
    capture = lab.capture(plan, ids["project_id"], ids["document_id"], profile="task-register.v1")
    drive = MemoryDrive()
    drive.seed("business", business, mime_type="application/vnd.google-apps.document")
    exported = lab.capture_drive(drive, "business", ids["project_id"], ids["business_document_id"],
                                 exported=True, profile="task-register.v1")
    lab.review("SOURCE", exported, expected_version=0, decision="ACCEPT", accept_observed_export=True)
    business_rows = lab.capture_artifact(exported)["preview"]["proposals"]
    if len(business_rows) != 1 or business_rows[0]["source_key"] != "BUSINESS-01":
        raise ValueError("Expected the reviewed business requirement.")
    source_key = "PLAN-01"
    lab.review("SOURCE", capture, expected_version=0, decision="ACCEPT")
    effect = lab.prepare_effect(capture, source_key, ids["task_id"], source_key, source_review_version=1)
    lab.review("EFFECT", effect, expected_version=0, decision="ACCEPT")
    receipt = lab.apply_effect(fixture_id("effect"), effect, review_version=1)
    if receipt["result"] != "SIMULATED_APPLIED":
        raise ValueError("Reviewed task was not applied in the fixture.")
    task = lab.entity(ids["task_id"])
    remote = fixture_id("plane-task")
    plane.seed(remote, {"name": "Unprojected fixture", "description": None})
    binding = fixture_id("binding")
    lab.bind_plane({"binding_id": binding, "internal_id": task["id"], "project_id": ids["project_id"],
                    "instance": "SYNTHETIC_PLANE", "workspace_id": "00000000-0000-4000-8000-000000000010",
                    "remote_project_id": "00000000-0000-4000-8000-000000000011", "remote_id": remote})
    projection = lab.prepare_projection(binding)
    lab.review("PROJECTION", projection, expected_version=0, decision="ACCEPT")
    command = fixture_id("projection")
    projected = lab.apply_projection(command, projection, review_version=1)
    if (projected["result"] != "SIMULATED_PROJECTED"
            or projected != lab.apply_projection(command, projection, review_version=1)
            or plane.read(remote) != {"name": task["title"], "description": task["description"]}):
        raise ValueError("Projection or replay did not match the reviewed task.")
    epic_remote = fixture_id("plane-epic")
    epic = {"kind": "EPIC", "internal_id": ids["epic_id"], "name": "Verify synthetic settlement",
            "description": business_rows[0]["fields"]["objective"]}
    reviewed_task = {"name": task["title"], "description": task["description"]}
    backlog = project_family({remote: plane.read(remote)}, epic_remote, epic, remote, reviewed_task)
    if (project_family(backlog, epic_remote, epic, remote, reviewed_task) is not backlog
            or backlog[remote]["parent_id"] != epic_remote):
        raise ValueError("The reviewed epic and its child did not survive projection replay.")
    return {**ids, "source_sha256": PLAN_PIN, "business_sha256": BUSINESS_PIN,
            "source_key": source_key, "title": task["title"], "description": task["description"],
            "epic_title": epic["name"], "plane_epic_remote_id": epic_remote,
            "requirement_title": business_rows[0]["fields"]["item"],
            "plane_projection": projected["manifest_sha256"], "plane_remote_id": remote,
            "plane_backlog": backlog}


def accepted_result(audit, fixture, packet):
    operation = fixture["operation_a"]
    rows = [r for r in audit["operations"] if r["id"] == operation]
    attempt, = audit["attempts"]
    acceptance, = audit["acceptance"]
    effect, = audit["effects"]
    reservation, = audit["reservations"]
    if (len(rows) != 1 or rows[0]["task_id"] != packet["task_id"] or rows[0]["state"] != "COMPLETED"
            or any(r["operation_id"] != operation for r in (attempt, effect, reservation))
            or acceptance["attempt_id"] != attempt["id"] or acceptance["evidence_type"] != "ACCEPTANCE_PASS"
            or effect["status"] != "APPLIED"):
        raise ValueError("The accepted operation does not match the projected task.")
    scheduled = [s for s in audit["schedule"] if s["planning_run_id"] == fixture["initial_plan"]
                 and s["operation_id"] == operation and s["task_id"] == packet["task_id"]
                 and s["resource_id"] == attempt["resource_id"]]
    delivery, = audit["deliveries"]
    if (len(scheduled) != 1 or delivery["attempt_id"] != attempt["id"]
            or delivery["worker_id"] != attempt["worker_id"]):
        raise ValueError("The delivery does not match the published schedule.")
    return {"operation": operation, "task": rows[0]["task_id"], "attempt": attempt["id"],
            "worker": attempt["worker_id"], "delivery": delivery["id"], "reservation": reservation["id"],
            "effect": effect["id"], "artifact": acceptance["artifact_id"]}


def check_lineage(case, packet, backlog_path):
    backlog = json.loads(backlog_path.read_text())
    parent = backlog[packet["plane_remote_id"]]["parent_id"]
    if parent != packet["plane_epic_remote_id"] or backlog[parent]["internal_id"] != packet["epic_id"]:
        raise ValueError("Destination task does not belong to the reviewed epic.")
    rows = case.compose(
        "exec", "-T", "db", "psql", "-XAt", "-U", "d4_owner", "-d", "postgres",
        "-v", "ON_ERROR_STOP=1", "-c",
        """SELECT json_build_array(t.id, t.title, t.description, b.external_id,
                                   e.id, e.title, eb.external_id, q.id, q.title, d.id, v.id, v.sha256)
           FROM tasks t JOIN epics e ON e.id = t.epic_id
           JOIN external_bindings b ON b.internal_id = t.id AND b.provider = 'SYNTHETIC_PLANE'
                                  AND b.internal_type = 'TASK' AND b.external_namespace = t.project_id::text
           JOIN epic_requirements eq ON eq.epic_id = e.id
           JOIN external_bindings eb ON eb.internal_id = e.id AND eb.provider = b.provider
                                    AND eb.internal_type = 'EPIC' AND eb.external_namespace = b.external_namespace
           JOIN requirements q ON q.id = eq.requirement_id
           JOIN requirement_sources rs ON rs.requirement_id = q.id
           JOIN source_revisions v ON v.id = rs.revision_id
           JOIN source_documents d ON d.id = v.document_id AND d.current_revision_id = v.id
           WHERE t.project_id = q.project_id AND d.project_id = t.project_id"""
    ).stdout.splitlines()
    child = backlog[packet["plane_remote_id"]]
    common = [packet["task_id"], child["name"], child["description"], packet["plane_remote_id"],
              backlog[parent]["internal_id"], backlog[parent]["name"], parent,
              packet["requirement_id"], packet["requirement_title"]]
    expected = [common + [packet[key] for key in keys] for keys in
                (("document_id", "revision_id", "source_sha256"),
                 ("business_document_id", "business_revision_id", "business_sha256"))]
    if sorted(map(json.loads, rows)) != sorted(expected):
        raise ValueError("The scheduled task lost its source lineage.")


def main():
    packet = reviewed_packet()
    name = "rehearsal-" + uuid.uuid4().hex[:12]
    run = ROOT / "run_data" / name
    run.mkdir(mode=0o700, parents=True)
    print(f"Project rehearsal: {run.relative_to(ROOT)}", flush=True)
    inputs = run / "input"
    inputs.mkdir()
    backlog_path = run / "plane-backlog.json"
    backlog_path.write_text(json.dumps(packet.pop("plane_backlog"), indent=2) + "\n")
    (inputs / "packet.json").write_text(json.dumps(packet, indent=2) + "\n")
    # build.sh tags by directory name; keep that name unique across concurrent rehearsals.
    image_dir = run / "build" / name
    subprocess.run(["bash", ROOT / "dev/build.sh", image_dir],
                   env=dict(os.environ, DEV_BUILD_OFFLINE="1"), check=True)
    image = (image_dir / "image-tag.txt").read_text().strip()
    identity = run / "identity"
    module("project_config", ROOT / "testing/D4/lab-config.py").prepare(identity, "DEV", name)
    state = run / "state"
    state.mkdir()
    env = dict(os.environ, DEV_STATE=str(state), LAB_CASE_DIR=str(identity), LAB_IMAGE=image,
               PG_IMAGE=PG, LAB_UID=str(os.getuid()), LAB_GID=str(os.getgid()))
    base = ["docker", "compose", "--env-file", "/dev/null", "-f", str(ROOT / "compose.dev.yaml"), "-p", name]

    def compose(*args):
        subprocess.run(base + list(args), env=env, check=True)

    services = ["control-plane", "effect-receiver", "worker-a", "worker-b", "verifier", "driver"]
    try:
        compose("up", "-d", "--wait", "db")
        compose("run", "--rm", "migrate")
        (inputs / "PrepareFixture.java").write_bytes((HERE / "PrepareFixture.java").read_bytes())
        compose("run", "--rm", "--volume", f"{inputs}:/input:ro", "--entrypoint", "java", "migrate",
                "-cp", "/app/classes:/app/lib/*", "/input/PrepareFixture.java")
        compose("up", "-d", "--wait", "--wait-timeout", "180", *services)
        lab = module("project_lab", ROOT / "testing/D4/lab-scenarios.py")
        case = lab.Case.__new__(lab.Case)
        case.env, case.base, case.run, case.path, case.checks = env, base, run, identity, []
        case.scenario, case.campaign = "DEV", name
        case.fixture = json.loads((identity / "public/fixture.json").read_text())
        check_lineage(case, packet, backlog_path)
        case.api("worker-a", "/lab/run", {})
        case.complete(case.phase(["CALLBACK_CONFIRMED"]))
        audit = case.audit()
        result = accepted_result(audit, case.fixture, packet)
        case.ledger(audit, case.fixture["account_a"], 0, 8)
        compose("restart", *services)
        compose("up", "-d", "--wait", "--wait-timeout", "180", *services)
        after = case.audit()
        check_lineage(case, packet, backlog_path)
        if accepted_result(after, case.fixture, packet) != result or audit["journal"] != after["journal"]:
            raise ValueError("Restart changed accepted work or its accounting.")
        case.ledger(after, case.fixture["account_a"], 0, 8)
        summary = {"scope": "fixed synthetic project", "source_sha256": PLAN_PIN,
                   "business_sha256": BUSINESS_PIN, "project": packet["project_id"],
                   "requirement": packet["requirement_id"], "epic": packet["epic_id"],
                   "plane_remote_id": packet["plane_remote_id"],
                   "plane_epic_remote_id": packet["plane_epic_remote_id"],
                   "projection": packet["plane_projection"], "plan": case.fixture["initial_plan"],
                   **result, "units_consumed": 8, "restart_preserved": True,
                   "postgres_image": PG, "base_image": JAVA}
    finally:
        compose("down")
    (run / "result.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("PASS:", (run / "result.json").relative_to(ROOT))


if __name__ == "__main__":
    main()
