---
layout: linear-algebra-lesson
title: "Similar Matrices"
lesson_number: 37
module: "Module 8 · Linear Transformations"
description: "Different matrix representations of the same transformation."
permalink: /linear-algebra/similar-matrices/
---

## Two disguises, one transformation

In Lesson 36, we watched the matrix

$$
A = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}
$$

transform into

$$
B = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}
$$

simply by switching to a different basis.

If you placed $A$ and $B$ side by side, their entries would look completely unrelated. Yet underneath, they describe the **exact same geometric action**: stretch by $3$ along one line, leave another line fixed.

Linear algebra has a special name for two matrices related in this way: **similar matrices**.

---

## 1. What are similar matrices?

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Definition of Similarity
</div>

<p>Two $n \times n$ matrices $A$ and $B$ are <strong>similar</strong> (written $B \sim A$) if there exists an invertible $n \times n$ matrix $M$ such that</p>

$$
B = M^{-1} A M.
$$

<p>Equivalently, $A = M B M^{-1}$.</p>

</div>

From Lesson 36, you already know the exact meaning of this equation:

> **$A$ and $B$ are similar if and only if they represent the same linear transformation in two different bases.**

Notice that $M$ is simply the change-of-basis matrix connecting the two coordinate systems. Read $B = M^{-1} A M$ as: *switch coordinates ($M$), apply $A$, switch back ($M^{-1}$)*.

Similarity also behaves like a clean "same family" relation (an equivalence relation):

- **Reflexive:** $A \sim A$ (take $M = I$).
- **Symmetric:** if $B = M^{-1} A M$, then $A = (M^{-1})^{-1} B (M^{-1})$, so $A \sim B$.
- **Transitive:** if $B = M^{-1} A M$ and $C = N^{-1} B N$, then $C = (MN)^{-1} A (MN)$, so $C \sim A$.

So all $n \times n$ matrices split neatly into families of similar matrices—each family representing one underlying linear transformation wearing many different coordinate outfits!

---

## 2. What stays invariant? (With crisp proofs!)

If two matrices represent the same transformation, every *intrinsic* property of the transformation must stay identical—no matter which basis you pick!

Let $B = M^{-1} A M$ with $M$ invertible. Here are the five big invariants and their short, satisfying proofs.

### 1. Determinant

Using $\det(XY) = \det(X)\det(Y)$ and $\det(M^{-1}) = 1/\det(M)$:

$$
\det(B) = \det(M^{-1} A M) = \det(M^{-1})\det(A)\det(M) = \frac{1}{\det(M)}\det(A)\det(M) = \det(A).
$$

**Intuition:** The determinant measures how much a transformation scales area or volume. Changing your grid paper does not change how much space gets stretched!

### 2. Trace

The trace obeys the **cyclic property** $\operatorname{tr}(XY) = \operatorname{tr}(YX)$ for any $n \times n$ matrices $X$ and $Y$ (you can check this for $2\times 2$ directly, or expand $\sum_i \sum_k X_{ik} Y_{ki} = \sum_k \sum_i Y_{ki} X_{ik}$).

Apply it with $X = M^{-1}A$ and $Y = M$:

$$
\operatorname{tr}(B) = \operatorname{tr}\big((M^{-1}A)M\big) = \operatorname{tr}\big(M(M^{-1}A)\big) = \operatorname{tr}(IA) = \operatorname{tr}(A).
$$

### 3. Characteristic polynomial

Since $I = M^{-1} I M$, we can factor $M^{-1}$ on the left and $M$ on the right:

<div class="math-scroll">

$$
\begin{aligned}
\det(B - \lambda I)
&= \det(M^{-1} A M - \lambda M^{-1} I M) \\
&= \det\big(M^{-1}(A - \lambda I)M\big) \\
&= \det(M^{-1})\det(A - \lambda I)\det(M) \\
&= \det(A - \lambda I).
\end{aligned}
$$

</div>

### 4. Eigenvalues (and their multiplicities!)

Because the eigenvalues are the roots of the characteristic polynomial, **similar matrices have the exact same eigenvalues** with the exact same algebraic multiplicities!

They even share the exact same **geometric multiplicities** (number of independent eigenvectors per eigenvalue), because $B - \lambda I = M^{-1}(A - \lambda I)M$ has the same nullspace dimension as $A - \lambda I$.

*(Bonus intuition: the trace is the sum of the eigenvalues and the determinant is their product—so invariance of the eigenvalues automatically reinforces invariance of trace and determinant!)*

### 5. Rank, nullity, and invertibility

Multiplying a matrix on the left or right by an invertible matrix never changes its rank. (Intuitively, invertible matrices perform a reversible scrambling of inputs and outputs without crushing any direction to zero.)

Therefore:

$$
\operatorname{rank}(B) = \operatorname{rank}(A),
\qquad
\operatorname{nullity}(B) = \operatorname{nullity}(A),
$$

and $B$ is invertible if and only if $A$ is invertible.

---

## 3. What changes when you change basis?

Be careful! Similarity preserves intrinsic geometry, **not** the raw coordinates of everything in sight.

| Stays the SAME (Invariant) | Usually CHANGES |
| :--- | :--- |
| Characteristic polynomial | Individual entries of the matrix |
| Eigenvalues (algebraic & geometric mult.) | **Eigenvectors** |
| Determinant & Trace | Column space & row space (coordinates) |
| Rank, nullity & invertibility | Nullspace (coordinates) |
| Powers structure: $B^k = M^{-1} A^k M$ | Symmetry & orthogonality |

Look closely at what happens to an **eigenvector**! Suppose $A\mathbf{x} = \lambda\mathbf{x}$. Rewrite using $A = M B M^{-1}$:

$$
(M B M^{-1})\mathbf{x} = \lambda \mathbf{x}.
$$

Multiply both sides on the left by $M^{-1}$:

$$
B(M^{-1}\mathbf{x}) = \lambda (M^{-1}\mathbf{x}).
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — How Eigenvectors Transform
</div>

<p>If $\mathbf{x}$ is an eigenvector of $A$ with eigenvalue $\lambda$, then</p>

$$
\mathbf{y} = M^{-1}\mathbf{x}
$$

<p>is an eigenvector of $B = M^{-1} A M$ with the <strong>same</strong> eigenvalue $\lambda$.</p>

<p>Of course! It is the exact same physical arrow—just rewritten in the new basis coordinates!</p>

</div>

Similarly, $\mathbf{z} \in N(A) \iff M^{-1}\mathbf{z} \in N(B)$, and $\mathbf{w} \in C(A) \iff M^{-1}\mathbf{w} \in C(B)$. The subspaces keep the exact same *dimension*, just described in the new coordinate system.

---

## 4. Worked example: verifying two matrices are similar

Let

$$
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix},
\qquad
B = \begin{bmatrix} 2 & 0 \\ 4 & 5 \end{bmatrix},
\qquad
M = \begin{bmatrix} 1 & 1 \\ 2 & 1 \end{bmatrix}.
$$

### Step 1: Check $B = M^{-1} A M$

First find $M^{-1}$. Since $\det(M) = 1(1) - 1(2) = -1$:

$$
M^{-1} = \frac{1}{-1}\begin{bmatrix} 1 & -1 \\ -2 & 1 \end{bmatrix} = \begin{bmatrix} -1 & 1 \\ 2 & -1 \end{bmatrix}.
$$

Multiply $AM$:

$$
AM = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}
     \begin{bmatrix} 1 & 1 \\ 2 & 1 \end{bmatrix}
   = \begin{bmatrix} 6 & 5 \\ 8 & 5 \end{bmatrix}.
$$

Now multiply on the left by $M^{-1}$:

$$
M^{-1}(AM)
= \begin{bmatrix} -1 & 1 \\ 2 & -1 \end{bmatrix}
  \begin{bmatrix} 6 & 5 \\ 8 & 5 \end{bmatrix}
= \begin{bmatrix} 2 & 0 \\ 4 & 5 \end{bmatrix}
= B.
$$

So $A$ and $B$ are indeed **similar**!

### Step 2: Check every invariant

- **Trace:** $\operatorname{tr}(A) = 4 + 3 = 7$ and $\operatorname{tr}(B) = 2 + 5 = 7$. ✓
- **Determinant:** $\det(A) = 12 - 2 = 10$ and $\det(B) = 10 - 0 = 10$. ✓
- **Characteristic polynomial:**
  - For $A$: $(4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$.
  - For $B$: $(2 - \lambda)(5 - \lambda) - 0 = (\lambda - 2)(\lambda - 5)$. ✓
- **Eigenvalues:** Both have $\lambda_1 = 5$ and $\lambda_2 = 2$. (And because $B$ is lower triangular, we could read its eigenvalues right off the diagonal!) ✓
- **Rank:** Both have determinant $10 \neq 0$, so $\operatorname{rank}(A) = \operatorname{rank}(B) = 2$. ✓

### Step 3: Watch the eigenvectors shift

Find the eigenvectors of $A$:
- For $\lambda = 5$: $(A - 5I)\mathbf{x} = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}\mathbf{x} = \mathbf{0} \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.
- For $\lambda = 2$: $(A - 2I)\mathbf{x} = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}\mathbf{x} = \mathbf{0} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$.

Now compute $\mathbf{y}_i = M^{-1}\mathbf{x}_i$:

$$
\mathbf{y}_1 = \begin{bmatrix} -1 & 1 \\ 2 & -1 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix},
\qquad
\mathbf{y}_2 = \begin{bmatrix} -1 & 1 \\ 2 & -1 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} -3 \\ 4 \end{bmatrix}.
$$

Verify directly with $B = \begin{bmatrix} 2 & 0 \\ 4 & 5 \end{bmatrix}$:

$$
B\mathbf{y}_1 = \begin{bmatrix} 0 \\ 5 \end{bmatrix} = 5\mathbf{y}_1,
\qquad
B\mathbf{y}_2 = \begin{bmatrix} -6 \\ 8 \end{bmatrix} = 2\mathbf{y}_2.
$$

Exact match!

---

## 5. Diagonalization: finding the simplest cousin in the family

Pause and look at Module 7's star equation with fresh eyes:

$$
A = S \Lambda S^{-1}
\qquad \Longleftrightarrow \qquad
\Lambda = S^{-1} A S.
$$

That is a **similarity transformation**!

Diagonalization asks a single, breathtakingly simple question:

> **Inside the family of all matrices similar to $A$, is there a diagonal matrix $\Lambda$?**

If $A$ has $n$ linearly independent eigenvectors, put them in the columns of $S$, and the answer is **yes**. In the eigenvector basis, $A$ wears its simplest possible outfit—a diagonal matrix $\Lambda$ with the eigenvalues down the diagonal.

Using our example from Section 4, set $S = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}$. Then $A$, $B$, and $\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ are *all three* in the exact same similarity family:

$$
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}
\;\sim\;
B = \begin{bmatrix} 2 & 0 \\ 4 & 5 \end{bmatrix}
\;\sim\;
\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}.
$$

### Caution: matching invariants is NOT enough!

It is tempting to think that if two matrices share the same trace, determinant, and eigenvalues, they must be similar. **Not true!**

Compare these two $2 \times 2$ matrices:

$$
I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
\qquad\text{and}\qquad
J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}.
$$

Both have trace $2$, determinant $1$, characteristic polynomial $(1 - \lambda)^2$, and repeated eigenvalue $\lambda = 1$.

Yet they are **not** similar! Why? Because for *any* invertible matrix $M$,

$$
M^{-1} I M = M^{-1} M = I \neq J.
$$

Geometrically, $I$ does nothing at all, while $J$ is a shear. You can never turn a shear into "do nothing" just by switching graph paper! (Notice also that $I$ has two independent eigenvectors for $\lambda = 1$, while $J$ only has one—their geometric multiplicities disagree.)

### A glimpse of Jordan form (when a matrix is defective)

When a matrix like $J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ does *not* have enough independent eigenvectors to be diagonalized, we call it **defective**.

Even then, you can still choose a clever basis to make the matrix *almost* diagonal: eigenvalues down the diagonal, and a handful of $1$s on the superdiagonal just above the diagonal (forming **Jordan blocks** like $\begin{bmatrix} \lambda & 1 \\ 0 & \lambda \end{bmatrix}$). That canonical representative is called the **Jordan normal form**. Every square complex matrix is similar to a Jordan matrix—it is the closest cousin to diagonalization when eigenvectors fall short.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Check Similarity and Invariants
</div>

<p>Let $A = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$, $B = \begin{bmatrix} 3 & 2 \\ 0 & 1 \end{bmatrix}$, and $M = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$.</p>

<p>Verify that $B = M^{-1} A M$, and confirm that $A$ and $B$ share the same trace, determinant, and eigenvalues.</p>

<details>

<summary>Show solution</summary>

<p>Since $\det(M) = 1$, we have $M^{-1} = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix}$.</p>

<p>Compute $AM$:</p>

$$
AM = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}
   = \begin{bmatrix} 3 & 2 \\ 3 & 3 \end{bmatrix}.
$$

<p>Multiply on the left by $M^{-1}$:</p>

$$
M^{-1}(AM) = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} 3 & 2 \\ 3 & 3 \end{bmatrix}
           = \begin{bmatrix} 3 & 2 \\ 0 & 1 \end{bmatrix} = B.
$$

<p>So $B \sim A$. Check invariants:</p>
<ul>
  <li><strong>Trace:</strong> $\operatorname{tr}(A) = 1 + 3 = 4$ and $\operatorname{tr}(B) = 3 + 1 = 4$. ✓</li>
  <li><strong>Determinant:</strong> $\det(A) = 3$ and $\det(B) = 3$. ✓</li>
  <li><strong>Eigenvalues:</strong> Both are upper triangular, so their eigenvalues sit on the diagonal: $\{1, 3\}$ for both! ✓</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Spot the Non-Similar Pair
</div>

<p>Consider the two matrices</p>

$$
A = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}
\qquad\text{and}\qquad
B = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}.
$$

<p>Show that they have the same trace, determinant, characteristic polynomial, and eigenvalues—yet prove they are <strong>not</strong> similar.</p>

<details>

<summary>Show solution</summary>

<ul>
  <li>Both have trace $0$, determinant $0$, characteristic polynomial $\lambda^2$, and eigenvalue $\lambda = 0$ (multiplicity $2$).</li>
  <li>However, $\operatorname{rank}(A) = 0$ while $\operatorname{rank}(B) = 1$. Since similar matrices must have the same rank, $A$ and $B$ cannot be similar.</li>
  <li>(Even faster: $M^{-1} A M = M^{-1} 0 M = 0 = A \neq B$ for every invertible $M$!)</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Powers of Similar Matrices
</div>

<p>Suppose $B = M^{-1} A M$. Prove by algebra that $B^3 = M^{-1} A^3 M$ (and explain why $B^k = M^{-1} A^k M$ for every positive integer $k$).</p>

<details>

<summary>Show solution</summary>

<p>Write out $B^3$ and watch the inner pairs $MM^{-1}$ collapse to $I$:</p>

<div class="math-scroll">

$$
B^3 = (M^{-1} A M)(M^{-1} A M)(M^{-1} A M)
    = M^{-1} A (MM^{-1}) A (MM^{-1}) A M
    = M^{-1} A^3 M.
$$

</div>

<p>The exact same cancellation happens with $k$ factors of $M^{-1} A M$, giving $B^k = M^{-1} A^k M$. (This is also why diagonalization makes computing $A^k$ effortless: $A^k = S \Lambda^k S^{-1}$!)</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Is a Matrix Similar to Its Own Transpose?
</div>

<p>Actually, <em>every</em> square matrix $A$ is similar to its transpose $A^T$ (a famous theorem!). For the matrix</p>

$$
A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix},
$$

<ol>
  <li>Show that $A$ and $A^T$ share the same trace, determinant, and characteristic polynomial.</li>
  <li>Find a diagonal matrix $M = \begin{bmatrix} a & 0 \\ 0 & d \end{bmatrix}$ such that $M^{-1} A M = A^T$, proving directly that $A \sim A^T$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Check invariants:</li>
</ol>
<ul>
  <li>$\operatorname{tr}(A) = 1 + 4 = 5 = \operatorname{tr}(A^T)$.</li>
  <li>$\det(A) = 4 - 6 = -2 = \det(A^T)$.</li>
  <li>Since transposing does not change a determinant,</li>
</ul>

     $$
     \det(A^T - \lambda I) = \det\big((A - \lambda I)^T\big) = \det(A - \lambda I) = \lambda^2 - 5\lambda - 2.
     $$

<ol>
  <li>Rewrite $M^{-1} A M = A^T$ as $AM = M A^T$:</li>
</ol>

   $$
   AM = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\begin{bmatrix} a & 0 \\ 0 & d \end{bmatrix}
      = \begin{bmatrix} a & 2d \\ 3a & 4d \end{bmatrix},
   \qquad
   M A^T = \begin{bmatrix} a & 0 \\ 0 & d \end{bmatrix}\begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}
         = \begin{bmatrix} a & 3a \\ 2d & 4d \end{bmatrix}.
   $$

<p>Matching the off-diagonal entries requires $2d = 3a$. Pick $a = 2$ and $d = 3$, giving $M = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$ (invertible since $\det M = 6 \neq 0$).</p>

<p>Verify directly:</p>

   $$
   M^{-1} A M
   = \begin{bmatrix} 1/2 & 0 \\ 0 & 1/3 \end{bmatrix}
     \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
     \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}
   = \begin{bmatrix} 1/2 & 1 \\ 1 & 4/3 \end{bmatrix}
     \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}
   = \begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix} = A^T.
   $$

<p>So $A$ and $A^T$ are indeed similar!</p>

</details>

</div>

---

## Summary

- Square matrices $A$ and $B$ are **similar** ($B \sim A$) if $B = M^{-1} A M$ for some invertible matrix $M$—meaning they represent the **same linear transformation in different bases**.
- **Invariants under similarity:** characteristic polynomial, eigenvalues (and multiplicities), determinant, trace, rank, nullity, and invertibility.
- **What changes:** matrix entries, coordinates of the column/row/null spaces, and **eigenvectors** (which transform via $\mathbf{y} = M^{-1}\mathbf{x}$).
- Matching trace, determinant, and eigenvalues does *not* guarantee similarity (e.g., $I$ vs. $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$).
- **Diagonalization** $A = S\Lambda S^{-1}$ is finding a diagonal matrix similar to $A$; when $A$ is defective, **Jordan form** is the closest almost-diagonal representative.

---

## What comes next?

Similarity and diagonalization are extraordinary—when they work.

But diagonalization comes with strict conditions: the matrix $A$ must be **square**, and it must have $n$ **linearly independent eigenvectors**. And even when it does, the eigenvector basis $S$ is usually tilted and messy (only symmetric matrices guarantee orthogonal eigenvectors!).

What if we allow **two** different orthogonal bases—one for the input space and one for the output space?

Then **every single matrix in existence**—rectangular, singular, defective, any shape at all—has a dazzlingly clean diagonalization. That is **Lesson 38: Singular Value Decomposition (SVD)**, the crown jewel of linear algebra.
