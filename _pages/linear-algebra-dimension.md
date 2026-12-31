---
layout: linear-algebra-lesson
title: "Dimension"
lesson_number: 17
module: "Module 4 · Basis & Dimension"
description: "Counting the independent directions in a space."
permalink: /linear-algebra/dimension/
---

In Lesson 16, we saw that $\mathbb{R}^2$ has a standard basis $\left\{\begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix}\right\}$, and also a tilted basis $\left\{\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ -1 \end{bmatrix}\right\}$. In fact, it has infinitely many bases!

Yet notice what every single one of those bases has in common: **they all contain exactly 2 vectors.** You can never build a basis for $\mathbb{R}^2$ out of 1 vector, and you can never build one out of 3 vectors.

That invariant count—the number of independent directions inside a vector space—is its **dimension**.

---

## 1. Every Basis Has the Same Size

It is completely natural to ask: *How do we know one person couldn't find a basis of size 2 for some space while someone else finds a basis of size 3 for the very same space?*

Suppose $V$ has a basis $\{\mathbf{v}_1, \ldots, \mathbf{v}_n\}$ of $n$ vectors, and you pick *any* collection of $m$ vectors $\{\mathbf{w}_1, \ldots, \mathbf{w}_m\}$ in $V$ with $m > n$.

Since $\{\mathbf{v}_1, \ldots, \mathbf{v}_n\}$ spans $V$, each $\mathbf{w}_j$ can be written as a linear combination of the $n$ basis vectors, giving an $n$-entry coordinate vector $\mathbf{c}_j \in \mathbb{R}^n$. Stack those $m$ coordinate vectors side by side into an $n \times m$ matrix $C$:

- The equation $x_1\mathbf{w}_1 + \cdots + x_m\mathbf{w}_m = \mathbf{0}$ becomes $C\mathbf{x} = \mathbf{0}$.
- Because $m > n$, the matrix $C$ is **wider than it is tall**—it has more columns (unknowns) than rows (equations).
- There can be at most $n$ pivots, so there is **at least one free variable**.
- Therefore $C\mathbf{x} = \mathbf{0}$ has a nonzero solution, which means $\{\mathbf{w}_1, \ldots, \mathbf{w}_m\}$ **must be linearly dependent**!

That single argument proves two huge facts at once:

1. No linearly independent set in $V$ can have *more* than $n$ vectors.
2. Therefore, if $\{\mathbf{w}_1, \ldots, \mathbf{w}_m\}$ is also a basis of $V$, we can't have $m > n$—and flipping the roles of the two bases, we can't have $n > m$ either. So **$m = n$**!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Every basis of a vector space $V$ contains the <strong>exact same number of vectors</strong>.</p>

<p>That number is called the <strong>dimension</strong> of $V$, written $\dim(V)$.</p>

</div>

Because of this theorem, our intuitive phrase "number of independent directions" is completely rigorous!

---

## 2. Why $n + 1$ Vectors in $\mathbb{R}^n$ Must Be Dependent

Apply that exact argument directly to $\mathbb{R}^n$:

If you place $n + 1$ vectors from $\mathbb{R}^n$ as the columns of an $n \times (n+1)$ matrix $A$, there are $n$ rows and $n + 1$ columns. Elimination can create at most $n$ pivots, leaving at least one free variable.

So $A\mathbf{x} = \mathbf{0}$ has nonzero solutions, meaning **$n + 1$ (or more) vectors in $\mathbb{R}^n$ are always linearly dependent.**

- $3$ vectors in $\mathbb{R}^2$? Always dependent.
- $4$ vectors in $\mathbb{R}^3$? Always dependent.
- $101$ vectors in $\mathbb{R}^{100}$? Always dependent.

---

## 3. Dimensions of Familiar Vector Spaces

Because we can find the dimension by counting the vectors in *any* basis (usually the standard one!), computing dimensions for familiar spaces is straightforward:

- **Euclidean space $\mathbb{R}^n$:** standard basis $\{\mathbf{e}_1, \ldots, \mathbf{e}_n\}$ has $n$ vectors, so

$$
\dim(\mathbb{R}^n) = n.
$$

- **Lines through the origin:** spanned by one nonzero vector $\mathbf{v}$, so $\dim(\text{line}) = 1$.
- **Planes through the origin:** spanned by two independent vectors $\mathbf{u}, \mathbf{v}$, so $\dim(\text{plane}) = 2$.
- **Polynomials $P_n$** (degree at most $n$): standard basis $\{1, x, x^2, \ldots, x^n\}$ has $n + 1$ polynomials, so

$$
\dim(P_n) = n + 1.
$$

  (Watch out for that $+1$! For example, $P_2 = \{a + bx + cx^2\}$ has dimension **3**, not 2.)

- **Matrix space $M_{m \times n}$** (all $m \times n$ matrices): each entry can be chosen independently, so the standard basis has one matrix with a single $1$ in each of the $mn$ slots:

$$
\dim(M_{m \times n}) = mn.
$$

  For instance, the space $M_{2 \times 2}$ of $2 \times 2$ matrices has dimension $2 \times 2 = 4$.

- **The zero subspace $\{\mathbf{0}\}$:** this contains *only* the zero vector. Since the zero vector by itself is linearly dependent ($1 \cdot \mathbf{0} = \mathbf{0}$), the basis is the **empty set** $\varnothing$, which contains $0$ vectors:

$$
\dim(\{\mathbf{0}\}) = 0.
$$

---

## 4. Dimensions of $C(A)$ and $N(A)$

For any $m \times n$ matrix $A$, let **$r$** be the number of pivots we find after eliminating $A$ to $U$ or $R$.

Remember how we built bases in Lesson 16:

- **Basis for $C(A)$:** the pivot columns of the original matrix $A$. How many are there? **$r$**!
- **Basis for $N(A)$:** the special solutions—one for each free variable. How many free variables are there out of $n$ columns? **$n - r$**!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>If $A$ is an $m \times n$ matrix with $r$ pivots:</p>

$$
\dim C(A) = r
\qquad\text{and}\qquad
\dim N(A) = n - r.
$$

<p>Notice how they add up to the total number of columns:</p>

$$
\dim C(A) + \dim N(A) = r + (n - r) = n.
$$

</div>

Every single column of $A$ is either a **pivot column** (adding 1 dimension to $C(A)$) or a **free column** (adding 1 dimension to $N(A)$). You can't gain a direction in one without giving one up in the other! This balance is a preview of the **Rank–Nullity Theorem**, which we will celebrate in Lesson 19.

<div class="example">

<div class="example-title">
Example — Counting dimensions from elimination
</div>

<p>Consider the $3 \times 4$ matrix</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 3 & 1 \\
2 & 4 & 7 & 4 \\
3 & 6 & 10 & 5
\end{bmatrix}.
$$

<p>Eliminate to echelon form $U$:</p>

$$
\begin{bmatrix}
1 & 2 & 3 & 1 \\
2 & 4 & 7 & 4 \\
3 & 6 & 10 & 5
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - 3R_1}}
\begin{bmatrix}
1 & 2 & 3 & 1 \\
0 & 0 & 1 & 2 \\
0 & 0 & 1 & 2
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 - R_2}
\begin{bmatrix}
1 & 2 & 3 & 1 \\
0 & 0 & 1 & 2 \\
0 & 0 & 0 & 0
\end{bmatrix}.
$$

<p>We see $r = 2$ pivots (in columns 1 and 3) out of $n = 4$ columns. Therefore:</p>

<ul>
  <li>$\dim C(A) = r = 2$ (a <strong>plane</strong> inside $\mathbb{R}^3$).</li>
  <li>$\dim N(A) = n - r = 4 - 2 = 2$ (a <strong>2D plane</strong> inside $\mathbb{R}^4$).</li>
  <li>Check: $\dim C(A) + \dim N(A) = 2 + 2 = 4 = n$.</li>
</ul>

</div>

Notice one more helpful bonus: once you know $\dim(V) = n$, checking whether a set of **exactly $n$** vectors is a basis becomes twice as fast! If they are linearly independent, they automatically span $V$ (otherwise you could add a missing vector to get $n+1$ independent vectors in an $n$-dimensional space, impossible!). And if they span $V$, they are automatically linearly independent.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Dimensions of Standard Spaces
</div>

<p>Find the dimension of each vector space:</p>

<ul>
  <li>(a) $\mathbb{R}^5$</li>
  <li>(b) $P_4$ (polynomials of degree at most $4$)</li>
  <li>(c) $M_{2 \times 3}$ (all $2 \times 3$ matrices)</li>
  <li>(d) The space of all $2 \times 2$ symmetric matrices $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$</li>
  <li>(e) The zero subspace $\{\mathbf{0}\}$</li>
</ul>

<details>

<summary>Show solution</summary>

<ul>
  <li>(a) $\dim(\mathbb{R}^5) = 5$ (standard basis $\mathbf{e}_1, \ldots, \mathbf{e}_5$).</li>
  <li>(b) $\dim(P_4) = 4 + 1 = 5$ (basis $\{1, x, x^2, x^3, x^4\}$).</li>
  <li>(c) $\dim(M_{2 \times 3}) = 2 \times 3 = 6$ (six independent entries).</li>
  <li>(d) Every $2 \times 2$ symmetric matrix is uniquely written as</li>
</ul>

$$
a\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
+
b\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
+
c\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}.
$$

<p>Those 3 matrices are linearly independent and span the space, so the dimension is <strong>$3$</strong>.</p>
<ul>
  <li>(e) $\dim(\{\mathbf{0}\}) = 0$ (empty basis).</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Subspace Dimensions of a $3 \times 4$ Matrix
</div>

<p>Find $\dim C(A)$ and $\dim N(A)$ for</p>

$$
A
=
\begin{bmatrix}
1 & 0 & 2 & 1 \\
0 & 1 & -1 & 3 \\
2 & 1 & 3 & 5
\end{bmatrix}.
$$

<p>Verify that $\dim C(A) + \dim N(A) = n$.</p>

<details>

<summary>Show solution</summary>

<p>Eliminate row 3 using rows 1 and 2 ($R_3 \leftarrow R_3 - 2R_1 - R_2$):</p>

$$
\begin{bmatrix}
1 & 0 & 2 & 1 \\
0 & 1 & -1 & 3 \\
2 & 1 & 3 & 5
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 - 2R_1 - R_2}
\begin{bmatrix}
1 & 0 & 2 & 1 \\
0 & 1 & -1 & 3 \\
0 & 0 & 0 & 0
\end{bmatrix}.
$$

<p>There are $r = 2$ pivots (columns 1 and 2) and $n = 4$ columns.</p>

<ul>
  <li>$\dim C(A) = r = 2$.</li>
  <li>$\dim N(A) = n - r = 4 - 2 = 2$.</li>
  <li>Check: $2 + 2 = 4 = n$.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Dimension of a Hyperplane in $\mathbb{R}^4$
</div>

<p>Let</p>

$$
W
=
\left\{
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} \in \mathbb{R}^4
:
x_1 + x_2 + x_3 + x_4 = 0
\right\}.
$$

<p>Find a basis for $W$ and determine $\dim(W)$.</p>

<details>

<summary>Show solution</summary>

<p>Notice that $W$ is the nullspace of the $1 \times 4$ matrix $A = \begin{bmatrix} 1 & 1 & 1 & 1 \end{bmatrix}$!</p>

<p>There is $r = 1$ pivot ($x_1$) and $n - r = 3$ free variables ($x_2, x_3, x_4$), with $x_1 = -x_2 - x_3 - x_4$.</p>

<p>The three special solutions give a basis for $W$:</p>

$$
\left\{
\begin{bmatrix} -1 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\begin{bmatrix} -1 \\ 0 \\ 1 \\ 0 \end{bmatrix},
\begin{bmatrix} -1 \\ 0 \\ 0 \\ 1 \end{bmatrix}
\right\}.
$$

<p>Therefore, $\dim(W) = 3$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — True or False?
</div>

<p>Decide whether each statement is <strong>true</strong> or <strong>false</strong>, and explain why:</p>

<ul>
  <li>(a) Any 3 vectors in $\mathbb{R}^3$ form a basis for $\mathbb{R}^3$.</li>
  <li>(b) Four vectors in $\mathbb{R}^3$ can never be linearly independent.</li>
  <li>(c) Two vectors in $\mathbb{R}^3$ can never span $\mathbb{R}^3$.</li>
</ul>

<details>

<summary>Show solution</summary>

<ul>
  <li>(a) <strong>False.</strong> They must also be linearly independent. For example, $\mathbf{e}_1, 2\mathbf{e}_1, 3\mathbf{e}_1$ are 3 vectors in $\mathbb{R}^3$, but they only span a 1D line.</li>
  <li>(b) <strong>True.</strong> Since $\dim(\mathbb{R}^3) = 3$, any set of more than 3 vectors (forming a $3 \times 4$ matrix with at most 3 pivots and at least 1 free variable) must be linearly dependent.</li>
  <li>(c) <strong>True.</strong> Two vectors span a subspace of dimension at most $2$ (a point, a line, or a plane), so they can never fill the 3-dimensional space $\mathbb{R}^3$.</li>
</ul>

</details>

</div>

---

## Summary

- Every basis of a vector space $V$ has the **same number of vectors**, called the **dimension** $\dim(V)$.
- Any set of more than $n$ vectors in an $n$-dimensional space (such as $n + 1$ vectors in $\mathbb{R}^n$) must be **linearly dependent**.
- Common dimensions: $\dim(\mathbb{R}^n) = n$, $\dim(P_n) = n + 1$, $\dim(M_{m \times n}) = mn$, and $\dim(\{\mathbf{0}\}) = 0$.
- For an $m \times n$ matrix $A$ with $r$ pivots: $\dim C(A) = r$ and $\dim N(A) = n - r$, summing to $n$.

---

## What comes next?

Every matrix $A$ actually generates not just two subspaces, but **four**—two sitting inside the input space $\mathbb{R}^n$, and two sitting inside the output space $\mathbb{R}^m$.

In Lesson 18, we step back to admire Gilbert Strang's famous Big Picture: **The Four Fundamental Subspaces**.
