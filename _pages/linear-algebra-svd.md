---
layout: linear-algebra-lesson
title: "Singular Value Decomposition"
lesson_number: 38
module: "Module 8 · Linear Transformations"
description: "A powerful decomposition of any matrix."
permalink: /linear-algebra/svd/
---

## Why diagonalization isn't enough

Diagonalization ($A = S\Lambda S^{-1}$) made square matrices feel effortless. In the eigenvector basis, $A$ becomes a pure stretch along each axis.

But diagonalization has three major limitations:

1. **It only works for square matrices.** Most real-world data matrices—images, user-movie ratings, spreadsheets—are rectangular ($m \times n$ with $m \neq n$).
2. **It fails for defective matrices.** Even square matrices like $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ do not have enough linearly independent eigenvectors.
3. **The eigenvectors are usually not orthogonal.** Only symmetric matrices guarantee an orthogonal eigenbasis ($A = Q\Lambda Q^T$).

How do we fix *all three* limitations in one stroke?

Diagonalization forced us to use the **same** basis for both the input space and the output space. If we instead allow **one orthogonal basis for the input space** ($\mathbf{v}_1, \ldots, \mathbf{v}_n \in \mathbb{R}^n$) and a **second orthogonal basis for the output space** ($\mathbf{u}_1, \ldots, \mathbf{u}_m \in \mathbb{R}^m$), the magic works for **every matrix on Earth**.

---

## 1. The SVD promise

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Singular Value Decomposition (SVD)
</div>

<p><strong>Every</strong> $m \times n$ matrix $A$—square or rectangular, invertible or singular, symmetric or not—can be factored as</p>

$$
A = U \Sigma V^T,
$$

<p>where:</p>

<ul>
  <li><strong>$U$</strong> is an $m \times m$ <strong>orthogonal</strong> matrix ($U^T U = I_m$). Its columns $\mathbf{u}_1, \ldots, \mathbf{u}_m$ are the <strong>left singular vectors</strong>.</li>
  <li><strong>$\Sigma$</strong> is an $m \times n$ <strong>"diagonal"</strong> matrix with non-negative <strong>singular values</strong> ordered from largest to smallest on the main diagonal:</li>
</ul>

  $$
  \sigma_1 \ge \sigma_2 \ge \cdots \ge \sigma_r > 0,
  $$

<p>where $r = \operatorname{rank}(A)$, and all other entries are zero.</p>
<ul>
  <li><strong>$V$</strong> is an $n \times n$ <strong>orthogonal</strong> matrix ($V^T V = I_n$). Its columns $\mathbf{v}_1, \ldots, \mathbf{v}_n$ are the <strong>right singular vectors</strong>.</li>
</ul>

</div>

Look at the structure of that factorization:

$$
A \;=\; (\text{orthogonal}) \;\times\; (\text{diagonal, }\ge 0) \;\times\; (\text{orthogonal}).
$$

Multiply both sides on the right by $V$. Since $V^T V = I_n$, we get the famous **fundamental equation of SVD**:

$$
AV = U\Sigma.
$$

Reading column by column, this says:

$$
A\mathbf{v}_i = \sigma_i \mathbf{u}_i \qquad (i = 1, 2, \ldots, r),
$$

and $A\mathbf{v}_i = \mathbf{0}$ for $i = r + 1, \ldots, n$.

In plain words: **every matrix finds an orthonormal set of perpendicular input axes ($\mathbf{v}_i$) and maps them directly onto an orthonormal set of perpendicular output axes ($\mathbf{u}_i$), stretched by $\sigma_i$ (or collapsed to zero)!**

*(Note: when people drop the zero columns/rows corresponding to $\sigma_i = 0$ and keep only the first $r$ columns of $U$ and $V$ with an $r \times r$ diagonal matrix $\Sigma_r$, that is called the **reduced** or **thin** SVD. Both versions carry the exact same information about $A$!)*

---

## 2. The geometric story: a circle becomes an ellipse

Think about what the product $A\mathbf{x} = U(\Sigma(V^T\mathbf{x}))$ does to a **unit circle** in $\mathbb{R}^2$ (or a unit sphere in $\mathbb{R}^n$), step by step from right to left:

1. **Apply $V^T$ (rotate or reflect):** Orthogonal matrices preserve every length and angle. The unit circle stays a unit circle, except the special input directions $\mathbf{v}_1, \mathbf{v}_2$ now line up straight with the coordinate axes.
2. **Apply $\Sigma$ (stretch, squash, or zero out):** The $x$-direction stretches by $\sigma_1$, the $y$-direction stretches by $\sigma_2$. (If $\sigma_2 = 0$, the circle squashes completely flat into a line segment!) The unit circle becomes an **axis-aligned ellipse** with semi-axis lengths $\sigma_1$ and $\sigma_2$.
3. **Apply $U$ (rotate or reflect):** The ellipse rotates (or reflects) into its final position in $\mathbb{R}^m$, without changing its shape! Its major semi-axis is $\sigma_1 \mathbf{u}_1$ and its minor semi-axis is $\sigma_2 \mathbf{u}_2$.

Every single linear transformation in the universe—no matter how complicated it looks—is literally just:

> **Rotate $\longrightarrow$ Stretch along perpendicular axes $\longrightarrow$ Rotate.**

Look at the simple non-symmetric matrix $A = \begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}$: its SVD is

$$
\begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}
=
\underbrace{\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}}_{U}
\underbrace{\begin{bmatrix} 2\sqrt{2} & 0 \\ 0 & \sqrt{2} \end{bmatrix}}_{\Sigma}
\underbrace{\frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}}_{V^T}.
$$

It rotates the plane by $45^\circ$ ($V^T$), stretches horizontally by $2\sqrt{2}$ and vertically by $\sqrt{2}$ ($\Sigma$), and leaves the final ellipse aligned right with the $x$- and $y$-axes ($U = I$)!

---

## 3. How to compute $V$, $\Sigma$, and $U$

We want $A = U\Sigma V^T$. Watch what happens when we compute $A^T A$ and cancel out $U$ using $U^T U = I_m$:

<div class="math-scroll">

$$
A^T A
= (U\Sigma V^T)^T (U\Sigma V^T)
= V \Sigma^T \underbrace{U^T U}_{I_m} \Sigma V^T
= V (\Sigma^T \Sigma) V^T.
$$

</div>

What a miracle! In Module 7, we learned that $A^T A$ is **always symmetric and positive semidefinite**—so it *always* has:
- real, non-negative eigenvalues $\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_n \ge 0$, and
- a complete set of **orthonormal eigenvectors** $\mathbf{v}_1, \ldots, \mathbf{v}_n$!

And comparing $A^T A = V(\Sigma^T \Sigma) V^T$ with the spectral theorem tells us everything:

1. **Find $V$:** Compute $A^T A$ ($n \times n$), find its eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n \ge 0$, and pick **orthonormal** eigenvectors $\mathbf{v}_1, \ldots, \mathbf{v}_n$ as the columns of $V$. (If an eigenvalue is repeated, use Gram–Schmidt to make its eigenvectors orthogonal.)
2. **Find $\Sigma$:** The nonzero singular values are the square roots of the positive eigenvalues:

   $$
   \sigma_i = \sqrt{\lambda_i} \qquad (i = 1, \ldots, r).
   $$

   Place them down the main diagonal of the $m \times n$ matrix $\Sigma$ in descending order, with zeros everywhere else.
3. **Find $U$:** For each nonzero singular value $\sigma_i > 0$, use the fundamental equation $A\mathbf{v}_i = \sigma_i \mathbf{u}_i$:

   $$
   \mathbf{u}_i = \frac{1}{\sigma_i} A\mathbf{v}_i.
   $$

   These vectors are **automatically unit length and mutually orthogonal!** Check it:

   $$
   \mathbf{u}_i^T \mathbf{u}_j
   = \frac{1}{\sigma_i \sigma_j} (A\mathbf{v}_i)^T (A\mathbf{v}_j)
   = \frac{1}{\sigma_i \sigma_j} \mathbf{v}_i^T (A^T A \mathbf{v}_j)
   = \frac{\sigma_j^2}{\sigma_i \sigma_j} \mathbf{v}_i^T \mathbf{v}_j
   = \begin{cases} 1 & i = j, \\ 0 & i \neq j. \end{cases}
   $$

4. **Complete $U$ if $r < m$:** Extend $\mathbf{u}_1, \ldots, \mathbf{u}_r$ to a full orthonormal basis of $\mathbb{R}^m$ using vectors from the left nullspace $N(A^T)$ (which are automatically perpendicular to the column space $C(A)$!).

**Important sign warning!** Never pick $\mathbf{u}_i$ independently as eigenvectors of $AA^T$ without checking the sign! If you flip the sign of $\mathbf{u}_i$, then $U\Sigma V^T$ breaks unless $\mathbf{v}_i$ flips too. Always compute $\mathbf{u}_i = \frac{1}{\sigma_i} A\mathbf{v}_i$ (or verify $A\mathbf{v}_i = \sigma_i \mathbf{u}_i$).

*(Shortcut for wide matrices with $m < n$: $AA^T$ is smaller than $A^T A$! Find $U$ and $\sigma_i$ from $AA^T$ first, then set $\mathbf{v}_i = \frac{1}{\sigma_i} A^T \mathbf{u}_i$, and complete $V$ using $N(A)$.)*

---

## 4. Worked $2 \times 2$ example (non-symmetric, exact integer $\sigma_i$!)

Let us compute the SVD of the non-symmetric matrix

$$
A = \begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix}.
$$

### Step 1: Compute $A^T A$ and its eigenvalues

$$
A^T A
= \begin{bmatrix} 3 & -2 \\ 2 & 0 \end{bmatrix}
  \begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix}
= \begin{bmatrix} 13 & 6 \\ 6 & 4 \end{bmatrix}.
$$

Its trace is $13 + 4 = 17$ and its determinant is $13(4) - 6(6) = 52 - 36 = 16$. So the characteristic polynomial is

$$
\lambda^2 - 17\lambda + 16 = (\lambda - 16)(\lambda - 1) = 0.
$$

Ordered largest to smallest:

$$
\lambda_1 = 16, \qquad \lambda_2 = 1.
$$

### Step 2: Singular values $\Sigma$

Take square roots:

$$
\sigma_1 = \sqrt{16} = 4, \qquad \sigma_2 = \sqrt{1} = 1,
\qquad
\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}.
$$

### Step 3: Orthonormal right singular vectors $V$

- For $\lambda_1 = 16$:

  $$
  A^T A - 16I = \begin{bmatrix} -3 & 6 \\ 6 & -12 \end{bmatrix}
  \implies \mathbf{v}_1 = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 \\ 1 \end{bmatrix}.
  $$

- For $\lambda_2 = 1$:

  $$
  A^T A - I = \begin{bmatrix} 12 & 6 \\ 6 & 3 \end{bmatrix}
  \implies \mathbf{v}_2 = \frac{1}{\sqrt{5}}\begin{bmatrix} -1 \\ 2 \end{bmatrix}.
  $$

Check orthonormality: $\mathbf{v}_1^T \mathbf{v}_2 = \frac{-2 + 2}{5} = 0$, and $\|\mathbf{v}_1\| = \|\mathbf{v}_2\| = 1$. So

$$
V = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix},
\qquad
V^T = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}.
$$

### Step 4: Left singular vectors $U$ from $\mathbf{u}_i = \frac{1}{\sigma_i} A\mathbf{v}_i$

$$
\mathbf{u}_1
= \frac{1}{4}\begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix}
  \cdot \frac{1}{\sqrt{5}}\begin{bmatrix} 2 \\ 1 \end{bmatrix}
= \frac{1}{4\sqrt{5}}\begin{bmatrix} 8 \\ -4 \end{bmatrix}
= \frac{1}{\sqrt{5}}\begin{bmatrix} 2 \\ -1 \end{bmatrix}.
$$

$$
\mathbf{u}_2
= \frac{1}{1}\begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix}
  \cdot \frac{1}{\sqrt{5}}\begin{bmatrix} -1 \\ 2 \end{bmatrix}
= \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ 2 \end{bmatrix}.
$$

Check: $\mathbf{u}_1^T \mathbf{u}_2 = \frac{2 - 2}{5} = 0$, and both have length $1$! So

$$
U = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}.
$$

### Step 5: Verify $U\Sigma V^T = A$

<div class="math-scroll">

$$
U\Sigma V^T
= \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}
  \begin{bmatrix} 4 & 0 \\ 0 & 1 \end{bmatrix}
  \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}
= \frac{1}{5}\begin{bmatrix} 8 & 1 \\ -4 & 2 \end{bmatrix}
  \begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}
= \frac{1}{5}\begin{bmatrix} 15 & 10 \\ -10 & 0 \end{bmatrix}
= \begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix} = A!
$$

</div>

*(Check the determinant as a bonus: $|\det(A)| = |0 - (-4)| = 4 = 4 \cdot 1 = \sigma_1 \sigma_2$! The product of the singular values always equals the absolute volume scaling factor $|\det(A)|$.)*

---

## 5. SVD reveals the Four Fundamental Subspaces

Remember the **Four Fundamental Subspaces** from Module 4? SVD hands you **orthonormal bases for all four of them at once**!

For an $m \times n$ matrix $A$ of rank $r$:

| Subspace | Lives in | Dimension | Orthonormal basis from SVD |
| :--- | :--- | :--- | :--- |
| **Row space** $C(A^T)$ | $\mathbb{R}^n$ | $r$ | $\mathbf{v}_1, \ldots, \mathbf{v}_r$ |
| **Nullspace** $N(A)$ | $\mathbb{R}^n$ | $n - r$ | $\mathbf{v}_{r+1}, \ldots, \mathbf{v}_n$ |
| **Column space** $C(A)$ | $\mathbb{R}^m$ | $r$ | $\mathbf{u}_1, \ldots, \mathbf{u}_r$ |
| **Left nullspace** $N(A^T)$ | $\mathbb{R}^m$ | $m - r$ | $\mathbf{u}_{r+1}, \ldots, \mathbf{u}_m$ |

Even better, the orthogonality of the columns of $V$ and $U$ instantly displays the **Fundamental Theorem of Linear Algebra**:
- Row space $\perp$ Nullspace inside $\mathbb{R}^n$.
- Column space $\perp$ Left nullspace inside $\mathbb{R}^m$.
- $A$ maps the row space *bijectively* onto the column space, stretching each $\mathbf{v}_i$ by $\sigma_i$ to get $\sigma_i\mathbf{u}_i$.

---

## 6. The outer product form: breaking $A$ into rank-1 pieces

When you multiply $U\Sigma V^T$ out using columns of $U$ and rows of $V^T$, you get a breathtaking sum of **rank-1 matrices**:

<div class="math-scroll">

$$
A = \sigma_1 \mathbf{u}_1 \mathbf{v}_1^T
  + \sigma_2 \mathbf{u}_2 \mathbf{v}_2^T
  + \cdots
  + \sigma_r \mathbf{u}_r \mathbf{v}_r^T.
$$

</div>

Each term $\mathbf{u}_i \mathbf{v}_i^T$ is an $m \times n$ matrix of rank $1$, and its singular value $\sigma_i$ measures how much "energy" or importance that layer contributes to $A$.

Check it on our worked example $A = \begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix}$:

- Term 1 ($\sigma_1 = 4$):

  $$
  4\,\mathbf{u}_1 \mathbf{v}_1^T
  = \frac{4}{5}\begin{bmatrix} 2 \\ -1 \end{bmatrix}\begin{bmatrix} 2 & 1 \end{bmatrix}
  = \frac{4}{5}\begin{bmatrix} 4 & 2 \\ -2 & -1 \end{bmatrix}
  = \begin{bmatrix} 3.2 & 1.6 \\ -1.6 & -0.8 \end{bmatrix}.
  $$

- Term 2 ($\sigma_2 = 1$):

  $$
  1\,\mathbf{u}_2 \mathbf{v}_2^T
  = \frac{1}{5}\begin{bmatrix} 1 \\ 2 \end{bmatrix}\begin{bmatrix} -1 & 2 \end{bmatrix}
  = \frac{1}{5}\begin{bmatrix} -1 & 2 \\ -2 & 4 \end{bmatrix}
  = \begin{bmatrix} -0.2 & 0.4 \\ -0.4 & 0.8 \end{bmatrix}.
  $$

Add them together:

$$
\begin{bmatrix} 3.2 & 1.6 \\ -1.6 & -0.8 \end{bmatrix}
+ \begin{bmatrix} -0.2 & 0.4 \\ -0.4 & 0.8 \end{bmatrix}
= \begin{bmatrix} 3 & 2 \\ -2 & 0 \end{bmatrix} = A!
$$

Notice that Term 1 *alone* is already strikingly close to $A$, because $\sigma_1 = 4$ dominates $\sigma_2 = 1$!

---

## 7. Why SVD rules the modern world

SVD is one of the most widely used algorithms in science, engineering, and machine learning. Here are three flagship applications:

### Image compression & low-rank approximation

Store a grayscale photo as an $m \times n$ matrix $A$ of pixel brightness values. Keep only the largest $k$ terms in the outer product sum:

$$
A_k = \sigma_1 \mathbf{u}_1 \mathbf{v}_1^T + \cdots + \sigma_k \mathbf{u}_k \mathbf{v}_k^T.
$$

Instead of storing $mn$ numbers, you store only $k(m + n + 1)$ numbers! When $k \ll \min(m, n)$, that is massive compression—and the **Eckart–Young Theorem** guarantees that $A_k$ is the **best possible** rank-$k$ approximation to $A$.

### Principal Component Analysis (PCA)

Suppose each row of a centered data matrix $X$ is a data point (e.g. a customer or a patient) and each column is a feature. The covariance matrix is proportional to $X^T X$. So the right singular vectors $\mathbf{v}_1, \mathbf{v}_2, \ldots$ from the SVD of $X$ are literally the **principal components**—the perpendicular directions capturing the most variance in the data!

### The pseudoinverse $A^+$

What if you want to "invert" a rectangular or singular matrix $A$? Form $\Sigma^+$ by transposing $\Sigma$ and taking reciprocals of only the **nonzero** singular values ($1/\sigma_i$, leaving zeros as zeros). Then the **Moore–Penrose pseudoinverse** is

$$
A^+ = V \Sigma^+ U^T.
$$

Even when $A\mathbf{x} = \mathbf{b}$ has no exact solution (or infinitely many), $\hat{\mathbf{x}} = A^+ \mathbf{b}$ gives the shortest least-squares solution!

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — SVD of a Symmetric Matrix with a Negative Eigenvalue
</div>

<p>Find the SVD of the symmetric matrix $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Pay special attention to the sign of $\mathbf{u}_2$!</p>

<details>

<summary>Show solution</summary>

<p>Because $A$ is symmetric, its eigenvalues are $\lambda_1 = 3$ (with $\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}$) and $\lambda_2 = -1$ (with $\mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$).</p>

<p>The singular values must be <strong>non-negative</strong>, so we take absolute values of the eigenvalues (equivalently, $\sqrt{\lambda_i^2}$):</p>

$$
\sigma_1 = 3, \qquad \sigma_2 = |-1| = 1,
\qquad
\Sigma = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}.
$$

<p>Now compute $\mathbf{u}_i = \frac{1}{\sigma_i} A\mathbf{v}_i$:</p>

$$
\mathbf{u}_1 = \frac{1}{3}(3\mathbf{v}_1) = \mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix},
\qquad
\mathbf{u}_2 = \frac{1}{1}(-1\,\mathbf{v}_2) = -\mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} -1 \\ 1 \end{bmatrix}.
$$

<p>The negative eigenvalue got absorbed as a sign flip into $\mathbf{u}_2$! Thus:</p>

$$
U = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix},
\qquad
\Sigma = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix},
\qquad
V^T = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}.
$$

<p>Check: $U\Sigma V^T = \frac{1}{2}\begin{bmatrix} 3 & -1 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 2 & 4 \\ 4 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix} = A$. ✓</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — SVD of a Rank-1 Matrix
</div>

<p>Find the full SVD of $A = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$. Identify the orthonormal bases for all four fundamental subspaces!</p>

<details>

<summary>Show solution</summary>

<p>Compute $A^T A = \begin{bmatrix} 1 & 0 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.</p>

<p>Eigenvalues: $\lambda_1 = 2$ and $\lambda_2 = 0$, so $\sigma_1 = \sqrt{2}$ and $\sigma_2 = 0$:</p>

$$
\Sigma = \begin{bmatrix} \sqrt{2} & 0 \\ 0 & 0 \end{bmatrix}.
$$

<p>Orthonormal eigenvectors of $A^T A$:</p>

$$
\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix},
\qquad
\mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} -1 \\ 1 \end{bmatrix}.
$$

<p>Find $\mathbf{u}_1 = \frac{1}{\sigma_1} A\mathbf{v}_1$:</p>

$$
\mathbf{u}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 2 \\ 0 \end{bmatrix}
= \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

<p>Complete $U$ with a unit vector orthogonal to $\mathbf{u}_1$: $\mathbf{u}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$. Thus $U = I_2$:</p>

$$
A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
    \begin{bmatrix} \sqrt{2} & 0 \\ 0 & 0 \end{bmatrix}
    \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix}.
$$

<p>Four fundamental subspaces ($r = 1$):</p>
<ul>
  <li>Row space $C(A^T) = \operatorname{span}\{\mathbf{v}_1\}$ (line $y = x$).</li>
  <li>Nullspace $N(A) = \operatorname{span}\{\mathbf{v}_2\}$ (line $y = -x$).</li>
  <li>Column space $C(A) = \operatorname{span}\{\mathbf{u}_1\}$ ($x$-axis).</li>
  <li>Left nullspace $N(A^T) = \operatorname{span}\{\mathbf{u}_2\}$ ($y$-axis).</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — SVD of a Rectangular $3 \times 2$ Matrix
</div>

<p>Find the full SVD of $A = \begin{bmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 2 \end{bmatrix}$. (Notice $U$ will be $3 \times 3$, $\Sigma$ will be $3 \times 2$, and $V$ will be $2 \times 2$!)</p>

<details>

<summary>Show solution</summary>

<p>Compute $A^T A$:</p>

$$
A^T A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}
        \begin{bmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 2 \end{bmatrix}
      = \begin{bmatrix} 2 & 0 \\ 0 & 4 \end{bmatrix}.
$$

<p>It is already diagonal! Sort eigenvalues largest to smallest: $\lambda_1 = 4$ and $\lambda_2 = 2$. So</p>

$$
\sigma_1 = 2, \qquad \sigma_2 = \sqrt{2},
\qquad
\Sigma = \begin{bmatrix} 2 & 0 \\ 0 & \sqrt{2} \\ 0 & 0 \end{bmatrix},
\qquad
V = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.
$$

<p>Compute $\mathbf{u}_1$ and $\mathbf{u}_2$:</p>

$$
\mathbf{u}_1 = \frac{1}{2}A\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix},
\qquad
\mathbf{u}_2 = \frac{1}{\sqrt{2}}A\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}.
$$

<p>For $\mathbf{u}_3$, pick a unit vector orthogonal to both $\mathbf{u}_1$ and $\mathbf{u}_2$ (from $N(A^T)$): $\mathbf{u}_3 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}$.</p>

<p>Therefore,</p>

<div class="math-scroll">

$$
U = \begin{bmatrix}
0 & 1/\sqrt{2} & 1/\sqrt{2} \\
0 & 1/\sqrt{2} & -1/\sqrt{2} \\
1 & 0 & 0
\end{bmatrix},
\qquad
\Sigma = \begin{bmatrix}
2 & 0 \\
0 & \sqrt{2} \\
0 & 0
\end{bmatrix},
\qquad
V^T = \begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}.
$$

</div>

<p>Quick check: $U\Sigma = \begin{bmatrix} 0 & 1 \\ 0 & 1 \\ 2 & 0 \end{bmatrix}$, and $(U\Sigma)V^T = \begin{bmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 2 \end{bmatrix} = A$. ✓</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — A Wide $2 \times 3$ Matrix via $AA^T$
</div>

<p>Find the singular values and reduced SVD of $A = \begin{bmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{bmatrix}$ using the shortcut of diagonalizing the smaller $2 \times 2$ matrix $AA^T$ first.</p>

<details>

<summary>Show solution</summary>

<p>Compute $AA^T$:</p>

$$
AA^T = \begin{bmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{bmatrix}
       \begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix}
     = \begin{bmatrix} 17 & 8 \\ 8 & 17 \end{bmatrix}.
$$

<p>Eigenvalues: $17 + 8 = 25$ and $17 - 8 = 9$. So <strong>$\sigma_1 = 5$</strong> and <strong>$\sigma_2 = 3$</strong>, with orthonormal eigenvectors:</p>

$$
\mathbf{u}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix},
\qquad
\mathbf{u}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Find $\mathbf{v}_1$ and $\mathbf{v}_2$ using $\mathbf{v}_i = \frac{1}{\sigma_i} A^T \mathbf{u}_i$:</p>

$$
\mathbf{v}_1 = \frac{1}{5\sqrt{2}}\begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix}
= \frac{1}{5\sqrt{2}}\begin{bmatrix} 5 \\ 5 \\ 0 \end{bmatrix}
= \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}.
$$

$$
\mathbf{v}_2 = \frac{1}{3\sqrt{2}}\begin{bmatrix} 3 & 2 \\ 2 & 3 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
= \frac{1}{3\sqrt{2}}\begin{bmatrix} 1 \\ -1 \\ 4 \end{bmatrix}.
$$

<p>Notice both are unit vectors and orthogonal ($\frac{1 - 1 + 0}{6} = 0$)! (To extend to the full SVD, add $\mathbf{v}_3 = \frac{1}{3}\begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix} \in N(A)$ as the third column of $V$, and put a column of zeros on the right of $\Sigma$.)</p>

<p>Check reduced SVD $U\Sigma_2 V_2^T$:</p>

<div class="math-scroll">

$$
\sigma_1 \mathbf{u}_1 \mathbf{v}_1^T + \sigma_2 \mathbf{u}_2 \mathbf{v}_2^T
= \frac{5}{2}\begin{bmatrix} 1 & 1 & 0 \\ 1 & 1 & 0 \end{bmatrix}
+ \frac{3}{6}\begin{bmatrix} 1 & -1 & 4 \\ -1 & 1 & -4 \end{bmatrix}
= \begin{bmatrix} 2.5 + 0.5 & 2.5 - 0.5 & 0 + 2 \\ 2.5 - 0.5 & 2.5 + 0.5 & 0 - 2 \end{bmatrix}
= \begin{bmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{bmatrix} = A!
$$

</div>

</details>

</div>

---

## Summary

- **Every** $m \times n$ matrix $A$ has a Singular Value Decomposition **$A = U\Sigma V^T$**, with orthogonal $U$ ($m\times m$), orthogonal $V$ ($n\times n$), and non-negative diagonal $\Sigma$ ($m\times n$) containing $\sigma_1 \ge \cdots \ge \sigma_r > 0$.
- **Geometrically**, any linear transformation is a rotation/reflection ($V^T$), followed by stretching/squashing along perpendicular axes ($\Sigma$), followed by a rotation/reflection ($U$). The unit sphere becomes a hyper-ellipse!
- **Recipe:** find $\lambda_i = \sigma_i^2$ and orthonormal $\mathbf{v}_i$ from $A^T A$, set $\sigma_i = \sqrt{\lambda_i}$, compute $\mathbf{u}_i = \frac{1}{\sigma_i} A\mathbf{v}_i$, and complete $U$ if $r < m$.
- SVD hands you orthonormal bases for all **Four Fundamental Subspaces** and decomposes $A$ into rank-1 layers: $A = \sigma_1 \mathbf{u}_1 \mathbf{v}_1^T + \cdots + \sigma_r \mathbf{u}_r \mathbf{v}_r^T$.
- Core applications include **image compression / low-rank approximation**, **PCA**, and the **pseudoinverse** $A^+ = V\Sigma^+ U^T$.

---

## What comes next?

Congratulations—you have completed **Module 8: Linear Transformations**! Along the way, you unified matrices, geometry, calculus operators, coordinate changes, similarity, and the universal SVD factorization.

Now we enter the final chapter of our journey: **Module 9 · Applications**. In **Lesson 39: Graphs and Networks**, we will see how simple incidence and adjacency matrices capture electrical circuits, road networks, and social connections—bringing the Four Fundamental Subspaces to life on real networks!
