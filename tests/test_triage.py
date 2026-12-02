import csv

import pytest

from triage import classify_rules, run, triage, validate


def test_billing_urgent():
    r = classify_rules("I was charged twice, refund me")
    assert (r["category"], r["priority"]) == ("billing", "high")


def test_general_is_low():
    assert classify_rules("Hello there")["priority"] == "low"


def test_invalid_model_output_rejected():
    with pytest.raises(ValueError):
        validate({"category": "x", "priority": "high", "reply": "hi"})


def test_llm_failure_falls_back():
    assert triage("password reset", client=object())["source"] == "rules"


def test_end_to_end_and_formula_safety(tmp_path):
    src = tmp_path / "in.csv"
    src.write_text("id,subject,body\n1,=1+1,error\n", encoding="utf-8")
    run(src, tmp_path / "out")
    with open(tmp_path / "out" / "triaged.csv", encoding="utf-8") as f:
        assert next(csv.DictReader(f))["subject"] == "'=1+1"
    assert (tmp_path / "out" / "report.md").exists()
