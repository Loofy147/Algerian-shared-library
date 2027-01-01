"""Offline design checks. The calculation below assumes a trusted parse."""
import json
import re
import unittest
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


FIX = json.loads(read("examples/catalog.json"))
SCHEMA = json.loads(read("contracts/catalog.resolve.v1.schema.json"))
Draft202012Validator.check_schema(SCHEMA)
CHECK = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def reference(request, keys):
    inputs = request["inputs"]
    day = date.fromisoformat(request["as_of"])
    lot = inputs.get("lot_ref")
    parsed = FIX["parse"]
    groups = {}
    for key in keys:
        supplier, sku, start, end, batch, size = FIX["rows"][key]
        if supplier != inputs["supplier_ref"] or sku != parsed["sku"]:
            continue
        if lot is not None and batch != lot:
            continue
        if date.fromisoformat(start) <= day and (end is None or day < date.fromisoformat(end)):
            groups.setdefault(batch, set()).add(size)
    if not groups:
        return "pack_mapping"
    sizes = set.union(*groups.values())
    if len(sizes) == 1:
        return parsed["cartons"] * sizes.pop()
    if lot is None and None not in groups and all(len(v) == 1 for v in groups.values()):
        return "lot_ref"
    return "conflict"


class Contract(unittest.TestCase):
    def test_catalog(self):
        for name, keys, overrides, expected in FIX["cases"]:
            with self.subTest(name=name):
                req = FIX["request"].copy()
                req["as_of"] = overrides.get("as_of", req["as_of"])
                if "lot_ref" in overrides:
                    req["inputs"] = dict(req["inputs"], lot_ref=overrides["lot_ref"])
                CHECK.validate(req)
                for order in (keys, reversed(keys)):
                    self.assertEqual(reference(req, order), expected)
                msg = {"request_id": req["request_id"]}
                if isinstance(expected, int):
                    msg.update(FIX["response"], snapshot=name, evidence=["parse-17", *dict.fromkeys(keys)])
                    msg["output"] = dict(msg["output"], quantity=expected)
                elif expected == "conflict":
                    msg["status"] = expected
                else:
                    msg.update(status="needs_input", missing=[expected])
                CHECK.validate(msg)

    def test_docs(self):
        blocks = re.findall(r"```json\n(.*?)```", read("docs/invocation.md"), re.S)
        req, res = map(json.loads, blocks)
        self.assertEqual([req, res], [FIX["request"], FIX["response"]])
        CHECK.validate(req)
        CHECK.validate(res)
        self.assertEqual(req["request_id"], res["request_id"])
        self.assertEqual(res["output"]["quantity"], reference(req, ["a"]))
        self.assertEqual(res["output"]["sku"], FIX["parse"]["sku"])

    def test_errors(self):
        for status in ("denied", "failed", "budget_exceeded", "conflict", "unsupported"):
            msg = dict(request_id="r", status=status)
            CHECK.validate(msg)
            self.assertFalse(CHECK.is_valid(dict(msg, output=FIX["response"]["output"])))
            self.assertFalse(CHECK.is_valid(dict(msg, snapshot="private")))

    def test_invalid_messages(self):
        req, res = FIX["request"], FIX["response"]
        for bad in (
            dict(req, as_of="2026-02-30"), dict(req, installation="B"),
            dict(req, route="catalog.resolve@2"), dict(req, limits={"deadline_ms": 0}),
            dict(res, evidence=[]), dict(res, missing=["lot_ref"]),
            dict(res, output=dict(res["output"], quantity=-1)),
            dict(request_id="r", status="needs_input", missing=[]),
        ):
            self.assertFalse(CHECK.is_valid(bad), bad)

    def test_local_links(self):
        for path in [ROOT / "README.md", ROOT / "CHANGELOG.md", *ROOT.glob("docs/*.md"), *ROOT.glob("examples/*.md")]:
            body = read(path)
            self.assertEqual(body.count("```") % 2, 0)
            for link in re.findall(r"\]\(([^)]+)\)", body):
                if not link.startswith("https://"):
                    self.assertTrue((path.parent / link).is_file(), link)
