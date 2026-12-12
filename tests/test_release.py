"""Offline release checks. Only synthetic questions and stub transports."""
import ast
import json
import re
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace as Obj
from unittest.mock import Mock

from test_conclave import literal_assignments, load_function, source_tree


class ReleaseChecks(unittest.TestCase):
    def test_decision_record_uses_one_turn_and_distinguishes_missing_evidence(self):
        ns = dict(turn_cost_snapshot=lambda *_: {"rows": [
            {"message": {"cost": 0.03}}, {"message": {"cost": None}}], "total": 0.03},
            split_disposition_response=lambda s: (s, ""), split_source_weighing=lambda s: (s, ""))
        export = load_function("decision_record", ns)
        turn = dict(turn_id=8, question="Which bid?", source_names=["A", "B", "C", "D"],
                    legend={"1": "A", "2": "B", "3": "judge"}, late_sources=["B"],
                    failed_sources=["C"], held_out=["D"])
        message = dict(turn_id=8, content="Choose A", reasoning="PRIVATE", revised=True,
                       adjudicator={"model_id": "reviewer"}, fresh_sources={"results": [
                       {"url": "https://example.org/1"}, {"url": "https://example.org/1"},
                       {"url": "file:///PRIVATE"}]})
        summary, _, body = export({"turns": [{"turn_id": 7, "question": "PRIVATE"}, turn]}, message, {}, "Synthesizer")
        self.assertIn("1 of 4 sources included", summary)
        self.assertIn("revised after audit", summary)
        for label in ("Late", "Failed", "Held out", "partial estimate", "Which bid?", "Choose A"):
            self.assertIn(label, body)
        self.assertNotIn("PRIVATE", body)
        self.assertEqual(body.count("https://example.org/1"), 1)
        self.assertIn("Solo follow-up", export({}, dict(message, solo=True), {}, "Synthesizer")[0])
        self.assertIn("coverage unavailable", export({}, {"content": "old"}, {}, "Evaluator")[0])
        self.assertNotIn("Choose A", export({}, dict(message, err=True), {}, "Evaluator")[2])

    def test_catalog_checks_the_actual_picker_plus_both_helpers(self):
        tables = "CLAUDE CHATGPT GEMINI META DEEPSEEK QWEN GLM NVIDIA MISTRAL KIMI MINIMAX MIMO"
        ns = literal_assignments("MODEL_ORDER", "KEY_MAP", "HELPER_KEYS", "JEV_MODEL",
            "CEREBRAS_PREVIEW_MODEL", "MODEL_GROK", "TENCENT_MODEL", "MODEL_CHECK_SKIP",
            "MODEL_FAMILY_PREFIX", "MISTRAL_ID_ALTERNATES", *(k+"_MODELS" for k in tables.split()))
        ns["ThreadPoolExecutor"] = ThreadPoolExecutor
        for node in source_tree().body:
            if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "MODEL_PICKER_SPECS":
                exec(compile(ast.Module([node], []), "<specs>", "exec"), ns)
        for name in ("offered_model_ids", "compare_model_lists", "all_offered_model_ids", "run_model_check"):
            self.assertEqual(sum(isinstance(n, ast.FunctionDef) and n.name == name for n in source_tree().body), 1)
            load_function(name, ns)
        ids = ns["offered_model_ids"]
        ns["list_provider_models"] = lambda provider, key: ids(provider)
        keys = dict.fromkeys([*ns["KEY_MAP"].values(), *ns["HELPER_KEYS"].values()], "test")
        checks = ns["run_model_check"](keys)
        self.assertEqual(len(checks), 16)
        for provider, row in checks.items():
            self.assertEqual(row, dict(status="ok", new=[], missing=[]), provider)
        self.assertEqual(ns["all_offered_model_ids"](), {m for p in ns["MODEL_ORDER"] for m in ids(p)})
        self.assertEqual(ids("Tencent"), ["hy4"])
        self.assertEqual(ids("Jev"), ["jev-1.14.0"])
        self.assertEqual(ids("Cerebras"), ["gpt-oss-120b"])

    def test_deepseek_is_separate_opt_in_and_pages_merge_across_three_engines(self):
        ns = literal_assignments("SEARCH_KEYS")
        stub = Mock(return_value={"results": [{"url": "https://example.org/", "summary": "long text"},
                                              {"url": "file:///ignored"}]})
        ns.update(st=Obj(session_state={}), json=json, time=time, SEARCH_TIMEOUT_S=10,
                  _site_of=lambda url: "example.org", _search_request=stub)
        for name in ("saved_search_services", "search_keys_now", "deepseek_search", "_url_key", "merge_search_results"):
            load_function(name, ns)
        key = {"deepseek": "test"}
        self.assertEqual(ns["search_keys_now"](key), {})
        ns["st"].session_state["k_use_deepseek"] = True
        self.assertEqual(ns["search_keys_now"](key), {"DeepSeek": "test"})
        pack = ns["deepseek_search"]("test", "a"*300)
        self.assertEqual(len(json.loads(stub.call_args.args[0].data)["query"]), 128)
        self.assertEqual(len(pack["results"]), 1)
        self.assertAlmostEqual(pack["cost"], .00075)
        other = {"results": [{"url": "https://www.example.org/?utm_medium=test"}]}
        rows, _, overlap = ns["merge_search_results"]({"Tavily": other, "Brave": other, "DeepSeek": pack})
        self.assertEqual((len(rows), overlap), (1, 1))
        self.assertEqual(rows[0]["found_by"], ["Tavily", "Brave", "DeepSeek"])
        self.assertEqual(rows[0]["text"], "long text")

    def test_source_requests_without_provider_access(self):
        ns = literal_assignments("TENCENT_URL", "TENCENT_MODEL", "MINIMAX_SPEED", "MINIMAX_THINK_OFF_OK")
        client = Mock()
        request = client.chat.completions.create
        request.return_value = Obj(choices=[Obj(message=Obj(content="ok"), finish_reason="stop")],
                                   usage=Obj(prompt_tokens=5, completion_tokens=2))
        ns.update(OpenAI=Mock(return_value=client), re=re, _content_text=str, _reasoning_from_choice=Mock(),
                  _reasoning_from_inline=Mock(), _request_timeout=lambda *_: 10, _request_retries=lambda *_: 0,
                  _oai_chat_messages=lambda messages, **kw: messages, output_cap=lambda *_: 100, _note_speed=Mock())
        call = load_function("call_model", ns)
        self.assertEqual(call("Tencent", "test", [], {}, False), ("ok", 5, 2))
        self.assertEqual(request.call_args.kwargs["model"], "hy4")
        self.assertEqual(ns["OpenAI"].call_args.kwargs["base_url"], "https://tokenhub-intl.tencentcloudmaas.com/v1")
        mm = load_function("_minimax_call", ns)
        for model, effort in (("MiniMax-M4", "high"), ("MiniMax-M3.1-Flash", "medium")):
            mm("MiniMax", "test", [], {"model_id": model, "speed": "Priority"}, False)
            self.assertEqual(request.call_args.kwargs["reasoning_effort"], effort)
            self.assertNotIn("service_tier", request.call_args.kwargs)

    def test_realtime_narration_has_no_history_and_rejects_incomplete_audio(self):
        import base64
        import io
        import wave
        from unittest.mock import patch
        narrate = load_function("realtime_read_aloud", {})
        with patch("websockets.sync.client.connect") as connect:
            conn = connect.return_value.__enter__.return_value
            def events(status):
                return [json.dumps(item) for item in [
                    {"type": "session.created"},
                    {"type": "response.output_audio.delta", "delta": base64.b64encode(b"abcd").decode()},
                    {"type": "response.done", "response": {"status": status, "usage": {
                        "input_tokens": 10, "output_tokens": 22, "output_token_details": {"audio_tokens": 20}}}}]]
            conn.recv.side_effect = events("completed")
            audio, cost = narrate("fixture", "x"*3000, "marin")
            with wave.open(io.BytesIO(audio), "rb") as wav:
                self.assertEqual((wav.getframerate(), wav.readframes(2)), (24000, b"abcd"))
            self.assertAlmostEqual(cost, 0.0004108)
            self.assertIn("gpt-realtime-2.1-mini", connect.call_args.args[0])
            req = json.loads(conn.send.call_args.args[0])["response"]
            self.assertEqual(req["conversation"], "none")
            self.assertEqual(len(req["input"][0]["content"][0]["text"]), 2400)
            conn.recv.side_effect = events("incomplete")
            with self.assertRaises(RuntimeError):
                narrate("fixture", "test", "marin")

    def test_paid_helpers_are_opt_in_and_alternatives_are_manual(self):
        v = literal_assignments("DEFAULTS", "PRESET_SOURCES")
        defaults = v["DEFAULTS"]
        self.assertEqual(defaults["k_jev_mode"], "Off")
        self.assertFalse(defaults["k_live_preview"])
        self.assertFalse(defaults["k_use_deepseek"])
        self.assertEqual(defaults["k_fresh_mode"], "When web search is on")
        for preset in v["PRESET_SOURCES"].values():
            for key in ("nv", "grok", "tencent", "meta", "mistral", "glm", "mimo"):
                self.assertFalse(preset["k_en_"+key])
        for k, v in v["PRESET_SOURCES"]["Light"].items():
            self.assertEqual(defaults[k], v)
