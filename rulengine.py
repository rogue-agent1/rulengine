#!/usr/bin/env python3
"""Simple JSON rule engine — evaluate conditions against data."""
import json, argparse, operator, re
OPS = {"eq": operator.eq, "ne": operator.ne, "gt": operator.gt, "lt": operator.lt,
       "gte": operator.ge, "lte": operator.le, "in": lambda a, b: a in b,
       "contains": lambda a, b: b in a, "matches": lambda a, b: bool(re.search(b, str(a)))}
def evaluate(rule, data):
    if "all" in rule: return all(evaluate(r, data) for r in rule["all"])
    if "any" in rule: return any(evaluate(r, data) for r in rule["any"])
    if "not" in rule: return not evaluate(rule["not"], data)
    field, op, value = rule["field"], rule["op"], rule["value"]
    actual = data
    for k in field.split("."): actual = actual.get(k, None) if isinstance(actual, dict) else None
    return OPS.get(op, lambda a, b: False)(actual, value)
def main():
    p = argparse.ArgumentParser(); p.add_argument("rules", help="Rules JSON file"); p.add_argument("data", help="Data JSON file")
    a = p.parse_args()
    rules = json.load(open(a.rules)); data_list = json.load(open(a.data))
    if not isinstance(data_list, list): data_list = [data_list]
    for i, d in enumerate(data_list):
        result = evaluate(rules, d)
        print(f"[{i}] {'PASS' if result else 'FAIL'}: {json.dumps(d, separators=(',',':'))[:80]}")
if __name__ == "__main__": main()
