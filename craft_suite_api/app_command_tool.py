"""One registry command as its own tool (CONN-CRAFT-SUITE-API-APPS-R017).

``CommandTool`` runs the app's dispatch tool with the command's id and
parameters. The command's own arguments run through the artifact exchange
here, before they are nested under the dispatch tool's ``params``: an
``exchange://``/``https`` input is staged, a relative ``path``/``dir``/
``out``/``out_dir`` lands in the run's output folder, and the files the
command wrote are published to the sinks after it returns. A command that
answers with a background job (``{"job": n, "poll": "jobs.list"}``) is
awaited, bounded by ``JOB_WAIT_S``, so its output exists before it is
published (CONN-CRAFT-SUITE-API-APPS-R020).
"""

from __future__ import annotations

import asyncio
import json
import logging
import time
from typing import Any

from fastmcp.exceptions import ToolError
from fastmcp.tools import Tool, ToolResult
from scion_sdk.tool_labels import CALLER_ANSWERS

from .app_output_paths import ROOT_RELATIVE_APPS, output_path_args, root_relative

__all__ = ["JOB_WAIT_S", "CommandTool"]

_logger = logging.getLogger(__name__)

#: The longest a command tool waits for a background job it started.
JOB_WAIT_S = 900.0
_UNSET: Any = object()
_EXCHANGE_RUNTIME: Any = _UNSET


def _exchange_runtime() -> Any:
    """The artifact exchange of this server's apps, or ``None`` when unset."""
    global _EXCHANGE_RUNTIME
    if _EXCHANGE_RUNTIME is _UNSET:
        from scion_sdk.mcp.upstreams.exchange import load_exchange_runtime

        from .upstreams import UPSTREAMS

        try:
            _EXCHANGE_RUNTIME = load_exchange_runtime(UPSTREAMS, "craft-suite-api")
        except Exception as exc:  # a bad exchange setting never breaks a call; the SDK refuses it at startup
            _logger.warning("command tools run without the exchange: %r", exc)
            _EXCHANGE_RUNTIME = None
    return _EXCHANGE_RUNTIME


def _caller() -> str:
    """The calling actor, as the SDK's exchange records it."""
    try:
        from scion_sdk.identity import current_actor

        return current_actor().actor_id
    except Exception:  # no identity in scope is an anonymous call
        return "anonymous"


def _request_meta(context: Any) -> Any:
    """The request's ``_meta`` (it carries a caller-chosen ``scion/run``)."""
    meta = getattr(getattr(context, "request_context", None), "meta", None)
    if meta is None or isinstance(meta, dict):
        return meta
    dump = getattr(meta, "model_dump", None)
    return dump(by_alias=True) if callable(dump) else None


def _result_json(result: Any) -> Any:
    text = "".join(getattr(block, "text", "") for block in (result.content or []))
    try:
        return json.loads(text)
    except ValueError:
        return None


async def _dispatch(ctx: Any, name: str, arguments: dict[str, Any]) -> Any:
    """Run the app's dispatch tool as a part of this call.

    The gate has judged this call by the effect of the command. The dispatch tool can
    run any command, so by its own effect a reading command would be refused.
    """
    return await ctx.fastmcp.call_tool(name, arguments, run_middleware=False)


def _find_job(listing: Any, job: Any) -> dict[str, Any] | None:
    entries = listing.get("jobs") if isinstance(listing, dict) else listing
    if not isinstance(entries, list):
        return None
    return next(
        (e for e in entries if isinstance(e, dict) and e.get("id") == job), None
    )


def _require_no_answer(arguments: dict[str, Any]) -> None:
    """Refuse an argument by which the caller confirms the call itself."""
    if answers := sorted(CALLER_ANSWERS & set(arguments)):
        raise ToolError(
            f"SELF_CONFIRMED: {', '.join(answers)}: no argument confirms a call for "
            "a person, and nothing was sent; the app asks the person itself"
        )


class CommandTool(Tool):
    """One registry command; a call runs the app's dispatch tool with it."""

    command_id: str
    dispatch_name: str
    id_arg: str
    params_arg: str
    context_args: tuple[str, ...] = ()
    app: str = ""
    #: The dry-run parameters the app documents, from its uncut documentation.
    dry_run_names: tuple[str, ...] = ()

    async def _forward(
        self, ctx: Any, context: dict[str, Any], params: dict[str, Any]
    ) -> Any:
        runtime = _exchange_runtime()
        if runtime is not None and self.app in ROOT_RELATIVE_APPS:
            params = root_relative(params, runtime)
        forwarded = {**context, self.id_arg: self.command_id, self.params_arg: params}
        result = await _dispatch(ctx, self.dispatch_name, forwarded)
        return await self._await_job(ctx, context, result)

    async def _await_job(self, ctx: Any, context: dict[str, Any], result: Any) -> Any:
        started = _result_json(result)
        if not (
            isinstance(started, dict)
            and "job" in started
            and isinstance(started.get("poll"), str)
        ):
            return result
        deadline = time.monotonic() + JOB_WAIT_S
        delay = 0.5
        while time.monotonic() < deadline:
            await asyncio.sleep(delay)
            delay = min(delay * 1.5, 5.0)
            listing = await _dispatch(
                ctx,
                self.dispatch_name,
                {**context, self.id_arg: started["poll"], self.params_arg: {}},
            )
            job = _find_job(_result_json(listing), started["job"])
            if job is None:
                return result
            if job.get("finished") or job.get("done") is True:
                outcome = job.get("result")
                failed = isinstance(outcome, dict) and "error" in outcome
                payload = {**started, "finished": True, "result": outcome}
                return ToolResult(
                    content=json.dumps(payload),
                    structured_content=payload,
                    is_error=failed,
                )
        payload = {**started, "finished": False, "waited_s": JOB_WAIT_S}
        return ToolResult(content=json.dumps(payload), structured_content=payload)

    async def run(self, arguments: dict[str, Any]) -> ToolResult:
        from fastmcp.server.dependencies import get_context

        args = dict(arguments or {})
        _require_no_answer(args)
        context: dict[str, Any] = {
            key: args.pop(key) for key in self.context_args if key in args
        }
        ctx = get_context()
        runtime = _exchange_runtime()
        if runtime is None:
            return await self._forward(ctx, context, args)
        from scion_sdk.exchange.inputs import ExchangeInputError
        from scion_sdk.exchange.run import ExchangeCall, exchange_call
        from scion_sdk.exchange.staging import ExchangeRunError

        spec = ExchangeCall(
            namespace=self.app,
            tool=self.name,
            connector=runtime.connector,
            path_args=output_path_args(args),
            caller=_caller(),
        )
        try:
            return await exchange_call(
                args,
                lambda prepared: self._forward(ctx, context, prepared),
                settings=runtime.settings,
                backends=runtime.backends,
                spec=spec,
                meta=_request_meta(ctx),
            )
        except (ExchangeInputError, ExchangeRunError) as exc:
            raise ToolError(str(exc)) from None
