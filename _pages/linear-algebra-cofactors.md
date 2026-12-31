---
layout: linear-algebra-lesson
title: "Cofactors"
lesson_number: 27
module: "Module 6 · Determinants"
description: "Expanding determinants and understanding their structure."
permalink: /linear-algebra/cofactors/
---

## Beyond elimination: an explicit formula

In Lesson 26, we used Gaussian elimination to compute determinants quickly by reducing $A$ to an upper triangular matrix $U$.

That is unbeatable for large numerical matrices. But sometimes we want an **explicit formula**—for instance:

- when a matrix contains **variables** (such as $\cos\theta$, $\sin\theta$, or the eigenvalue variable $\lambda$ in Module 7),
- when a matrix is **sparse** (full of zeros) or follows a repeating pattern,
- or when we want a symbolic formula for $A^{-1}$.

By applying **row linearity** from Lesson 26, we can unfold any $n \times n$ determinant into a gorgeous structure built from smaller determinants called **cofactors**.

---

## 1. The "big formula" intuition

Start with a $2 \times 2$ matrix and split **Row 1** into two pieces using linearity (Property 3b):

<div class="math-scroll">

$$
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix}
=
\det \begin{bmatrix} a & 0 \\ c & d \end{bmatrix}
+
\det \begin{bmatrix} 0 & b \\ c & d \end{bmatrix}.
$$

</div>

Now split **Row 2** in each matrix the same way. We get $2 \times 2 = 4$ matrices:

<div class="math-scroll">

$$
\det \begin{bmatrix} a & 0 \\ c & 0 \end{bmatrix}
+
\det \begin{bmatrix} a & 0 \\ 0 & d \end{bmatrix}
+
\det \begin{bmatrix} 0 & b \\ c & 0 \end{bmatrix}
+
\det \begin{bmatrix} 0 & b \\ 0 & d \end{bmatrix}.
$$

</div>

Look at the first and last terms: they each have a **column of zeros**, so their determinants are $0$! Only the two terms that pick **one entry from each row and each column** survive:

$$
\det \begin{bmatrix} a & 0 \\ 0 & d \end{bmatrix}
+
\det \begin{bmatrix} 0 & b \\ c & 0 \end{bmatrix}
=
ad \det \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
+
bc \det \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
=
ad - bc.
$$

The exact same idea works for **any** $n \times n$ matrix! Split every row into single entries. Every term that reuses a column gives determinant $0$. What survives is one term for each way to pick **one entry from each row and each column**—in other words, each **permutation** of the columns!

For a $3 \times 3$ matrix, there are $3! = 6$ permutations:

<div class="math-scroll">

$$
\begin{aligned}
\det \begin{bmatrix}
a_{11} & a_{12} & a_{13} \\
a_{21} & a_{22} & a_{23} \\
a_{31} & a_{32} & a_{33}
\end{bmatrix}
={}&
+ a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} \\
&- a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33} - a_{13}a_{22}a_{31}.
\end{aligned}
$$

</div>

More generally, for an $n \times n$ matrix there are $n!$ terms (the **big formula**):

$$
\det(A)
=
\sum_{\sigma} \operatorname{sgn}(\sigma)\, a_{1,\sigma(1)} a_{2,\sigma(2)} \cdots a_{n,\sigma(n)},
$$

where the sum runs over all permutations $\sigma$ of $\{1, 2, \ldots, n\}$. The sign $\operatorname{sgn}(\sigma)$ is $+1$ if the permutation can be sorted back to $(1, 2, \ldots, n)$ with an **even** number of row swaps, and $-1$ if it takes an **odd** number of row swaps.

---

## 2. Minors, cofactors, and the checkerboard

Writing out all $n!$ terms by hand gets messy fast (for $n = 4$ there are $24$ terms; for $n = 5$ there are $120$!).

**Cofactors** organize the big formula neatly by grouping all terms that multiply a single entry $a_{ij}$.

### Minor $M_{ij}$

To form the **minor** $M_{ij}$ of entry $a_{ij}$:

1. Cross out **row $i$** and **column $j$** of $A$.
2. Take the determinant of the remaining $(n-1) \times (n-1)$ submatrix.

### Cofactor $C_{ij}$

The **cofactor** $C_{ij}$ is simply the minor with a built-in plus or minus sign:

$$
C_{ij} = (-1)^{i+j} M_{ij}.
$$

That factor $(-1)^{i+j}$ creates a memorable **checkerboard pattern** of signs starting with $+$ in the top-left corner $(1, 1)$:

$$
\text{3×3: }
\begin{bmatrix}
+ & - & + \\
- & + & - \\
+ & - & +
\end{bmatrix}
\qquad\qquad
\text{4×4: }
\begin{bmatrix}
+ & - & + & - \\
- & + & - & + \\
+ & - & + & - \\
- & + & - & +
\end{bmatrix}
$$

---

## 3. Cofactor expansion along any row or column

Here is the payoff: you can compute $\det(A)$ by multiplying every entry in **any single row** (or **any single column**) by its cofactor and adding the results!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p><strong>Along row $i$:</strong></p>

$$
\det(A) = a_{i1}C_{i1} + a_{i2}C_{i2} + \cdots + a_{in}C_{in}.
$$

<p><strong>Along column $j$:</strong> (works identically because $\det(A^T) = \det(A)$!)</p>

$$
\det(A) = a_{1j}C_{1j} + a_{2j}C_{2j} + \cdots + a_{nj}C_{nj}.
$$

<p><strong>Pro tip:</strong> Always expand along the row or column with the <strong>most zeros</strong>—each zero entry eliminates an entire sub-determinant!</p>

</div>

Let us test this on a $3 \times 3$ matrix in two different ways and watch them give the exact same answer.

<div class="example">

<div class="example-title">
Example 1 — Expanding along Row 1 vs. Row 2
</div>

<p>Consider</p>

$$
A = \begin{bmatrix}
2 & 1 & 3 \\
0 & 4 & -1 \\
5 & 0 & 2
\end{bmatrix}.
$$

<p><strong>Way A: Expand along Row 1</strong> (signs $+, -, +$):</p>

<ul>
  <li>$C_{11} = +\det \begin{bmatrix} 4 & -1 \\ 0 & 2 \end{bmatrix} = +(8 - 0) = 8$</li>
  <li>$C_{12} = -\det \begin{bmatrix} 0 & -1 \\ 5 & 2 \end{bmatrix} = -(0 - (-5)) = -5$</li>
  <li>$C_{13} = +\det \begin{bmatrix} 0 & 4 \\ 5 & 0 \end{bmatrix} = +(0 - 20) = -20$</li>
</ul>

<p>So</p>

$$
\det(A) = 2(8) + 1(-5) + 3(-20) = 16 - 5 - 60 = -49.
$$

<p><strong>Way B: Expand along Row 2</strong> (signs $-, +, -$, taking advantage of the $0$!):</p>

<ul>
  <li>Entry $a_{21} = 0$: skip it!</li>
  <li>$C_{22} = +\det \begin{bmatrix} 2 & 3 \\ 5 & 2 \end{bmatrix} = +(4 - 15) = -11$</li>
  <li>$C_{23} = -\det \begin{bmatrix} 2 & 1 \\ 5 & 0 \end{bmatrix} = -(0 - 5) = 5$</li>
</ul>

<p>So</p>

$$
\det(A) = 0 + 4(-11) + (-1)(5) = -44 - 5 = -49.
$$

<p>Exact same answer, with one less $2 \times 2$ determinant to compute!</p>

</div>

*(Quick check with the big formula for $A$: the six terms are $2(4)(2) + 1(-1)(5) + 3(0)(0) - 2(-1)(0) - 1(0)(2) - 3(4)(5) = 16 - 5 + 0 - 0 - 0 - 60 = -49$!)*

---

## 4. Sparse, banded, and trigonometric examples

Cofactors truly shine when a matrix is full of zeros, repeats a pattern, or contains functions instead of plain numbers.

<div class="example">

<div class="example-title">
Example 2 — A sparse $4 \times 4$ matrix
</div>

<p>Compute the determinant of</p>

$$
S = \begin{bmatrix}
3 & 0 & 2 & 0 \\
1 & 4 & -1 & 0 \\
0 & 0 & 5 & 2 \\
2 & 0 & 1 & 0
\end{bmatrix}.
$$

<p>Look at <strong>Column 4</strong>—it has three zeros and just one nonzero entry, $s_{34} = 2$! Its checkerboard sign is $(-1)^{3+4} = -1$. Expanding along Column 4 gives:</p>

$$
\det(S)
=
-2 \det \begin{bmatrix}
3 & 0 & 2 \\
1 & 4 & -1 \\
2 & 0 & 1
\end{bmatrix}.
$$

<p>Now look at <strong>Column 2</strong> of that $3 \times 3$ matrix—two zeros and a single $4$ at position $(2, 2)$ with sign $(-1)^{2+2} = +1$:</p>

$$
\det(S)
=
-2 \cdot \left(+4 \det \begin{bmatrix} 3 & 2 \\ 2 & 1 \end{bmatrix}\right)
=
-8(3 - 4)
=
8.
$$

<p>Picking smart columns turned a $4 \times 4$ matrix into a single $2 \times 2$ determinant in two seconds!</p>

</div>

<div class="example">

<div class="example-title">
Example 3 — A tridiagonal (banded) matrix pattern
</div>

<p>In physics and engineering, matrices often have nonzero entries only along the main diagonal and its two neighbors—called <strong>tridiagonal matrices</strong>. Consider the famous family</p>

$$
K_1 = [2],
\quad
K_2 = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix},
\quad
K_3 = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix},
\quad \ldots
$$

<p>Compute the first two directly:</p>

$$
\det(K_1) = 2,
\qquad
\det(K_2) = 4 - 1 = 3.
$$

<p>Now expand $K_n$ along <strong>Row 1</strong>! Only two entries are nonzero: $2$ at $(1, 1)$ and $-1$ at $(1, 2)$:</p>

$$
\det(K_n) = 2\det(K_{n-1}) - (-1)\det \begin{bmatrix} -1 & -1 & 0 & \cdots \\ 0 & 2 & -1 & \cdots \\ 0 & -1 & 2 & \cdots \\ \vdots & \vdots & \vdots & \ddots \end{bmatrix}.
$$

<p>Expand that second determinant down <strong>Column 1</strong> (only the top $-1$ is nonzero, with sign $+$): it equals $(-1)\det(K_{n-2})$! So</p>

$$
\det(K_n) = 2\det(K_{n-1}) - \det(K_{n-2}).
$$

<p>Let us check the pattern:</p>

<ul>
  <li>$\det(K_1) = 2$</li>
  <li>$\det(K_2) = 3$</li>
  <li>$\det(K_3) = 2(3) - 2 = 4$</li>
  <li>$\det(K_4) = 2(4) - 3 = 5$</li>
</ul>

<p>Every step adds $1$! In general, $\det(K_n) = n + 1$.</p>

</div>

<div class="example">

<div class="example-title">
Example 4 — A trigonometric matrix
</div>

<p>Compute the determinant of</p>

$$
T = \begin{bmatrix}
2 & \cos\theta & \sin\theta \\
0 & \cos\theta & -\sin\theta \\
0 & \sin\theta & \cos\theta
\end{bmatrix}.
$$

<p>Expand down <strong>Column 1</strong> (two zeros!):</p>

$$
\det(T)
=
2 \det \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
=
2(\cos^2\theta + \sin^2\theta)
=
2.
$$

<p>No matter what angle $\theta$ is, the determinant is always $2$!</p>

</div>

---

## 5. Preview: the cofactor matrix and $A^{-1}$

What happens if we collect *every* cofactor $C_{ij}$ into a matrix $C$, transpose it to get $C^T$ (called the **adjugate**, $\operatorname{adj}(A)$), and multiply $A C^T$?

Let us check the entry in row $i$, column $k$ of $A C^T$:

$$
(A C^T)_{ik} = a_{i1}C_{k1} + a_{i2}C_{k2} + \cdots + a_{in}C_{kn}.
$$

- **On the diagonal ($i = k$):** that sum is literally the cofactor expansion of $\det(A)$ along row $i$! So every diagonal entry equals $\det(A)$.
- **Off the diagonal ($i \neq k$):** we are multiplying the entries of **row $i$** by the cofactors of **row $k$**. That is the determinant of a fake matrix where row $k$ has been replaced by a duplicate copy of row $i$. Two identical rows $\implies$ determinant **$0$**!

Therefore,

$$
A C^T = (\det A)\, I.
$$

Whenever $\det(A) \neq 0$, divide both sides by $\det(A)$ to get the classic **adjugate formula for the inverse**:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

$$
A^{-1} = \frac{1}{\det(A)}\, C^T = \frac{1}{\det(A)}\, \operatorname{adj}(A).
$$

</div>

### Checking on a $2 \times 2$ matrix

For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, the four cofactors are:

$$
C_{11} = +d, \qquad C_{12} = -c, \qquad C_{21} = -b, \qquad C_{22} = +a.
$$

Put them in $C$ and transpose:

$$
C = \begin{bmatrix} d & -c \\ -b & a \end{bmatrix}
\quad\Longrightarrow\quad
C^T = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.
$$

Divide by $\det(A) = ad - bc$:

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}!
$$

It recovers our familiar $2 \times 2$ inverse formula automatically!

### A quick $3 \times 3$ example

For $G = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 1 & 1 & 4 \end{bmatrix}$, you can check that $\det(G) = 1$, and its cofactor matrix and transpose are

$$
C = \begin{bmatrix} 3 & 1 & -1 \\ 2 & 2 & -1 \\ -2 & -1 & 1 \end{bmatrix},
\qquad
G^{-1} = \frac{1}{1} C^T = \begin{bmatrix} 3 & 2 & -2 \\ 1 & 2 & -1 \\ -1 & -1 & 1 \end{bmatrix}.
$$

Multiply $G G^{-1}$ and every entry collapses cleanly to $I_3$!

*(Practical note: cofactor expansion takes roughly $n!$ operations, whereas Gaussian elimination takes roughly $\frac{2}{3}n^3$. For a $20 \times 20$ numeric matrix, elimination takes microseconds while cofactors would take longer than the age of the universe! Use **elimination** for large numeric computations, and **cofactors** for theory, sparse matrices, patterns, and small symbolic formulas.)*

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Smart $3 \times 3$ cofactor expansion
</div>

<p>Compute the determinant of</p>

$$
A = \begin{bmatrix}
1 & 3 & 2 \\
0 & -2 & 0 \\
4 & 5 & -1
\end{bmatrix}
$$

<p>by choosing the easiest row or column to expand along.</p>

<details>

<summary>Show solution</summary>

<p>Row 2 has two zeros and only one nonzero entry, $a_{22} = -2$, whose checkerboard sign is $(-1)^{2+2} = +1$:</p>

$$
\det(A)
=
(-2) \cdot (+1) \det \begin{bmatrix} 1 & 2 \\ 4 & -1 \end{bmatrix}
=
-2\bigl((1)(-1) - (2)(4)\bigr)
=
-2(-1 - 8)
=
18.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Sparse $4 \times 4$ determinant
</div>

<p>Compute</p>

$$
\det \begin{bmatrix}
2 & 0 & 0 & 1 \\
3 & 1 & 2 & 0 \\
0 & 0 & 3 & 0 \\
1 & 0 & 4 & 2
\end{bmatrix}
$$

<p>using strategic cofactor expansion.</p>

<details>

<summary>Show solution</summary>

<p>Expand along <strong>Row 3</strong>, where the only nonzero entry is $3$ at position $(3, 3)$ (sign $(-1)^{3+3} = +1$):</p>

$$
\det(A)
=
+3 \det \begin{bmatrix}
2 & 0 & 1 \\
3 & 1 & 0 \\
1 & 0 & 2
\end{bmatrix}.
$$

<p>Now expand along <strong>Column 2</strong>, where the only nonzero entry is $1$ at position $(2, 2)$ (sign $(-1)^{2+2} = +1$):</p>

$$
\det(A)
=
3 \cdot (+1) \det \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}
=
3(4 - 1)
=
9.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Finding a $3 \times 3$ inverse via cofactors
</div>

<p>For the matrix</p>

$$
H = \begin{bmatrix}
1 & 2 & 0 \\
0 & 1 & 1 \\
1 & 0 & 1
\end{bmatrix},
$$

<p>find $\det(H)$, the cofactor matrix $C$, and the inverse $H^{-1} = \frac{1}{\det(H)} C^T$. Check the $(1,1)$ entry of $HH^{-1}$.</p>

<details>

<summary>Show solution</summary>

<p>First, expand along Row 1:</p>

$$
\det(H)
=
1(1 \cdot 1 - 1 \cdot 0) - 2(0 \cdot 1 - 1 \cdot 1) + 0
=
1 + 2
=
3.
$$

<p>Compute all nine cofactors using the checkerboard signs:</p>

<ul>
  <li>$C_{11} = +(1 - 0) = 1$, $\quad C_{12} = -(0 - 1) = 1$, $\quad C_{13} = +(0 - 1) = -1$</li>
  <li>$C_{21} = -(2 - 0) = -2$, $\quad C_{22} = +(1 - 0) = 1$, $\quad C_{23} = -(0 - 2) = 2$</li>
  <li>$C_{31} = +(2 - 0) = 2$, $\quad C_{32} = -(1 - 0) = -1$, $\quad C_{33} = +(1 - 0) = 1$</li>
</ul>

<p>So</p>

$$
C = \begin{bmatrix}
1 & 1 & -1 \\
-2 & 1 & 2 \\
2 & -1 & 1
\end{bmatrix},
\qquad
C^T = \begin{bmatrix}
1 & -2 & 2 \\
1 & 1 & -1 \\
-1 & 2 & 1
\end{bmatrix}.
$$

<p>Therefore,</p>

$$
H^{-1}
=
\frac{1}{3}
\begin{bmatrix}
1 & -2 & 2 \\
1 & 1 & -1 \\
-1 & 2 & 1
\end{bmatrix}.
$$

<p>Checking the $(1,1)$ entry of $HH^{-1}$:</p>

$$
\frac{1}{3}\bigl(1(1) + 2(1) + 0(-1)\bigr) = \frac{3}{3} = 1.
$$

<p>(In fact, $HC^T = 3I_3$, so $HH^{-1} = I_3$!)</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — A new tridiagonal recurrence
</div>

<p>Consider the tridiagonal matrix $T_n$ with $3$ on the main diagonal and $1$ on the sub- and super-diagonals:</p>

$$
T_1 = [3],
\quad
T_2 = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix},
\quad
T_3 = \begin{bmatrix} 3 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 3 \end{bmatrix},
\quad \ldots
$$

<p>Use cofactor expansion to show that $\det(T_n) = 3\det(T_{n-1}) - \det(T_{n-2})$, and compute $\det(T_3)$ and $\det(T_4)$.</p>

<details>

<summary>Show solution</summary>

<p>Expand $T_n$ along Row 1:</p>

$$
\det(T_n)
=
3\det(T_{n-1}) - 1 \det \begin{bmatrix} 1 & 1 & 0 & \cdots \\ 0 & 3 & 1 & \cdots \\ 0 & 1 & 3 & \cdots \\ \vdots & \vdots & \vdots & \ddots \end{bmatrix}.
$$

<p>Expanding that second determinant down its first column leaves $1 \cdot \det(T_{n-2})$, so</p>

$$
\det(T_n) = 3\det(T_{n-1}) - \det(T_{n-2}).
$$

<p>Starting from $\det(T_1) = 3$ and $\det(T_2) = 9 - 1 = 8$:</p>

<ul>
  <li>$\det(T_3) = 3(8) - 3 = 24 - 3 = 21$.</li>
  <li>$\det(T_4) = 3(21) - 8 = 63 - 8 = 55$.</li>
</ul>

<p>(Fun surprise: $3, 8, 21, 55, \ldots$ are every <em>other</em> Fibonacci number!)</p>

</details>

</div>

---

## Summary

- Applying row linearity turns $\det(A)$ into the **big formula**: a sum over $n!$ permutations picking one entry from each row and column, each with a $+$ or $-$ sign.
- The **minor** $M_{ij}$ deletes row $i$ and column $j$ and takes the determinant; the **cofactor** adds the checkerboard sign: $C_{ij} = (-1)^{i+j} M_{ij}$.
- **Cofactor expansion** works along *any* row or column—always pick the one with the most zeros!
- Cofactors shine for sparse matrices, repeating patterns (like tridiagonal matrices), and symbolic/trigonometric matrices.
- The **adjugate formula** expresses the inverse directly as $A^{-1} = \frac{1}{\det(A)} C^T$.

---

## What comes next?

We opened Module 6 by claiming that $|\det(A)|$ measures area and volume. Then we studied the three defining rules, elimination, and cofactors.

In **Lesson 28: Determinants and Volume**, we close the loop and prove *why* $|\det(A)|$ truly equals the volume of the box formed by $A$'s rows or columns—and unlock three great applications: **orthogonal matrices**, **Cramer's rule**, and the **cross product / Jacobian**!
