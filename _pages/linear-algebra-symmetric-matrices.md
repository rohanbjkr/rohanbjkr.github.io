---
layout: linear-algebra-lesson
title: "Symmetric Matrices"
lesson_number: 32
module: "Module 7 · Eigenvalues & Eigenvectors"
description: "Orthogonal eigenvectors and symmetric structure."
permalink: /linear-algebra/symmetric-matrices/
---

## The nicest matrices in linear algebra

Earlier in this module, we ran into two annoyances with general square matrices:

1. A matrix like a $90^\circ$ rotation can have **complex** eigenvalues.
2. A matrix like a shear can be **defective**—missing eigenvectors so it cannot be diagonalized.
3. Even when $A = S\Lambda S^{-1}$ *works*, the eigenvectors in $S$ usually sit at awkward, slanted angles, forcing us to invert $S$ by hand.

Now suppose a real square matrix equals its own transpose:

$$
A = A^T.
$$

In other words, entries mirror each other across the main diagonal ($a_{ij} = a_{ji}$). That simple symmetry **eliminates every single annoyance at once**. Real symmetric matrices are arguably the most important matrices in physics, engineering, statistics, and machine learning—and the reason is one of the crown jewels of mathematics: **the Spectral Theorem**.

---

## 1. The Spectral Theorem

Recall from Module 5 that a matrix $Q$ with **orthonormal columns** (each column has length $1$, and any two distinct columns are perpendicular) satisfies $Q^T Q = I$. When $Q$ is square, its inverse is effortless:

$$
Q^{-1} = Q^T.
$$

Now behold what happens when $A$ is real and symmetric:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — The Spectral Theorem
</div>

<p>Every real <strong>symmetric</strong> $n \times n$ matrix $A = A^T$ has:</p>

<ol>
  <li><strong>Only real eigenvalues</strong> $\lambda_1, \lambda_2, \ldots, \lambda_n$ (never complex!).</li>
  <li><strong>A complete set of $n$ orthonormal eigenvectors</strong> $\mathbf{q}_1, \mathbf{q}_2, \ldots, \mathbf{q}_n$ (so it is <em>always</em> diagonalizable!).</li>
</ol>

<p>Putting those unit eigenvectors into $Q$ gives the orthogonal diagonalization:</p>

$$
A = Q \Lambda Q^T.
$$

</div>

Notice the change from $S\Lambda S^{-1}$ to $Q\Lambda Q^T$: because the eigenvectors are perpendicular and scaled to unit length, we never need to invert a matrix again—we just transpose it!

Geometrically, $A = Q\Lambda Q^T$ says something extraordinary: **every real symmetric matrix acts as a pure stretch/shrink along $n$ mutually perpendicular axes.** (Compare that with a general matrix, whose eigenvector axes can be skewed like a pair of scissors.)

---

## 2. Why are the eigenvalues always real?

You might wonder how merely forcing $a_{ij} = a_{ji}$ forbids imaginary numbers like $i$. The proof is only four lines long, using complex conjugates.

Recall that for any complex number $z = a + bi$, its **complex conjugate** is $\overline{z} = a - bi$, and $\overline{z} = z$ exactly when $z$ is real. Also, $z\overline{z} = a^2 + b^2 \ge 0$, which is strictly positive whenever $z \neq 0$.

For a vector or matrix, write $\overline{\mathbf{x}}^T$ (often written $\mathbf{x}^H$, the conjugate transpose) to flip rows to columns and conjugate every entry. Then for any nonzero vector $\mathbf{x}$,

$$
\overline{\mathbf{x}}^T \mathbf{x} = \lvert x_1 \rvert^2 + \lvert x_2 \rvert^2 + \cdots + \lvert x_n \rvert^2 > 0.
$$

**Short proof that $\lambda$ is real:** Suppose $A = A^T$ is real and $A\mathbf{x} = \lambda\mathbf{x}$ with $\mathbf{x} \neq \mathbf{0}$ (allowing $\lambda$ and $\mathbf{x}$ to be complex for the moment). Take the complex conjugate of both sides (since $A$ is real, $\overline{A} = A$):

$$
A\overline{\mathbf{x}} = \overline{\lambda}\,\overline{\mathbf{x}}.
$$

Now compute the scalar $\overline{\mathbf{x}}^T A \mathbf{x}$ in two ways:

1. **Group on the right:** $\overline{\mathbf{x}}^T (A\mathbf{x}) = \overline{\mathbf{x}}^T (\lambda\mathbf{x}) = \lambda(\overline{\mathbf{x}}^T \mathbf{x})$.
2. **Group on the left:** $(\overline{\mathbf{x}}^T A)\mathbf{x} = (A^T \overline{\mathbf{x}})^T \mathbf{x} = (A\overline{\mathbf{x}})^T \mathbf{x} = (\overline{\lambda}\,\overline{\mathbf{x}})^T \mathbf{x} = \overline{\lambda}(\overline{\mathbf{x}}^T \mathbf{x})$.

Both give the exact same number, so:

$$
\lambda(\overline{\mathbf{x}}^T \mathbf{x}) = \overline{\lambda}(\overline{\mathbf{x}}^T \mathbf{x}) \implies (\lambda - \overline{\lambda})(\overline{\mathbf{x}}^T \mathbf{x}) = 0.
$$

Since $\mathbf{x} \neq \mathbf{0}$, we know $\overline{\mathbf{x}}^T \mathbf{x} > 0$, so we can divide it out:

$$
\lambda = \overline{\lambda}.
$$

Therefore **$\lambda$ must be real!** $\blacksquare$

---

## 3. Why are eigenvectors for distinct eigenvalues orthogonal?

The proof that eigenvectors of a symmetric matrix sit at right angles is even shorter—and uses only the transpose rule $(A\mathbf{x})^T = \mathbf{x}^T A^T$!

**Short proof:** Suppose $A = A^T$, and let $\mathbf{x}_1, \mathbf{x}_2$ be eigenvectors for **distinct** eigenvalues $\lambda_1 \neq \lambda_2$. Compute $\mathbf{x}_1^T A \mathbf{x}_2$ in two ways:

1. **Multiply $A$ onto $\mathbf{x}_2$:**

   $$
   \mathbf{x}_1^T (A\mathbf{x}_2) = \mathbf{x}_1^T (\lambda_2 \mathbf{x}_2) = \lambda_2 (\mathbf{x}_1^T \mathbf{x}_2).
   $$

2. **Move $A$ onto $\mathbf{x}_1$ using $A = A^T$:**

   $$
   \mathbf{x}_1^T A \mathbf{x}_2 = (A^T \mathbf{x}_1)^T \mathbf{x}_2 = (A\mathbf{x}_1)^T \mathbf{x}_2 = (\lambda_1 \mathbf{x}_1)^T \mathbf{x}_2 = \lambda_1 (\mathbf{x}_1^T \mathbf{x}_2).
   $$

Setting the two results equal gives:

$$
\lambda_1 (\mathbf{x}_1^T \mathbf{x}_2) = \lambda_2 (\mathbf{x}_1^T \mathbf{x}_2) \implies (\lambda_1 - \lambda_2)(\mathbf{x}_1^T \mathbf{x}_2) = 0.
$$

Because $\lambda_1 \neq \lambda_2$, we must have $\mathbf{x}_1^T \mathbf{x}_2 = 0$. **The eigenvectors are perpendicular!** $\blacksquare$

**What if an eigenvalue is repeated?** Inside its eigenspace, the eigenvectors are automatically perpendicular to eigenvectors from all *other* eigenvalues—and within the repeated eigenspace itself, we can choose $k$ independent eigenvectors (where $k$ equals the algebraic multiplicity!) and apply **Gram–Schmidt** (Lesson 23) to make them orthonormal too!

---

## 4. A worked 2×2 example and rank-1 projections

Let's see the Spectral Theorem in action on a clean $2 \times 2$ symmetric matrix.

<div class="example">

<div class="example-title">
Example — Orthogonally diagonalizing $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$
</div>

<p><strong>Step 1: Find the eigenvalues.</strong></p>

<p>Here $\operatorname{tr}(A) = 6$ and $\det(A) = 9 - 1 = 8$:</p>

$$
\lambda^2 - 6\lambda + 8 = (\lambda - 4)(\lambda - 2) = 0 \implies \lambda_1 = 4, \quad \lambda_2 = 2.
$$

<p><strong>Step 2: Find the eigenvectors and check orthogonality.</strong></p>

<ul>
  <li>For $\lambda_1 = 4$: $A - 4I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = 2$: $A - 2I = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</li>
</ul>

<p>Check dot product: $\mathbf{x}_1^T \mathbf{x}_2 = (1)(1) + (1)(-1) = 0$. Automatically perpendicular! $\checkmark$</p>

<p><strong>Step 3: Normalize to unit length to build $Q$.</strong></p>

<p>Both vectors have length $\sqrt{1^2 + 1^2} = \sqrt{2}$, so:</p>

$$
\mathbf{q}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad
\mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Thus</p>

$$
Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad
\Lambda = \begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix}.
$$

<p><strong>Step 4: Verify $A = Q\Lambda Q^T$.</strong></p>

$$
Q\Lambda Q^T
= \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 4 & 2 \\ 4 & -2 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 6 & 2 \\ 2 & 6 \end{bmatrix}
= \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} = A. \quad \checkmark
$$

</div>

Now rewrite $Q\Lambda Q^T$ using **columns times rows**:

<div class="math-scroll">

$$
A = Q\Lambda Q^T
= \begin{bmatrix} \mathbf{q}_1 & \cdots & \mathbf{q}_n \end{bmatrix}
  \begin{bmatrix} \lambda_1 & & \\ & \ddots & \\ & & \lambda_n \end{bmatrix}
  \begin{bmatrix} \mathbf{q}_1^T \\ \vdots \\ \mathbf{q}_n^T \end{bmatrix}
= \lambda_1 \mathbf{q}_1\mathbf{q}_1^T + \lambda_2 \mathbf{q}_2\mathbf{q}_2^T + \cdots + \lambda_n \mathbf{q}_n\mathbf{q}_n^T.
$$

</div>

Look at each piece $P_i = \mathbf{q}_i \mathbf{q}_i^T$! From Module 5, since $\mathbf{q}_i$ is a unit vector, $\mathbf{q}_i \mathbf{q}_i^T$ is literally the **orthogonal projection matrix** onto the line spanned by $\mathbf{q}_i$—a clean **rank-1** symmetric matrix!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Spectral Decomposition as Rank-1 Projections
</div>

<p>Every real symmetric matrix breaks down into a weighted sum of mutually orthogonal rank-1 projections:</p>

$$
A = \lambda_1 \mathbf{q}_1\mathbf{q}_1^T + \lambda_2 \mathbf{q}_2\mathbf{q}_2^T + \cdots + \lambda_n \mathbf{q}_n\mathbf{q}_n^T.
$$

<p>When $A$ multiplies any vector $\mathbf{x}$, it projects $\mathbf{x}$ onto each perpendicular axis $\mathbf{q}_i$, scales by $\lambda_i$, and adds the pieces back together.</p>

</div>

Check this on $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$:

$$
4\mathbf{q}_1\mathbf{q}_1^T + 2\mathbf{q}_2\mathbf{q}_2^T
= 4\cdot\frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}
+ 2\cdot\frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
= \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} + \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
= \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}. \quad \checkmark
$$

---

## 5. Handling a repeated eigenvalue: a 3×3 example

Let's see Gram–Schmidt save the day inside a repeated eigenspace.

<div class="example">

<div class="example-title">
Example — A 3×3 symmetric matrix with a repeated eigenvalue
</div>

<p>Consider</p>

$$
B = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}.
$$

<p>Notice that every row adds up to $4$! That means $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$ is immediately an eigenvector with $\lambda_1 = 4$:</p>

$$
B\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \\ 4 \end{bmatrix} = 4\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}.
$$

<p>Also look at $B - I = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$! It has rank $1$, so its nullspace has dimension $3 - 1 = 2$. That means $\lambda = 1$ is an eigenvalue with <strong>both</strong> algebraic and geometric multiplicity $2$! (Quick trace check: $4 + 1 + 1 = 6 = 2 + 2 + 2$. $\checkmark$)</p>

<p>The eigenspace for $\lambda = 1$ is the plane $x_1 + x_2 + x_3 = 0$. Two obvious independent vectors in that plane are:</p>

$$
\mathbf{v}_1 = \begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}
\qquad \text{and} \qquad
\mathbf{v}_2 = \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix}.
$$

<p>Both are already perpendicular to $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$! But they are <em>not</em> perpendicular to each other ($\mathbf{v}_1^T\mathbf{v}_2 = 1$). Apply Gram–Schmidt to $\mathbf{v}_2$:</p>

$$
\mathbf{w}_2 = \mathbf{v}_2 - \frac{\mathbf{v}_1^T\mathbf{v}_2}{\mathbf{v}_1^T\mathbf{v}_1}\mathbf{v}_1
= \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix} - \frac{1}{2}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}
= \begin{bmatrix} 1/2 \\ 1/2 \\ -1 \end{bmatrix}.
$$

<p>Scaling $\mathbf{w}_2$ by $2$ gives the clean orthogonal vector $\mathbf{x}_3 = \begin{bmatrix} 1 \\ 1 \\ -2 \end{bmatrix}$. Now normalize all three:</p>

$$
\mathbf{q}_1 = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}, \qquad
\mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}, \qquad
\mathbf{q}_3 = \frac{1}{\sqrt{6}}\begin{bmatrix} 1 \\ 1 \\ -2 \end{bmatrix}.
$$

<p>Every pair has dot product $0$, every vector has length $1$, and $B = 4\mathbf{q}_1\mathbf{q}_1^T + 1\mathbf{q}_2\mathbf{q}_2^T + 1\mathbf{q}_3\mathbf{q}_3^T$!</p>

</div>

---

## 6. Why symmetric matrices appear everywhere in data science

Suppose you collect $m$ centered data points as the rows of a matrix $X$. The **covariance matrix** is proportional to $X^T X$—and notice that

$$
(X^T X)^T = X^T (X^T)^T = X^T X.
$$

**Every covariance matrix is automatically symmetric!**

By the Spectral Theorem, $X^T X = Q\Lambda Q^T$ gives an orthonormal basis of **principal directions** ($\mathbf{q}_1, \ldots, \mathbf{q}_n$):

- The eigenvector $\mathbf{q}_1$ with the **largest** eigenvalue $\lambda_1$ points in the direction where the data spreads out the most.
- The second eigenvector $\mathbf{q}_2$ points in the perpendicular direction with the next largest spread, and so on.

This is the entire mathematical heart of **Principal Component Analysis (PCA)**! And notice one more remarkable property of symmetric matrices: the **number of positive, negative, and zero eigenvalues** of $A = A^T$ always equals the **number of positive, negative, and zero pivots** (without row swaps). That sets up a stunning payoff in the final lesson of this module.

---

## 7. Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Orthogonal diagonalization and spectral sum
</div>

<p>Orthogonally diagonalize</p>

$$
A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}
$$

<p>as $A = Q\Lambda Q^T$, and write out its spectral decomposition $\lambda_1\mathbf{q}_1\mathbf{q}_1^T + \lambda_2\mathbf{q}_2\mathbf{q}_2^T$.</p>

<details>

<summary>Show solution</summary>

<p>Here $\operatorname{tr}(A) = 4$ and $\det(A) = 4 - 1 = 3$, so $\lambda^2 - 4\lambda + 3 = (\lambda - 3)(\lambda - 1) = 0$. The eigenvalues are $\lambda_1 = 3$ and $\lambda_2 = 1$.</p>

<ul>
  <li>For $\lambda_1 = 3$: $A - 3I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \implies \mathbf{q}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = 1$: $A - I = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \implies \mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</li>
</ul>

<p>Thus</p>

$$
Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix},
$$

<p>and the rank-1 spectral expansion is:</p>

$$
A = 3\cdot\frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + 1\cdot\frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
= \begin{bmatrix} 3/2 & 3/2 \\ 3/2 & 3/2 \end{bmatrix} + \begin{bmatrix} 1/2 & -1/2 \\ -1/2 & 1/2 \end{bmatrix}
= \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}. \quad \checkmark
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Finding the third eigenvector without the matrix
</div>

<p>A $3 \times 3$ real symmetric matrix has three distinct eigenvalues. Two of its eigenvectors are</p>

$$
\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} \qquad \text{and} \qquad \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}.
$$

<p>Find a possible third eigenvector $\mathbf{x}_3$ (without knowing any entries of the matrix!).</p>

<details>

<summary>Show solution</summary>

<p>Because the matrix is symmetric and the three eigenvalues are distinct, $\mathbf{x}_3$ must be <strong>orthogonal to both</strong> $\mathbf{x}_1$ and $\mathbf{x}_2$.</p>

<p>So solve $\mathbf{x}_1^T\mathbf{x}_3 = 0$ and $\mathbf{x}_2^T\mathbf{x}_3 = 0$:</p>

$$
\begin{cases} x + y = 0, \\ x - y + z = 0. \end{cases}
$$

<p>From the first equation, $y = -x$. Plug into the second: $2x + z = 0 \implies z = -2x$. Choosing $x = 1$ gives:</p>

$$
\mathbf{x}_3 = \begin{bmatrix} 1 \\ -1 \\ -2 \end{bmatrix}.
$$

<p>Check: $\mathbf{x}_1^T\mathbf{x}_3 = 1 - 1 + 0 = 0$ and $\mathbf{x}_2^T\mathbf{x}_3 = 1 + 1 - 2 = 0$. $\checkmark$ (Any nonzero scalar multiple works.)</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Rank-1 projection matrices
</div>

<p>Let $\mathbf{u} \in \mathbb{R}^n$ be any unit vector ($\mathbf{u}^T\mathbf{u} = 1$), and define $P = \mathbf{u}\mathbf{u}^T$.</p>

<ol>
  <li>Prove that $P$ is symmetric.</li>
  <li>Find the eigenvalues of $P$ and explain why $P = \mathbf{u}\mathbf{u}^T$ is <em>already</em> its spectral decomposition.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Take the transpose using $(AB)^T = B^T A^T$:</li>
</ol>

   $$
   P^T = (\mathbf{u}\mathbf{u}^T)^T = (\mathbf{u}^T)^T \mathbf{u}^T = \mathbf{u}\mathbf{u}^T = P.
   $$

<p>So $P$ is symmetric. $\checkmark$</p>

<ol>
  <li>Multiply $P$ by $\mathbf{u}$: $P\mathbf{u} = \mathbf{u}(\mathbf{u}^T\mathbf{u}) = \mathbf{u}(1) = 1\cdot\mathbf{u}$, so $\lambda_1 = 1$ with eigenvector $\mathbf{q}_1 = \mathbf{u}$.</li>
</ol>

<p>For any nonzero vector $\mathbf{v}$ perpendicular to $\mathbf{u}$ ($\mathbf{u}^T\mathbf{v} = 0$), $P\mathbf{v} = \mathbf{u}(\mathbf{u}^T\mathbf{v}) = \mathbf{0} = 0\cdot\mathbf{v}$. So $\lambda_2 = \cdots = \lambda_n = 0$ (multiplicity $n - 1$).</p>

<p>Completing $\mathbf{u}$ to an orthonormal basis $\mathbf{q}_1 = \mathbf{u}, \mathbf{q}_2, \ldots, \mathbf{q}_n$, the spectral expansion is:</p>

   $$
   P = 1\cdot\mathbf{u}\mathbf{u}^T + 0\cdot\mathbf{q}_2\mathbf{q}_2^T + \cdots + 0\cdot\mathbf{q}_n\mathbf{q}_n^T = \mathbf{u}\mathbf{u}^T.
   $$

<p>It was already written in spectral form!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Building a symmetric matrix to order
</div>

<p>Construct the unique $2 \times 2$ real symmetric matrix $A$ with eigenvalues $\lambda_1 = 5$, $\lambda_2 = 0$, and unit eigenvector $\mathbf{q}_1 = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix}$ for $\lambda_1 = 5$.</p>

<details>

<summary>Show solution</summary>

<p>Since $\lambda_2 = 0$, the second term in the spectral decomposition vanishes completely! We don't even need $\mathbf{q}_2$:</p>

$$
A = \lambda_1\mathbf{q}_1\mathbf{q}_1^T + \lambda_2\mathbf{q}_2\mathbf{q}_2^T
= 5\cdot\frac{1}{25}\begin{bmatrix} 3 \\ 4 \end{bmatrix}\begin{bmatrix} 3 & 4 \end{bmatrix} + 0
= \frac{1}{5}\begin{bmatrix} 9 & 12 \\ 12 & 16 \end{bmatrix}
= \begin{bmatrix} 9/5 & 12/5 \\ 12/5 & 16/5 \end{bmatrix}.
$$

<p>Check: $A$ is symmetric, $\operatorname{tr}(A) = \frac{25}{5} = 5 = 5 + 0$, $\det(A) = \frac{144 - 144}{25} = 0 = 5 \cdot 0$, and $A\mathbf{q}_1 = 5\mathbf{q}_1(\mathbf{q}_1^T\mathbf{q}_1) = 5\mathbf{q}_1$. $\checkmark$</p>

</details>

</div>

---

## Summary

- A real **symmetric** matrix satisfies $A = A^T$.
- **Spectral Theorem:** Every real symmetric matrix has **all real eigenvalues** and an **orthonormal basis of eigenvectors**, giving **$A = Q\Lambda Q^T$** (since $Q^{-1} = Q^T$).
- Distinct eigenvalues guarantee **orthogonal** eigenvectors ($\mathbf{x}_1^T\mathbf{x}_2 = 0$); inside repeated eigenspaces, Gram–Schmidt makes them orthonormal.
- Expanding $Q\Lambda Q^T$ writes $A$ as a sum of orthogonal **rank-1 projections**: $A = \sum_{i=1}^n \lambda_i \mathbf{q}_i\mathbf{q}_i^T$.
- Covariance matrices ($X^T X$) are always symmetric, so their eigenvectors point along the principal directions of variance in data.

---

## What comes next?

Among symmetric matrices, there is an even more special VIP club: the ones whose eigenvalues are **all strictly positive**.

They represent upward-opening "energy bowls," guarantee unique minima in optimization and least squares, and give us the second-derivative test in multivariable calculus. They are called **Positive Definite Matrices**—and they close out Module 7 in Lesson 33.
