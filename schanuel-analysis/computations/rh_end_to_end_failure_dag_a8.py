#!/usr/bin/env python3
"""Low-memory checker for A8 end-to-end failure/fallback DAG."""

import json
from collections import defaultdict, deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "rh-end-to-end-failure-dag-a8.json"
DOC = ROOT / "RH-END-TO-END-FAILURE-DAG-AUDIT-A8.md"


def reachable(graph, start, target):
    todo = [start]
    seen = set()
    while todo:
        node = todo.pop()
        if node == target:
            return True
        if node in seen:
            continue
        seen.add(node)
        todo.extend(graph[node])
    return False


data = json.loads(DATA.read_text(encoding="utf-8"))
failures = data["failures"]
fallbacks = {item["id"]: item for item in data["fallbacks"]}
consumers = {item["id"] for item in data["consumers"]}

assert data["full_census"] is False
assert data["completion_claim"] == "NONE"
assert {f["status"] for f in failures} <= {"excluded", "open", "fallback"}
assert len({f["id"] for f in failures}) == len(failures)
assert all(type(f["uncovered"]) is bool for f in failures)
assert all(f["consumer"] in consumers for f in failures)

for failure in failures:
    if failure["status"] == "fallback":
        assert failure["fallback"] in fallbacks
        assert failure["uncovered"] is False
    else:
        assert failure["fallback"] is None
    if failure["status"] == "excluded":
        assert failure["uncovered"] is False
    if failure["status"] == "open":
        assert failure["uncovered"] is True
        assert failure["next_certificate"]

nodes = set(consumers) | set(fallbacks)
graph = defaultdict(list)
indegree = defaultdict(int)
for edge in data["edges"]:
    source, target = edge["from"], edge["to"]
    nodes.update((source, target))
    graph[source].append(target)
    indegree[target] += 1

queue = deque(node for node in nodes if indegree[node] == 0)
visited = 0
while queue:
    node = queue.popleft()
    visited += 1
    for target in graph[node]:
        indegree[target] -= 1
        if indegree[target] == 0:
            queue.append(target)
cycle_detected = visited != len(nodes)
assert not cycle_detected

for fallback_id, fallback in fallbacks.items():
    consumer = fallback["consumer"]
    assert consumer in consumers
    assert reachable(graph, fallback_id, consumer)
    assert not reachable(graph, consumer, fallback_id), (
        f"fallback {fallback_id} points back from its consumer {consumer}"
    )

uncovered = [f["id"] for f in failures if f["uncovered"]]
assert uncovered
assert all(next(f for f in failures if f["id"] == fid)["status"] == "open" for fid in uncovered)

doc = DOC.read_text(encoding="utf-8")
for anchor in ("F02", "F03", "F04", "F05", "F13", "F14", "F16"):
    assert anchor in doc
for anchor in ("K_PAIRU_DIRECT", "K_CARU_DIRECT", "K_INTERNAL_SUPPLIERS"):
    assert anchor in doc
assert "completion_claim" in doc and "NONE" in doc

print("A8 EndToEndFailureDAGAudit: PASS")
print(f"failures={len(failures)} fallbacks={len(fallbacks)} edges={len(data['edges'])}")
print(f"cycle_detected={cycle_detected}")
print("uncovered=" + ",".join(uncovered))
print("completion_claim=" + data["completion_claim"])
