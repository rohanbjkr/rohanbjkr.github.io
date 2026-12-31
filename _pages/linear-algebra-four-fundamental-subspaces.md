---
layout: linear-algebra-lesson
title: "The Four Fundamental Subspaces"
lesson_number: 18
module: "Module 4 · Basis & Dimension"
description: "Column space, nullspace, row space, and left nullspace."
permalink: /linear-algebra/four-fundamental-subspaces/
---

Every $m \times n$ matrix $A$ acts like a bridge between two spaces: it takes an input vector $\mathbf{x} \in \mathbb{R}^n$ and sends it to an output vector $A\mathbf{x} \in \mathbb{R}^m$.

So far we have met three subspaces attached to $A$: the column space $C(A)$, the nullspace $N(A)$, and the row space $C(A^T)$. Now we invite the fourth and final member to the table—the **left nullspace** $N(A^T)$—and see how all four fit together into one unforgettable diagram.

---

## 1. The Four Subspaces at a Glance

Suppose $A$ is an $m \times n$ matrix with $r$ pivots (we call $r$ the **rank** of $A$, explored fully in Lesson 19).

Two of its subspaces live in the **input space $\mathbb{R}^n$**:

1. **Row space** $C(A^T) \subseteq \mathbb{R}^n$ — all linear combinations of the rows of $A$. Its dimension is **$r$**.
2. **Nullspace** $N(A) \subseteq \mathbb{R}^n$ — all solutions to $A\mathbf{x} = \mathbf{0}$. Its dimension is **$n - r$**.

And two of its subspaces live in the **output space $\mathbb{R}^m$**:

3. **Column space** $C(A) \subseteq \mathbb{R}^m$ — all linear combinations of the columns of $A$. Its dimension is **$r$**.
4. **Left nullspace** $N(A^T) \subseteq \mathbb{R}^m$ — all solutions to $A^T\mathbf{y} = \mathbf{0}$. Its dimension is **$m - r$**.

Check the dimension sums on each side:

- Inside $\mathbb{R}^n$: $\dim C(A^T) + \dim N(A) = r + (n - r) = n$.
- Inside $\mathbb{R}^m$: $\dim C(A) + \dim N(A^T) = r + (m - r) = m$.

---

## 2. Why Is It Called the "Left Nullspace"?

The nullspace of $A^T$ consists of all vectors $\mathbf{y} \in \mathbb{R}^m$ such that

$$
A^T \mathbf{y} = \mathbf{0}.
$$

Take the transpose of both sides! Remember that $(A^T\mathbf{y})^T = \mathbf{y}^T (A^T)^T = \mathbf{y}^T A$:

$$
A^T \mathbf{y} = \mathbf{0}
\iff
\mathbf{y}^T A = \mathbf{0}^T.
$$

Look where $\mathbf{y}^T$ is sitting: **on the left** of $A$! That is why $N(A^T)$ is called the **left nullspace** of $A$.

What does $\mathbf{y}^T A = \mathbf{0}^T$ mean? It says that a linear combination of the *rows* of $A$ (with weights $y_1, y_2, \ldots, y_m$) adds up to the zero row!

In other words, $N(A^T)$ is the catalog of all dependencies among the **rows** of $A$—just as $N(A)$ is the catalog of all dependencies among the **columns** of $A$.

---

## 3. The Big Picture Diagram

Here is the most famous diagram in linear algebra—showing how an $m \times n$ matrix $A$ splits both $\mathbb{R}^n$ and $\mathbb{R}^m$ into two complementary subspaces meeting at right angles:

<div style="display:flex;justify-content:center;margin:32px 0;">

<svg
  width="700"
  height="330"
  viewBox="0 0 700 330"
  style="max-width:100%;height:auto;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <defs>
    <marker id="arrowDark" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <polygon points="0 0, 8 4, 0 8" fill="#111827"/>
    </marker>
    <marker id="arrowMuted" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
      <polygon points="0 0, 8 4, 0 8" fill="#64748b"/>
    </marker>
  </defs>

  <!-- Titles -->
  <text x="155" y="34" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Input Space ℝⁿ</text>
  <text x="545" y="34" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Output Space ℝᵐ</text>
  <text x="350" y="34" text-anchor="middle" font-size="13" font-weight="600" fill="#64748b">A (m × n, rank r)</text>

  <!-- Left top: Row space -->
  <rect x="45" y="55" width="220" height="105" rx="8" fill="#f1f5f9" stroke="#111827" stroke-width="1.5"/>
  <text x="155" y="92" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Row Space C(Aᵀ)</text>
  <text x="155" y="116" text-anchor="middle" font-size="13" fill="#475569">dimension = r</text>
  <text x="155" y="138" text-anchor="middle" font-size="12" fill="#64748b">vector xᵣ ∈ C(Aᵀ)</text>

  <!-- Left bottom: Nullspace -->
  <rect x="45" y="175" width="220" height="105" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
  <text x="155" y="212" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Nullspace N(A)</text>
  <text x="155" y="236" text-anchor="middle" font-size="13" fill="#475569">dimension = n − r</text>
  <text x="155" y="258" text-anchor="middle" font-size="12" fill="#64748b">vector xₙ ∈ N(A)</text>

  <!-- Right-angle symbol left -->
  <rect x="147" y="160" width="16" height="15" fill="none" stroke="#0f172a" stroke-width="1.5"/>
  <text x="172" y="172" font-size="12" font-weight="700" fill="#0f172a">⊥</text>

  <!-- Origin dot left -->
  <circle cx="155" cy="167.5" r="3" fill="#111827"/>
  <text x="60" y="172" font-size="11" font-weight="600" fill="#64748b">0</text>

  <!-- Right top: Column space -->
  <rect x="435" y="55" width="220" height="105" rx="8" fill="#f1f5f9" stroke="#111827" stroke-width="1.5"/>
  <text x="545" y="92" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Column Space C(A)</text>
  <text x="545" y="116" text-anchor="middle" font-size="13" fill="#475569">dimension = r</text>
  <text x="545" y="138" text-anchor="middle" font-size="12" fill="#64748b">vector b = Axᵣ ∈ C(A)</text>

  <!-- Right bottom: Left Nullspace -->
  <rect x="435" y="175" width="220" height="105" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
  <text x="545" y="212" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">Left Nullspace N(Aᵀ)</text>
  <text x="545" y="236" text-anchor="middle" font-size="13" fill="#475569">dimension = m − r</text>
  <text x="545" y="258" text-anchor="middle" font-size="12" fill="#64748b">vector y ∈ N(Aᵀ)</text>

  <!-- Right-angle symbol right -->
  <rect x="537" y="160" width="16" height="15" fill="none" stroke="#0f172a" stroke-width="1.5"/>
  <text x="562" y="172" font-size="12" font-weight="700" fill="#0f172a">⊥</text>

  <!-- Origin dot right -->
  <circle cx="545" cy="167.5" r="3" fill="#111827"/>
  <text x="636" y="172" font-size="11" font-weight="600" fill="#64748b">0</text>

  <!-- Arrow: Row space -> Column space -->
  <line x1="270" y1="107" x2="427" y2="107" stroke="#111827" stroke-width="2" marker-end="url(#arrowDark)"/>
  <text x="350" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Axᵣ = b</text>
  <text x="350" y="126" text-anchor="middle" font-size="11" fill="#475569">one-to-one mapping</text>

  <!-- Arrow: Nullspace -> 0 in R^m -->
  <path d="M 270 227 Q 350 227 427 156" fill="none" stroke="#64748b" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrowMuted)"/>
  <text x="352" y="232" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">Axₙ = 0</text>

  <!-- Bottom note -->
  <text x="155" y="308" text-anchor="middle" font-size="12" fill="#64748b">r + (n − r) = n</text>
  <text x="545" y="308" text-anchor="middle" font-size="12" fill="#64748b">r + (m − r) = m</text>

</svg>

</div>

Pause and appreciate what this picture says:

- Every input $\mathbf{x} \in \mathbb{R}^n$ splits cleanly into a row-space piece $\mathbf{x}_r$ and a nullspace piece $\mathbf{x}_n$.
- $A$ crushes the nullspace piece $\mathbf{x}_n$ straight to $\mathbf{0}$.
- $A$ maps the row-space piece $\mathbf{x}_r$ **one-to-one** onto a unique output $\mathbf{b} \in C(A)$! That is why $\dim C(A^T)$ and $\dim C(A)$ are *always equal* to $r$.
- And on each side, the two subspaces meet at **right angles** (they are **orthogonal**)—a sneak peek at Module 5!

---

## 4. Finding Bases for All Four Subspaces from $EA = R$

Remember how we recorded row operations in a matrix $E$ by reducing $[A \mid I_m]$ down to $[R \mid E]$? That gives us the magic identity

$$
EA = R.
$$

Look at the last $m - r$ rows of $R$: they are all **zero rows**!

So multiplying the last $m - r$ rows of $E$ by $A$ produces those zero rows:

$$
(\text{last } m - r \text{ rows of } E) \cdot A = 0.
$$

That means the **last $m - r$ rows of $E$** are literally a basis for the left nullspace $N(A^T)$! (They are guaranteed linearly independent because $E$ is an invertible matrix.)

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — All Four Bases from One Elimination
</div>

<p>Reduce $\begin{bmatrix} A & I_m \end{bmatrix} \longrightarrow \begin{bmatrix} R & E \end{bmatrix}$, where $EA = R$ and there are $r$ pivots:</p>

<ol>
  <li><strong>Row space $C(A^T)$</strong> (dim $r$): first $r$ (nonzero) rows of $R$.</li>
  <li><strong>Column space $C(A)$</strong> (dim $r$): the $r$ pivot columns of the <strong>original $A$</strong>.</li>
  <li><strong>Nullspace $N(A)$</strong> (dim $n - r$): the $n - r$ special solutions of $R\mathbf{x} = \mathbf{0}$.</li>
  <li><strong>Left nullspace $N(A^T)$</strong> (dim $m - r$): the last $m - r$ rows of $E$.</li>
</ol>

</div>

---

## 5. Complete Worked Example

<div class="example">

<div class="example-title">
Example — Computing all four subspaces for a $3 \times 4$ matrix
</div>

<p>Let</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 1 & 0 \\
2 & 4 & 3 & 2 \\
3 & 6 & 4 & 2
\end{bmatrix}.
$$

<p>Augment with $I_3$ and reduce $[A \mid I_3]$ all the way to $[R \mid E]$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{cccc|ccc}
1 & 2 & 1 & 0 & 1 & 0 & 0 \\
2 & 4 & 3 & 2 & 0 & 1 & 0 \\
3 & 6 & 4 & 2 & 0 & 0 & 1
\end{array}\right]
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - 3R_1}}
\left[\begin{array}{cccc|ccc}
1 & 2 & 1 & 0 & 1 & 0 & 0 \\
0 & 0 & 1 & 2 & -2 & 1 & 0 \\
0 & 0 & 1 & 2 & -3 & 0 & 1
\end{array}\right]
$$

</div>

<p>Now clear row 3 ($R_3 \leftarrow R_3 - R_2$) and clear above the second pivot ($R_1 \leftarrow R_1 - R_2$):</p>

<div class="math-scroll">

$$
\longrightarrow
\left[\begin{array}{cccc|ccc}
1 & 2 & 0 & -2 & 3 & -1 & 0 \\
0 & 0 & 1 & 2 & -2 & 1 & 0 \\
0 & 0 & 0 & 0 & -1 & -1 & 1
\end{array}\right]
=
\left[\begin{array}{c|c}
R & E
\end{array}\right].
$$

</div>

<p>Here $m = 3$, $n = 4$, and <strong>$r = 2$</strong> pivots (in columns 1 and 3). Let's read off all four bases:</p>

<ol>
  <li><strong>Row space $C(A^T) \subseteq \mathbb{R}^4$</strong> ($\dim = 2$): first 2 rows of $R$,</li>
</ol>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 0 \\ -2 \end{bmatrix},
\begin{bmatrix} 0 \\ 0 \\ 1 \\ 2 \end{bmatrix}
\right\}.
$$

<ol>
  <li><strong>Nullspace $N(A) \subseteq \mathbb{R}^4$</strong> ($\dim = 4 - 2 = 2$): special solutions (free variables $x_2, x_4$),</li>
</ol>

$$
\left\{
\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\begin{bmatrix} 2 \\ 0 \\ -2 \\ 1 \end{bmatrix}
\right\}.
$$

<ol>
  <li><strong>Column space $C(A) \subseteq \mathbb{R}^3$</strong> ($\dim = 2$): pivot columns 1 and 3 of <strong>original $A$</strong>,</li>
</ol>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},
\begin{bmatrix} 1 \\ 3 \\ 4 \end{bmatrix}
\right\}.
$$

<ol>
  <li><strong>Left nullspace $N(A^T) \subseteq \mathbb{R}^3$</strong> ($\dim = 3 - 2 = 1$): last row of $E$,</li>
</ol>

$$
\left\{
\begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}
\right\}.
$$

<p>(Notice why that vector satisfies $\mathbf{y}^T A = \mathbf{0}^T$: $-R_1 - R_2 + R_3 = \mathbf{0}^T$, because row 3 is the sum of rows 1 and 2!)</p>

<p>### Preview of Orthogonality</p>

<p>Take the dot product of <em>any</em> row-space basis vector with <em>any</em> nullspace basis vector:</p>

<ul>
  <li>$(1, 2, 0, -2) \cdot (-2, 1, 0, 0) = -2 + 2 + 0 + 0 = 0$.</li>
  <li>$(1, 2, 0, -2) \cdot (2, 0, -2, 1) = 2 + 0 + 0 - 2 = 0$.</li>
  <li>$(0, 0, 1, 2) \cdot (-2, 1, 0, 0) = 0$.</li>
  <li>$(0, 0, 1, 2) \cdot (2, 0, -2, 1) = 0 + 0 - 2 + 2 = 0$.</li>
</ul>

<p>Every single pair is <strong>perpendicular</strong>! That's because $A\mathbf{x} = \mathbf{0}$ literally says every row of $A$ has dot product $0$ with $\mathbf{x}$.</p>

<p>And check the output space $\mathbb{R}^3$—column space against left nullspace:</p>

<ul>
  <li>$(1, 2, 3) \cdot (-1, -1, 1) = -1 - 2 + 3 = 0$.</li>
  <li>$(1, 3, 4) \cdot (-1, -1, 1) = -1 - 3 + 4 = 0$.</li>
</ul>

<p>Every vector in $C(A)$ is perpendicular to every vector in $N(A^T)$! In Module 5, we will turn this geometric miracle into projections and least squares.</p>

</div>

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — All Four Subspaces of a $2 \times 3$ Matrix
</div>

<p>Find a basis and dimension for all four fundamental subspaces of</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 3 \\
2 & 4 & 6
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Augment with $I_2$ and subtract $2R_1$ from $R_2$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{ccc|cc}
1 & 2 & 3 & 1 & 0 \\
2 & 4 & 6 & 0 & 1
\end{array}\right]
\xrightarrow{R_2 \leftarrow R_2 - 2R_1}
\left[\begin{array}{ccc|cc}
1 & 2 & 3 & 1 & 0 \\
0 & 0 & 0 & -2 & 1
\end{array}\right]
=
\left[\begin{array}{c|c}
R & E
\end{array}\right].
$$

</div>

<p>Here $m = 2$, $n = 3$, and $r = 1$ (pivot in column 1):</p>

<ul>
  <li><strong>Row space $C(A^T) \subseteq \mathbb{R}^3$</strong> ($\dim = 1$): $\left\{ \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \right\}$.</li>
  <li><strong>Nullspace $N(A) \subseteq \mathbb{R}^3$</strong> ($\dim = 3 - 1 = 2$): $\left\{ \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} -3 \\ 0 \\ 1 \end{bmatrix} \right\}$.</li>
  <li><strong>Column space $C(A) \subseteq \mathbb{R}^2$</strong> ($\dim = 1$): $\left\{ \begin{bmatrix} 1 \\ 2 \end{bmatrix} \right\}$.</li>
  <li><strong>Left nullspace $N(A^T) \subseteq \mathbb{R}^2$</strong> ($\dim = 2 - 1 = 1$): $\left\{ \begin{bmatrix} -2 \\ 1 \end{bmatrix} \right\}$.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Finding $E$ and All Four Bases for a $3 \times 3$ Matrix
</div>

<p>Reduce $[A \mid I_3]$ to $[R \mid E]$ for</p>

$$
A
=
\begin{bmatrix}
1 & 1 & 2 \\
2 & 3 & 5 \\
1 & 2 & 3
\end{bmatrix}.
$$

<p>Verify $EA = R$ and list a basis for each of the four fundamental subspaces.</p>

<details>

<summary>Show solution</summary>

<div class="math-scroll">

$$
\left[\begin{array}{ccc|ccc}
1 & 1 & 2 & 1 & 0 & 0 \\
2 & 3 & 5 & 0 & 1 & 0 \\
1 & 2 & 3 & 0 & 0 & 1
\end{array}\right]
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - R_1}}
\left[\begin{array}{ccc|ccc}
1 & 1 & 2 & 1 & 0 & 0 \\
0 & 1 & 1 & -2 & 1 & 0 \\
0 & 1 & 1 & -1 & 0 & 1
\end{array}\right]
\xrightarrow{\substack{R_3 \leftarrow R_3 - R_2 \\ R_1 \leftarrow R_1 - R_2}}
\left[\begin{array}{ccc|ccc}
1 & 0 & 1 & 3 & -1 & 0 \\
0 & 1 & 1 & -2 & 1 & 0 \\
0 & 0 & 0 & 1 & -1 & 1
\end{array}\right].
$$

</div>

<p>Verify $EA$:</p>

$$
\begin{bmatrix}
3 & -1 & 0 \\
-2 & 1 & 0 \\
1 & -1 & 1
\end{bmatrix}
\begin{bmatrix}
1 & 1 & 2 \\
2 & 3 & 5 \\
1 & 2 & 3
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 & 1 \\
0 & 1 & 1 \\
0 & 0 & 0
\end{bmatrix}
= R.
$$

<p>With $m = 3$, $n = 3$, and $r = 2$ (pivots in columns 1 and 2):</p>

<ul>
  <li><strong>Row space $C(A^T)$</strong> ($\dim = 2$): $\left\{ \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} \right\}$.</li>
  <li><strong>Nullspace $N(A)$</strong> ($\dim = 1$): $\left\{ \begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix} \right\}$.</li>
  <li><strong>Column space $C(A)$</strong> ($\dim = 2$): $\left\{ \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ 3 \\ 2 \end{bmatrix} \right\}$ (pivot columns of original $A$).</li>
  <li><strong>Left nullspace $N(A^T)$</strong> ($\dim = 1$): $\left\{ \begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix} \right\}$ (last row of $E$).</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Checking Orthogonality Pairs
</div>

<p>For the matrix $A$ in Exercise 2, verify by dot products that:</p>

<ul>
  <li>(a) Every basis vector of $C(A^T)$ is perpendicular to the basis vector of $N(A)$.</li>
  <li>(b) Every basis vector of $C(A)$ is perpendicular to the basis vector of $N(A^T)$.</li>
</ul>

<details>

<summary>Show solution</summary>

<ul>
  <li>(a) Row space $\perp$ Nullspace:</li>
  <li>$(1, 0, 1) \cdot (-1, -1, 1) = -1 + 0 + 1 = 0$.</li>
  <li>$(0, 1, 1) \cdot (-1, -1, 1) = 0 - 1 + 1 = 0$.</li>
  <li>(b) Column space $\perp$ Left nullspace:</li>
  <li>$(1, 2, 1) \cdot (1, -1, 1) = 1 - 2 + 1 = 0$.</li>
  <li>$(1, 3, 2) \cdot (1, -1, 1) = 1 - 3 + 2 = 0$.</li>
</ul>

<p>Both orthogonality pairs hold!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Dimension Counting
</div>

<p>Suppose $A$ is a $5 \times 8$ matrix with rank $r = 3$. State the ambient space ($\mathbb{R}^5$ or $\mathbb{R}^8$) and dimension of each of the four fundamental subspaces.</p>

<details>

<summary>Show solution</summary>

<p>Here $m = 5$, $n = 8$, and $r = 3$:</p>

<ul>
  <li><strong>Row space $C(A^T)$:</strong> sits in $\mathbb{R}^8$, dimension $r = 3$.</li>
  <li><strong>Nullspace $N(A)$:</strong> sits in $\mathbb{R}^8$, dimension $n - r = 8 - 3 = 5$. (Check: $3 + 5 = 8$.)</li>
  <li><strong>Column space $C(A)$:</strong> sits in $\mathbb{R}^5$, dimension $r = 3$.</li>
  <li><strong>Left nullspace $N(A^T)$:</strong> sits in $\mathbb{R}^5$, dimension $m - r = 5 - 3 = 2$. (Check: $3 + 2 = 5$.)</li>
</ul>

</details>

</div>

---

## Summary

- An $m \times n$ matrix $A$ of rank $r$ produces **four fundamental subspaces**:
  - In $\mathbb{R}^n$: **row space** $C(A^T)$ (dim $r$) and **nullspace** $N(A)$ (dim $n - r$).
  - In $\mathbb{R}^m$: **column space** $C(A)$ (dim $r$) and **left nullspace** $N(A^T)$ (dim $m - r$).
- $N(A^T)$ is called the **left nullspace** because $A^T\mathbf{y} = \mathbf{0} \iff \mathbf{y}^T A = \mathbf{0}^T$.
- Reducing $[A \mid I_m]$ to $[R \mid E]$ (so $EA = R$) yields bases for all four subspaces at once; the last $m - r$ rows of $E$ form a basis for $N(A^T)$.
- $C(A^T)$ and $N(A)$ are orthogonal inside $\mathbb{R}^n$, and $C(A)$ and $N(A^T)$ are orthogonal inside $\mathbb{R}^m$.

---

## What comes next?

Every single dimension in the Big Picture hinges on one number: **$r$**.

In Lesson 19—the finale of Module 4—we zoom in on **Rank**, connect it to the Rank–Nullity Theorem and rank-one matrices, and classify *every* $m \times n$ matrix into four crystal-clear cases showing how many solutions $A\mathbf{x} = \mathbf{b}$ can have.
