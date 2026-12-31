---
layout: linear-algebra-lesson
title: "Diagonalization"
lesson_number: 30
module: "Module 7 · Eigenvalues & Eigenvectors"
description: "Simplifying matrices using eigenvectors."
permalink: /linear-algebra/diagonalization/
---

## Putting all the eigenvectors into one matrix

In Lesson 29, we discovered that an $n \times n$ matrix $A$ often has $n$ special directions—its eigenvectors $\mathbf{x}_1, \mathbf{x}_2, \ldots, \mathbf{x}_n$—where multiplication by $A$ reduces to simple scalar multiplication:

$$
A\mathbf{x}_1 = \lambda_1 \mathbf{x}_1, \qquad A\mathbf{x}_2 = \lambda_2 \mathbf{x}_2, \qquad \ldots, \qquad A\mathbf{x}_n = \lambda_n \mathbf{x}_n.
$$

So far, those are $n$ separate equations. What happens if we pack all $n$ eigenvectors side by side as the columns of a single **eigenvector matrix** $S$?

Something magical happens: the matrix $A$ simplifies all the way down to a **diagonal matrix** $\Lambda$ containing the eigenvalues. That factorization is called **diagonalization**, and it turns messy matrix problems into effortless arithmetic.

---

## 1. Deriving $A = S\Lambda S^{-1}$

Suppose an $n \times n$ matrix $A$ has **$n$ linearly independent eigenvectors** $\mathbf{x}_1, \ldots, \mathbf{x}_n$ with corresponding eigenvalues $\lambda_1, \ldots, \lambda_n$. (The eigenvalues do *not* all have to be distinct—we only need $n$ independent eigenvectors.)

Stack the eigenvectors into the columns of a matrix $S$:

$$
S = \begin{bmatrix} \vert & \vert & & \vert \\ \mathbf{x}_1 & \mathbf{x}_2 & \cdots & \mathbf{x}_n \\ \vert & \vert & & \vert \end{bmatrix}.
$$

Now multiply $A$ by $S$, column by column:

$$
AS = \begin{bmatrix} \vert & \vert & & \vert \\ A\mathbf{x}_1 & A\mathbf{x}_2 & \cdots & A\mathbf{x}_n \\ \vert & \vert & & \vert \end{bmatrix}
= \begin{bmatrix} \vert & \vert & & \vert \\ \lambda_1\mathbf{x}_1 & \lambda_2\mathbf{x}_2 & \cdots & \lambda_n\mathbf{x}_n \\ \vert & \vert & & \vert \end{bmatrix}.
$$

Now ask: how do you scale column $1$ of $S$ by $\lambda_1$, column $2$ by $\lambda_2$, and so on, using a matrix multiplication on the **right**? You multiply $S$ on the right by the diagonal eigenvalue matrix $\Lambda$ (capital *Lambda*):

<div class="math-scroll">

$$
\begin{bmatrix} \vert & \vert & & \vert \\ \mathbf{x}_1 & \mathbf{x}_2 & \cdots & \mathbf{x}_n \\ \vert & \vert & & \vert \end{bmatrix}
\begin{bmatrix} \lambda_1 & 0 & \cdots & 0 \\ 0 & \lambda_2 & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & \lambda_n \end{bmatrix}
=
\begin{bmatrix} \vert & \vert & & \vert \\ \lambda_1\mathbf{x}_1 & \lambda_2\mathbf{x}_2 & \cdots & \lambda_n\mathbf{x}_n \\ \vert & \vert & & \vert \end{bmatrix}.
$$

</div>

That gives the compact matrix equation:

$$
AS = S\Lambda.
$$

Because the $n$ columns of $S$ are linearly independent, $S$ is **invertible**—so $S^{-1}$ exists! Multiplying on the right by $S^{-1}$ (or on the left by $S^{-1}$) gives the two famous forms of diagonalization:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Diagonalization
</div>

<p>If an $n \times n$ matrix $A$ has $n$ linearly independent eigenvectors (the columns of $S$), then $S$ is invertible and</p>

$$
A = S \Lambda S^{-1} \qquad \text{and equivalently} \qquad \Lambda = S^{-1} A S,
$$

<p>where $\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \ldots, \lambda_n)$ holds the eigenvalues in the <strong>exact same order</strong> as the corresponding eigenvectors in $S$.</p>

</div>

**Watch the order!** Column $j$ of $S$ must be an eigenvector for the $j$-th diagonal entry $\lambda_j$ of $\Lambda$. You can swap columns of $S$ (and scale them by nonzero constants), as long as you swap the diagonal entries of $\Lambda$ to match. Thus $S$ and $\Lambda$ are not unique, even though $S\Lambda S^{-1}$ always equals $A$.

---

## 2. The geometric picture

Read the equation $A\mathbf{v} = S\Lambda S^{-1}\mathbf{v}$ from **right to left**—the order in which matrices act on a vector $\mathbf{v}$:

1. **Change coordinates ($S^{-1}\mathbf{v}$):** Since $S$ maps standard coordinates into combinations of eigenvectors, $S^{-1}$ does the reverse—it rewrites $\mathbf{v}$ in the **eigenvector coordinate system** as $\mathbf{c} = S^{-1}\mathbf{v}$, where $\mathbf{v} = c_1\mathbf{x}_1 + \cdots + c_n\mathbf{x}_n$.
2. **Stretch independently ($\Lambda \mathbf{c}$):** In the eigenvector basis, $A$ does no rotation or mixing at all. It simply multiplies coordinate $1$ by $\lambda_1$, coordinate $2$ by $\lambda_2$, and so on.
3. **Change back ($S(\Lambda \mathbf{c})$):** Finally, $S$ translates the result back into standard coordinates.

In short, diagonalization says: *almost every transformation looks complicated only because we are looking at it through tilted glasses. Put on the eigenvector glasses, and it is just pure stretching along each axis!*

---

## 3. A complete worked example

Let's diagonalize the exact matrix from Lesson 29 so we can see all the pieces snap together.

<div class="example">

<div class="example-title">
Example — Diagonalizing $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$
</div>

<p>From Lesson 29, the eigenpairs of $A$ are:</p>

$$
\lambda_1 = 5, \quad \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},
\qquad\qquad
\lambda_2 = 2, \quad \mathbf{x}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}.
$$

<p><strong>Step 1: Build $S$ and $\Lambda$.</strong></p>

<p>Put $\mathbf{x}_1$ in column 1 and $\lambda_1$ in position $(1,1)$; put $\mathbf{x}_2$ in column 2 and $\lambda_2$ in position $(2,2)$:</p>

$$
S = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix},
\qquad
\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}.
$$

<p><strong>Step 2: Compute $S^{-1}$.</strong></p>

<p>Here $\det(S) = (1)(-2) - (1)(1) = -3$, so using the $2 \times 2$ inverse formula:</p>

$$
S^{-1} = \frac{1}{-3}\begin{bmatrix} -2 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}.
$$

<p><strong>Step 3: Check that $S\Lambda S^{-1} = A$.</strong></p>

<p>First multiply $S\Lambda$:</p>

$$
S\Lambda = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}.
$$

<p>(Notice that $AS = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix} = \begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}$, matching $S\Lambda$!)</p>

<p>Now multiply by $S^{-1}$:</p>

<div class="math-scroll">

$$
S\Lambda S^{-1} = \frac{1}{3}\begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 10 + 2 & 5 - 2 \\ 10 - 4 & 5 + 4 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 12 & 3 \\ 6 & 9 \end{bmatrix}
= \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = A. \quad \checkmark
$$

</div>

<p>We can also verify the reverse form:</p>

$$
S^{-1}AS = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 5 & 2 \\ 5 & -4 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 15 & 0 \\ 0 & 6 \end{bmatrix} = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix} = \Lambda. \quad \checkmark
$$

</div>

---

## 4. When is a matrix guaranteed to be diagonalizable?

Diagonalization required one crucial ingredient: $n$ **linearly independent** eigenvectors. When do we know for sure that we have them?

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Distinct Eigenvalues Guarantee Independence
</div>

<p>Eigenvectors corresponding to <strong>distinct eigenvalues</strong> are always linearly independent.</p>

<p>Therefore, if an $n \times n$ matrix $A$ has <strong>$n$ distinct eigenvalues</strong>, it is <strong>automatically diagonalizable</strong>.</p>

</div>

Let's prove this cleanly for two eigenvectors—the argument is short and wonderfully illuminating.

**Proof for $n = 2$:** Suppose $A\mathbf{x}_1 = \lambda_1\mathbf{x}_1$ and $A\mathbf{x}_2 = \lambda_2\mathbf{x}_2$ with $\lambda_1 \neq \lambda_2$ (and $\mathbf{x}_1, \mathbf{x}_2 \neq \mathbf{0}$). Assume a linear combination equals zero:

$$
c_1\mathbf{x}_1 + c_2\mathbf{x}_2 = \mathbf{0}. \tag{1}
$$

We must show $c_1 = c_2 = 0$. Multiply equation $(1)$ by $A$:

$$
c_1\lambda_1\mathbf{x}_1 + c_2\lambda_2\mathbf{x}_2 = \mathbf{0}. \tag{2}
$$

Also multiply equation $(1)$ by $\lambda_2$:

$$
c_1\lambda_2\mathbf{x}_1 + c_2\lambda_2\mathbf{x}_2 = \mathbf{0}. \tag{3}
$$

Subtract $(3)$ from $(2)$ to knock out the $\mathbf{x}_2$ term:

$$
c_1(\lambda_1 - \lambda_2)\mathbf{x}_1 = \mathbf{0}.
$$

Since $\lambda_1 \neq \lambda_2$ and $\mathbf{x}_1 \neq \mathbf{0}$, we are forced to conclude $c_1 = 0$. Plugging $c_1 = 0$ back into $(1)$ gives $c_2\mathbf{x}_2 = \mathbf{0}$, so $c_2 = 0$ as well. Hence $\mathbf{x}_1$ and $\mathbf{x}_2$ are linearly independent! $\blacksquare$

The exact same elimination idea extends by mathematical induction to any $k$ eigenvectors corresponding to $k$ distinct eigenvalues $\lambda_1, \ldots, \lambda_k$: if $c_1\mathbf{x}_1 + \cdots + c_k\mathbf{x}_k = \mathbf{0}$, multiplying by $A - \lambda_k I$ eliminates $\mathbf{x}_k$ while keeping nonzero factors $(\lambda_i - \lambda_k)$ on the rest, forcing all coefficients to vanish.

---

## 5. Non-diagonalizable (defective) matrices

What if an eigenvalue is **repeated**? Then a matrix *might* still be diagonalizable—or it might fall short of $n$ independent eigenvectors.

To tell the two cases apart, we compare two numbers for every eigenvalue $\lambda$:

- **Algebraic multiplicity (AM):** how many times $\lambda$ appears as a root of the characteristic polynomial $\det(A - \lambda I) = 0$.
- **Geometric multiplicity (GM):** the dimension of the eigenspace $N(A - \lambda I)$—that is, how many *independent eigenvectors* belong to $\lambda$.

It is always true that:

$$
1 \le \operatorname{GM}(\lambda) \le \operatorname{AM}(\lambda).
$$

A matrix is **diagonalizable** if and only if $\operatorname{GM}(\lambda) = \operatorname{AM}(\lambda)$ for **every** eigenvalue $\lambda$ (so the independent eigenvectors add up to $n$). When some eigenvalue has $\operatorname{GM}(\lambda) < \operatorname{AM}(\lambda)$, the matrix is called **defective** and cannot be diagonalized.

<div class="example">

<div class="example-title">
Example — Two matrices with repeated eigenvalue $\lambda = 1, 1$
</div>

<p><strong>Case A: The identity matrix $I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.</strong></p>

<p>Here $\lambda = 1$ has $\operatorname{AM} = 2$. What is $N(I - 1\cdot I) = N(0)$? Every vector in $\mathbb{R}^2$! So $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $\begin{bmatrix} 0 \\ 1 \end{bmatrix}$ are independent eigenvectors, giving $\operatorname{GM} = 2 = \operatorname{AM}$. Indeed, $I$ is already diagonal! (The same holds for any scalar multiple $cI$.)</p>

<p><strong>Case B: The shear matrix $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.</strong></p>

<p>Again $\lambda = 1$ has $\operatorname{AM} = 2$. But</p>

$$
A - I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}
$$

<p>has rank $1$, so its nullspace has dimension $2 - 1 = 1$: only $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ (and its multiples) are eigenvectors. Thus $\operatorname{GM} = 1 < 2 = \operatorname{AM}$.</p>

<p>You cannot fill a $2 \times 2$ invertible matrix $S$ with only one independent eigenvector! Therefore, <strong>the shear matrix is not diagonalizable</strong>.</p>

</div>

Notice also that for real matrices with **complex** eigenvalues (like the $90^\circ$ rotation $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$), the matrix is *not* diagonalizable over $\mathbb{R}$, though it *is* diagonalizable over $\mathbb{C}$ because its two eigenvalues $i$ and $-i$ are distinct.

---

## 6. Invertibility vs. diagonalizability

One of the most common beginner mistakes is mixing up **invertibility** and **diagonalizability**. They are **two completely independent properties**!

- **Invertibility** asks: are all eigenvalues **nonzero**? ($\lambda_i \neq 0 \iff \det(A) \neq 0$.)
- **Diagonalizability** asks: are there **$n$ linearly independent eigenvectors**? (No shortage of eigenvectors.)

To prove they are completely separate, here is a $2 \times 2$ matrix for **every** one of the four combinations:

| Matrix | Eigenvalues | Invertible? | Diagonalizable? |
| --- | --- | --- | --- |
| $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ | $5, 2$ | Yes ($\lambda_i \neq 0$) | Yes (2 distinct $\lambda$'s) |
| $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ | $1, 1$ | Yes ($\det = 1$) | **No** (only 1 eigenvector) |
| $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ | $1, 0$ | **No** ($\det = 0$) | Yes (already diagonal!) |
| $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ | $0, 0$ | **No** ($\det = 0$) | **No** (only 1 eigenvector) |

Look at those middle two rows: a projection matrix is singular yet perfectly diagonalizable, while a shear matrix is invertible yet impossible to diagonalize!

---

## 7. Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Diagonalize a triangular matrix
</div>

<p>Diagonalize</p>

$$
A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}
$$

<p>by finding $S$, $\Lambda$, and $S^{-1}$. Verify that $S\Lambda S^{-1} = A$.</p>

<details>

<summary>Show solution</summary>

<p>Because $A$ is upper triangular, the eigenvalues are $\lambda_1 = 2$ and $\lambda_2 = 3$.</p>

<p>For $\lambda_1 = 2$: $A - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.</p>

<p>For $\lambda_2 = 3$: $A - 3I = \begin{bmatrix} -1 & 1 \\ 0 & 0 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.</p>

<p>So</p>

$$
S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \qquad
\Lambda = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}, \qquad
S^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}.
$$

<p>Verify:</p>

$$
S\Lambda S^{-1} = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 2 & 3 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} = A. \quad \checkmark
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Test for diagonalizability
</div>

<p>Is the matrix</p>

$$
B = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}
$$

<p>diagonalizable? Justify using algebraic and geometric multiplicities.</p>

<details>

<summary>Show solution</summary>

<p>The characteristic polynomial is $\det(B - \lambda I) = (2 - \lambda)^2$, so $\lambda = 2$ is the only eigenvalue, with <strong>algebraic multiplicity</strong> $\operatorname{AM} = 2$.</p>

<p>Now compute $B - 2I$:</p>

$$
B - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}.
$$

<p>This has rank $1$, so the nullspace $N(B - 2I) = \operatorname{span}\left\{\begin{bmatrix} 1 \\ 0 \end{bmatrix}\right\}$ has dimension $1$. Therefore the <strong>geometric multiplicity</strong> is $\operatorname{GM} = 1$.</p>

<p>Since $\operatorname{GM} = 1 < 2 = \operatorname{AM}$, the matrix $B$ is <strong>not diagonalizable</strong> (it is defective). Note that $B$ <em>is</em> invertible since $\det(B) = 4 \neq 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Reconstruct a matrix from its eigenpairs
</div>

<p>Find the unique $2 \times 2$ matrix $A$ that has eigenpairs</p>

$$
\lambda_1 = 3, \quad \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}
\qquad\text{and}\qquad
\lambda_2 = -1, \quad \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Since $A = S\Lambda S^{-1}$, form</p>

$$
S = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}.
$$

<p>Here $\det(S) = -2$, so</p>

$$
S^{-1} = \frac{1}{-2}\begin{bmatrix} -1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}.
$$

<p>Multiply out:</p>

$$
A = S\Lambda S^{-1} = \frac{1}{2}\begin{bmatrix} 3 & -1 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 2 & 4 \\ 4 & 2 \end{bmatrix}
= \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}.
$$

<p>Check: $A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ and $A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix} = -1\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. $\checkmark$</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — True or false?
</div>

<p>Decide whether each statement is true or false, and briefly explain why:</p>

<ol>
  <li>Every invertible $n \times n$ matrix is diagonalizable.</li>
  <li>If $A$ is diagonalizable, then $A + 5I$ is also diagonalizable.</li>
  <li>If $A$ has a zero eigenvalue, it cannot be diagonalized.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li><strong>False.</strong> The shear matrix $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is invertible ($\det = 1$) but defective (not diagonalizable).</li>
  <li><strong>True.</strong> If $A = S\Lambda S^{-1}$, then $A + 5I = S\Lambda S^{-1} + S(5I)S^{-1} = S(\Lambda + 5I)S^{-1}$, which is diagonalized by the <strong>exact same</strong> eigenvector matrix $S$ (each eigenvalue simply increases by $5$).</li>
  <li><strong>False.</strong> The projection matrix $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ has $\lambda = 0$, so it is singular, yet it is already diagonal (hence diagonalizable).</li>
</ol>

</details>

</div>

---

## Summary

- Stacking $n$ linearly independent eigenvectors into $S$ gives $AS = S\Lambda$, so **$A = S\Lambda S^{-1}$** and **$\Lambda = S^{-1}AS$**.
- Geometrically, $S\Lambda S^{-1}$ means: switch into the eigenvector basis ($S^{-1}$), scale along each axis ($\Lambda$), and switch back ($S$).
- Eigenvectors for **distinct eigenvalues** are always linearly independent, so $n$ distinct eigenvalues guarantee diagonalizability.
- For repeated eigenvalues, compare algebraic multiplicity (AM) and geometric multiplicity (GM): $A$ is diagonalizable iff $\operatorname{GM} = \operatorname{AM}$ for every eigenvalue. Otherwise $A$ is **defective**.
- **Invertibility** ($\lambda_i \neq 0$) and **diagonalizability** (enough independent eigenvectors) are completely unrelated properties.

---

## What comes next?

Now comes the immediate payoff of writing $A = S\Lambda S^{-1}$.

Suppose you need to apply a matrix **10 times, 100 times, or $k$ times in a row**—like tracking a population, a random walk, or the Fibonacci sequence. Multiplying $A$ by itself directly is exhausting, yet diagonalization makes $A^k$ collapse in a single line.

That is Lesson 31: **Powers of a Matrix**.
