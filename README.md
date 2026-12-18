# 32 Road Networks — Fastest Python Shortest Paths

Multi-source Dijkstra per map: parse all ints at once, adjacency lists,
binary heap, count/sum accumulated on final pop with early exit when all
nodes settled. Reads the single `/input/<id>.in`, writes `/output/<id>.out`
(stdin/stdout fallback for the public sample).

Local checks: sample `5 11`; 60 random small maps vs Bellman-Ford brute
force all match; synthetic worst-shape bench (32 maps, 79,870 roads incl.
one 5,000-node/25,000-road map) runs 0.12–0.16s incl. interpreter start,
well under the 0.75s cap.
