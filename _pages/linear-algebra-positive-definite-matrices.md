---
layout: linear-algebra-lesson
title: "Positive Definite Matrices"
lesson_number: 33
module: "Module 7 · Eigenvalues & Eigenvectors"
description: "Quadratic forms, energy, and stability."
permalink: /linear-algebra/positive-definite-matrices/
---

## From numbers to bowls

In single-variable calculus, how do you know that $f(x) = ax^2$ has a minimum at $x = 0$?

You simply check whether $a > 0$! If $a > 0$, the parabola $ax^2$ opens **upward** like a bowl, and $f(x) > 0$ for every $x \neq 0$.

Now move to $n$ variables. The multivariable version of $ax^2$ is the scalar number $\mathbf{x}^T A \mathbf{x}$, where $A$ is a real **symmetric** $n \times n$ matrix.

> What does it mean for a matrix $A$ to be "positive"—so that $\mathbf{x}^T A \mathbf{x}$ opens upward like a bowl in every direction?

That is the concept of a **positive definite matrix**. It ties together almost everything we have learned so far: eigenvalues, pivots, determinants, least squares, and symmetric matrices!

---

## 1. Quadratic forms and energy surfaces

For a real symmetric $2 \times 2$ matrix $A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ and vector $\mathbf{x} = \begin{bmatrix} x \\ y \end{bmatrix}$, multiply out $\mathbf{x}^T A \mathbf{x}$:

$$
\mathbf{x}^T A \mathbf{x}
= \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix}
= ax^2 + 2bxy + cy^2.
$$

This expression is called a **quadratic form**. Every term has degree $2$ ($x^2$, $xy$, or $y^2$), and notice it produces a single scalar "energy" value $E(x, y) = \mathbf{x}^T A \mathbf{x}$ for every point $(x, y)$ in the plane.

*(Why assume $A$ is symmetric? Because for any square matrix, the cross term $b_{12}xy + b_{21}yx$ depends only on the average $b = \frac{b_{12}+b_{21}}{2}$ anyway—so we always replace $A$ by its symmetric part $\frac{1}{2}(A + A^T)$ without changing $\mathbf{x}^T A \mathbf{x}$!)*

Plot $z = \mathbf{x}^T A \mathbf{x}$ above the $(x, y)$-plane, and there are four fundamental shapes:

- **Positive definite:** $\mathbf{x}^T A \mathbf{x} > 0$ for all $\mathbf{x} \neq \mathbf{0}$. The surface is a **bowl opening upward** with a unique minimum at the origin $(0, 0)$.
- **Positive semidefinite:** $\mathbf{x}^T A \mathbf{x} \ge 0$ for all $\mathbf{x}$ (with equality for some $\mathbf{x} \neq \mathbf{0}$). The surface is a **trough/valley** that touches zero along a line or subspace.
- **Negative definite:** $\mathbf{x}^T A \mathbf{x} < 0$ for all $\mathbf{x} \neq \mathbf{0}$. The surface is an **upside-down bowl** with a unique maximum at the origin.
- **Indefinite:** $\mathbf{x}^T A \mathbf{x}$ is positive in some directions and negative in others. The surface is a **saddle**—curving up in one direction and down in another!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Definition of Positive Definite
</div>

<p>A real <strong>symmetric</strong> $n \times n$ matrix $A$ is <strong>positive definite</strong> if its quadratic form (energy) is strictly positive for every nonzero vector:</p>

$$
\mathbf{x}^T A \mathbf{x} > 0 \qquad \text{for all } \mathbf{x} \neq \mathbf{0}.
$$

</div>

---

## 2. Four equivalent tests for positive definiteness

Checking $\mathbf{x}^T A \mathbf{x} > 0$ for *infinitely many* vectors $\mathbf{x}$ directly looks impossible! Fortunately, for any real symmetric matrix $A$, there are **four completely equivalent tests**—and if *any one* passes, all four pass!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — The Four Positive Definite Tests
</div>

<p>For a real symmetric $n \times n$ matrix $A$, the following five statements are <strong>all equivalent</strong>:</p>

<ol>
  <li><strong>Energy test:</strong> $\mathbf{x}^T A \mathbf{x} > 0$ for every nonzero $\mathbf{x} \in \mathbb{R}^n$.</li>
  <li><strong>Eigenvalue test:</strong> All $n$ eigenvalues of $A$ are strictly positive: $\lambda_1 > 0, \lambda_2 > 0, \ldots, \lambda_n > 0$.</li>
  <li><strong>Determinant test (Sylvester's criterion):</strong> All $n$ <strong>leading principal determinants</strong> (the top-left $1\times 1$, $2\times 2$, $\ldots$, $n\times n$ submatrices $A_k$) are strictly positive:</li>
</ol>

   $$
   \det(A_1) > 0, \quad \det(A_2) > 0, \quad \ldots, \quad \det(A_n) > 0.
   $$

<ol>
  <li><strong>Pivot test:</strong> All $n$ pivots of $A$ (from elimination with no row swaps) are strictly positive: $d_1 > 0, d_2 > 0, \ldots, d_n > 0$.</li>
  <li><strong>Factorization test:</strong> $A = R^T R$ for some matrix $R$ with <strong>linearly independent columns</strong> (for instance, the Cholesky factorization $A = L L^T$, where $L$ is lower triangular with positive diagonal entries).</li>
</ol>

</div>

**Why do all of these say the exact same thing?** Look at the intuition behind each link:

- **Energy $\iff$ Eigenvalues:** By the Spectral Theorem (Lesson 32), write $A = Q\Lambda Q^T$ and switch coordinates to $\mathbf{y} = Q^T\mathbf{x}$. Then:

  $$
  \mathbf{x}^T A \mathbf{x} = \mathbf{y}^T \Lambda \mathbf{y} = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \cdots + \lambda_n y_n^2.
  $$

  A pure sum of squares is always $> 0$ (for $\mathbf{y} \neq \mathbf{0}$) if and only if every coefficient $\lambda_i$ is $> 0$! And notice the eigenvalues literally measure the bowl's steepness along each perpendicular axis!

- **Energy $\iff$ Pivots:** Completing the square in $2\times 2$ shows this instantly:

  $$
  ax^2 + 2bxy + cy^2 = a\left(x + \frac{b}{a}y\right)^2 + \frac{ac - b^2}{a}y^2.
  $$

  The numbers outside the squares—$a$ and $\frac{ac - b^2}{a}$—are **literally the two pivots** $d_1$ and $d_2$! They are both positive iff the quadratic form is strictly positive.

- **Pivots $\iff$ Leading determinants:** Without row swaps, the determinant of each top-left $k \times k$ submatrix $A_k$ equals the product of the first $k$ pivots: $\det(A_k) = d_1 d_2 \cdots d_k$, so $d_k = \det(A_k)/\det(A_{k-1})$. Thus every pivot is positive iff every leading determinant is positive!

- **Energy $\iff$ $A = R^T R$:** If $A = R^T R$, then

  $$
  \mathbf{x}^T A \mathbf{x} = \mathbf{x}^T R^T R \mathbf{x} = (R\mathbf{x})^T(R\mathbf{x}) = \|R\mathbf{x}\|^2 \ge 0.
  $$

  This is strictly positive for all $\mathbf{x} \neq \mathbf{0}$ if and only if $R\mathbf{x} = \mathbf{0}$ has only the trivial solution $\mathbf{x} = \mathbf{0}$—which means $R$ has **linearly independent columns**! (Conversely, from $A = Q\Lambda Q^T$ with $\lambda_i > 0$, setting $R = \sqrt{\Lambda}Q^T$ gives $R^T R = Q\Lambda Q^T = A$!)

**Common trap on negative definite matrices:** To test if $A$ is *negative* definite, check all $\lambda_i < 0$—do **not** demand all leading determinants be negative! Since $\det(A_k) = \text{product of } k \text{ negative pivots}$, the leading determinants must **alternate** in sign: $\det(A_1) < 0$, $\det(A_2) > 0$, $\det(A_3) < 0$, $\ldots$.

---

## 3. Side-by-side comparison: bowl, trough, and saddle

Let's compare three symmetric $2 \times 2$ matrices that all start with the exact same top-left entry $a = 2$.

<div class="example">

<div class="example-title">
Example — Positive definite vs. semidefinite vs. indefinite
</div>

<p><strong>1. Positive definite (bowl opening upward):</strong></p>

$$
A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}, \qquad \mathbf{x}^T A \mathbf{x} = 2x^2 - 2xy + 2y^2.
$$

<ul>
  <li><strong>Complete the square:</strong> $2(x - \frac{1}{2}y)^2 + \frac{3}{2}y^2 > 0$ for all $(x, y) \neq (0, 0)$.</li>
  <li><strong>Eigenvalues:</strong> $\operatorname{tr}(A) = 4, \det(A) = 3 \implies \lambda_1 = 3, \lambda_2 = 1$ (both $> 0$).</li>
  <li><strong>Leading determinants:</strong> $\det(A_1) = 2 > 0$, $\det(A_2) = 3 > 0$.</li>
  <li><strong>Pivots:</strong> $d_1 = 2 > 0$, $d_2 = \frac{3}{2} > 0$.</li>
  <li><strong>$R^T R$ check:</strong> With $R = \begin{bmatrix} 1 & -1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}$ (independent columns!), $R^T R = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = A$. $\checkmark$</li>
</ul>

<p><strong>2. Positive semidefinite (trough touching zero):</strong></p>

$$
B = \begin{bmatrix} 2 & -2 \\ -2 & 2 \end{bmatrix}, \qquad \mathbf{x}^T B \mathbf{x} = 2x^2 - 4xy + 2y^2 = 2(x - y)^2.
$$

<ul>
  <li><strong>Energy:</strong> Always $\ge 0$, and equals $0$ along the entire line $x = y$ (for example, $\mathbf{x} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$).</li>
  <li><strong>Eigenvalues:</strong> $\operatorname{tr}(B) = 4, \det(B) = 0 \implies \lambda_1 = 4, \lambda_2 = 0$.</li>
  <li><strong>Leading determinants:</strong> $\det(B_1) = 2 > 0$, $\det(B_2) = 0$.</li>
  <li><strong>Pivots:</strong> Only one pivot ($d_1 = 2$); the second row zeros out.</li>
</ul>

<p><strong>3. Indefinite (saddle surface):</strong></p>

$$
C = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}, \qquad \mathbf{x}^T C \mathbf{x} = 2x^2 + 6xy + 2y^2.
$$

<ul>
  <li><strong>Complete the square:</strong> $2(x + \frac{3}{2}y)^2 - \frac{5}{2}y^2$. At $(1, 1)$ it equals $+10 > 0$, while at $(1, -1)$ it equals $-2 < 0$!</li>
  <li><strong>Eigenvalues:</strong> $\operatorname{tr}(C) = 4, \det(C) = -5 \implies \lambda_1 = 5 > 0, \lambda_2 = -1 < 0$.</li>
  <li><strong>Leading determinants:</strong> $\det(C_1) = 2 > 0$, $\det(C_2) = -5 < 0$.</li>
  <li><strong>Pivots:</strong> $d_1 = 2 > 0$, $d_2 = -\frac{5}{2} < 0$.</li>
</ul>

</div>

Notice how the single number $b$ (the off-diagonal coupling between $x$ and $y$) bent the surface from a bowl ($b = -1$), down until its bottom flattened into a trough ($b = -2$), and finally ripped it into a saddle ($b = 3$)!

---

## 4. Testing a 3×3 matrix with Sylvester's criterion

Computing eigenvalues of a $3 \times 3$ (or larger) matrix requires solving a cubic or higher polynomial. Sylvester's criterion and pivots are *much* faster!

<div class="example">

<div class="example-title">
Example — The classic spring-mass matrix
</div>

<p>Test whether</p>

$$
M = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}
$$

<p>is positive definite. (This famous matrix shows up everywhere in physics, differential equations, and engineering simulations!)</p>

<p><strong>Method 1: Leading principal determinants (Sylvester's criterion).</strong></p>

<ul>
  <li>$M_1 = \begin{bmatrix} 2 \end{bmatrix} \implies \det(M_1) = 2 > 0$.</li>
  <li>$M_2 = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} \implies \det(M_2) = 4 - 1 = 3 > 0$.</li>
  <li>$M_3 = M$: expand along row 1:</li>
</ul>

  $$
  \det(M_3) = 2(4 - 1) - (-1)(-2 - 0) + 0 = 6 - 2 = 4 > 0.
  $$

<p>All three leading determinants ($2, 3, 4$) are strictly positive, so <strong>$M$ is positive definite!</strong></p>

<p><strong>Method 2: Elimination pivots.</strong></p>

<p>Perform $R_2 \leftarrow R_2 + \frac{1}{2}R_1$, then $R_3 \leftarrow R_3 + \frac{2}{3}R_2$:</p>

$$
M = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}
\longrightarrow
\begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & -1 & 2 \end{bmatrix}
\longrightarrow
\begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & 0 & 4/3 \end{bmatrix}.
$$

<p>The pivots are $2, \frac{3}{2}, \frac{4}{3}$—all strictly positive! And check their products: $2 = 2$, $2 \cdot \frac{3}{2} = 3$, $2 \cdot \frac{3}{2} \cdot \frac{4}{3} = 4$—matching $\det(M_1), \det(M_2), \det(M_3)$ exactly! $\checkmark$</p>

<p>(In fact, the eigenvalues of $M$ are $2 - \sqrt{2} \approx 0.586$, $2$, and $2 + \sqrt{2} \approx 3.414$—all strictly positive, without ever having to solve a cubic!)</p>

</div>

---

## 5. Where positive definite matrices shine: calculus and least squares

### Multivariable calculus: the second-derivative test

Suppose $f(x, y)$ has a flat spot (critical point) where $\nabla f = \mathbf{0}$. Near that point, its second-order Taylor approximation behaves like:

$$
f(\mathbf{x}_0 + \mathbf{h}) \approx f(\mathbf{x}_0) + \frac{1}{2}\mathbf{h}^T H \mathbf{h},
$$

where $H$ is the **Hessian matrix** of second partial derivatives:

$$
H = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{xy} & f_{yy} \end{bmatrix}.
$$

Because $f_{xy} = f_{yx}$ (for smooth functions), the Hessian is **symmetric**! So checking for a local minimum, maximum, or saddle is *literally* testing the definiteness of $H$:

- $H$ **positive definite** ($f_{xx} > 0$ and $f_{xx}f_{yy} - f_{xy}^2 > 0$) $\implies$ upward bowl $\implies$ **local minimum**!
- $H$ **negative definite** ($f_{xx} < 0$ and $f_{xx}f_{yy} - f_{xy}^2 > 0$) $\implies$ downward bowl $\implies$ **local maximum**!
- $H$ **indefinite** ($f_{xx}f_{yy} - f_{xy}^2 < 0$) $\implies$ **saddle point**!

That mysterious discriminant formula $D = f_{xx}f_{yy} - f_{xy}^2$ from multivariable calculus was just **Sylvester's criterion for a $2 \times 2$ Hessian** in disguise!

For example, $f(x, y) = x^2 - xy + y^2$ has Hessian $H = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ (positive definite $\implies$ strict minimum at $(0, 0)$), whereas $g(x, y) = x^2 + 3xy + y^2$ has Hessian $H = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$ (indefinite $\implies$ saddle at $(0, 0)$).

### Least squares and convex optimization

In Module 5, we solved least-squares problems using the normal equations:

$$
A^T A \hat{\mathbf{x}} = A^T \mathbf{b}.
$$

By Test 5, whenever $A$ has **linearly independent columns**, the matrix $A^T A$ is guaranteed to be **symmetric positive definite**! That means:

1. $A^T A$ is automatically invertible (no zero eigenvalues!).
2. The squared-error surface $\|A\mathbf{x} - \mathbf{b}\|^2$ is a single giant upward-opening bowl—so $\hat{\mathbf{x}}$ is the **unique global minimum**!

In modern machine learning and optimization, positive definite matrices guarantee that algorithms like gradient descent actually roll downhill to *the* single best answer instead of getting trapped on a saddle.

---

## 6. Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Classify four symmetric matrices
</div>

<p>Classify each matrix as <strong>positive definite</strong>, <strong>positive semidefinite</strong>, <strong>negative definite</strong>, or <strong>indefinite</strong>, using leading determinants and eigenvalues:</p>

<ol>
  <li>$A_1 = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$</li>
  <li>$A_2 = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$</li>
  <li>$A_3 = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$</li>
  <li>$A_4 = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>$A_1 = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$: leading minors $3 > 0$ and $\det = 9 - 1 = 8 > 0$; eigenvalues $\lambda = 4, 2$. <strong>Positive definite.</strong></li>
  <li>$A_2 = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$: leading minors $-2 < 0$ and $\det = 4 - 1 = 3 > 0$ (alternating signs $-, +$!); eigenvalues $\lambda = -1, -3$. <strong>Negative definite.</strong></li>
  <li>$A_3 = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$: leading minors $1 > 0$ and $\det = 1 - 4 = -3 < 0$; eigenvalues $\lambda = 3, -1$. <strong>Indefinite.</strong></li>
  <li>$A_4 = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$: leading minors $1 > 0$ and $\det = 4 - 4 = 0$; eigenvalues $\lambda = 5, 0$. <strong>Positive semidefinite.</strong></li>
</ol>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Tuning a matrix to stay positive definite
</div>

<p>For which real values of $k$ is the symmetric matrix</p>

$$
A = \begin{bmatrix} 2 & k \\ k & 8 \end{bmatrix}
$$

<p>positive definite? What happens at the boundary values of $k$?</p>

<details>

<summary>Show solution</summary>

<p>Apply Sylvester's criterion:</p>

<ul>
  <li>$\det(A_1) = 2 > 0$ (always satisfied).</li>
  <li>$\det(A_2) = 2(8) - k^2 = 16 - k^2 > 0 \iff k^2 < 16 \iff -4 < k < 4$.</li>
</ul>

<p>So $A$ is <strong>positive definite for $-4 < k < 4$</strong>.</p>

<p>At the boundary values $k = 4$ and $k = -4$, we get $\det(A_2) = 0$ with $\det(A_1) = 2 > 0$ (and $\operatorname{tr}(A) = 10$, so eigenvalues are $10$ and $0$). Thus $A$ becomes <strong>positive semidefinite</strong> at $k = \pm 4$. For $\lvert k \rvert > 4$, $\det(A_2) < 0$, so $A$ is <strong>indefinite</strong>.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — A 3×3 Sylvester and pivot check
</div>

<p>Determine whether</p>

$$
A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 3 \end{bmatrix}
$$

<p>is positive definite using <strong>both</strong> Sylvester's criterion and pivots.</p>

<details>

<summary>Show solution</summary>

<p><strong>Leading determinants:</strong></p>

<ul>
  <li>$\det(A_1) = 1 > 0$.</li>
  <li>$\det(A_2) = \det\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix} = 2 - 1 = 1 > 0$.</li>
  <li>$\det(A_3) = 1(6 - 1) - 1(3 - 0) + 0 = 5 - 3 = 2 > 0$.</li>
</ul>

<p>All leading determinants ($1, 1, 2$) are positive.</p>

<p><strong>Pivots:</strong> Perform $R_2 \leftarrow R_2 - R_1$, then $R_3 \leftarrow R_3 - R_2$:</p>

$$
\begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 3 \end{bmatrix}
\longrightarrow
\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 3 \end{bmatrix}
\longrightarrow
\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix}.
$$

<p>The pivots are $1, 1, 2$—all strictly positive! (And their partial products $1, 1, 2$ match the leading determinants.) Therefore <strong>$A$ is positive definite</strong>.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Why $R^T R$ is always positive definite (when columns are independent)
</div>

<p>Let $R = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$.</p>

<ol>
  <li>Explain in two lines why $R^T R$ must be symmetric positive definite <em>without</em> computing $R^T R$.</li>
  <li>Compute $A = R^T R$ explicitly and verify using eigenvalues or leading determinants.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>First, $(R^T R)^T = R^T R$, so $R^T R$ is symmetric. Second, the two columns of $R$ are not multiples of each other, so they are linearly independent; therefore for any $\mathbf{x} \neq \mathbf{0}$, $R\mathbf{x} \neq \mathbf{0}$, giving $\mathbf{x}^T(R^T R)\mathbf{x} = \|R\mathbf{x}\|^2 > 0$. Thus $R^T R$ is positive definite!</li>
</ol>

<ol>
  <li>Computing explicitly:</li>
</ol>

   $$
   A = R^T R = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}.
   $$

<p>Check: leading minors are $2 > 0$ and $\det(A) = 4 - 1 = 3 > 0$ (eigenvalues are $3$ and $1$, both $> 0$). $\checkmark$</p>

</details>

</div>

---

## Summary

- A real symmetric matrix $A$ defines a **quadratic form** $\mathbf{x}^T A \mathbf{x}$ whose graph behaves like an energy surface: an upward bowl (**positive definite**), a trough (**positive semidefinite**), a downward bowl (**negative definite**), or a saddle (**indefinite**).
- For symmetric $A$, positive definiteness has **four equivalent tests**: (1) all eigenvalues $\lambda_i > 0$, (2) all leading principal determinants $> 0$ (**Sylvester's criterion**), (3) all pivots $> 0$, and (4) $A = R^T R$ for some $R$ with linearly independent columns.
- In multivariable calculus, testing the **Hessian** matrix for positive definiteness identifies local minima (and indefiniteness identifies saddles).
- In least squares and optimization, $A^T A$ is symmetric positive definite whenever $A$ has full column rank, guaranteeing a unique global minimum.

---

## What comes next?

Congratulations—you have completed **Module 7: Eigenvalues & Eigenvectors**! You now know how to find a matrix's special directions, diagonalize it, take arbitrary powers, harness symmetric matrices via the Spectral Theorem, and detect upward-opening energy bowls with positive definite tests.

In **Module 8 (Linear Transformations)**, we step back and look at matrices from the highest, cleanest vantage point of all: as **functions between vector spaces**, independent of any particular choice of coordinates—leading us straight to change of basis, similar matrices, and the ultimate factorization of *every* matrix: **Singular Value Decomposition (SVD)**.
