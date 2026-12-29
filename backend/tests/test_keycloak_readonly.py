from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_infra_keycloak_prebuilds_before_readonly_start():
    compose = (ROOT / "docker-compose.infra.yml").read_text()
    service = compose.split("  keycloak:\n", 1)[1].split("\nnetworks:", 1)[0]
    assert "read_only: true" in service
    assert "dockerfile: Dockerfile.keycloak" in service
    assert 'command: ["start", "--optimized"]' in service
    assert 'KC_HTTP_ENABLED: "true"' in service
    assert 'KC_HOSTNAME_STRICT: "false"' in service
    assert "KC_DB: dev-file" in service
    dockerfile = (ROOT / "Dockerfile.keycloak").read_text()
    assert "RUN /opt/keycloak/bin/kc.sh build --db=dev-file" in dockerfile
    assert "/opt/keycloak/lib" not in service
