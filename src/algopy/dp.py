from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + (ca != cb))
        prev = cur
    return prev[-1]

@dataclass(frozen=True)
class Interval:
    start: int
    end: int
    weight: int


def weighted_interval_scheduling(intervals: list[Interval]) -> int:
    jobs = sorted(intervals, key=lambda x: x.end)
    ends = [j.end for j in jobs]
    dp = [0] * (len(jobs) + 1)
    for i, job in enumerate(jobs, 1):
        p = bisect_right(ends, job.start)
        dp[i] = max(dp[i-1], dp[p] + job.weight)
    return dp[-1]
