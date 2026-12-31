---
layout: linear-algebra-lesson
title: "Putting It All Together"
lesson_number: 43
module: "Module 9 · Applications"
description: "Connecting the major ideas of linear algebra."
permalink: /linear-algebra/course-review/
---

Pause for a moment and look back at where we began.

In **Lesson 1**, we asked a humble question about two lines crossing on a sheet of paper:

$$
A\mathbf{x} = \mathbf{b}.
$$

Forty-two lessons later, that single equation has carried us through elimination, subspaces, orthogonality, projections, least squares, determinants, eigenvalues, linear transformations, the Singular Value Decomposition, electrical networks, Google PageRank, differential equations, and Fourier waves.

Now it is time to zoom all the way out and see how **every piece of linear algebra is really one unified story viewed through different lenses.**

---

## 1. The Grand Map of the Course

Look at how naturally each module grew out of the previous one:

| Module | Core Question | Signature Idea |
| :--- | :--- | :--- |
| **1 · Linear Equations** | How do we solve $A\mathbf{x} = \mathbf{b}$? | Elimination & row/column pictures |
| **2 · Matrix Algebra** | How do we package operations? | $A^{-1}$ and **$A = LU$** |
| **3 · Vector Spaces** | Where do inputs and outputs live? | Column space $C(A)$ & nullspace $N(A)$ |
| **4 · Basis & Dimension** | How big are those spaces? | The Four Subspaces & **rank $r$** |
| **5 · Orthogonality** | What if $A\mathbf{x} = \mathbf{b}$ has *no* exact solution? | Projections, least squares & **$A = QR$** |
| **6 · Determinants** | How does $A$ scale area and volume? | $\det(A)$ and invertibility |
| **7 · Eigenvalues** | What happens when we repeat $A$? | **$A = S\Lambda S^{-1}$**, symmetric & SPD |
| **8 · Transformations** | What *is* a matrix geometrically? | Change of basis & **$A = U\Sigma V^T$** |
| **9 · Applications** | Where does this appear in the real world? | Graphs, Markov, ODEs & Fourier |

Every single module answered a deeper question about the exact same object: a matrix $A$.

---

## 2. The Invertible Matrix Theorem

One of the most satisfying moments in all of mathematics is watching a dozen completely different properties collapse into **one single fact**.

Let $A$ be a **square $n \times n$ matrix**. The following statements are **all equivalent**—if *one* of them is true, then *all twelve* are true (and if one fails, they all fail):

1. **$A$ is invertible** ($A^{-1}$ exists, with $A^{-1}A = AA^{-1} = I$).
2. **$A$ has $n$ nonzero pivots** during elimination (no zero rows in $U$).
3. **$\operatorname{rank}(A) = n$** (full rank).
4. **The only solution to $A\mathbf{x} = \mathbf{0}$ is $\mathbf{x} = \mathbf{0}$** (trivial nullspace: $N(A) = \{\mathbf{0}\}$).
5. **The columns of $A$ are linearly independent.**
6. **The columns of $A$ span all of $\mathbb{R}^n$** (so $C(A) = \mathbb{R}^n$).
7. **The columns of $A$ form a basis for $\mathbb{R}^n$.**
8. **The rows of $A$ are linearly independent** (so $C(A^T) = \mathbb{R}^n$ and $N(A^T) = \{\mathbf{0}\}$).
9. **$A\mathbf{x} = \mathbf{b}$ has a unique solution** for every $\mathbf{b} \in \mathbb{R}^n$.
10. **$\det(A) \neq 0$** (it does not flatten $n$-dimensional volume to zero).
11. **$\lambda = 0$ is *not* an eigenvalue of $A$.**
12. **All $n$ singular values $\sigma_1, \dots, \sigma_n$ are strictly positive** ($\sigma_n > 0$).

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Every module added a new lens to the exact same binary question: <em>"Does $A$ lose information?"</em></p>

<ul>
  <li>Elimination asks: <em>Are there $n$ pivots?</em></li>
  <li>Subspaces ask: <em>Is the nullspace just $\{\mathbf{0}\}$?</em></li>
  <li>Determinants ask: <em>Is the volume nonzero?</em></li>
  <li>Eigenvalues ask: <em>Does $A$ avoid squashing any direction by $0$?</em></li>
</ul>

<p>They all agree—always!</p>

</div>

---

## 3. The Five Big Matrix Factorizations

If linear algebra had a hall of fame, these five factorizations would be its centerpieces. Notice how each one splits a complicated matrix into simpler pieces whose jobs are crystal clear:

| Factorization | Works for | What the pieces are | Superpower |
| :--- | :--- | :--- | :--- |
| **$A = LU$** | Square (with row swaps $PA = LU$) | $L$: lower triangular, $U$: upper triangular | Fast exact solves of $A\mathbf{x} = \mathbf{b}$ |
| **$A = QR$** | Independent columns ($m \times n$) | $Q$: orthonormal cols, $R$: upper triangular | Stable least squares ($R\hat{\mathbf{x}} = Q^T\mathbf{b}$) |
| **$A = S\Lambda S^{-1}$** | Diagonalizable square ($n$ indep. eigvecs) | $S$: eigenvectors, $\Lambda$: eigenvalues | Powers $A^k$, Markov, ODEs ($e^{At}$) |
| **$A = Q\Lambda Q^T$** | Symmetric ($A = A^T$) | $Q$: orthogonal eigvecs, $\Lambda$: real eigvals | Pure orthogonal rotation + stretch |
| **$A = U\Sigma V^T$** | **Every** matrix ($m \times n$) | $U, V$: orthogonal, $\Sigma$: singular values $\ge 0$ | Compression, rank, pseudoinverse, PCA |

Look at the progression:
- $LU$ comes from **elimination** (Modules 1–2).
- $QR$ comes from **Gram–Schmidt** (Module 5).
- $S\Lambda S^{-1}$ comes from **eigenvectors** (Module 7).
- $Q\Lambda Q^T$ is the **miracle of symmetry** (Module 7).
- $U\Sigma V^T$ is the **ultimate theorem**, working for *every* rectangular or singular matrix on Earth (Module 8).

---

## 4. Quick Decision Guide: Which Tool Should I Use?

When you meet a brand-new problem in the wild, ask what you want to *do*:

- **Solve $A\mathbf{x} = \mathbf{b}$ exactly (for one or many $\mathbf{b}$'s):** Use elimination / **$PA = LU$** (never invert $A$ numerically if you do not have to!).
- **Fit a line or model when there are too many equations ($m > n$):** Use **least squares**—project $\mathbf{b}$ onto $C(A)$ via $A^TA\hat{\mathbf{x}} = A^T\mathbf{b}$, or more reliably **$A = QR$** so $R\hat{\mathbf{x}} = Q^T\mathbf{b}$.
- **Compute $A^k\mathbf{u}_0$, Markov long-run states, or solve $\mathbf{u}' = A\mathbf{u}$:** Use **eigenvalues and diagonalization** ($A = S\Lambda S^{-1}$).
- **Measure volume distortion or test orientation flip:** Compute **$\det(A)$**.
- **Compress an image, denoise data, or analyze a rectangular matrix:** Use **SVD** ($A = U\Sigma V^T$) and keep the largest singular values.
- **Analyze a network or circuit:** Build the **incidence matrix $A$** and the **graph Laplacian $A^TCA$** (or the adjacency matrix $M$ to count walks).
- **Analyze frequencies inside a signal:** Project onto orthogonal sines/cosines (**Fourier series**) or multiply by **$F_N$** (DFT / FFT).

---

## 5. Capstone Synthesis: One Matrix Through Every Lens

Let us take a single friendly $2 \times 2$ matrix and inspect it with *every major tool* from the entire course:

$$
A =
\begin{bmatrix}
5 & 2 \\
2 & 2
\end{bmatrix}.
$$

<div class="exercise">

<div class="exercise-title">
Capstone Exercise — Analyze $A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ Through All 9 Lenses
</div>

<p>Before opening the solution, try working through as many parts as you can on paper:</p>

<ol>
  <li><strong>Elimination & $LU$:</strong> Row-reduce $A$ to $U$, record the pivots, and write $A = LU$.</li>
  <li><strong>Rank & Four Fundamental Subspaces:</strong> Find $r = \operatorname{rank}(A)$ and describe $C(A), N(A), C(A^T), N(A^T)$.</li>
  <li><strong>Determinant & Geometry:</strong> Compute $\det(A)$. What happens to the area of the unit square?</li>
  <li><strong>Inverse & Exact Solve:</strong> Find $A^{-1}$ and solve $A\mathbf{x} = \begin{bmatrix} 9 \\ 6 \end{bmatrix}$.</li>
  <li><strong>Orthogonality & $QR$:</strong> Run Gram–Schmidt on the columns of $A$ to find $A = QR$.</li>
  <li><strong>Eigenvalues & Eigenvectors:</strong> Find $\lambda_1, \lambda_2$ and their eigenvectors $\mathbf{x}_1, \mathbf{x}_2$. Check that $\mathbf{x}_1 \perp \mathbf{x}_2$!</li>
  <li><strong>Diagonalization & Spectral Theorem:</strong> Write $A = Q\Lambda Q^T$. Is $A$ <strong>positive definite</strong>?</li>
  <li><strong>SVD & Best Rank-1 Approximation:</strong> What are the singular values $\sigma_1, \sigma_2$ and the closest rank-1 matrix $A_1$?</li>
  <li><strong>Dynamic System View:</strong> If $\mathbf{u}' = -A\mathbf{u}$, is the origin stable?</li>
</ol>

<details>

<summary>Show full worked solution</summary>

<ol>
  <li><strong>Elimination & $LU$:</strong> Subtract $\ell_{21} = \frac{2}{5}$ times row $1$ from row $2$:</li>
</ol>
   $$U = \begin{bmatrix} 5 & 2 \\ 0 & 6/5 \end{bmatrix}, \qquad L = \begin{bmatrix} 1 & 0 \\ 2/5 & 1 \end{bmatrix}.$$
<p>The pivots are $d_1 = 5$ and $d_2 = \frac{6}{5}$ (both strictly positive!). Check: $LU = A$.</p>

<ol>
  <li><strong>Rank & Four Subspaces:</strong> Two pivots mean full rank $r = 2$:</li>
</ol>
<ul>
  <li>$C(A) = \mathbb{R}^2$ (dim $2$),</li>
  <li>$C(A^T) = \mathbb{R}^2$ (dim $2$),</li>
  <li>$N(A) = \{\mathbf{0}\}$ (dim $0$),</li>
  <li>$N(A^T) = \{\mathbf{0}\}$ (dim $0$).</li>
</ul>

<ol>
  <li><strong>Determinant & Geometry:</strong> $\det(A) = (5)(2) - (2)(2) = 10 - 4 = 6$ (also the product of pivots: $5 \cdot \frac{6}{5} = 6$). $A$ multiplies every 2D area by $6$ and preserves orientation (positive determinant).</li>
</ol>

<ol>
  <li><strong>Inverse & Exact Solve:</strong></li>
</ol>
   $$A^{-1} = \frac{1}{6}\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix} = \begin{bmatrix} 1/3 & -1/3 \\ -1/3 & 5/6 \end{bmatrix}.$$
<p>For $\mathbf{b} = \begin{bmatrix} 9 \\ 6 \end{bmatrix}$:</p>
   $$\mathbf{x} = A^{-1}\mathbf{b} = \begin{bmatrix} 3 - 2 \\ -3 + 5 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}.$$
<p>Check: $A\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5+4 \\ 2+4 \end{bmatrix} = \begin{bmatrix} 9 \\ 6 \end{bmatrix}$.</p>

<ol>
  <li><strong>Orthogonality & $QR$:</strong> Columns are $\mathbf{a}_1 = \begin{bmatrix} 5 \\ 2 \end{bmatrix}$ and $\mathbf{a}_2 = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$.</li>
</ol>
<ul>
  <li>$\|\mathbf{a}_1\| = \sqrt{29}$, so $\mathbf{q}_1 = \frac{1}{\sqrt{29}}\begin{bmatrix} 5 \\ 2 \end{bmatrix}$.</li>
  <li>$\mathbf{q}_1^T \mathbf{a}_2 = \frac{14}{\sqrt{29}}$.</li>
  <li>$\mathbf{v}_2 = \mathbf{a}_2 - \frac{14}{29}\begin{bmatrix} 5 \\ 2 \end{bmatrix} = \begin{bmatrix} -12/29 \\ 30/29 \end{bmatrix} = \frac{6}{29}\begin{bmatrix} -2 \\ 5 \end{bmatrix}$, with length $\|\mathbf{v}_2\| = \frac{6}{\sqrt{29}}$.</li>
  <li>Normalize: $\mathbf{q}_2 = \frac{1}{\sqrt{29}}\begin{bmatrix} -2 \\ 5 \end{bmatrix}$.</li>
</ul>
   $$Q = \frac{1}{\sqrt{29}}\begin{bmatrix} 5 & -2 \\ 2 & 5 \end{bmatrix}, \qquad R = \frac{1}{\sqrt{29}}\begin{bmatrix} 29 & 14 \\ 0 & 6 \end{bmatrix}.$$
<p>Check: $\det(R) = \frac{29 \cdot 6}{29} = 6 = \det(A)$!</p>

<ol>
  <li><strong>Eigenvalues & Eigenvectors:</strong> $\operatorname{tr}(A) = 7$ and $\det(A) = 6$, so $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1) = 0$:</li>
</ol>
   $$\lambda_1 = 6, \qquad \lambda_2 = 1.$$
<ul>
  <li>For $\lambda_1 = 6$: $A - 6I = \begin{bmatrix} -1 & 2 \\ 2 & -4 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = 1$: $A - I = \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$.</li>
</ul>
<p>Check orthogonality: $\mathbf{x}_1^T \mathbf{x}_2 = (2)(1) + (1)(-2) = 0$! (Guaranteed because $A$ is symmetric!)</p>

<ol>
  <li><strong>Spectral Theorem & Positive Definiteness:</strong> Normalize both eigenvectors by $\sqrt{5}$:</li>
</ol>
   $$A = Q\Lambda Q^T = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} 6 & 0 \\ 0 & 1 \end{bmatrix} \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}.$$
<p>Every test agrees: both pivots ($5, 6/5$), both eigenvalues ($6, 1$), and leading determinants ($5, 6$) are strictly positive! So $A$ is <strong>symmetric positive definite (SPD)</strong> ($\mathbf{x}^TA\mathbf{x} = 5x_1^2 + 4x_1x_2 + 2x_2^2 > 0$ for all $\mathbf{x} \neq \mathbf{0}$).</p>

<ol>
  <li><strong>SVD & Rank-1 Approximation:</strong> Because $A$ is symmetric positive definite, its SVD <em>is</em> its spectral decomposition!</li>
</ol>
<ul>
  <li>$U = V = Q$,</li>
  <li>Singular values: $\sigma_1 = 6$, $\sigma_2 = 1$.</li>
  <li>Best rank-1 approximation:</li>
</ul>
   $$A_1 = \sigma_1 \mathbf{u}_1 \mathbf{v}_1^T = 6 \cdot \frac{1}{5}\begin{bmatrix} 2 \\ 1 \end{bmatrix}\begin{bmatrix} 2 & 1 \end{bmatrix} = \begin{bmatrix} 24/5 & 12/5 \\ 12/5 & 6/5 \end{bmatrix}.$$
<p>It captures the dominant stretch ($6$) along $\begin{bmatrix} 2 \\ 1 \end{bmatrix}$ and leaves an error matrix of size $\sigma_2 = 1$!</p>

<ol>
  <li><strong>Dynamic System View:</strong> The matrix $-A$ has eigenvalues $-6$ and $-1$ (both strictly negative!). Therefore every solution to $\mathbf{u}' = -A\mathbf{u}$ decays exponentially to $\mathbf{0}$—the origin is <strong>globally stable</strong>.</li>
</ol>

</details>

</div>

---

## 6. Two Quick Synthesis Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Spot the Equivalent Consequences
</div>

<p>Suppose a square $5 \times 5$ matrix $B$ has $B\begin{bmatrix} 1 & 0 & -2 & 0 & 3 \end{bmatrix}^T = \mathbf{0}$. Without computing anything else, list <strong>five</strong> facts you immediately know about $B$.</p>

<details>

<summary>Show solution</summary>

<p>Since $N(B)$ contains a nonzero vector, $B$ is <strong>singular</strong>—so <em>every</em> condition of the Invertible Matrix Theorem fails simultaneously! Five immediate facts:</p>
<ol>
  <li>$B^{-1}$ does not exist.</li>
  <li>$\operatorname{rank}(B) < 5$ (at most $4$ pivots).</li>
  <li>$\det(B) = 0$.</li>
  <li>$\lambda = 0$ is an eigenvalue of $B$.</li>
  <li>The smallest singular value is $\sigma_5 = 0$, and the columns of $B$ are linearly dependent (they cannot span $\mathbb{R}^5$).</li>
</ol>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Match the Matrix to Its Special Power
</div>

<p>Match each matrix below to its signature property:</p>

<ol>
  <li>$M_1 = \begin{bmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{bmatrix}$</li>
  <li>$M_2 = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$</li>
  <li>$M_3 = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$</li>
  <li>$M_4 = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li><strong>$M_1$ is a Markov matrix:</strong> nonnegative entries, columns sum to $1$, guaranteed eigenvalue $\lambda = 1$ with steady state $\begin{bmatrix} 4/7 \\ 3/7 \end{bmatrix}$.</li>
  <li><strong>$M_2$ is symmetric positive definite:</strong> real eigenvalues ($\lambda = 4, 2 > 0$), orthogonal eigenvectors ($\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ -1 \end{bmatrix}$), and positive quadratic form.</li>
  <li><strong>$M_3$ is an orthogonal rotation matrix:</strong> $M_3^T M_3 = I$, preserves all lengths and angles, $\det(M_3) = 1$, and complex eigenvalues $e^{\pm i\theta}$.</li>
  <li><strong>$M_4$ is a rank-1 singular matrix:</strong> $\det(M_4) = 0$, row 2 is twice row 1, $N(M_4)$ is the line spanned by $\begin{bmatrix} -2 \\ 1 \end{bmatrix}$, and its only nonzero eigenvalue is $\lambda = 5 = \operatorname{tr}(M_4)$ (matching $\sigma_1 = 5, \sigma_2 = 0$).</li>
</ol>

</details>

</div>

---

## Summary

- Every module of linear algebra studies the **same matrix $A$** from a sharper angle: solving ($LU$), subspaces ($C(A), N(A)$), geometry ($QR$, $\det$), dynamics ($S\Lambda S^{-1}$), symmetry ($Q\Lambda Q^T$), and universal structure ($U\Sigma V^T$).
- For square $n \times n$ matrices, the **Invertible Matrix Theorem** locks pivots, rank, nullspace, independence, span, determinant, eigenvalues, and singular values into one all-or-nothing equivalence.
- The **five big factorizations** ($LU, QR, S\Lambda S^{-1}, Q\Lambda Q^T, U\Sigma V^T$) are the practical workhorses of modern science and engineering.

---

## Congratulations — You Finished *Linear Algebra from Zero*!

If you worked through these 43 lessons, take a moment to appreciate what you have accomplished. You did not just memorize recipes for multiplying grids of numbers—you built **geometric intuition** for vector spaces, **structural understanding** for matrices and transformations, and **real-world fluency** in networks, probability, differential equations, and signals.

Whenever you meet linear algebra again, keep the course's motto close:

> **Start with intuition. Visualize the idea. Then write down the mathematics.**

### Where to go next?

Linear algebra is not the end of the road—it is the launchpad for nearly every modern quantitative field:

- **Numerical Linear Algebra:** Learn how computers handle huge matrices accurately and fast (floating-point stability, iterative solvers, sparse matrices, and the FFT).
- **Probability, Statistics & Econometrics:** Ordinary least squares, covariance matrices, multivariate Gaussian distributions, and Principal Component Analysis (PCA) are all built directly on Modules 5, 7, and 8.
- **Machine Learning & Data Science:** Neural networks are alternating layers of matrix multiplications and nonlinearities; embeddings, transformers, and recommender systems run on dot products, projections, and SVD.
- **Convex Optimization:** Use positive definite matrices, gradients, and quadratic forms to find optimal decisions under constraints.
- **Abstract Algebra & Functional Analysis:** Generalize vector spaces to groups, rings, Hilbert spaces, and quantum mechanics!

Thank you for taking this journey. Now go build something extraordinary with it.
