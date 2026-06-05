from __future__ import annotations

import heapq
from collections import Counter


def huffman_lengths(text: str) -> dict[str, int]:
    heap = [[freq, [ch, 0]] for ch, freq in Counter(text).items()]
    heapq.heapify(heap)
    if len(heap) == 1:
        return {heap[0][1][0]: 1}
    while len(heap) > 1:
        lo = heapq.heappop(heap); hi = heapq.heappop(heap)
        for pair in lo[1:]: pair[1] += 1
        for pair in hi[1:]: pair[1] += 1
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])
    return {ch: length for ch, length in heap[0][1:]}
