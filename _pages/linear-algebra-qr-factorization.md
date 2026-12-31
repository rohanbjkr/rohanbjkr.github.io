---
layout: linear-algebra-lesson
title: "QR Factorization"
lesson_number: 24
module: "Module 5 · Orthogonality & Least Squares"
description: "Matrix factorization built from orthogonal vectors."
permalink: /linear-algebra/qr-factorization/
---

## Putting Gram–Schmidt into matrix form

In Module 2, we took a step-by-step algorithm—Gaussian elimination—and packed all its bookkeeping into a single matrix equation: **$A = LU$**.

In Lesson 23, we learned a second step-by-step algorithm: **Gram–Schmidt**, which turns the independent columns $\mathbf{a}_1, \dots, \mathbf{a}_n$ of a matrix $A$ into orthonormal columns $\mathbf{q}_1, \dots, \mathbf{q}_n$ of a matrix $Q$.

Now let us pack *that* bookkeeping into a single matrix equation:

$$
A = QR.
$$

Once you see why $A = QR$ works, you will understand how real-world scientific software (MATLAB, NumPy, R, Julia) solves least squares problems accurately and effortlessly—without ever inverting $A^T A$!

---

## 1. Writing Gram–Schmidt as a matrix equation

Look back at how Gram–Schmidt builds $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3$ from $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$:

- $\mathbf{a}_1$ points completely along $\mathbf{q}_1$.
- $\mathbf{a}_2$ is built only from $\mathbf{q}_1$ and $\mathbf{q}_2$.
- $\mathbf{a}_3$ is built from $\mathbf{q}_1$, $\mathbf{q}_2$, and $\mathbf{q}_3$.

More generally, each original column $\mathbf{a}_j$ lies inside $\operatorname{span}\{\mathbf{q}_1, \dots, \mathbf{q}_j\}$!

Rewrite each $\mathbf{a}_j$ in terms of the orthonormal vectors $\mathbf{q}_1, \dots, \mathbf{q}_j$:

$$
\begin{aligned}
\mathbf{a}_1 &= r_{11}\mathbf{q}_1, \\
\mathbf{a}_2 &= r_{12}\mathbf{q}_1 + r_{22}\mathbf{q}_2, \\
\mathbf{a}_3 &= r_{13}\mathbf{q}_1 + r_{23}\mathbf{q}_2 + r_{33}\mathbf{q}_3.
\end{aligned}
$$

Now remember the column picture of matrix multiplication: putting those three equations side by side turns them straight into $A = QR$!

<div class="math-scroll">

$$
\underbrace{\begin{bmatrix}
| & | & | \\
\mathbf{a}_1 & \mathbf{a}_2 & \mathbf{a}_3 \\
| & | & |
\end{bmatrix}}_{A}
=
\underbrace{\begin{bmatrix}
| & | & | \\
\mathbf{q}_1 & \mathbf{q}_2 & \mathbf{q}_3 \\
| & | & |
\end{bmatrix}}_{Q}
\underbrace{\begin{bmatrix}
r_{11} & r_{12} & r_{13} \\
0 & r_{22} & r_{23} \\
0 & 0 & r_{33}
\end{bmatrix}}_{R}.
$$

</div>

Look at the zeros in the bottom-left corner of $R$: **they appear automatically** because $\mathbf{a}_1$ uses no $\mathbf{q}_2$ or $\mathbf{q}_3$, and $\mathbf{a}_2$ uses no $\mathbf{q}_3$!

---

## 2. Why $R = Q^T A$ is upper triangular

How do we read off the exact numbers $r_{ij}$ inside $R$?

Multiply both sides of $A = QR$ on the left by $Q^T$. Because $Q$ has orthonormal columns, $Q^T Q = I$:

$$
Q^T A = (Q^T Q) R = I R = R.
$$

Look at the $(i, j)$ entry of $R = Q^T A$. It is the dot product of row $i$ of $Q^T$ (which is $\mathbf{q}_i^T$) with column $j$ of $A$ (which is $\mathbf{a}_j$):

$$
r_{ij} = \mathbf{q}_i^T\mathbf{a}_j.
$$

This explains the entire shape of $R$ in one glance:

1. **Below the diagonal ($i > j$):** $\mathbf{a}_j$ lies in $\operatorname{span}\{\mathbf{q}_1, \dots, \mathbf{q}_j\}$, and every later vector $\mathbf{q}_i$ ($i > j$) is orthogonal to that span. Therefore $r_{ij} = \mathbf{q}_i^T\mathbf{a}_j = 0$! So **$R$ is guaranteed to be upper triangular.**
2. **On the diagonal ($i = j$):** Remember $\mathbf{a}_j = \text{(combination of earlier } \mathbf{q}\text{'s)} + \mathbf{v}_j$, and $\mathbf{v}_j = \|\mathbf{v}_j\|\mathbf{q}_j$. Dotting with $\mathbf{q}_j$ wipes out the earlier terms and leaves:

   $$
   r_{jj} = \mathbf{q}_j^T\mathbf{a}_j = \mathbf{q}_j^T\mathbf{v}_j = \|\mathbf{v}_j\| > 0.
   $$

   The diagonal entries of $R$ are simply the lengths of the orthogonal vectors $\mathbf{v}_j$ before normalizing! When the columns of $A$ are linearly independent, every $\|\mathbf{v}_j\| > 0$, so $R$ is **invertible** (all pivots positive).

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Every $m \times n$ matrix $A$ with linearly independent columns has a unique <strong>QR factorization</strong></p>

$$
A = QR
$$

<p>(with positive diagonal entries in $R$), where:</p>

<ul>
<li>$Q$ is $m \times n$ with <strong>orthonormal columns</strong> ($Q^T Q = I_n$), and</li>
<li>$R = Q^T A$ is $n \times n$ <strong>upper triangular</strong> and invertible, with entries $r_{ij} = \mathbf{q}_i^T\mathbf{a}_j$ and $r_{jj} = \|\mathbf{v}_j\| > 0$.</li>
</ul>

</div>

### A note on shapes: reduced vs. full QR

When $A$ is tall ($m > n$), the version above—$Q$ is $m \times n$ and $R$ is $n \times n$—is called **reduced (or thin) QR**. It carries every bit of information needed for projections and least squares.

(In some software libraries, you will also see **full QR**, where $Q$ is extended to a square $m \times m$ orthogonal matrix by adding $m - n$ orthonormal vectors from $N(A^T)$, and $R$ is padded with $m - n$ rows of zeros at the bottom to become $m \times n$. The product $QR = A$ is identical!)

---

## 3. Worked example: factoring a $3\times 3$ matrix into $QR$

<div class="example">

<div class="example-title">
Example · Computing $A = QR$ and Verifying $QR = A$
</div>

<p>Factor the matrix</p>

$$
A = \begin{bmatrix}
2 & 0 & -1 \\
1 & 3 & 4 \\
2 & 3 & -1
\end{bmatrix}
$$

<p>into $A = QR$.</p>

<strong>Step 1: Find the orthonormal columns of $Q$ via Gram–Schmidt.</strong>

<ul>
  <li>$\mathbf{v}_1 = \mathbf{a}_1 = \begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix}$, with $\|\mathbf{v}_1\|^2 = 9$ and $\|\mathbf{v}_1\| = 3$.</li>
  <li>$\mathbf{v}_1^T\mathbf{a}_2 = 0 + 3 + 6 = 9$, so ratio is $\frac{9}{9} = 1$:</li>
</ul>

  $$
  \mathbf{v}_2 = \begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix} - 1\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix},
  \qquad \|\mathbf{v}_2\| = 3.
  $$

<ul>
  <li>$\mathbf{v}_1^T\mathbf{a}_3 = -2 + 4 - 2 = 0$ (ratio $0$), and $\mathbf{v}_2^T\mathbf{a}_3 = 2 + 8 - 1 = 9$ (ratio $1$):</li>
</ul>

  $$
  \mathbf{v}_3 = \begin{bmatrix} -1 \\ 4 \\ -1 \end{bmatrix} - 0\mathbf{v}_1 - 1\begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ -2 \end{bmatrix},
  \qquad \|\mathbf{v}_3\| = 3.
  $$

<p>Dividing each vector by $3$ gives:</p>

$$
Q = \frac{1}{3}\begin{bmatrix}
2 & -2 & 1 \\
1 & 2 & 2 \\
2 & 1 & -2
\end{bmatrix}.
$$

<p>We already verified in Lesson 23 that $Q^T Q = I_3$.</p>

<strong>Step 2: Compute $R = Q^T A$.</strong>

<div class="math-scroll">

$$
R = Q^T A
=
\frac{1}{3}\begin{bmatrix}
2 & 1 & 2 \\
-2 & 2 & 1 \\
1 & 2 & -2
\end{bmatrix}
\begin{bmatrix}
2 & 0 & -1 \\
1 & 3 & 4 \\
2 & 3 & -1
\end{bmatrix}
=
\frac{1}{3}\begin{bmatrix}
9 & 9 & 0 \\
0 & 9 & 9 \\
0 & 0 & 9
\end{bmatrix}
=
\begin{bmatrix}
3 & 3 & 0 \\
0 & 3 & 3 \\
0 & 0 & 3
\end{bmatrix}.
$$

</div>

<p>Look at the diagonal entries: $3, 3, 3$—exactly $\|\mathbf{v}_1\|, \|\mathbf{v}_2\|, \|\mathbf{v}_3\|$! And every entry below the diagonal is $0$!</p>

<strong>Step 3: Verify $QR = A$ by multiplying back.</strong>

<div class="math-scroll">

$$
QR
=
\frac{1}{3}\begin{bmatrix}
2 & -2 & 1 \\
1 & 2 & 2 \\
2 & 1 & -2
\end{bmatrix}
\begin{bmatrix}
3 & 3 & 0 \\
0 & 3 & 3 \\
0 & 0 & 3
\end{bmatrix}
=
\begin{bmatrix}
2 & -2 & 1 \\
1 & 2 & 2 \\
2 & 1 & -2
\end{bmatrix}
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1 \\
0 & 0 & 1
\end{bmatrix}
=
\begin{bmatrix}
2 & 0 & -1 \\
1 & 3 & 4 \\
2 & 3 & -1
\end{bmatrix}
= A. \quad \checkmark
$$

</div>

</div>

---

## 4. Solving least squares with $QR$

Here is the real payoff of $A = QR$! Start with the normal equations from Lesson 22:

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}.
$$

Substitute $A = QR$ (and $A^T = R^T Q^T$):

$$
R^T \underbrace{(Q^T Q)}_{I} R\hat{\mathbf{x}} = R^T Q^T\mathbf{b}
\quad\Longrightarrow\quad
R^T R\hat{\mathbf{x}} = R^T Q^T\mathbf{b}.
$$

Because $R$ is upper triangular with positive diagonal entries, $R^T$ is invertible—so cancel $R^T$ from both sides!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea · Least Squares via QR
</div>

<p>Once you have $A = QR$, the least squares solution $\hat{\mathbf{x}}$ satisfies the simple upper triangular system:</p>

$$
R\hat{\mathbf{x}} = Q^T\mathbf{b}.
$$

<p>Solving takes just two tiny steps:</p>
<ol>
  <li>Compute the dot products $\mathbf{c} = Q^T\mathbf{b}$.</li>
  <li>Solve the upper triangular system $R\hat{\mathbf{x}} = \mathbf{c}$ by <strong>back substitution</strong>!</li>
</ol>

<p>No $A^T A$. No matrix inverse.</p>

</div>

### Why computers prefer QR over normal equations

In pure math, solving $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$ and solving $R\hat{\mathbf{x}} = Q^T\mathbf{b}$ give the *exact same answer*.

In real floating-point arithmetic, however, **forming $A^T A$ can destroy accuracy**. It squares the sensitivity (condition number) of the problem!

Imagine $\varepsilon = 10^{-8}$ (smaller than the precision limit of standard 64-bit numbers when added to $1$) in:

$$
A = \begin{bmatrix} 1 & 1 \\ \varepsilon & 0 \\ 0 & \varepsilon \end{bmatrix}.
$$

Clearly the two columns of $A$ are linearly independent. Yet when a computer forms $A^T A$:

$$
A^T A = \begin{bmatrix} 1 + \varepsilon^2 & 1 \\ 1 & 1 + \varepsilon^2 \end{bmatrix}
= \begin{bmatrix} 1 + 10^{-16} & 1 \\ 1 & 1 + 10^{-16} \end{bmatrix}
\approx \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}!
$$

The computer rounds $1 + 10^{-16}$ straight to $1$—making $A^T A$ look **singular** and blowing up the solver! Because $Q$ preserves lengths and angles without distortion, **$A = QR$ avoids squaring $\varepsilon$** and keeps full precision.

---

## 5. Comparing $A = LU$ and $A = QR$

You have now met the two classic "triangular" factorizations of linear algebra. Putting them side by side highlights how cleanly they complement each other:

| Feature | $A = LU$ (Module 2) | $A = QR$ (Module 5) |
| :--- | :--- | :--- |
| **Built from** | Gaussian elimination | Gram–Schmidt orthogonalization |
| **First factor** | $L$: lower triangular, $1$'s on diagonal | $Q$: orthonormal columns ($Q^T Q = I$) |
| **Second factor** | $U$: upper triangular (pivots on diagonal) | $R$: upper triangular ($r_{jj} = \|\mathbf{v}_j\| > 0$) |
| **Best for** | Square systems $A\mathbf{x} = \mathbf{b}$ | Least squares & rectangular systems ($m > n$) |
| **Geometry** | Preserves solution set via row shears | Preserves lengths and angles rigidly |
| **Numerical stability** | Needs pivoting for stability | Excellent stability (does not form $A^T A$) |
| **Rough cost** | $\sim \frac{2}{3}n^3$ operations (square $n\times n$) | $\sim \frac{4}{3}n^3$ operations (square $n\times n$) |

In short: **$LU$ is faster for standard square solves, while $QR$ is the gold standard for least squares and orthogonal geometry.**

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Rectangular $3\times 2$ QR Factorization
</div>

<p>Find the reduced $QR$ factorization of</p>

$$
A = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 2 & 2 \end{bmatrix}.
$$

<p>Verify both $Q^T Q = I_2$ and $QR = A$.</p>

<details>

<summary>Show solution</summary>

<p>Apply Gram–Schmidt to the columns $\mathbf{a}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$ and $\mathbf{a}_2 = \begin{bmatrix} 4 \\ 5 \\ 2 \end{bmatrix}$:</p>

<ul>
  <li>$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$, so $\mathbf{v}_1^T\mathbf{v}_1 = 9$ and $\|\mathbf{v}_1\| = 3$.</li>
  <li>$\mathbf{v}_1^T\mathbf{a}_2 = 4 + 10 + 4 = 18$, so ratio is $\frac{18}{9} = 2$:</li>
</ul>

  $$
  \mathbf{v}_2 = \begin{bmatrix} 4 \\ 5 \\ 2 \end{bmatrix} - 2\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix},
  \qquad \|\mathbf{v}_2\| = 3.
  $$

<p>Normalize to get $Q$:</p>

$$
Q = \frac{1}{3}\begin{bmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{bmatrix}.
$$

<p>Check $Q^T Q$:</p>

$$
Q^T Q = \frac{1}{9}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{bmatrix} = \frac{1}{9}\begin{bmatrix} 9 & 0 \\ 0 & 9 \end{bmatrix} = I_2.
$$

<p>Compute $R = Q^T A$:</p>

$$
R = \frac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \end{bmatrix}\begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 2 & 2 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 9 & 18 \\ 0 & 9 \end{bmatrix}
= \begin{bmatrix} 3 & 6 \\ 0 & 3 \end{bmatrix}.
$$

<p>Verify $QR = A$:</p>

$$
QR = \frac{1}{3}\begin{bmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} 3 & 6 \\ 0 & 3 \end{bmatrix}
= \begin{bmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 2 & 2 \end{bmatrix} = A.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Least Squares Using $R\hat{\mathbf{x}} = Q^T\mathbf{b}$
</div>

<p>Using the $QR$ factorization of $A = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 2 & 2 \end{bmatrix}$ from Exercise 1, solve the least squares problem for $\mathbf{b} = \begin{bmatrix} 3 \\ 0 \\ 3 \end{bmatrix}$. Compute the residual $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ and verify $A^T\mathbf{e} = \mathbf{0}$.</p>

<details>

<summary>Show solution</summary>

<p>Step 1: Compute $Q^T\mathbf{b}$:</p>

$$
Q^T\mathbf{b}
= \frac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \end{bmatrix}\begin{bmatrix} 3 \\ 0 \\ 3 \end{bmatrix}
= \begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
= \begin{bmatrix} 3 \\ 0 \end{bmatrix}.
$$

<p>Step 2: Solve $R\hat{\mathbf{x}} = Q^T\mathbf{b}$ by back substitution:</p>

$$
\begin{bmatrix} 3 & 6 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} \hat{x}_1 \\ \hat{x}_2 \end{bmatrix}
= \begin{bmatrix} 3 \\ 0 \end{bmatrix}.
$$

<p>From row 2: $3\hat{x}_2 = 0 \implies \hat{x}_2 = 0$.</p>

<p>From row 1: $3\hat{x}_1 + 6(0) = 3 \implies \hat{x}_1 = 1$.</p>

<p>So $\hat{\mathbf{x}} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.</p>

<p>Compute the residual:</p>

$$
\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}} = \begin{bmatrix} 3 \\ 0 \\ 3 \end{bmatrix} - \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ -2 \\ 1 \end{bmatrix}.
$$

<p>Check orthogonality:</p>

$$
A^T\mathbf{e}
= \begin{bmatrix} 1 & 2 & 2 \\ 4 & 5 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ -2 \\ 1 \end{bmatrix}
= \begin{bmatrix} 2 - 4 + 2 \\ 8 - 10 + 2 \end{bmatrix}
= \begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

<p>Notice also the minimum squared error is $\|\mathbf{e}\|^2 = 4 + 4 + 1 = 9$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Factoring a $3\times 3$ Matrix into $QR$
</div>

<p>Find $Q$ and $R$ for</p>

$$
A = \begin{bmatrix}
1 & 2 & 5 \\
2 & 1 & 1 \\
2 & -2 & 1
\end{bmatrix},
$$

<p>and verify $QR = A$.</p>

<details>

<summary>Show solution</summary>

<ol>
  <li>$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$, with $\|\mathbf{v}_1\|^2 = 9$ and $\|\mathbf{v}_1\| = 3$.</li>
</ol>

<ol>
  <li>$\mathbf{v}_1^T\mathbf{a}_2 = 2 + 2 - 4 = 0$! So $\mathbf{a}_2$ is already orthogonal to $\mathbf{v}_1$:</li>
</ol>

   $$
   \mathbf{v}_2 = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix},
   \qquad \|\mathbf{v}_2\| = 3.
   $$

<ol>
  <li>$\mathbf{v}_1^T\mathbf{a}_3 = 5 + 2 + 2 = 9$ (ratio $1$) and $\mathbf{v}_2^T\mathbf{a}_3 = 10 + 1 - 2 = 9$ (ratio $1$):</li>
</ol>

   $$
   \mathbf{v}_3 = \begin{bmatrix} 5 \\ 1 \\ 1 \end{bmatrix} - \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} - \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2 \\ -2 \\ 1 \end{bmatrix},
   \qquad \|\mathbf{v}_3\| = 3.
   $$

<p>Thus</p>

$$
Q = \frac{1}{3}\begin{bmatrix}
1 & 2 & 2 \\
2 & 1 & -2 \\
2 & -2 & 1
\end{bmatrix},
\qquad
R = Q^T A = \begin{bmatrix}
3 & 0 & 3 \\
0 & 3 & 3 \\
0 & 0 & 3
\end{bmatrix}.
$$

<p>Verify $QR = A$:</p>

$$
QR = \begin{bmatrix}
1 & 2 & 2 \\
2 & 1 & -2 \\
2 & -2 & 1
\end{bmatrix}
\begin{bmatrix}
1 & 0 & 1 \\
0 & 1 & 1 \\
0 & 0 & 1
\end{bmatrix}
=
\begin{bmatrix}
1 & 2 & 5 \\
2 & 1 & 1 \\
2 & -2 & 1
\end{bmatrix} = A.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Understanding the Factors
</div>

<ol>
  <li>If $A$ already has orthonormal columns, what are $Q$ and $R$ in $A = QR$?</li>
  <li>Suppose $A = QR$ with positive diagonal entries in $R$. If you multiply the first column of $A$ by $-2$, how do $Q$ and $R$ change if we keep the convention $r_{ii} > 0$?</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Because the columns of $A$ are already orthonormal, Gram–Schmidt leaves them untouched: $Q = A$ and $R = Q^T A = A^T A = I$.</li>
  <li>Because we keep $r_{11} > 0$, $\mathbf{q}_1 = \frac{-2\mathbf{a}_1}{\|-2\mathbf{a}_1\|} = -\frac{\mathbf{a}_1}{\|\mathbf{a}_1\|}$ flips sign! All remaining orthogonal directions are unchanged. Meanwhile, column 1 of $R$ becomes $\begin{bmatrix} 2r_{11} \\ 0 \\ \vdots \\ 0 \end{bmatrix}$ (scaled by $|-2| = 2$), and row 1 of $R$ (for columns $j \ge 2$) flips sign because $r_{1j} = \mathbf{q}_1^T\mathbf{a}_j$ uses the negated $\mathbf{q}_1$! Check: $(-\mathbf{q}_1)(-r_{1j}) = \mathbf{q}_1 r_{1j}$, so the remaining columns of $A$ stay identical.</li>
</ol>

</details>

</div>

---

## Summary

You have now completed **Module 5: Orthogonality & Least Squares**! Look at the single golden thread running through all five lessons:

$$
\text{Orthogonal Vectors}
\;\longrightarrow\;
\text{Projections}
\;\longrightarrow\;
\text{Least Squares}
\;\longrightarrow\;
\text{Gram–Schmidt}
\;\longrightarrow\;
QR\text{ Factorization}
$$

In this lesson specifically:

- Expressing Gram–Schmidt in matrix form gives **$A = QR$**, where $Q$ has orthonormal columns ($Q^T Q = I$) and $R = Q^T A$ is upper triangular with positive diagonal entries $r_{jj} = \|\mathbf{v}_j\|$.
- Entry $r_{ij} = \mathbf{q}_i^T\mathbf{a}_j$ is zero whenever $i > j$ because $\mathbf{a}_j$ lies in $\operatorname{span}\{\mathbf{q}_1, \dots, \mathbf{q}_j\}$.
- Substituting $A = QR$ turns the normal equations $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$ into the effortless triangular system **$R\hat{\mathbf{x}} = Q^T\mathbf{b}$**, which avoids forming $A^T A$ and delivers dramatically better numerical stability.
- Compared with $A = LU$, $A = QR$ trades a modest amount of extra arithmetic for rigid geometry preservation and rock-solid accuracy on least squares problems.

---

## What comes next?

We have conquered systems, subspaces, and right angles. In Module 6, we turn to a single remarkable **number** attached to every square matrix—a number that captures **area, volume, orientation, and invertibility** all at once.

Next up is Lesson 25: **What Is a Determinant?**
