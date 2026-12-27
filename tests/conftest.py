from pathlib import Path

import httpx
import pytest


@pytest.fixture(scope="session")
def connector_content_pack():
    """The connector content pack of the packaged content, built once per session.

    The phase 3 gate (CONN-CRAFT-SUITE-API-APPS-R011) and the served import
    test (CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R008) both capture the same
    packaged content through the same SDK build: identical work. The session
    builds the pack once and both tests share the immutable archive.
    """
    import asyncio

    from tests.test_pack_import_served import _pack

    return asyncio.run(_pack())


@pytest.fixture
def backend(monkeypatch):
    """Build the backend sub-server over a fake transport.

    ``make(respond, allow_writes=..., configured=...)`` returns the
    sub-server; ``respond`` receives every outbound ``httpx.Request``.
    """
    from craft_suite_api import auth
    from craft_suite_api.backend import Gate, build_backend_server

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv("CRAFT_SUITE_FIXTURE_SESSION", "synthetic-session")
    monkeypatch.setenv("CRAFT_SUITE_API_TOKEN_REF", "env://CRAFT_SUITE_FIXTURE_SESSION")
    monkeypatch.setenv("ENABLE_DELEGATION", "false")

    def make(respond, *, allow_writes=False, configured=True):
        if configured:
            monkeypatch.setenv("CRAFT_SUITE_API_BASE_URL", ORIGIN)
        else:
            monkeypatch.delenv("CRAFT_SUITE_API_BASE_URL", raising=False)
        settings = auth.backend_settings()
        client = auth.build_client(settings, transport=httpx.MockTransport(respond))
        return build_backend_server(
            client, Gate(configured=configured, allow_writes=allow_writes)
        )

    yield make
    auth.close_client()


@pytest.fixture
def connector(backend, monkeypatch):
    """Build the whole connector over a fake transport, with the gate of the SDK.

    ``make(respond, allow_writes=...)`` returns the server without the suite apps, whose
    programs a test does not start.
    """
    from scion_sdk.testing.approval import installed_approval_verifier

    import craft_suite_api.mcp as registrars
    from craft_suite_api import auth
    from craft_suite_api.mcp_server import build_server
    from craft_suite_api.upstreams import UPSTREAMS

    build_client = auth.build_client

    def make(respond, *, allow_writes=False):
        monkeypatch.setenv("CRAFT_SUITE_API_BASE_URL", ORIGIN)
        monkeypatch.setenv("CRAFT_SUITE_API_ALLOW_WRITES", str(allow_writes).lower())
        off = ",".join(each.name for each in UPSTREAMS)
        monkeypatch.setenv("SCION_UPSTREAMS_DISABLED", off)
        transport = httpx.MockTransport(respond)
        monkeypatch.setattr(
            registrars,
            "build_client",
            lambda settings: build_client(settings, transport=transport),
        )
        return build_server(command_args=[])

    with installed_approval_verifier():
        yield make


ORIGIN = "https://craft.example.invalid"


@pytest.fixture
def app_cli_factory(tmp_path, monkeypatch):
    """Place fixture app CLIs (tests/fixtures/fake_app_cli.py) on the PATH.

    Returns ``make(app, **knobs) -> wrapper_path``. The factory prepends its
    bin directory to the PATH for the rest of the test.
    """
    import os
    import stat
    import sys

    fixture = Path(__file__).resolve().parent / "fixtures" / "fake_app_cli.py"
    bin_dir = tmp_path / "app-bin"
    bin_dir.mkdir()
    monkeypatch.setenv("PATH", str(bin_dir) + os.pathsep + os.environ["PATH"])

    def make(
        app,
        *,
        die=False,
        no_mcp=False,
        drift=False,
        files=False,
        version="0.0.1-fixture",
    ):
        wrapper = bin_dir / f"{app}-cli"
        knobs = {
            "FAKE_APP_CLI_DIE_ON_MCP": die,
            "FAKE_APP_CLI_NO_MCP": no_mcp,
            "FAKE_APP_CLI_TOOL_DRIFT": drift,
            "FAKE_APP_CLI_FILES": files,
        }
        env_lines = [f"{name}=1" for name, enabled in knobs.items() if enabled]
        body = "\n".join(f"export {line}\n" for line in env_lines)
        wrapper.write_text(
            "#!/bin/sh\n"
            + body
            + f'FAKE_APP_CLI_APP="{app}"\n'
            + "export FAKE_APP_CLI_APP\n"
            + f'FAKE_APP_CLI_VERSION="{version}"\n'
            + "export FAKE_APP_CLI_VERSION\n"
            + f'exec "{sys.executable}" "{fixture}" "$@"\n',
            encoding="utf-8",
        )
        wrapper.chmod(wrapper.stat().st_mode | stat.S_IEXEC)
        return wrapper

    return make


@pytest.fixture(scope="session")
def fixture_app_tools():
    """What the fixture app lists, as a catalog records it: ``tools(files=False)``."""
    import asyncio
    import functools
    import os
    import sys

    from fastmcp import Client
    from fastmcp.client.transports import StdioTransport

    fixture = Path(__file__).resolve().parent / "fixtures" / "fake_app_cli.py"

    async def listed(files):
        environment = {**os.environ, "FAKE_APP_CLI_APP": "recorded"}
        if files:
            environment["FAKE_APP_CLI_FILES"] = "1"
        transport = StdioTransport(
            sys.executable, [str(fixture), "mcp"], env=environment
        )
        async with Client(transport, mode="legacy") as client:
            return tuple(await client.list_tools())

    @functools.cache
    def tools(files=False):
        return asyncio.run(listed(files))

    return tools


@pytest.fixture
def serve_apps(monkeypatch, fixture_app_tools):
    """Serve ``apps`` in place of the suite, each with the catalog of the fixture app.

    ``serve(*apps, files=False) -> server``. The engine commands of the suite are left
    out, so that a listing holds the backend and the fixture apps only.
    """
    import dataclasses

    import craft_suite_api
    from craft_suite_api import upstreams
    from craft_suite_api.app_catalog import AppCatalog
    from craft_suite_api.mcp_server import build_server

    for name in (
        "CRAFT_SUITE_API_BASE_URL",
        "CRAFT_SUITE_READ_ROOTS",
        "CRAFT_SUITE_WRITE_ROOTS",
        "SCION_UPSTREAMS_FILE",
        "SCION_UPSTREAMS_DISABLED",
        "SCION_UPSTREAM_ACTIVATION",
    ):
        monkeypatch.delenv(name, raising=False)

    def serve(*apps, files=False):
        tools = fixture_app_tools(files)
        monkeypatch.setattr(upstreams, "APPS", apps)
        monkeypatch.setattr(
            upstreams, "app_catalog", lambda app: AppCatalog(app, "0.0.1", tools, ())
        )
        monkeypatch.setattr(craft_suite_api.mcp, "UPSTREAMS", ())
        monkeypatch.setattr(
            craft_suite_api,
            "connector",
            dataclasses.replace(
                craft_suite_api.connector, upstreams=upstreams.build_upstreams()
            ),
        )
        return build_server(command_args=[])

    return serve


@pytest.fixture
def overlay_writer(tmp_path):
    """Write one overlay TOML mapping apps to commands; returns the path."""
    import textwrap

    def write(entries: dict) -> Path:
        lines = []
        for name, command in entries.items():
            lines.append("[[upstream]]")
            lines.append(f'name = "{name}"')
            lines.append(f'command = "{command}"')
            lines.append("")
        path = tmp_path / f"overlay-{len(lines // 4)}.toml"
        path.write_text(textwrap.dedent("\n".join(lines)), encoding="utf-8")
        return path

    return write
