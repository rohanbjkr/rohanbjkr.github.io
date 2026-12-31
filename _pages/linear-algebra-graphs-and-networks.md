---
layout: linear-algebra-lesson
title: "Graphs and Networks"
lesson_number: 39
module: "Module 9 · Applications"
description: "Using matrices to represent networks."
permalink: /linear-algebra/graphs-and-networks/
---

Welcome to **Module 9: Applications**.

At the end of Module 8, we reached the pinnacle of matrix theory: the **Singular Value Decomposition (SVD)**, which breaks any matrix into pure rotations and stretches. Now we step out of pure theory and watch every tool we built—nullspaces, transposes, rank, subspaces, eigenvalues, and orthogonality—come alive in real-world problems.

We begin with one of the most visual ideas in applied mathematics: **graphs and networks**. Roads, power grids, water pipes, computer routers, social connections, and electrical circuits all share the exact same underlying skeleton—**nodes** connected by **edges**. Amazingly, a single matrix captures the entire network, and its **four fundamental subspaces** automatically discover physics' most famous conservation laws!

---

## 1. Nodes, Edges, and Our Example Network

A **graph** (or **network**) consists of:

- $n$ **nodes** (also called **vertices**), representing places, junctions, or objects;
- $m$ **edges**, representing connections or channels between pairs of nodes.

When we give every edge an arrow pointing from a **tail** (start) to a **head** (end), we get a **directed graph**. The arrow does not mean traffic can *only* go that way—it simply sets a reference direction so we can track whether a flow is positive (with the arrow) or negative (against the arrow).

Let us build a concrete network with **$n = 4$ nodes** and **$m = 5$ directed edges**:

- Edge $e_1$: $1 \to 2$
- Edge $e_2$: $1 \to 3$
- Edge $e_3$: $2 \to 3$
- Edge $e_4$: $2 \to 4$
- Edge $e_5$: $3 \to 4$

<div style="display:flex;justify-content:center;margin:35px 0;">

<svg
  width="500"
  height="300"
  viewBox="0 0 500 300"
  style="max-width:100%;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <defs>
    <marker
      id="edgeArrow"
      markerWidth="9"
      markerHeight="9"
      refX="8"
      refY="4.5"
      orient="auto">
      <polygon points="0 0, 9 4.5, 0 9" fill="#334155"></polygon>
    </marker>
  </defs>

  <!-- Subtle title -->
  <text x="250" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" letter-spacing="0.6">
    DIRECTED NETWORK (n = 4 NODES, m = 5 EDGES)
  </text>

  <!-- Edges (shortened so arrowheads stop cleanly at node circle r=22) -->
  <!-- e1: 1 (90,155) -> 2 (250,75) -->
  <line x1="110" y1="145" x2="229" y2="85.5" stroke="#334155" stroke-width="2.2" marker-end="url(#edgeArrow)"/>
  <!-- e2: 1 (90,155) -> 3 (250,235) -->
  <line x1="110" y1="165" x2="229" y2="224.5" stroke="#334155" stroke-width="2.2" marker-end="url(#edgeArrow)"/>
  <!-- e3: 2 (250,75) -> 3 (250,235) -->
  <line x1="250" y1="97" x2="250" y2="211" stroke="#334155" stroke-width="2.2" marker-end="url(#edgeArrow)"/>
  <!-- e4: 2 (250,75) -> 4 (410,155) -->
  <line x1="270" y1="85" x2="389" y2="144.5" stroke="#334155" stroke-width="2.2" marker-end="url(#edgeArrow)"/>
  <!-- e5: 3 (250,235) -> 4 (410,155) -->
  <line x1="270" y1="225" x2="389" y2="165.5" stroke="#334155" stroke-width="2.2" marker-end="url(#edgeArrow)"/>

  <!-- Edge labels -->
  <text x="158" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">e₁</text>
  <text x="158" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">e₂</text>
  <text x="268" y="160" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a">e₃</text>
  <text x="342" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">e₄</text>
  <text x="342" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">e₅</text>

  <!-- Nodes -->
  <circle cx="90" cy="155" r="22" fill="#111827"/>
  <text x="90" y="161" text-anchor="middle" font-size="16" font-weight="700" fill="white">1</text>

  <circle cx="250" cy="75" r="22" fill="#111827"/>
  <text x="250" y="81" text-anchor="middle" font-size="16" font-weight="700" fill="white">2</text>

  <circle cx="250" cy="235" r="22" fill="#111827"/>
  <text x="250" y="241" text-anchor="middle" font-size="16" font-weight="700" fill="white">3</text>

  <circle cx="410" cy="155" r="22" fill="#111827"/>
  <text x="410" y="161" text-anchor="middle" font-size="16" font-weight="700" fill="white">4</text>

  <!-- Caption -->
  <text x="250" y="284" text-anchor="middle" font-size="12" fill="#64748b">
    Two independent triangle loops: (1 → 2 → 3 → 1) and (2 → 4 → 3 → 2)
  </text>

</svg>

</div>

Notice how clean this shape is: a diamond split down the middle into two triangles. Every single theorem about networks will show up vividly right here.

---

## 2. The Incidence Matrix $A$

How do we turn that picture into a matrix? We build the **edge–node incidence matrix** $A$ of size $m \times n$:

- Each **row** corresponds to an edge ($e_1, \dots, e_5$).
- Each **column** corresponds to a node ($1, \dots, 4$).
- In row $e$ (pointing from tail $i$ to head $j$), put **$-1$** in column $i$, **$+1$** in column $j$, and **$0$** everywhere else.

For our 4-node, 5-edge network:

<div class="math-scroll">

$$
A =
\begin{bmatrix}
-1 &  1 &  0 &  0 \\
-1 &  0 &  1 &  0 \\
 0 & -1 &  1 &  0 \\
 0 & -1 &  0 &  1 \\
 0 &  0 & -1 &  1
\end{bmatrix}
\begin{array}{l}
\leftarrow e_1: 1 \to 2 \\
\leftarrow e_2: 1 \to 3 \\
\leftarrow e_3: 2 \to 3 \\
\leftarrow e_4: 2 \to 4 \\
\leftarrow e_5: 3 \to 4
\end{array}
$$

</div>

Look at the rows: every single row contains exactly one $-1$ and one $+1$. Every row sums to zero! That simple pattern drives everything that follows.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>The <strong>incidence matrix</strong> $A$ is a complete blueprint of a directed graph:</p>

<ul>
  <li>Rows = edges ($m$), Columns = nodes ($n$).</li>
  <li>$-1$ marks where an edge <strong>leaves</strong> (the tail).</li>
  <li>$+1$ marks where an edge <strong>enters</strong> (the head).</li>
  <li>$0$ means the edge does not touch that node.</li>
</ul>

</div>

---

## 3. What Does $A\mathbf{x}$ Mean? Potential Differences

Think of a vector $\mathbf{x} = \begin{bmatrix} x_1 & x_2 & x_3 & x_4 \end{bmatrix}^T$ as assigning a **potential** to each node—for instance, voltage in a circuit, water pressure in pipes, or elevation in a terrain map.

Multiply $A$ by $\mathbf{x}$:

<div class="math-scroll">

$$
A\mathbf{x} =
\begin{bmatrix}
x_2 - x_1 \\
x_3 - x_1 \\
x_3 - x_2 \\
x_4 - x_2 \\
x_4 - x_3
\end{bmatrix}.
$$

</div>

Every entry of $A\mathbf{x}$ is the **potential difference** across one edge: $x_{\text{head}} - x_{\text{tail}}$. It measures the change as you walk along that arrow.

<div class="example">

<div class="example-title">
Example — Computing Potential Differences
</div>

<p>Suppose the node potentials are $\mathbf{x} = \begin{bmatrix} 10 & 6 & 3 & 1 \end{bmatrix}^T$. Then:</p>

$$
A\mathbf{x} =
\begin{bmatrix}
6 - 10 \\
3 - 10 \\
3 - 6 \\
1 - 6 \\
1 - 3
\end{bmatrix}
=
\begin{bmatrix}
-4 \\
-7 \\
-3 \\
-5 \\
-2
\end{bmatrix}.
$$

<p>Every difference is negative because the potential drops along every arrow. Notice that if you go around triangle $1 \to 2 \to 3 \to 1$, the net change is $(-4) + (-3) - (-7) = 0$. You always return to the same elevation!</p>

</div>

---

## 4. The Nullspace $N(A)$: Connected Components

Now ask our favorite Module 3 question: **which potential vectors $\mathbf{x}$ satisfy $A\mathbf{x} = \mathbf{0}$?**

Setting every row of $A\mathbf{x}$ to zero gives:

$$
x_2 - x_1 = 0, \quad x_3 - x_1 = 0, \quad x_3 - x_2 = 0, \quad x_4 - x_2 = 0, \quad x_4 - x_3 = 0.
$$

So all potentials must be equal:

$$
x_1 = x_2 = x_3 = x_4 = c.
$$

That means the nullspace is the one-dimensional line spanned by the all-ones vector:

$$
N(A) = \operatorname{span}
\left\{
\begin{bmatrix}
1 \\ 1 \\ 1 \\ 1
\end{bmatrix}
\right\},
\qquad
\dim N(A) = 1.
$$

Physically, adding a constant $c$ to every node's voltage or height does not change *any* potential difference! Only differences matter—which is why electrical engineers pick one node (like node $4$) as **ground** and set $x_4 = 0$.

What if a graph were **disconnected**, split into two separate islands with no edges between them? Then each island could have its *own* independent constant potential $c_1$ or $c_2$, so $\dim N(A) = 2$. In general:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For any graph with $n$ nodes and incidence matrix $A$:</p>

<ul>
  <li>$\dim N(A) = $ <strong>number of connected components</strong>.</li>
  <li>For a connected graph, $\dim N(A) = 1$, so by the rank–nullity theorem, <strong>$\operatorname{rank}(A) = n - 1$</strong>.</li>
</ul>

</div>

In our connected 4-node network, $\operatorname{rank}(A) = 4 - 1 = 3$.

---

## 5. The Left Nullspace $N(A^T)$: Kirchhoff's Current Law and Loops

Now flip the matrix on its side and look at the **transpose** $A^T$:

<div class="math-scroll">

$$
A^T =
\begin{bmatrix}
-1 & -1 &  0 &  0 &  0 \\
 1 &  0 & -1 & -1 &  0 \\
 0 &  1 &  1 &  0 & -1 \\
 0 &  0 &  0 &  1 &  1
\end{bmatrix}.
$$

</div>

Let $\mathbf{y} = \begin{bmatrix} y_1 & y_2 & y_3 & y_4 & y_5 \end{bmatrix}^T$ represent a **flow** (such as electrical current or water volume per second) along each of the 5 edges, where positive means flowing *with* the arrow.

Multiply $A^T \mathbf{y}$:

<div class="math-scroll">

$$
A^T \mathbf{y} =
\begin{bmatrix}
-y_1 - y_2 \\
y_1 - y_3 - y_4 \\
y_2 + y_3 - y_5 \\
y_4 + y_5
\end{bmatrix}
=
\begin{bmatrix}
\text{net flow into node } 1 \\
\text{net flow into node } 2 \\
\text{net flow into node } 3 \\
\text{net flow into node } 4
\end{bmatrix}.
$$

</div>

At every node, $+1$ counts **incoming** flow and $-1$ counts **outgoing** flow. So the equation

$$
A^T \mathbf{y} = \mathbf{0}
$$

says **flow IN = flow OUT at every single node**! No current disappears, and none appears out of thin air. In physics, this is **Kirchhoff's Current Law (KCL)**.

How can flow keep moving around a closed network without piling up at any node? **By circulating in loops!**

Let us count the independent loops using the Fundamental Theorem of Linear Algebra (Lesson 18). Since $A$ is $m \times n$ with rank $r$:

$$
\dim N(A^T) = m - r.
$$

For a connected graph, $r = n - 1$, so:

$$
\dim N(A^T) = m - (n - 1) = m - n + 1.
$$

Look at that formula! Let us write it out with faces (loops) $f = \dim N(A^T)$:

$$
\text{nodes} - \text{edges} + \text{independent loops} = n - m + f = 1.
$$

(If you also count the "outside region" of a planar drawing as a face, $F = f + 1$, you recover **Euler's famous polyhedron formula**: $V - E + F = 2$!)

In our diamond network, $m = 5$ and $n = 4$, so there are $5 - 4 + 1 = \mathbf{2}$ independent loops:

1. **Left triangle** ($1 \to 2 \to 3 \to 1$): follow $e_1$ forward ($+1$), $e_3$ forward ($+1$), and $e_2$ backward ($-1$):
   $$\mathbf{y}_1 = \begin{bmatrix} 1 & -1 & 1 & 0 & 0 \end{bmatrix}^T.$$
2. **Right triangle** ($2 \to 4 \to 3 \to 2$): follow $e_4$ forward ($+1$), $e_5$ backward ($-1$), and $e_3$ backward ($-1$):
   $$\mathbf{y}_2 = \begin{bmatrix} 0 & 0 & -1 & 1 & -1 \end{bmatrix}^T.$$

Check $A^T \mathbf{y}_1 = \mathbf{0}$ and $A^T \mathbf{y}_2 = \mathbf{0}$—every node balances to zero! What about the big outer loop $1 \to 2 \to 4 \to 3 \to 1$? It is simply $\mathbf{y}_1 + \mathbf{y}_2 = \begin{bmatrix} 1 & -1 & 0 & 1 & -1 \end{bmatrix}^T$, so it is *not* independent—the two small triangles form a basis for $N(A^T)$.

---

## 6. Orthogonality Gives Kirchhoff's Voltage Law

Remember one of the deepest geometric facts from Module 4 and Module 5? The **column space** $C(A)$ and the **left nullspace** $N(A^T)$ are orthogonal complements!

So if $\mathbf{b} = A\mathbf{x}$ is a vector of true potential differences (in $C(A)$), and $\mathbf{y}$ is any loop (in $N(A^T)$), then:

$$
\mathbf{y}^T \mathbf{b} = \mathbf{y}^T (A\mathbf{x}) = (A^T \mathbf{y})^T \mathbf{x} = \mathbf{0}^T \mathbf{x} = 0.
$$

In plain English:

> **The sum of potential differences around any closed loop is zero.**

That is **Kirchhoff's Voltage Law (KVL)**! It is literally the statement $C(A) \perp N(A^T)$ in disguise.

Conversely, if someone hands you five measured edge differences $\mathbf{b}$ and asks whether genuine node potentials $\mathbf{x}$ exist with $A\mathbf{x} = \mathbf{b}$, you just check whether $\mathbf{y}_1^T \mathbf{b} = 0$ and $\mathbf{y}_2^T \mathbf{b} = 0$. If $\mathbf{b} = \begin{bmatrix} 2 & 1 & 3 & 0 & 0 \end{bmatrix}^T$, then $\mathbf{y}_1^T \mathbf{b} = 2 - 1 + 3 = 4 \neq 0$, so no consistent potentials exist!

---

## 7. Ohm's Law and the Graph Laplacian $A^T C A$

Now connect potential differences to flows. In a circuit of resistors, **Ohm's law** says current flows from *high* potential to *low* potential, proportional to the edge's **conductance** $c_e = 1/R_e > 0$:

$$
y_e = -c_e (x_{\text{head}} - x_{\text{tail}}).
$$

Collecting conductances into a positive diagonal matrix $C = \operatorname{diag}(c_1, \dots, c_m)$, this becomes:

$$
\mathbf{y} = -C A \mathbf{x}.
$$

Now suppose external currents $\mathbf{f}$ are pumped *into* the nodes (for example, $f_1 = +8$ entering node $1$ and $f_4 = -8$ leaving node $4$). Conservation at every node reads:

$$
\text{(internal flow in)} + \text{(external current in)} = 0 \implies A^T \mathbf{y} + \mathbf{f} = \mathbf{0} \implies -A^T \mathbf{y} = \mathbf{f}.
$$

Substitute $\mathbf{y} = -C A \mathbf{x}$:

$$
A^T C A \mathbf{x} = \mathbf{f}.
$$

This symmetric matrix $L = A^T C A$ is the **weighted graph Laplacian**! (When every conductance is $c_e = 1$, $L = A^T A$ is the standard **graph Laplacian**.)

For our diamond network with unit conductances $C = I$:

<div class="math-scroll">

$$
L = A^T A =
\begin{bmatrix}
 2 & -1 & -1 &  0 \\
-1 &  3 & -1 & -1 \\
-1 & -1 &  3 & -1 \\
 0 & -1 & -1 &  2
\end{bmatrix}.
$$

</div>

Notice its beautiful structure:
- The **diagonal entry** $L_{ii}$ is the **degree** of node $i$ (how many edges touch it: nodes $1,4$ have degree $2$; nodes $2,3$ have degree $3$).
- The **off-diagonal entry** $L_{ij}$ is $-1$ if nodes $i$ and $j$ share an edge, and $0$ otherwise.
- Every row sums to $0$, and $L$ is **symmetric positive semidefinite** (since $\mathbf{x}^T L \mathbf{x} = \|A\mathbf{x}\|^2 \ge 0$, representing power dissipated as heat!).

<div class="example">

<div class="example-title">
Example — Solving the Diamond Circuit
</div>

<p>Send $8$ amps into node $1$ and draw $8$ amps out of node $4$, so $\mathbf{f} = \begin{bmatrix} 8 & 0 & 0 & -8 \end{bmatrix}^T$. Because we can shift all potentials by a constant, ground node $4$ by setting $x_4 = 0$.</p>

<p>Dropping the 4th row and column leaves a $3 \times 3$ symmetric positive definite system:</p>

$$
\begin{bmatrix}
 2 & -1 & -1 \\
-1 &  3 & -1 \\
-1 & -1 &  3
\end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}
=
\begin{bmatrix} 8 \\ 0 \\ 0 \end{bmatrix}.
$$

<p>By symmetry between nodes $2$ and $3$, let $x_2 = x_3$:</p>
<ul>
  <li>Row 2: $-x_1 + 2x_2 = 0 \implies x_1 = 2x_2$.</li>
  <li>Row 1: $2(2x_2) - 2x_2 = 8 \implies 2x_2 = 8 \implies x_2 = x_3 = 4$, and $x_1 = 8$.</li>
</ul>

<p>So the potentials are $\mathbf{x} = \begin{bmatrix} 8 & 4 & 4 & 0 \end{bmatrix}^T$, and the edge currents are:</p>

$$
\mathbf{y} = -A\mathbf{x} =
\begin{bmatrix} 4 & 4 & 0 & 4 & 4 \end{bmatrix}^T.
$$

<p>Half the current ($4$ amps) goes along the top path, half goes along the bottom path, and <strong>zero current</strong> crosses the balanced middle bridge $e_3$!</p>

</div>

---

## 8. The Adjacency Matrix $M$ and Counting Walks

There is a second famous way to encode a graph as a matrix. Instead of edges vs. nodes, the **adjacency matrix** $M$ is $n \times n$ (nodes vs. nodes):

$$
M_{ij} =
\begin{cases}
1 & \text{if there is an edge from node } i \text{ to node } j, \\
0 & \text{otherwise.}
\end{cases}
$$

For the **undirected** version of our 4-node diamond network:

$$
M =
\begin{bmatrix}
0 & 1 & 1 & 0 \\
1 & 0 & 1 & 1 \\
1 & 1 & 0 & 1 \\
0 & 1 & 1 & 0
\end{bmatrix}.
$$

(Notice a lovely connection: if $D = \operatorname{diag}(2, 3, 3, 2)$ is the degree matrix, then the graph Laplacian is simply $L = D - M$!)

Now watch what happens when we multiply $M$ by itself:

$$
(M^2)_{ij} = \sum_{p=1}^{n} M_{ip} M_{pj}.
$$

Each term $M_{ip} M_{pj}$ equals $1$ precisely when there is an edge $i \to p$ **and** an edge $p \to j$—that is, a **walk of length 2** from $i$ to $j$ through $p$! Repeating this $k$ times gives a magical theorem:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For any adjacency matrix $M$, the entry $(M^k)_{ij}$ counts the exact number of <strong>walks of length $k$</strong> from node $i$ to node $j$.</p>

</div>

Let us square our diamond's adjacency matrix:

$$
M^2 =
\begin{bmatrix}
2 & 1 & 1 & 2 \\
1 & 3 & 2 & 1 \\
1 & 2 & 3 & 1 \\
2 & 1 & 1 & 2
\end{bmatrix}.
$$

Check the entries by hand!
- $(M^2)_{14} = 2$: there are 2 walks of length 2 from node $1$ to node $4$ ($1-2-4$ and $1-3-4$).
- $(M^2)_{22} = 3$: node $2$ has degree $3$, so you can step out to any of its 3 neighbors and step right back!
- $(M^2)_{23} = 2$: from $2$ to $3$ in 2 steps via $1$ ($2-1-3$) or via $4$ ($2-4-3$).

In the directed version where edges only go left-to-right ($1 \to 2, 1 \to 3, 2 \to 3, 2 \to 4, 3 \to 4$), $M_{\text{dir}}$ is strictly upper triangular, so its powers eventually hit the zero matrix—because you can walk forward at most 3 steps ($1 \to 2 \to 3 \to 4$)!

---

## 9. Practice Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — A Graph With Two Islands
</div>

<p>Consider a graph on $4$ nodes with only two edges: $e_1: 1 \to 2$ and $e_2: 3 \to 4$.</p>

<ol>
  <li>Write down the $2 \times 4$ incidence matrix $A$.</li>
  <li>Find a basis for $N(A)$ and confirm that $\dim N(A)$ equals the number of connected components.</li>
  <li>Find $\dim N(A^T)$. Does this graph have any loops?</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>The incidence matrix is:</li>
</ol>
   $$A = \begin{bmatrix} -1 & 1 & 0 & 0 \\ 0 & 0 & -1 & 1 \end{bmatrix}.$$

<ol>
  <li>Setting $A\mathbf{x} = \mathbf{0}$ gives $x_1 = x_2$ and $x_3 = x_4$, with no link between the two pairs. A basis for $N(A)$ is:</li>
</ol>
   $$\begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} 0 \\ 0 \\ 1 \\ 1 \end{bmatrix}.$$
<p>So $\dim N(A) = 2$, matching the $2$ disconnected components $\{1,2\}$ and $\{3,4\}$.</p>

<ol>
  <li>Since $A$ has 2 independent rows, $\operatorname{rank}(A) = 2$. Therefore:</li>
</ol>
   $$\dim N(A^T) = m - r = 2 - 2 = 0.$$
<p>There are no nonzero solutions to $A^T\mathbf{y} = \mathbf{0}$, confirming there are <strong>no loops</strong> in the graph.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Checking Kirchhoff's Voltage Law
</div>

<p>For our 4-node, 5-edge diamond network, suppose someone proposes the edge potential differences $\mathbf{b} = \begin{bmatrix} 2 & 5 & 3 & -1 & -4 \end{bmatrix}^T$.</p>

<ol>
  <li>Check whether $\mathbf{b}$ is orthogonal to both loop vectors $\mathbf{y}_1 = \begin{bmatrix} 1 & -1 & 1 & 0 & 0 \end{bmatrix}^T$ and $\mathbf{y}_2 = \begin{bmatrix} 0 & 0 & -1 & 1 & -1 \end{bmatrix}^T$.</li>
  <li>If it is, find the node potentials $\mathbf{x}$ with $x_4 = 0$ such that $A\mathbf{x} = \mathbf{b}$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Compute the two dot products:</li>
</ol>
   $$\mathbf{y}_1^T \mathbf{b} = (1)(2) + (-1)(5) + (1)(3) = 2 - 5 + 3 = 0,$$
   $$\mathbf{y}_2^T \mathbf{b} = (-1)(3) + (1)(-1) + (-1)(-4) = -3 - 1 + 4 = 0.$$
<p>Both vanish! So $\mathbf{b} \perp N(A^T)$, which guarantees $\mathbf{b} \in C(A)$ and consistent node potentials exist.</p>

<ol>
  <li>Set $x_4 = 0$ and solve backwards from the rows of $A\mathbf{x} = \mathbf{b}$:</li>
</ol>
<ul>
  <li>Row 5: $x_4 - x_3 = -4 \implies 0 - x_3 = -4 \implies x_3 = 4$.</li>
  <li>Row 4: $x_4 - x_2 = -1 \implies 0 - x_2 = -1 \implies x_2 = 1$.</li>
  <li>Row 3 check: $x_3 - x_2 = 4 - 1 = 3$. Matches!</li>
  <li>Row 1: $x_2 - x_1 = 2 \implies 1 - x_1 = 2 \implies x_1 = -1$.</li>
  <li>Row 2 check: $x_3 - x_1 = 4 - (-1) = 5$. Matches!</li>
</ul>

<p>So $\mathbf{x} = \begin{bmatrix} -1 & 1 & 4 & 0 \end{bmatrix}^T$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Removing an Edge (The 4-Cycle)
</div>

<p>Remove the middle edge $e_3$ from our diamond network, leaving $4$ nodes and $4$ edges ($1 \to 2 \to 4 \leftarrow 3 \leftarrow 1$).</p>

<ol>
  <li>What are $\operatorname{rank}(A)$, $\dim N(A)$, and $\dim N(A^T)$?</li>
  <li>Find a loop vector in $N(A^T)$ that represents walking around the cycle $1 \to 2 \to 4 \to 3 \to 1$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>The graph is still connected, so $\dim N(A) = 1$ and $\operatorname{rank}(A) = n - 1 = 3$. With $m = 4$ edges:</li>
</ol>
   $$\dim N(A^T) = m - n + 1 = 4 - 4 + 1 = 1.$$
<p>There is exactly $1$ independent loop.</p>

<ol>
  <li>Label the remaining edges $e_1: 1 \to 2$, $e_2: 1 \to 3$, $e_4: 2 \to 4$, $e_5: 3 \to 4$. Walking $1 \to 2 \to 4 \to 3 \to 1$ uses $e_1$ forward, $e_4$ forward, $e_5$ backward, and $e_2$ backward:</li>
</ol>
   $$\mathbf{y} = \begin{bmatrix} 1 & -1 & 1 & -1 \end{bmatrix}^T \quad (\text{ordered } e_1, e_2, e_4, e_5).$$
<p>Check every node: node $1$ has $-1+1=0$; node $2$ has $1-1=0$; node $3$ has $-1+1=0$; node $4$ has $1-1=0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Counting 3-Step Walks
</div>

<p>Using the undirected diamond adjacency matrix $M$ and its square $M^2$ from Section 8, compute the single entry $(M^3)_{12}$—the number of walks of length $3$ from node $1$ to node $2$.</p>

<details>

<summary>Show solution</summary>

<p>We take the dot product of row $1$ of $M^2$ with column $2$ of $M$:</p>

$$(M^3)_{12} = \begin{bmatrix} 2 & 1 & 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ 0 \\ 1 \\ 1 \end{bmatrix} = (2)(1) + (1)(0) + (1)(1) + (2)(1) = 5.$$

<p>We can list all $5$ walks of length $3$ from $1$ to $2$ to double-check:</p>
<ol>
  <li>$1 - 2 - 1 - 2$</li>
  <li>$1 - 3 - 1 - 2$</li>
  <li>$1 - 2 - 3 - 2$</li>
  <li>$1 - 2 - 4 - 2$</li>
  <li>$1 - 3 - 4 - 2$</li>
</ol>

<p>Exact match!</p>

</details>

</div>

---

## Summary

- A directed graph with $n$ nodes and $m$ edges becomes an $m \times n$ **incidence matrix** $A$ with $-1$ at each tail and $+1$ at each head.
- $A\mathbf{x}$ computes **potential differences** $x_{\text{head}} - x_{\text{tail}}$.
- $N(A)$ holds potentials constant on each connected island, so $\dim N(A)$ equals the number of **connected components**.
- $A^T\mathbf{y} = \mathbf{0}$ is **Kirchhoff's Current Law** (flow in = flow out at every node).
- $N(A^T)$ is spanned by **independent loops**, with $\dim N(A^T) = m - n + 1$ for a connected graph (Euler's formula).
- $C(A) \perp N(A^T)$ is **Kirchhoff's Voltage Law** (potential drops around any loop sum to $0$).
- Combining Ohm's law ($\mathbf{y} = -CA\mathbf{x}$) with KCL gives the symmetric **graph Laplacian** equation $A^T C A \mathbf{x} = \mathbf{f}$.
- For the $n \times n$ **adjacency matrix** $M$, the entry $(M^k)_{ij}$ counts walks of length $k$ from node $i$ to node $j$.

---

## What comes next?

In this lesson, flows stayed balanced in a single snapshot. What happens when quantities *hop* from state to state step by step—like weather switching between sunny and rainy, or web surfers clicking from page to page?

In the next lesson, **Markov Matrices**, we combine probability with **eigenvalues and powers of a matrix** to predict the long-run future!
