---
layout: linear-algebra-lesson
title: "Properties of Determinants"
lesson_number: 26
module: "Module 6 · Determinants"
description: "How row operations change determinants."
permalink: /linear-algebra/determinant-properties/
---

## Why learn the rules instead of memorizing huge formulas?

In Lesson 25, we saw that for a $2 \times 2$ matrix,

$$
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc,
$$

and for any triangular matrix, the determinant is simply the product of its diagonal entries.

That gives us a brilliant idea. In Module 1, we used **Gaussian elimination** to reduce *any* square matrix $A$ into an upper triangular matrix $U$!

If we know exactly how each row operation changes the determinant, we can compute the determinant of a $4 \times 4$—or even a $100 \times 100$—matrix effortlessly.

Even better, it turns out the **entire theory of determinants** grows out of just **three simple defining rules**.

---

## 1. The three defining properties

The determinant is the *unique* function assigning a number $\det(A)$ to every square matrix $A$ that obeys these three rules:

### Property 1 — The determinant of the identity is $1$

$$
\det(I) = 1.
$$

Geometrically, the identity matrix does nothing to the unit square or unit cube. Area and volume stay equal to $1$.

### Property 2 — Swapping two rows reverses the sign

If you exchange any two rows of $A$, the determinant multiplies by $-1$:

<div class="math-scroll">

$$
\det \begin{bmatrix} c & d \\ a & b \end{bmatrix}
=
-\det \begin{bmatrix} a & b \\ c & d \end{bmatrix}.
$$

</div>

We already saw this for the permutation matrix $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$: swapping the rows of $I$ gives $\det(P) = -1$. In general, any row swap flips orientation.

### Property 3 — Linearity in each row separately

The determinant is linear in **one row at a time**, keeping all other rows fixed. This breaks into two pieces:

**(3a) Scaling a single row scales the determinant by the same factor:**

<div class="math-scroll">

$$
\det \begin{bmatrix} ta & tb \\ c & d \end{bmatrix}
=
t \det \begin{bmatrix} a & b \\ c & d \end{bmatrix}.
$$

</div>

Notice the rule applies to *one* row. Double one edge of a rectangle, and the area doubles!

**(3b) Splitting a sum in a single row splits the determinant:**

<div class="math-scroll">

$$
\det \begin{bmatrix} a + a' & b + b' \\ c & d \end{bmatrix}
=
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix}
+
\det \begin{bmatrix} a' & b' \\ c & d \end{bmatrix}.
$$

</div>

Think of adding two vectors along one edge of a parallelogram while keeping the other edge fixed: the signed areas add up cleanly!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Every single determinant property—and every formula in this module—follows logically from just <strong>three rules</strong>:</p>

<ol>
  <li>$\det(I) = 1$</li>
  <li>Swapping two rows flips the sign of $\det(A)$</li>
  <li>$\det(A)$ is linear in each row separately</li>
</ol>

</div>

---

## 2. Common trap: $\det(A + B) \neq \det(A) + \det(B)$

Property 3 is *so* tempting to misread that it deserves its own warning sign.

Linearity works **one row at a time**—it does **not** mean $\det(A + B) = \det(A) + \det(B)$!

Check with the simplest possible example: $A = I_2$ and $B = I_2$.

$$
\det(A) + \det(B) = \det(I_2) + \det(I_2) = 1 + 1 = 2.
$$

Now add the matrices *first*:

$$
A + B = 2I_2 = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix},
\qquad
\det(A + B) = (2)(2) = 4.
$$

Clearly $4 \neq 2$! When you multiply an *entire* $2 \times 2$ matrix by $2$, you double **both** rows, so the determinant multiplies by $2^2 = 4$, not $2$.

---

## 3. Derived properties: row operations and zeros

Now watch how quickly Properties 1–3 produce everything we need for elimination.

### Property 4 — Two equal rows give $\det(A) = 0$

Suppose $A$ has two identical rows. Swap those two rows:

- The matrix does not change at all, so the determinant is still $\det(A)$.
- By Property 2, swapping two rows flips the sign, so the determinant becomes $-\det(A)$.

Therefore,

$$
\det(A) = -\det(A)
\quad\Longrightarrow\quad
2\det(A) = 0
\quad\Longrightarrow\quad
\det(A) = 0.
$$

### Property 5 — Elimination steps leave $\det(A)$ unchanged

Subtracting a multiple $\ell$ of row $i$ from row $j$ does **not** change the determinant!

Let us prove it for a $2 \times 2$ matrix using Properties 3 and 4:

<div class="math-scroll">

$$
\det \begin{bmatrix} a & b \\ c - \ell a & d - \ell b \end{bmatrix}
=
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix}
- \ell \det \begin{bmatrix} a & b \\ a & b \end{bmatrix}
=
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} - 0.
$$

</div>

The exact same argument works for any size $n \times n$. **Standard elimination steps keep the determinant completely unchanged.**

### Property 6 — A row of zeros gives $\det(A) = 0$

Multiply the zero row by $t = 0$. The matrix doesn't change, and by Property 3a:

$$
\det(A) = 0 \cdot \det(A) = 0.
$$

### Property 7 — Triangular matrix: product of the diagonal entries

Suppose $U$ is upper triangular with diagonal entries $d_1, d_2, \ldots, d_n$.

- If any diagonal entry is $0$, elimination produces a row of zeros, so $\det(U) = 0 = d_1 d_2 \cdots d_n$.
- If all diagonal entries are nonzero, we can eliminate **upward** (above each pivot) using Property 5 without changing $\det(U)$ until we reach the diagonal matrix $\operatorname{diag}(d_1, d_2, \ldots, d_n)$. Then pull out each factor $d_i$ one row at a time using Property 3a, leaving $\det(I) = 1$:

$$
\det(U) = d_1 d_2 \cdots d_n \cdot \det(I) = d_1 d_2 \cdots d_n.
$$

### Property 8 — $A$ is singular if and only if $\det(A) = 0$

Reduce $A$ to an upper triangular echelon matrix $U$ using only row swaps ($s$ of them) and subtracting multiples of rows from other rows. Then:

$$
\det(A) = (-1)^s \det(U) = (-1)^s \cdot (\text{product of diagonal entries of } U).
$$

- If $A$ is **invertible**, it has $n$ nonzero pivots, so $\det(A) = (-1)^s d_1 d_2 \cdots d_n \neq 0$.
- If $A$ is **singular**, $U$ has a zero row (a zero on the diagonal), so $\det(A) = 0$.

---

## 4. Worked example: a $4 \times 4$ determinant by elimination

Let us put Property 5 and row swaps to work on a full $4 \times 4$ matrix. Just keep a careful count of **row swaps**!

<div class="example">

<div class="example-title">
Example — $4 \times 4$ determinant via Gaussian elimination
</div>

<p>Compute the determinant of</p>

$$
A = \begin{bmatrix}
0 & 2 & 1 & 1 \\
1 & 1 & 0 & 2 \\
2 & 0 & 1 & 1 \\
1 & -1 & 2 & 0
\end{bmatrix}.
$$

<p><strong>Step 1: Swap Row 1 and Row 2</strong> to get a pivot in the top-left corner. Remember: <strong>1 row swap multiplies $\det$ by $-1$!</strong></p>

<div class="math-scroll">

$$
\det(A)
=
-\det \begin{bmatrix}
1 & 1 & 0 & 2 \\
0 & 2 & 1 & 1 \\
2 & 0 & 1 & 1 \\
1 & -1 & 2 & 0
\end{bmatrix}.
$$

</div>

<p><strong>Step 2: Eliminate below the first pivot</strong> ($R_3 \leftarrow R_3 - 2R_1$, $R_4 \leftarrow R_4 - R_1$). The determinant does not change:</p>

<div class="math-scroll">

$$
\det(A)
=
-\det \begin{bmatrix}
1 & 1 & 0 & 2 \\
0 & 2 & 1 & 1 \\
0 & -2 & 1 & -3 \\
0 & -2 & 2 & -2
\end{bmatrix}.
$$

</div>

<p><strong>Step 3: Eliminate below the second pivot</strong> ($R_3 \leftarrow R_3 + R_2$, $R_4 \leftarrow R_4 + R_2$). Again, no sign change:</p>

<div class="math-scroll">

$$
\det(A)
=
-\det \begin{bmatrix}
1 & 1 & 0 & 2 \\
0 & 2 & 1 & 1 \\
0 & 0 & 2 & -2 \\
0 & 0 & 3 & -1
\end{bmatrix}.
$$

</div>

<p><strong>Step 4: Eliminate below the third pivot</strong> ($R_4 \leftarrow R_4 - \frac{3}{2} R_3$):</p>

<div class="math-scroll">

$$
\det(A)
=
-\det \begin{bmatrix}
1 & 1 & 0 & 2 \\
0 & 2 & 1 & 1 \\
0 & 0 & 2 & -2 \\
0 & 0 & 0 & 2
\end{bmatrix}.
$$

</div>

<p>Now we have an upper triangular matrix with pivots $1, 2, 2, 2$! Multiply them together and apply the sign $(-1)^1 = -1$ from our single row swap:</p>

$$
\det(A) = -(1)(2)(2)(2) = -8.
$$

<p>Not a single giant formula needed—just four clean elimination steps!</p>

</div>

*(Note: if you ever scale a row by a factor $c$ during elimination to avoid fractions, remember Property 3a: scaling a row multiplies the determinant by $c$, so you must divide your final result by $c$ to recover $\det(A)$!)*

---

## 5. Three more superstar properties

### Property 9 — Product rule: $\det(AB) = \det(A)\det(B)$

This is one of the most useful formulas in all of linear algebra:

$$
\det(AB) = \det(A)\det(B).
$$

**Why is this true geometrically?** Applying $B$ scales every area/volume by $|\det(B)|$. Applying $A$ next scales that new area/volume by $|\det(A)|$. Together, $AB$ scales area/volume by $|\det(A)\det(B)|$—and the orientation signs multiply too!

### Property 10 — Inverse rule: $\det(A^{-1}) = \dfrac{1}{\det(A)}$

If $A$ is invertible, then $AA^{-1} = I$. Take determinants using Property 9:

$$
\det(A)\det(A^{-1}) = \det(I) = 1
\quad\Longrightarrow\quad
\det(A^{-1}) = \frac{1}{\det(A)}.
$$

That matches intuition perfectly: if $A$ doubles areas ($\det = 2$), then $A^{-1}$ must cut areas in half ($\det = 1/2$).

### Property 11 — Transpose rule: $\det(A^T) = \det(A)$

Taking the transpose never changes the determinant:

$$
\det(A^T) = \det(A).
$$

To see why, recall the factorization $PA = LU$ from Module 2 (where $P$ is a permutation matrix, $L$ is lower triangular with $1$s on the diagonal, and $U$ is upper triangular). Transposing gives $A^T P^T = U^T L^T$. Using Property 9:

$$
\det(P)\det(A) = \det(L)\det(U)
\qquad\text{and}\qquad
\det(A^T)\det(P^T) = \det(U^T)\det(L^T).
$$

Since transposing a triangular matrix preserves its diagonal entries, $\det(L^T) = \det(L)$ and $\det(U^T) = \det(U)$. And since $P^{-1} = P^T$, $\det(P^T) = \det(P) = \pm 1$. Therefore, $\det(A^T) = \det(A)$!

**What a bonus this gives us:** every rule we proved for **rows** applies identically to **columns**!

- Swapping two columns flips the sign of $\det(A)$.
- A column of zeros or two equal columns gives $\det(A) = 0$.
- $\det(A)$ is linear in each column separately.
- Adding a multiple of one column to another leaves $\det(A)$ unchanged.

### Property 12 — Scaling the whole matrix: $\det(cA) = c^n \det(A)$

If $A$ is an $n \times n$ matrix and $c$ is a scalar, multiplying $A$ by $c$ multiplies **every one of its $n$ rows** by $c$. Applying Property 3a $n$ times pulls out $n$ copies of $c$:

$$
\det(cA) = c^n \det(A).
$$

Double all sides of a square ($n = 2$), and its area grows by $2^2 = 4$. Double all edges of a cube ($n = 3$), and its volume grows by $2^3 = 8$!

---

## Quick reference table

| Property | Rule |
| :--- | :--- |
| Identity | $\det(I) = 1$ |
| Row swap | Swapping two rows multiplies $\det$ by $-1$ |
| Row scaling | Multiplying **one** row by $t$ multiplies $\det$ by $t$ |
| Row elimination | $R_j \leftarrow R_j - \ell R_i$ leaves $\det$ unchanged |
| Zero row / equal rows | $\det(A) = 0$ |
| Triangular | $\det(U) = d_1 d_2 \cdots d_n$ |
| Product | $\det(AB) = \det(A)\det(B)$ |
| Inverse | $\det(A^{-1}) = 1 / \det(A)$ |
| Transpose | $\det(A^T) = \det(A)$ |
| Matrix scaling ($n \times n$) | $\det(cA) = c^n \det(A)$ |
| **Watch out!** | $\det(A + B) \neq \det(A) + \det(B)$ in general |

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Elimination with a row swap
</div>

<p>Compute the determinant of</p>

$$
A = \begin{bmatrix}
0 & 1 & 3 \\
2 & 2 & -2 \\
4 & 1 & -1
\end{bmatrix}
$$

<p>using Gaussian elimination, tracking any row swaps.</p>

<details>

<summary>Show solution</summary>

<p>Swap Row 1 and Row 2 (one swap introduces a factor of $-1$):</p>

$$
\det(A)
=
-\det \begin{bmatrix}
2 & 2 & -2 \\
0 & 1 & 3 \\
4 & 1 & -1
\end{bmatrix}.
$$

<p>Eliminate below the first pivot with $R_3 \leftarrow R_3 - 2R_1$:</p>

$$
\det(A)
=
-\det \begin{bmatrix}
2 & 2 & -2 \\
0 & 1 & 3 \\
0 & -3 & 3
\end{bmatrix}.
$$

<p>Eliminate below the second pivot with $R_3 \leftarrow R_3 + 3R_2$:</p>

$$
\det(A)
=
-\det \begin{bmatrix}
2 & 2 & -2 \\
0 & 1 & 3 \\
0 & 0 & 12
\end{bmatrix}.
$$

<p>Multiply the diagonal pivots and include the minus sign:</p>

$$
\det(A) = -(2)(1)(12) = -24.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Using the algebraic rules
</div>

<p>Suppose $A$ and $B$ are $3 \times 3$ matrices with $\det(A) = 3$ and $\det(B) = -2$. Find:</p>

<ol>
  <li>$\det(AB)$</li>
  <li>$\det(A^{-1})$</li>
  <li>$\det(2A)$</li>
  <li>$\det(A^T B^2)$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>By the product rule:</li>
</ol>

   $$
   \det(AB) = \det(A)\det(B) = (3)(-2) = -6.
   $$

<ol>
  <li>By the inverse rule:</li>
</ol>

   $$
   \det(A^{-1}) = \frac{1}{\det(A)} = \frac{1}{3}.
   $$

<ol>
  <li>Since $A$ is $3 \times 3$ ($n = 3$), multiplying by $2$ multiplies all $3$ rows by $2$:</li>
</ol>

   $$
   \det(2A) = 2^3 \det(A) = 8 \cdot 3 = 24.
   $$

<ol>
  <li>Using the product and transpose rules:</li>
</ol>

   $$
   \det(A^T B^2) = \det(A^T)\det(B)\det(B) = (3)(-2)(-2) = 12.
   $$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Tracking row operations symbolically
</div>

<p>Suppose</p>

$$
\det \begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix} = 5.
$$

<p>Find the determinant of each matrix below:</p>

<ol>
  <li>$\begin{bmatrix} g & h & i \\ d & e & f \\ a & b & c \end{bmatrix}$</li>
  <li>$\begin{bmatrix} a & b & c \\ 2d & 2e & 2f \\ g & h & i \end{bmatrix}$</li>
  <li>$\begin{bmatrix} a & b & c \\ d & e & f \\ g + 4a & h + 4b & i + 4c \end{bmatrix}$</li>
  <li>$\begin{bmatrix} d & e & f \\ a & b & c \\ 3g & 3h & 3i \end{bmatrix}$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li><strong>Row 1 and Row 3 swapped</strong> (1 swap $\to$ multiply by $-1$):</li>
</ol>

   $$
   -5.
   $$

<ol>
  <li><strong>Row 2 scaled by $2$</strong> (multiply by $2$):</li>
</ol>

   $$
   2 \cdot 5 = 10.
   $$

<ol>
  <li><strong>Multiple of Row 1 added to Row 3</strong> (no change):</li>
</ol>

   $$
   5.
   $$

<ol>
  <li><strong>Row 1 and Row 2 swapped ($\times (-1)$), and Row 3 scaled by $3$ ($\times 3$):</strong></li>
</ol>

   $$
   (-1)(3)(5) = -15.
   $$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Determinants of orthogonal matrices
</div>

<p>Recall from Module 5 that a square orthogonal matrix $Q$ satisfies $Q^T Q = I$. Use the properties of determinants to prove that $\det(Q)$ can only be $+1$ or $-1$.</p>

<details>

<summary>Show solution</summary>

<p>Take the determinant of both sides of $Q^T Q = I$:</p>

$$
\det(Q^T Q) = \det(I) = 1.
$$

<p>By the product rule,</p>

$$
\det(Q^T)\det(Q) = 1.
$$

<p>By the transpose rule, $\det(Q^T) = \det(Q)$, so</p>

$$
\bigl(\det(Q)\bigr)^2 = 1.
$$

<p>Taking square roots gives</p>

$$
\det(Q) = \pm 1.
$$

<p>(We will see in Lesson 28 that $+1$ corresponds to rotations and $-1$ corresponds to reflections!)</p>

</details>

</div>

---

## Summary

- Three defining rules determine everything: $\det(I) = 1$, swapping two rows flips the sign, and $\det$ is linear in each row separately.
- **Standard elimination** ($R_j \leftarrow R_j - \ell R_i$) leaves $\det(A)$ unchanged, so $\det(A) = (-1)^s \cdot (\text{product of pivots of } U)$ where $s$ is the number of row swaps.
- **Algebraic rules:** $\det(AB) = \det(A)\det(B)$, $\det(A^{-1}) = 1/\det(A)$, $\det(A^T) = \det(A)$, and $\det(cA) = c^n \det(A)$.
- Because $\det(A^T) = \det(A)$, every row property also applies to **columns**.
- Never forget: $\det(A + B) \neq \det(A) + \det(B)$ in general!

---

## What comes next?

Gaussian elimination is fast and practical for numbers—it computes an $n \times n$ determinant in roughly $\frac{2}{3}n^3$ operations.

But what if the entries of $A$ are symbols (like $a, b, c$ or $\lambda$), or the matrix is mostly zeros? Then we want an explicit **formula** for the determinant.

In **Lesson 27: Cofactors**, we will unfold row linearity into the "big formula," discover the elegant checkerboard pattern of **cofactor expansion**, and meet a classic formula for $A^{-1}$!
