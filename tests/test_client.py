"""Unit tests for FortiGateClient using httpx.MockTransport."""

from __future__ import annotations

import logging
from pathlib import Path

import httpx
import pytest

from fortios_api import (
    AuthenticationError,
    FortiGateApiError,
    FortiGateClient,
    FortiGateConnectionError,
    FortiGateTimeoutError,
    FortiGateTransaction,
    InternalServerError,
    NotFoundError,
    RateLimitError,
    endpoints,
)
from fortios_api.client import _normalize_base_url, resolve_path


def _mock_client(handler, **kwargs) -> FortiGateClient:
    """Create a FortiGateClient wired to an httpx.MockTransport."""
    return FortiGateClient(
        host="192.0.2.99",
        token="test-token",
        transport=httpx.MockTransport(handler),
        **kwargs,
    )


def test_normalize_base_url() -> None:
    assert _normalize_base_url("192.0.2.99") == "https://192.0.2.99"
    assert _normalize_base_url("192.0.2.99", port=8443) == "https://192.0.2.99:8443"
    assert _normalize_base_url("https://fw.example.com:8443/api/v2") == "https://fw.example.com:8443"


def test_resolve_path() -> None:
    assert resolve_path(endpoints.CmdbFirewall.POLICY) == "/api/v2/cmdb/firewall/policy"
    assert resolve_path(endpoints.CmdbFirewall.POLICY, resource_id=10) == "/api/v2/cmdb/firewall/policy/10"
    assert (
        resolve_path(endpoints.CmdbFirewall.ADDRESS, resource_id="LAN Net") == "/api/v2/cmdb/firewall/address/LAN%20Net"
    )
    assert resolve_path(endpoints.LogSource.VIRUS_ARCHIVE, resource_id="memory") == "/api/v2/log/memory/virus/archive"
    assert (
        resolve_path(endpoints.LogSource.RAW, resource_id={"source": "disk", "type": "traffic"})
        == "/api/v2/log/disk/traffic/raw"
    )
    assert resolve_path(endpoints.LogSearch.STATUS, resource_id="sess-42") == ("/api/v2/log/search/status/sess-42")
    assert resolve_path(endpoints.LogSearch.ABORT, resource_id={"session_id": "sess-42"}) == (
        "/api/v2/log/search/abort/sess-42"
    )
    assert resolve_path("/api/v2/log/search/status/:session_id", resource_id="sess-42") == (
        "/api/v2/log/search/status/sess-42"
    )
    with pytest.raises(ValueError):
        resolve_path(endpoints.LogSource.VIRUS_ARCHIVE)
    with pytest.raises(ValueError):
        resolve_path(endpoints.LogSearch.STATUS)


def test_config_ini_loading(tmp_path: Path) -> None:
    ini_file = tmp_path / "config.ini"
    ini_file.write_text(
        "[fortios]\n"
        "host = 10.0.0.1\n"
        "token = default-tok\n"
        "port = 8443\n"
        "vdom = root\n"
        "verify_ssl = false\n"
        "timeout = 15.0\n\n"
        "[branch]\n"
        "host = branch.example.com\n"
        "token = branch-tok\n",
        encoding="utf-8",
    )

    with FortiGateClient(config_path=ini_file) as client:
        assert client.base_url == "https://10.0.0.1:8443"
        assert client.vdom == "root"

    with FortiGateClient(config_path=ini_file, profile="branch") as branch_client:
        assert branch_client.base_url == "https://branch.example.com"


def test_get_policies_and_addresses_with_vdom() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        if request.url.path == "/api/v2/cmdb/firewall/policy":
            return httpx.Response(200, json={"results": [{"policyid": 1, "name": "Allow_LAN"}]})
        if request.url.path == "/api/v2/cmdb/firewall/address":
            return httpx.Response(200, json={"results": [{"name": "LAN_10", "subnet": "10.0.0.0 255.255.255.0"}]})
        return httpx.Response(404, json={"status": "error"})

    with _mock_client(handler, vdom="root") as client:
        policies = client.get(endpoints.CmdbFirewall.POLICY)
        addresses = client.get(endpoints.CmdbFirewall.ADDRESS, vdom="dmz")
        client.get(endpoints.CmdbFirewall.POLICY, vdom="dmz", params={"vdom": "tenant"})

    assert policies["results"][0]["policyid"] == 1
    assert addresses["results"][0]["name"] == "LAN_10"
    assert seen[0].headers["Authorization"] == "Bearer test-token"
    assert seen[0].url.params["vdom"] == "root"
    assert seen[1].url.params["vdom"] == "dmz"
    assert seen[2].url.params["vdom"] == "tenant"


def test_retry_transport_logs_attempt_and_retries_custom_transport(caplog: pytest.LogCaptureFixture) -> None:
    attempts = 0

    def handler(_request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(503, request=_request)
        return httpx.Response(200, json={"status": "success"})

    caplog.set_level(logging.DEBUG, logger="fortios_api.client")
    with _mock_client(handler, max_retries=1) as client:
        assert client.get(endpoints.CmdbFirewall.POLICY) == {"status": "success"}

    assert attempts == 2
    retry_record = next(record for record in caplog.records if record.msg == "Retrying FortiOS request")
    assert retry_record.__dict__["fortios_retry_attempt"] == 1
    assert retry_record.__dict__["fortios_retry_method"] == "GET"
    assert retry_record.__dict__["fortios_retry_status_code"] == 503


def test_explicit_vdom_and_transaction_header_precedence() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        action = request.url.params.get("action")
        if action == "transaction-start":
            return httpx.Response(200, json={"status": "success", "results": {"transaction-id": 19}})
        return httpx.Response(200, json={"status": "success"})

    with (
        _mock_client(handler, vdom="root") as client,
        client.transaction(vdom="transaction-vdom") as tx,
    ):
        tx.request(
            "POST",
            endpoints.CmdbSystem.INTERFACE,
            vdom="call-vdom",
            params={"vdom": "params-vdom"},
            headers={"x-transaction-id": "explicit-id"},
        )
        tx.request("POST", endpoints.CmdbSystem.INTERFACE, vdom="call-vdom")

    assert seen[0].url.params["vdom"] == "transaction-vdom"
    assert seen[1].url.params["vdom"] == "params-vdom"
    assert seen[1].headers["x-transaction-id"] == "explicit-id"
    assert seen[2].url.params["vdom"] == "call-vdom"
    assert seen[2].headers["x-transaction-id"] == "19"
    assert seen[3].url.params["vdom"] == "transaction-vdom"


def test_transaction_start_requires_transaction_id() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"status": "success", "results": {}})

    with _mock_client(handler) as client, pytest.raises(FortiGateApiError, match="Missing 'transaction-id'"):
        client.transaction_start()


def test_schema_and_move_helpers() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"status": "success"})

    with _mock_client(handler) as client:
        client.schema(endpoints.CmdbFirewall.POLICY)
        client.move(endpoints.CmdbFirewall.POLICY, resource_id=5, before=1)

    assert seen[0].method == "GET"
    assert seen[0].url.params["action"] == "schema"
    assert seen[1].method == "PUT"
    assert seen[1].url.path == "/api/v2/cmdb/firewall/policy/5"
    assert seen[1].url.params["action"] == "move"
    assert seen[1].url.params["before"] == "1"


def test_error_mapping_and_network_errors() -> None:
    def auth_err(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, json={"cli_error": "Invalid token"})

    with _mock_client(auth_err) as client:
        with pytest.raises(AuthenticationError) as exc_info:
            client.test_connection()
        assert exc_info.value.status_code == 401
        assert "Invalid token" in str(exc_info.value)

    def not_found(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"error": -3})

    with _mock_client(not_found) as client, pytest.raises(NotFoundError):
        client.get(endpoints.CmdbFirewall.POLICY, resource_id=9999)

    def timeout_handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("timed out")

    with _mock_client(timeout_handler) as client, pytest.raises(FortiGateTimeoutError):
        client.get(endpoints.CmdbFirewall.POLICY)

    def conn_handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("refused")

    with _mock_client(conn_handler) as client, pytest.raises(FortiGateConnectionError):
        client.get(endpoints.CmdbFirewall.POLICY)


def test_get_filtering_sorting_paging_formatting() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"results": []})

    with _mock_client(handler) as client:
        client.get(
            endpoints.CmdbFirewall.POLICY,
            filters=["schedule==always", "action==accept,action==deny"],
            sort=["policyid,dsc", "name,asc"],
            start=4,
            count=3,
            fields=["policyid", "srcintf", "action"],
        )

    params = seen[0].url.params
    assert params.get_list("filter") == ["schedule==always", "action==accept,action==deny"]
    assert params.get_list("sort") == ["policyid,dsc", "name,asc"]
    assert params["start"] == "4"
    assert params["count"] == "3"
    assert params["format"] == "policyid|srcintf|action"


def test_request_strips_none_params() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"results": []})

    with _mock_client(handler) as client:
        client.request("GET", endpoints.CmdbFirewall.POLICY, params={"count": 5, "start": None, "format": None})

    assert dict(seen[0].url.params) == {"count": "5"}


def test_transaction_commit_and_show() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        action = request.url.params.get("action")
        if action == "transaction-start":
            return httpx.Response(200, json={"status": "success", "results": {"transaction-id": 19}})
        if action == "transaction-show":
            return httpx.Response(200, json={"status": "success", "results": ["config system interface"]})
        if action == "transaction-commit":
            return httpx.Response(200, json={"status": "success"})
        return httpx.Response(200, json={"status": "success", "mkey": "officeNetwork"})

    with _mock_client(handler, vdom="root") as client, client.transaction(timeout=60) as tx:
        tx.post(endpoints.CmdbSystem.INTERFACE, json={"name": "officeNetwork", "vlanid": 10})
        tx.post(endpoints.CmdbFirewall.POLICY, json={"policyid": 0})
        staged = tx.show()

    assert staged["results"] == ["config system interface"]
    assert seen[0].url.params["action"] == "transaction-start"
    assert seen[1].headers["X-TRANSACTION-ID"] == "19"
    assert seen[2].headers["X-TRANSACTION-ID"] == "19"
    assert seen[3].url.params["action"] == "transaction-show"
    assert seen[3].url.params["transaction-id"] == "19"
    assert seen[4].url.params["action"] == "transaction-commit"


def test_transaction_auto_aborts_on_error() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        action = request.url.params.get("action")
        if action == "transaction-start":
            return httpx.Response(200, json={"status": "success", "results": {"transaction-id": 23}})
        if action == "transaction-abort":
            return httpx.Response(200, json={"status": "success"})
        if request.url.path == "/api/v2/cmdb/firewall/policy":
            return httpx.Response(
                500,
                json={"status": "error", "error": -651, "cli_error": "node_check_object fail!"},
            )
        return httpx.Response(200, json={"status": "success"})

    with (
        _mock_client(handler, vdom="root") as client,
        pytest.raises(InternalServerError),
        client.transaction(timeout=60) as tx,
    ):
        tx.post(endpoints.CmdbSystem.INTERFACE, json={"name": "officeNetwork"})
        tx.post(endpoints.CmdbFirewall.POLICY, json={"srcintf": [{"name": "missing"}]})

    actions = [req.url.params.get("action") for req in seen]
    assert actions == ["transaction-start", None, None, "transaction-abort"]


def test_transaction_aborts_after_nested_exception_and_cannot_be_reused() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        if request.url.params.get("action") == "transaction-start":
            return httpx.Response(200, json={"status": "success", "results": {"transaction-id": 29}})
        return httpx.Response(200, json={"status": "success"})

    def fail_from_nested_call(tx: FortiGateTransaction) -> None:
        tx.post(endpoints.CmdbSystem.INTERFACE, json={"name": "nested"})
        raise ValueError("nested failure")

    transaction: FortiGateTransaction | None = None
    with (
        _mock_client(handler) as client,
        pytest.raises(ValueError, match="nested failure"),
        client.transaction() as tx,
    ):
        transaction = tx
        fail_from_nested_call(tx)

    assert [request.url.params.get("action") for request in seen] == [
        "transaction-start",
        None,
        "transaction-abort",
    ]
    assert transaction is not None
    with pytest.raises(RuntimeError, match="not active"):
        transaction.post(endpoints.CmdbSystem.INTERFACE, json={"name": "reuse"})


def test_transaction_commit_failure_attempts_abort_and_preserves_error() -> None:
    actions: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        action = request.url.params.get("action")
        actions.append(action)
        if action == "transaction-start":
            return httpx.Response(200, json={"status": "success", "results": {"transaction-id": 31}})
        if action == "transaction-commit":
            return httpx.Response(500, json={"status": "error", "cli_error": "commit failed"})
        return httpx.Response(200, json={"status": "success"})

    with (
        _mock_client(handler) as client,
        pytest.raises(InternalServerError, match="commit failed"),
        client.transaction(),
    ):
        pass

    assert actions == ["transaction-start", "transaction-commit", "transaction-abort"]


def test_download_returns_raw_bytes_and_streams_to_file(tmp_path: Path) -> None:
    binary_payload = b"\x89PNG\r\n\x1a\n\xff\xfe\x00\x01"
    seen: list[tuple[str, str, dict[str, str]]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.method, request.url.path, dict(request.url.params)))
        if request.url.path == "/api/v2/monitor/system/config/backup":
            return httpx.Response(200, content=binary_payload)
        if request.url.path == "/api/v2/log/disk/traffic/archive-download":
            return httpx.Response(200, content=binary_payload)
        return httpx.Response(404, json={"status": "error", "error": -3, "cli_error": "missing"})

    with _mock_client(handler, vdom="root") as client:
        raw = client.download(endpoints.MonitorSystem.CONFIG_BACKUP, json={"scope": "global", "destination": "file"})
        assert raw == binary_payload

        dest = tmp_path / "sub" / "backup.conf"
        saved = client.download(
            endpoints.MonitorSystem.CONFIG_BACKUP,
            output_path=dest,
            json={"scope": "global", "destination": "file"},
        )
        assert saved == dest
        assert dest.read_bytes() == binary_payload

        archive_dest = tmp_path / "archive.pcap"
        client.download(
            endpoints.LogSource.ARCHIVE_DOWNLOAD,
            resource_id={"source": "disk", "type": "traffic"},
            params={"mkey": "42"},
            output_path=archive_dest,
        )
        assert archive_dest.read_bytes() == binary_payload

        missing_dest = tmp_path / "should_not_exist.bin"
        with pytest.raises(NotFoundError) as exc_info:
            client.download(endpoints.MonitorSystem.DEBUG_DOWNLOAD, output_path=missing_dest)
        assert not missing_dest.exists()
        assert exc_info.value.cli_error == "missing"
        assert exc_info.value.error_code == -3

    assert seen[0][0] == "POST"
    assert seen[1][0] == "POST"
    assert seen[2][0] == "GET"
    assert seen[2][2]["mkey"] == "42"
    assert seen[2][2]["vdom"] == "root"


def test_exception_attributes_cli_error_error_code_and_retry_after() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/v2/cmdb/firewall/policy":
            return httpx.Response(
                500,
                json={"status": "error", "error": -651, "cli_error": "invalid interface"},
            )
        return httpx.Response(429, headers={"Retry-After": "12.5"}, json={"status": "error", "error": "rate_limit"})

    with _mock_client(handler, max_retries=0) as client:
        with pytest.raises(InternalServerError) as server_exc:
            client.post(endpoints.CmdbFirewall.POLICY, json={"policyid": 0})
        assert server_exc.value.cli_error == "invalid interface"
        assert server_exc.value.error_code == -651

        with pytest.raises(RateLimitError) as rate_exc:
            client.get(endpoints.MonitorSystem.STATUS)
        assert rate_exc.value.retry_after == 12.5
        assert rate_exc.value.error_code == "rate_limit"


def test_retry_backoff_and_safe_methods() -> None:
    post_calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal post_calls
        post_calls += 1
        return httpx.Response(503, headers={"Retry-After": "0"}, json={"status": "error"})

    with _mock_client(handler, max_retries=2) as client:
        retry = client._client._transport.retry  # type: ignore[attr-defined]
        assert retry.backoff_factor == 0.5
        assert retry.backoff_jitter == 1.0
        assert retry.max_backoff_wait == 120.0
        assert "POST" not in retry.allowed_methods
        assert "GET" in retry.allowed_methods
        with pytest.raises(FortiGateApiError):
            client.post(endpoints.CmdbFirewall.POLICY, json={"name": "p1"})
    assert post_calls == 1


def test_event_hooks_observe_request_and_response() -> None:
    observed: list[tuple[str, str | int]] = []
    hooks = {
        "request": [lambda request: observed.append(("request", request.method))],
        "response": [lambda response: observed.append(("response", response.status_code))],
    }

    with FortiGateClient(
        host="fortigate.example.com",
        token="token",
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={"results": []})),
        event_hooks=hooks,
    ) as client:
        assert client.get(endpoints.MonitorSystem.STATUS) == {"results": []}

    assert observed == [("request", "GET"), ("response", 200)]

    with pytest.raises(ValueError, match="Unsupported HTTP event hook"):
        FortiGateClient(host="fortigate.example.com", token="token", event_hooks={"invalid": [lambda _: None]})


def test_warns_when_default_transport_disables_tls_verification(caplog: pytest.LogCaptureFixture) -> None:
    with (
        caplog.at_level("WARNING", logger="fortios_api.client"),
        FortiGateClient(host="fortigate.example.com", token="token"),
    ):
        pass

    assert "TLS certificate verification is disabled" in caplog.text


def test_http_200_logical_error_body_raises() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/policy"):
            return httpx.Response(
                200,
                json={"status": "error", "http_status": 500, "error": -651, "cli_error": "invalid"},
            )
        return httpx.Response(200, json={"status": "error", "error": -1, "message": "failed"})

    with _mock_client(handler, max_retries=0) as client:
        with pytest.raises(InternalServerError) as exc1:
            client.get(endpoints.CmdbFirewall.POLICY)
        assert exc1.value.error_code == -651
        assert exc1.value.error == "-651"
        assert exc1.value.code == -651
        assert exc1.value.cli_error == "invalid"

        with pytest.raises(FortiGateApiError) as exc2:
            client.get(endpoints.MonitorSystem.STATUS)
        assert exc2.value.error_code == -1


def test_download_atomic_cleans_temp_file_on_stream_error(tmp_path: Path) -> None:
    class FailingStream(httpx.SyncByteStream):
        def __iter__(self):
            yield b"partial"
            raise httpx.ReadError("boom")

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, stream=FailingStream())

    dest = tmp_path / "backup.conf"
    with _mock_client(handler, max_retries=0) as client, pytest.raises(FortiGateConnectionError):
        client.download(endpoints.MonitorSystem.CONFIG_BACKUP, output_path=dest)

    assert not dest.exists()
    assert list(tmp_path.glob("*.part")) == []


def test_phase3_verify_ssl_ini_max_retries_response_body_and_http_date(tmp_path: Path) -> None:
    import ssl
    import warnings
    from datetime import UTC, datetime, timedelta
    from email.utils import format_datetime

    from fortios_api import RateLimitError

    cfg = tmp_path / "fortios.ini"
    cfg.write_text("[fortios]\nhost = 192.0.2.10\ntoken = tok\nmax_retries = 2\nverify_ssl = false\n", encoding="utf-8")
    with FortiGateClient(config_path=cfg) as c:
        assert c.max_retries == 2
    with FortiGateClient(config_path=cfg, max_retries=0, verify_ssl=ssl.create_default_context()) as c2:
        assert c2.max_retries == 0

    ca_file = ssl.get_default_verify_paths().cafile
    if ca_file:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", DeprecationWarning)
            with FortiGateClient(host="192.0.2.10", token="tok", verify_ssl=ca_file):
                pass
        assert not [w for w in caught if issubclass(w.category, DeprecationWarning) and "httpx" in (w.filename or "")]

    future_http_date = format_datetime(datetime.now(UTC) + timedelta(seconds=60), usegmt=True)

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, headers={"Retry-After": future_http_date}, json={"message": "slow"})

    with _mock_client(handler, max_retries=0) as client:
        with pytest.raises(RateLimitError) as rl:
            client.get(endpoints.CmdbFirewall.POLICY)
        assert rl.value.retry_after is not None and rl.value.retry_after > 0
        assert rl.value.response_body == {"message": "slow"}
