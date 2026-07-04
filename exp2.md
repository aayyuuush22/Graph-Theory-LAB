# Experiment 2



Aim: To implement graph isomorphism verification in order to compare structural equivalence between two graphs. 



Graph isomorphism is an important concept in graph theory that deals with identifying whether two graphs are structurally identical. Two graphs are said to be isomorphic if there exists a one-to-one correspondence between their vertex sets such that the adjacency relationship between vertices is preserved. This means that even if the graphs appear different in terms of drawing, labeling, or arrangement, they represent the same structure mathematically.

In simpler terms, graph isomorphism focuses on the connectivity pattern rather than the visual representation. If the vertices of one graph can be renamed in such a way that it becomes identical to another graph, then the two graphs are isomorphic. The number of vertices and edges must be the same, and the connections between vertices must follow the same pattern.

Formally, let ( G\_1 = (V\_1, E\_1) ) and ( G\_2 = (V\_2, E\_2) ) be two graphs. They are isomorphic if there exists a bijective function

( f : V\_1 \\rightarrow V\_2 ) such that for every pair of vertices ( u, v \\in V\_1 ),

( (u, v) \\in E\_1 ) if and only if ( (f(u), f(v)) \\in E\_2 ).

This function ( f ) is called an isomorphism mapping. If such a mapping exists, both graphs have identical structure and properties.

Graph isomorphism has many applications in computer science and related fields. It is used in chemical structure comparison, pattern recognition, circuit design, database indexing, and network analysis. It helps in determining whether two different representations actually describe the same system.

Algorithm to Check Graph Isomorphism

To determine whether two graphs are isomorphic, the following systematic steps are followed:

Step 1: Compare the number of vertices in both graphs.

If the number of vertices is not equal, the graphs are not isomorphic.

Step 2: Compare the number of edges in both graphs.

If the number of edges differs, the graphs are not isomorphic.

Step 3: Determine the degree of each vertex in both graphs.

Form the degree sequence by arranging the degrees in non-increasing order.

Step 4: Compare the degree sequences of both graphs.

If the sequences are different, the graphs are not isomorphic.

If they are the same, proceed further (this is a necessary but not sufficient condition).

Step 5: Try to establish a one-to-one mapping between vertices of the two graphs such that adjacency is preserved.

Step 6:

•	If a valid mapping exists where connected vertices correspond correctly → graphs are isomorphic.

•	If no such mapping exists → graphs are not isomorphic.

