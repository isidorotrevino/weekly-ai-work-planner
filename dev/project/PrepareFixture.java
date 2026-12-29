// SPDX-License-Identifier: GPL-3.0-only
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.time.Duration;
import java.time.Instant;
import java.util.Map;
import java.util.Properties;
import java.util.UUID;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;
import tools.jackson.databind.node.ObjectNode;
import io.github.isidorotrevino.planner.postgres.PlanningStore;
import io.github.isidorotrevino.planner.scheduler.CapacityScheduler;
import io.github.isidorotrevino.planner.scheduler.PlanningModel.Disposition;

/** Provision one reviewed synthetic task in a newly bootstrapped, isolated DEV instance. */
public class PrepareFixture {
    private static UUID id(JsonNode data, String key) {
        return UUID.fromString(data.get(key).asText());
    }

    private static void insertOne(Connection c, String statement, Object... values) throws SQLException {
        try (var query = c.prepareStatement(statement)) {
            for (int i = 0; i < values.length; i++) query.setObject(i + 1, values[i]);
            if (query.executeUpdate() != 1) throw new SQLException("Expected exactly one affected row");
        }
    }

    private static void linkSource(Connection c, UUID project, UUID requirement, UUID document, UUID revision,
                                   String type, String file, String hash, String key) throws SQLException {
        insertOne(c, "INSERT INTO source_documents(id,project_id,source_type,source_uri) VALUES(?,?,?,?)",
                  document, project, type, "urn:fixture:" + file);
        insertOne(c, "INSERT INTO source_revisions(id,document_id,sha256,content_ref) VALUES(?,?,?,?)",
                  revision, document, hash, "dev/project/" + file);
        insertOne(c, "UPDATE source_documents SET current_revision_id=? WHERE id=?", revision, document);
        insertOne(c, """
            INSERT INTO requirement_sources(project_id,requirement_id,document_id,revision_id,source_locator)
            VALUES(?,?,?,?,?)
            """, project, requirement, document, revision, key);
    }

    public static void main(String[] args) throws Exception {
        var json = JsonMapper.builder().build();
        Path output = Path.of("/public/fixture.json");
        var fixture = (ObjectNode) json.readTree(Files.readAllBytes(output));
        JsonNode packet = json.readTree(Files.readAllBytes(Path.of("/input/packet.json")));
        if (!"DEV".equals(fixture.get("scenario").asText())
                || !fixture.get("campaign").asText().startsWith("rehearsal-")) {
            throw new IllegalStateException("A fresh project rehearsal instance is required");
        }
        Properties props = new Properties();
        try (var stream = Files.newInputStream(Path.of("/config/service/service.properties"))) {
            props.load(stream);
        }
        UUID project = id(packet, "project_id"), task = id(packet, "task_id");
        UUID requirement = id(packet, "requirement_id"), epic = id(packet, "epic_id");
        UUID original = id(fixture, "operation_a"), account = id(fixture, "account_a");
        UUID operation = UUID.randomUUID();
        try (var c = DriverManager.getConnection(props.getProperty("jdbc.url"), props.getProperty("jdbc.user"),
                                                 props.getProperty("jdbc.password"))) {
            c.setAutoCommit(false);
            try (var check = c.createStatement(); var rows = check.executeQuery("""
                SELECT (SELECT count(*) FROM operations)=1
                   AND NOT EXISTS(SELECT FROM execution_attempts)
                   AND NOT EXISTS(SELECT FROM d2.effect_receipts)
                """)) {
                rows.next();
                if (!rows.getBoolean(1)) throw new IllegalStateException("Fixture already used");
            }
            insertOne(c, "INSERT INTO projects(id,code,name,workflow_type,priority) VALUES(?,'REHEARSAL','Project rehearsal','HYBRID','P1')", project);
            insertOne(c, "INSERT INTO requirements(id,project_id,requirement_key,title) VALUES(?,?,'BUSINESS-01',?)",
                      requirement, project, packet.get("requirement_title").asText());
            linkSource(c, project, requirement, id(packet, "document_id"), id(packet, "revision_id"),
                       "GENTLE_AI", "plan.md", packet.get("source_sha256").asText(), packet.get("source_key").asText());
            linkSource(c, project, requirement, id(packet, "business_document_id"), id(packet, "business_revision_id"),
                       "GOOGLE_DRIVE", "business.md", packet.get("business_sha256").asText(), "BUSINESS-01");
            insertOne(c, "INSERT INTO epics(id,project_id,epic_key,title) VALUES(?,?,'SETTLEMENT',?)",
                      epic, project, packet.get("epic_title").asText());
            insertOne(c, "INSERT INTO epic_requirements(epic_id,requirement_id,project_id) VALUES(?,?,?)",
                      epic, requirement, project);
            insertOne(c, """
                INSERT INTO external_bindings(provider,external_namespace,external_type,external_id,internal_type,internal_id)
                VALUES('SYNTHETIC_PLANE',?,'EPIC',?,'EPIC',?)
                """, project.toString(), packet.get("plane_epic_remote_id").asText(), epic);
            insertOne(c, "INSERT INTO tasks(id,project_id,epic_id,task_key,title,description) VALUES(?,?,?,?,?,?)",
                      task, project, epic, packet.get("source_key").asText(),
                      packet.get("title").asText(), packet.get("description").asText());
            insertOne(c, """
                INSERT INTO external_bindings(provider,external_namespace,external_type,external_id,internal_type,internal_id)
                VALUES('SYNTHETIC_PLANE',?,'TASK',?,'TASK',?)
                """, project.toString(), packet.get("plane_remote_id").asText(), task);
            insertOne(c, """
                UPDATE projects SET status='PAUSED', priority='P4'
                WHERE id=(SELECT project_id FROM tasks WHERE id=?)
                """, id(fixture, "task_a"));
            insertOne(c, """
                INSERT INTO operations(id,task_id,operation_type,idempotency_key,context_pack_sha256,context_pack_ref,policy_snapshot)
                SELECT ?,?,operation_type,?,context_pack_sha256,context_pack_ref,policy_snapshot
                FROM operations WHERE id=? AND task_id=?
                """, operation, task, operation.toString(), original, id(fixture, "task_a"));
            insertOne(c, """
                INSERT INTO d4.lab_intents(operation_id,context_bytes,consumed_units)
                SELECT ?,context_bytes,consumed_units FROM d4.lab_intents
                WHERE operation_id=? AND convert_from(context_bytes,'UTF8')::jsonb->>'fixture'='SUCCESS'
                """, operation, original);
            UUID resource;
            try (var query = c.prepareStatement("SELECT resource_id FROM d2.accounts WHERE id=?")) {
                query.setObject(1, account);
                try (var rows = query.executeQuery()) {
                    if (!rows.next()) throw new IllegalStateException("Fixture capacity account is missing");
                    resource = rows.getObject(1, UUID.class);
                }
            }
            // The scheduler computes from an immutable committed snapshot without SQL locks.
            c.commit();
            c.setAutoCommit(true);
            var store = new PlanningStore();
            var now = Instant.now();
            store.configure(c, UUID.randomUUID(), Map.ofEntries(
                Map.entry("action", "ESTIMATE"), Map.entry("reason", "Reviewed local fixture operation"),
                Map.entry("estimate_id", UUID.randomUUID()), Map.entry("operation_id", operation),
                Map.entry("resource_id", resource), Map.entry("units", Map.of(account, 10)),
                Map.entry("duration_ms", 900000), Map.entry("confidence", 1),
                Map.entry("calibration_ref", "fixture-v1"), Map.entry("provenance", "SYNTHETIC"),
                Map.entry("observed_at", now.minusSeconds(1)), Map.entry("valid_until", now.plus(Duration.ofDays(10)))));
            var capture = store.capture(c, UUID.randomUUID());
            var result = new CapacityScheduler().plan(capture.request(), capture.snapshot());
            var selected = result.decisions().stream().filter(d -> d.disposition() == Disposition.TENTATIVE).toList();
            if (selected.size() != 1 || !selected.getFirst().operationId().equals(operation)) {
                throw new IllegalStateException("Weekly plan did not select the reviewed task: " + result.decisions());
            }
            UUID plan = store.publish(c, UUID.randomUUID(), UUID.randomUUID(), capture, result);
            fixture.put("initial_plan", plan.toString());
            fixture.put("operation_a", operation.toString());
            fixture.put("task_a", task.toString());
        }
        Path staged = output.resolveSibling("project-fixture.next");
        Files.write(staged, json.writeValueAsBytes(fixture));
        Files.move(staged, output, StandardCopyOption.ATOMIC_MOVE, StandardCopyOption.REPLACE_EXISTING);
    }
}
