---
layout: linear-algebra-lesson
title: "Rank"
lesson_number: 19
module: "Module 4 · Basis & Dimension"
description: "Understanding the number of independent directions in a matrix."
permalink: /linear-algebra/rank/
---

Throughout Module 4, a single number $r$ has appeared everywhere: it counts the pivots, measures the column space, measures the row space, and locks down the nullspaces.

That number is the **rank** of a matrix. If you could know only one integer about an $m \times n$ matrix $A$, its rank tells you the most about what $A$ can do—and immediately reveals whether $A\mathbf{x} = \mathbf{b}$ has zero, one, or infinitely many solutions.

---

## 1. What Is Rank?

The **rank** of a matrix $A$, denoted $\operatorname{rank}(A)$ or simply $r$, counts its genuinely independent directions. One of the most remarkable truths in linear algebra is that *row* independence and *column* independence always produce the exact same number!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For any $m \times n$ matrix $A$:</p>

$$
r
=
\operatorname{rank}(A)
=
\text{number of pivots}
=
\dim C(A)
=
\dim C(A^T).
$$

<p>In particular, <strong>$\operatorname{rank}(A) = \operatorname{rank}(A^T)$</strong>—the number of independent columns always equals the number of independent rows.</p>

</div>

Because every row can hold at most one pivot and every column can hold at most one pivot, the rank is automatically capped by the smaller dimension of the matrix:

$$
0 \le r \le \min(m, n).
$$

Only the zero matrix has rank $r = 0$.

---

## 2. The Rank–Nullity Theorem

Now put the rank together with the dimension of the nullspace (often called the **nullity** of $A$).

Since every one of the $n$ columns is either a **pivot column** ($r$ of them) or a **free column** ($n - r$ of them), they add up to $n$:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — The Rank–Nullity Theorem
</div>

<p>For any $m \times n$ matrix $A$:</p>

$$
\operatorname{rank}(A) + \dim N(A) = n.
$$

<p>Applying the same theorem to the transpose $A^T$ (which has $m$ columns) gives</p>

$$
\operatorname{rank}(A) + \dim N(A^T) = m.
$$

</div>

Think of the Rank–Nullity Theorem as a conservation law for dimensions: of the $n$ input dimensions entering $A$, $r$ survive into the output space $C(A)$, and the remaining $n - r$ collapse to $\mathbf{0}$ in $N(A)$.

---

## 3. Rank-One Matrices: The Building Blocks

The simplest nonzero matrices in existence are **rank-one matrices** ($r = 1$). Every column is a multiple of a single nonzero column vector $\mathbf{u} \in \mathbb{R}^m$, and every row is a multiple of a single nonzero row vector $\mathbf{v}^T \in \mathbb{R}^n$.

That means every rank-one matrix factors as an **outer product** $A = \mathbf{u}\mathbf{v}^T$!

<div class="example">

<div class="example-title">
Example — A rank-one matrix $A = \mathbf{u}\mathbf{v}^T$
</div>

<p>Let</p>

$$
\mathbf{u} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},
\qquad
\mathbf{v} = \begin{bmatrix} 2 \\ -1 \\ 4 \end{bmatrix}.
$$

<p>Their outer product is</p>

$$
A
=
\mathbf{u}\mathbf{v}^T
=
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
\begin{bmatrix} 2 & -1 & 4 \end{bmatrix}
=
\begin{bmatrix}
2 & -1 & 4 \\
4 & -2 & 8 \\
6 & -3 & 12
\end{bmatrix}.
$$

<p>Every column is a multiple of $\mathbf{u}$ (so $C(A)$ is a 1D line spanned by $\mathbf{u}$), and every row is a multiple of $\mathbf{v}^T$ (so $C(A^T)$ is a 1D line spanned by $\mathbf{v}$). Hence $\operatorname{rank}(A) = 1$.</p>

</div>

Even better: **every matrix of rank $r$ can be written as a sum of $r$ rank-one matrices.** That idea powers image compression, recommender systems, and the Singular Value Decomposition (SVD) later in the course!

---

## 4. The Four Possible Cases of Rank

Comparing $r$ with the number of rows $m$ and the number of columns $n$ divides *all* matrices into exactly four cases—and completely determines the possible number of solutions to $A\mathbf{x} = \mathbf{b}$!

### Case 1: Full Column Rank ($r = n < m$) — Tall and Independent

Every column has a pivot, so there are **no free variables** and $N(A) = \{\mathbf{0}\}$. Because $r < m$, $C(A)$ does not fill all of $\mathbb{R}^m$.

- **Example:** $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$ ($3 \times 2$, $r = 2$).
- **Solutions to $A\mathbf{x} = \mathbf{b}$:** **$0$ or $1$** (never $\infty$). If $\mathbf{b} \in C(A)$, the solution is unique; otherwise there is no solution.

### Case 2: Full Row Rank ($r = m < n$) — Wide and Onto

Every row has a pivot, so $C(A) = \mathbb{R}^m$—every vector $\mathbf{b}$ is reachable! Because $r < n$, there are $n - m \ge 1$ free variables.

- **Example:** $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \end{bmatrix}$ ($2 \times 3$, $r = 2$).
- **Solutions to $A\mathbf{x} = \mathbf{b}$:** **$\infty$ solutions** for *every* $\mathbf{b} \in \mathbb{R}^m$ (always solvable, never unique).

### Case 3: Full Rank Square ($r = m = n$) — Invertible

Every row *and* every column has a pivot. $C(A) = \mathbb{R}^n$, $N(A) = \{\mathbf{0}\}$, and $R = I_n$. The matrix $A$ is **invertible**!

- **Example:** $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ ($2 \times 2$, $r = 2$).
- **Solutions to $A\mathbf{x} = \mathbf{b}$:** **exact $1$ solution** ($\mathbf{x} = A^{-1}\mathbf{b}$) for every $\mathbf{b}$.

### Case 4: Rank-Deficient ($r < m$ and $r < n$) — Neither Full Row nor Full Column Rank

There is at least one zero row in $R$ (so some $\mathbf{b}$ are unreachable) **and** at least one free variable (so whenever a solution exists, infinitely many do).

- **Example:** $A = \begin{bmatrix} 1 & 1 & 2 \\ 2 & 1 & 3 \\ 3 & 1 & 4 \end{bmatrix}$ ($3 \times 3$, $r = 2$).
- **Solutions to $A\mathbf{x} = \mathbf{b}$:** **$0$ or $\infty$** (never exactly $1$).

---

## 5. The Master Summary Table

| Case | Condition | Shape / Example | Nullspace $N(A)$ | Column Space $C(A)$ | Solutions to $A\mathbf{x} = \mathbf{b}$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Full column rank** | $r = n < m$ | Tall ($R$ has $I_n$ and zero rows) | $\{\mathbf{0}\}$ | Proper subspace of $\mathbb{R}^m$ | **$0$ or $1$** |
| **Full row rank** | $r = m < n$ | Wide ($R$ has no zero rows) | $\dim = n - m > 0$ | All of $\mathbb{R}^m$ | **$\infty$** (always) |
| **Full rank square** | $r = m = n$ | Square invertible ($R = I_n$) | $\{\mathbf{0}\}$ | All of $\mathbb{R}^n$ | **Exactly $1$** |
| **Rank-deficient** | $r < m$ and $r < n$ | Zero rows *and* free columns | $\dim = n - r > 0$ | Proper subspace of $\mathbb{R}^m$ | **$0$ or $\infty$** |

Notice how cleanly the table captures all of Module 1 through Module 4! For instance, in $R = \operatorname{rref}(A)$, you can recognize the case immediately just by checking whether there are **zero rows** and whether there are **free columns**.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Classify Three Matrices by Rank
</div>

<p>Find the rank $r$, nullity $\dim N(A)$, number of solutions possible for $A\mathbf{x} = \mathbf{b}$, and rank case for each matrix:</p>

<ul>
  <li>(a) $A_1 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$</li>
  <li>(b) $A_2 = \begin{bmatrix} 1 & 0 & 2 & 1 \\ 0 & 1 & 3 & -1 \end{bmatrix}$</li>
  <li>(c) $A_3 = \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 3 \\ 3 & 6 & 4 \end{bmatrix}$</li>
</ul>

<details>

<summary>Show solution</summary>

<ul>
  <li>(a) $A_1$ is $3 \times 2$ and reduces to $\begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix}$: $r = 2 = n < m$, nullity $= 2 - 2 = 0$. <strong>Full column rank</strong> $\implies$ <strong>$0$ or $1$ solution</strong>.</li>
  <li>(b) $A_2$ is $2 \times 4$ and is already in RREF with pivots in columns 1 and 2: $r = 2 = m < n$, nullity $= 4 - 2 = 2$. <strong>Full row rank</strong> $\implies$ <strong>$\infty$ solutions</strong> for every $\mathbf{b} \in \mathbb{R}^2$.</li>
  <li>(c) $A_3$ is $3 \times 3$ and reduces to $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$: $r = 2 < 3$, nullity $= 3 - 2 = 1$. <strong>Rank-deficient</strong> $\implies$ <strong>$0$ or $\infty$ solutions</strong>.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Factoring a Rank-One Matrix
</div>

<p>Factor</p>

$$
A
=
\begin{bmatrix}
3 & -6 & 9 \\
1 & -2 & 3 \\
-2 & 4 & -6
\end{bmatrix}
$$

<p>as $\mathbf{u}\mathbf{v}^T$, and state the dimensions of all four fundamental subspaces of $A$.</p>

<details>

<summary>Show solution</summary>

<p>Look at the first row $\begin{bmatrix} 3 & -6 & 9 \end{bmatrix}$: it is $3 \begin{bmatrix} 1 & -2 & 3 \end{bmatrix}$. Row 2 is $1 \begin{bmatrix} 1 & -2 & 3 \end{bmatrix}$, and row 3 is $-2 \begin{bmatrix} 1 & -2 & 3 \end{bmatrix}$.</p>

<p>So</p>

$$
A
=
\begin{bmatrix} 3 \\ 1 \\ -2 \end{bmatrix}
\begin{bmatrix} 1 & -2 & 3 \end{bmatrix}
=
\mathbf{u}\mathbf{v}^T.
$$

<p>(Any nonzero scaling like $c\mathbf{u}$ and $\frac{1}{c}\mathbf{v}^T$ also works.)</p>

<p>Since $m = 3$, $n = 3$, and $r = 1$:</p>

<ul>
  <li>$\dim C(A) = 1$, $\dim C(A^T) = 1$.</li>
  <li>$\dim N(A) = 3 - 1 = 2$, $\dim N(A^T) = 3 - 1 = 2$.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Using the Rank–Nullity Theorem
</div>

<ul>
  <li>(a) A $4 \times 6$ matrix $A$ has $\dim N(A) = 3$. What are $\operatorname{rank}(A)$ and $\dim N(A^T)$?</li>
  <li>(b) Can a $5 \times 3$ matrix satisfy $\dim N(A) = 0$ and $\dim N(A^T) = 0$ simultaneously?</li>
</ul>

<details>

<summary>Show solution</summary>

<ul>
  <li>(a) By Rank–Nullity, $\operatorname{rank}(A) = n - \dim N(A) = 6 - 3 = 3$.</li>
</ul>
<p>Applying Rank–Nullity to $A^T$, $\dim N(A^T) = m - \operatorname{rank}(A) = 4 - 3 = 1$.</p>
<ul>
  <li>(b) <strong>No.</strong> For $\dim N(A) = 0$, we need $r = n = 3$. For $\dim N(A^T) = 0$, we need $r = m = 5$. Since $3 \neq 5$, both cannot be zero at the same time—only a <strong>square</strong> matrix ($m = n$) can have trivial nullspace and trivial left nullspace simultaneously!</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Rank Depending on a Parameter
</div>

<p>Find all values of $k$ for which</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 3 \\
2 & k & 6 \\
1 & 1 & 2
\end{bmatrix}
$$

<p>has rank less than $3$, and determine its rank for that value of $k$.</p>

<details>

<summary>Show solution</summary>

<p>Eliminate below the first pivot ($R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 - R_1$):</p>

$$
\begin{bmatrix}
1 & 2 & 3 \\
2 & k & 6 \\
1 & 1 & 2
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - R_1}}
\begin{bmatrix}
1 & 2 & 3 \\
0 & k - 4 & 0 \\
0 & -1 & -1
\end{bmatrix}.
$$

<p>Swap rows 2 and 3 to put $-1$ cleanly in the second pivot slot:</p>

$$
\begin{bmatrix}
1 & 2 & 3 \\
0 & -1 & -1 \\
0 & k - 4 & 0
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 + (k - 4)R_2}
\begin{bmatrix}
1 & 2 & 3 \\
0 & -1 & -1 \\
0 & 0 & -(k - 4)
\end{bmatrix}.
$$

<p>The third pivot is $-(k - 4) = 4 - k$. It vanishes <strong>if and only if $k = 4$</strong> (in which case row 2 of the original $A$ is simply twice row 1!).</p>

<ul>
  <li>For <strong>$k = 4$</strong>, there are $2$ pivots, so $\operatorname{rank}(A) = 2$.</li>
  <li>For <strong>$k \neq 4$</strong>, there are $3$ pivots, so $\operatorname{rank}(A) = 3$ (invertible).</li>
</ul>

</details>

</div>

---

## Summary

- The **rank** $r$ of a matrix $A$ equals the number of pivots, $\dim C(A)$, and $\dim C(A^T)$. Always $\operatorname{rank}(A) = \operatorname{rank}(A^T)$ and $0 \le r \le \min(m, n)$.
- **Rank–Nullity Theorem:** $r + \dim N(A) = n$ and $r + \dim N(A^T) = m$.
- A **rank-one matrix** has the form $A = \mathbf{u}\mathbf{v}^T$; every rank-$r$ matrix is a sum of $r$ rank-one matrices.
- Comparing $r$ to $m$ and $n$ gives four exhaustive cases:
  - Full column rank ($r = n < m$): $0$ or $1$ solution.
  - Full row rank ($r = m < n$): $\infty$ solutions (always solvable).
  - Full rank square ($r = m = n$): exactly $1$ solution (invertible).
  - Rank-deficient ($r < m$ and $r < n$): $0$ or $\infty$ solutions.

---

## What comes next?

Congratulations on completing **Module 4 · Basis & Dimension**! You now understand the full algebraic architecture of any matrix: its four fundamental subspaces, how to find bases for all of them, their dimensions, and its rank.

In **Module 5 · Orthogonality & Least Squares**, we bring geometry right back to center stage. Remember those right-angle symbols in the Big Picture diagram from Lesson 18? In Lesson 20, **Orthogonal Vectors**, we will use the dot product to measure perpendicularity—and unlock projections, best approximations, and least squares!
