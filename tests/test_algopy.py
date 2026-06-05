import unittest
from algopy.graphs import bfs, dijkstra, topological_sort
from algopy.dp import edit_distance, weighted_interval_scheduling, Interval
from algopy.strings import kmp_search
from algopy.datastructures import UnionFind
from algopy.greedy import huffman_lengths

class AlgoTests(unittest.TestCase):
    def test_graphs(self):
        self.assertEqual(bfs({'a':['b'], 'b':['c']}, 'a')['c'], 2)
        self.assertEqual(dijkstra({'a':[('b',2),('c',5)], 'b':[('c',1)]}, 'a')['c'], 3)
        self.assertEqual(topological_sort({'a':['b'], 'b':[]})[0], 'a')

    def test_dp_strings_ds(self):
        self.assertEqual(edit_distance('kitten', 'sitting'), 3)
        self.assertEqual(weighted_interval_scheduling([Interval(0,3,5), Interval(3,5,6), Interval(1,4,10)]), 11)
        self.assertEqual(kmp_search('abababa', 'aba'), [0,2,4])
        uf = UnionFind(3); self.assertTrue(uf.union(0,1)); self.assertEqual(uf.find(0), uf.find(1))

    def test_huffman(self):
        lengths = huffman_lengths('aaabbc')
        self.assertLessEqual(lengths['a'], lengths['c'])

if __name__ == "__main__":
    unittest.main()
