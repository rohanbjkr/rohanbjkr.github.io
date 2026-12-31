---
layout: linear-algebra-lesson
title: "Eigenvalues and Eigenvectors"
lesson_number: 29
module: "Module 7 · Eigenvalues & Eigenvectors"
description: "Directions that a matrix does not rotate."
permalink: /linear-algebra/eigenvalues/
---

## What stays on its own line?

In Module 6, we studied **determinants**. A determinant boiled an entire square matrix $A$ down to a single number that measures how $A$ scales area or volume—and tells us whether $A$ collapses space to a lower dimension ($\det(A) = 0$).

That tells us how much space stretches overall. Now we ask a sharper, more revealing question:

> When a matrix $A$ transforms space, **which directions refuse to turn?**

When you multiply most vectors $\mathbf{x}$ by a matrix $A$, the output $A\mathbf{x}$ points in a brand-new direction. The vector gets rotated, tilted, and stretched all at once.

Almost every vector changes direction.

But for most matrices, a few special nonzero vectors do something remarkably simple: they stay on the **exact same line** through the origin. The matrix only stretches, shrinks, or flips them along their own line.

Those special directions are **eigenvectors**, and the scaling factors are **eigenvalues**.

---

## 1. The geometric intuition

Think of a matrix $A$ as a machine that moves every arrow in $\mathbb{R}^2$ (or $\mathbb{R}^n$) to a new arrow $A\mathbf{x}$.

Take a concrete vector $\mathbf{x} \neq \mathbf{0}$. Draw the infinite line passing through the origin and $\mathbf{x}$. Now apply $A$ to $\mathbf{x}$:

- For a **typical vector**, $A\mathbf{x}$ jumps off that line.
- For an **eigenvector**, $A\mathbf{x}$ lands right back on that same line.

It might be stretched longer ($\lambda > 1$), shrunk shorter ($0 < \lambda < 1$), squashed all the way to the origin ($\lambda = 0$), or flipped to point backward along the same line ($\lambda < 0$). Regardless, its direction line never changes.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>A nonzero vector $\mathbf{x}$ is an <strong>eigenvector</strong> of a square matrix $A$ if $A\mathbf{x}$ is just a scalar multiple of $\mathbf{x}$:</p>

$$
A\mathbf{x} = \lambda \mathbf{x}.
$$

<p>The scalar $\lambda$ (pronounced <em>lambda</em>) is the corresponding <strong>eigenvalue</strong>. It tells you how much $A$ stretches, shrinks, or flips $\mathbf{x}$.</p>

</div>

Two quick rules are worth locking in immediately:

1. **The zero vector is never an eigenvector.** Because $A\mathbf{0} = \lambda \mathbf{0}$ is true for *every* number $\lambda$, calling $\mathbf{0}$ an eigenvector would tell us nothing about a direction.
2. **An eigenvalue *can* be zero.** Saying $\lambda = 0$ means $A\mathbf{x} = \mathbf{0}$ for some nonzero $\mathbf{x}$. That means $\mathbf{x}$ is in the **nullspace** of $A$! So:

   $$
   \lambda = 0 \text{ is an eigenvalue} \iff A \text{ is singular (not invertible)}.
   $$

---

## 2. Intuition before algebra: projections and reflections

Before we write a single formula to solve for eigenvalues, notice that you can often *spot* them just by picturing what a matrix does geometrically.

<div class="example">

<div class="example-title">
Example — Projection onto a line
</div>

<p>Consider projection onto the $x$-axis in $\mathbb{R}^2$:</p>

$$
P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}.
$$

<p>Which vectors stay on their own line when you project them onto the $x$-axis?</p>

<ul>
  <li>Any vector <strong>already on the $x$-axis</strong>, like $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, does not move at all:</li>
</ul>

  $$
  P\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} = 1\begin{bmatrix} 1 \\ 0 \end{bmatrix}.
  $$

<p>So $\lambda_1 = 1$ with eigenvector $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$.</p>

<ul>
  <li>Any vector <strong>perpendicular to the $x$-axis</strong>, like $\mathbf{x}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, is crushed to $\mathbf{0}$:</li>
</ul>

  $$
  P\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} = 0\begin{bmatrix} 0 \\ 1 \end{bmatrix}.
  $$

<p>So $\lambda_2 = 0$ with eigenvector $\mathbf{x}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.</p>

<p>The exact same geometry works for projection onto <em>any</em> line—for instance, projection onto $y = x$:</p>

$$
P = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}.
$$

<p>Vectors along $y = x$ stay put ($\lambda_1 = 1$, $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$), and vectors perpendicular to $y = x$ collapse to zero ($\lambda_2 = 0$, $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$). Every projection matrix only ever has eigenvalues <strong>$1$ and $0$</strong>!</p>

</div>

Now try a reflection.

<div class="example">

<div class="example-title">
Example — Reflection across the line $y = x$
</div>

<p>The matrix</p>

$$
R = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
$$

<p>swaps coordinates, reflecting every vector across the diagonal line $y = x$.</p>

<ul>
  <li>Any vector <strong>on the mirror line</strong> $y = x$, such as $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$, stays fixed:</li>
</ul>

  $$
  R\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \end{bmatrix} = 1\begin{bmatrix} 1 \\ 1 \end{bmatrix} \quad (\lambda_1 = 1).
  $$

<ul>
  <li>Any vector <strong>perpendicular to the mirror line</strong>, such as $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$, flips straight backward:</li>
</ul>

  $$
  R\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix} = -1\begin{bmatrix} 1 \\ -1 \end{bmatrix} \quad (\lambda_2 = -1).
  $$

<p>So reflections across a line in $\mathbb{R}^2$ have eigenvalues <strong>$1$ and $-1$</strong>—geometry hands us the answer instantly.</p>

</div>

Notice one more thing: if $\mathbf{x}$ is an eigenvector with eigenvalue $\lambda$, then $3\mathbf{x}$ or $-5\mathbf{x}$ is also an eigenvector with the exact same eigenvalue $\lambda$, because

$$
A(c\mathbf{x}) = c(A\mathbf{x}) = c(\lambda\mathbf{x}) = \lambda(c\mathbf{x}) \qquad (c \neq 0).
$$

Eigenvectors live as entire lines (or subspaces, called **eigenspaces**) through the origin. When we list "an eigenvector," we simply pick a clean, convenient representative on that line.

---

## 3. Turning the geometry into algebra

For a general matrix like $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, we cannot just guess the special directions by eye. We need a systematic method—and this is where Module 6 (Determinants) pays off.

Start with the eigenvalue equation:

$$
A\mathbf{x} = \lambda \mathbf{x}.
$$

We want both unknowns ($\lambda$ and $\mathbf{x}$) on the same side. To subtract $\lambda\mathbf{x}$ from $A\mathbf{x}$, write $\lambda\mathbf{x} = \lambda I\mathbf{x}$ (where $I$ is the $n \times n$ identity matrix):

$$
A\mathbf{x} - \lambda I\mathbf{x} = \mathbf{0} \implies (A - \lambda I)\mathbf{x} = \mathbf{0}.
$$

Look closely at that equation! We want a **nonzero** vector $\mathbf{x}$ in the nullspace of the matrix $A - \lambda I$.

When does a square matrix have a nonzero vector in its nullspace? Precisely when it is **singular**—which, from Module 6, happens if and only if its determinant is zero!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — The Characteristic Equation
</div>

<p>To find the eigenvalues and eigenvectors of an $n \times n$ matrix $A$:</p>

<ol>
  <li><strong>Find the eigenvalues $\lambda$</strong> by solving the <strong>characteristic equation</strong>:</li>
</ol>

   $$
   \det(A - \lambda I) = 0.
   $$

<ol>
  <li><strong>For each eigenvalue $\lambda$</strong>, find the eigenvectors $\mathbf{x}$ by solving the homogeneous system</li>
</ol>

   $$
   (A - \lambda I)\mathbf{x} = \mathbf{0}
   $$

<p>and taking the nonzero vectors in its nullspace.</p>

</div>

The expression $p(\lambda) = \det(A - \lambda I)$ is called the **characteristic polynomial** of $A$. For an $n \times n$ matrix, it is a polynomial of degree $n$, so it has $n$ roots (counting repeats and possibly complex numbers).

---

## 4. A complete worked 2×2 example

Let's walk step by step through a classic matrix with clean integer eigenvalues.

<div class="example">

<div class="example-title">
Example — Finding eigenvalues and eigenvectors of a 2×2 matrix
</div>

<p>Let</p>

$$
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}.
$$

<p><strong>Step 1: Form $A - \lambda I$ and take its determinant.</strong></p>

<p>Subtract $\lambda$ from the diagonal entries:</p>

$$
A - \lambda I = \begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix}.
$$

<p>Now set the determinant to zero:</p>

<div class="math-scroll">

$$
\det(A - \lambda I) = (4 - \lambda)(3 - \lambda) - (1)(2) = 12 - 7\lambda + \lambda^2 - 2 = \lambda^2 - 7\lambda + 10 = 0.
$$

</div>

<p>Factor the quadratic:</p>

$$
(\lambda - 5)(\lambda - 2) = 0.
$$

<p>So the eigenvalues are</p>

$$
\lambda_1 = 5 \qquad \text{and} \qquad \lambda_2 = 2.
$$

<p><strong>Step 2: Find the eigenvector for $\lambda_1 = 5$.</strong></p>

<p>Substitute $\lambda = 5$ into $A - \lambda I$:</p>

$$
A - 5I = \begin{bmatrix} 4 - 5 & 1 \\ 2 & 3 - 5 \end{bmatrix} = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}.
$$

<p>Notice the rows are multiples of each other—that <strong>must</strong> happen if our eigenvalue is right, because $A - 5I$ must be singular! Solving $-x_1 + x_2 = 0$ gives $x_1 = x_2$. Choosing $x_1 = 1$:</p>

$$
\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}.
$$

<p>Quick check:</p>

$$
A\mathbf{x}_1 = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix} = 5\begin{bmatrix} 1 \\ 1 \end{bmatrix}. \quad \checkmark
$$

<p><strong>Step 3: Find the eigenvector for $\lambda_2 = 2$.</strong></p>

<p>Substitute $\lambda = 2$ into $A - \lambda I$:</p>

$$
A - 2I = \begin{bmatrix} 4 - 2 & 1 \\ 2 & 3 - 2 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}.
$$

<p>Again, the matrix is singular! Solving $2x_1 + x_2 = 0$ gives $x_2 = -2x_1$. Choosing $x_1 = 1$:</p>

$$
\mathbf{x}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}.
$$

<p>Quick check:</p>

$$
A\mathbf{x}_2 = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2 \\ -4 \end{bmatrix} = 2\begin{bmatrix} 1 \\ -2 \end{bmatrix}. \quad \checkmark
$$

</div>

What a satisfying picture! The matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ looks messy at first glance, yet along the line through $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ it simply stretches by $5$, and along the line through $\begin{bmatrix} 1 \\ -2 \end{bmatrix}$ it simply stretches by $2$.

And for a **triangular** (or diagonal) matrix, there is even less work: if $A$ is upper or lower triangular, $A - \lambda I$ is also triangular, so its determinant is just the product of its diagonal entries. **The eigenvalues of any triangular matrix sit right on its main diagonal.**

---

## 5. Two magical sanity checks: trace and determinant

Notice something curious in our example $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$:

- The diagonal entries add up to $4 + 3 = 7$. The eigenvalues add up to $5 + 2 = 7$!
- The determinant is $4 \cdot 3 - 1 \cdot 2 = 10$. The eigenvalues multiply to $5 \cdot 2 = 10$!

That is no coincidence.

Define the **trace** of a square matrix $A$, written $\operatorname{tr}(A)$, as the sum of its main diagonal entries:

$$
\operatorname{tr}(A) = a_{11} + a_{22} + \cdots + a_{nn}.
$$

For *every* $n \times n$ matrix (counting repeated and complex eigenvalues):

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Trace and Determinant Formulas
</div>

$$
\lambda_1 + \lambda_2 + \cdots + \lambda_n = \operatorname{tr}(A) = a_{11} + a_{22} + \cdots + a_{nn}
$$

$$
\lambda_1 \lambda_2 \cdots \lambda_n = \det(A).
$$

</div>

For any $2 \times 2$ matrix $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, this lets you write the characteristic polynomial in one second:

$$
\lambda^2 - \operatorname{tr}(A)\lambda + \det(A) = 0.
$$

Why is this true? For a $2 \times 2$ matrix, expanding $(a - \lambda)(d - \lambda) - bc$ gives $\lambda^2 - (a + d)\lambda + (ad - bc)$. Comparing that with $(\lambda - \lambda_1)(\lambda - \lambda_2) = \lambda^2 - (\lambda_1 + \lambda_2)\lambda + \lambda_1\lambda_2$ forces $\lambda_1 + \lambda_2 = a + d$ and $\lambda_1\lambda_2 = ad - bc$. (The same comparison of coefficients holds for all $n \times n$ matrices!)

Always use trace and determinant to check your eigenvalues after solving—it catches sign mistakes immediately!

Check our earlier geometric examples:

- Projection $P = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$: $\operatorname{tr}(P) = 1 = 1 + 0$, $\det(P) = 0 = 1 \cdot 0$. $\checkmark$
- Reflection $R = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$: $\operatorname{tr}(R) = 0 = 1 + (-1)$, $\det(R) = -1 = 1 \cdot (-1)$. $\checkmark$

---

## 6. Two surprises to watch out for

Real $2 \times 2$ matrices always have two eigenvalues—if you allow **complex numbers** and **repeats**. Both cases reveal important geometry.

### Surprise 1: Complex eigenvalues (rotations)

Consider a $90^\circ$ counterclockwise rotation in $\mathbb{R}^2$:

$$
Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}.
$$

Picture it geometrically: every nonzero vector in the plane turns by $90^\circ$. Can *any* real arrow stay on its own line?

**No!** Not a single one.

Let's see how the algebra reflects that geometric fact. Here $\operatorname{tr}(Q) = 0$ and $\det(Q) = 1$, so the characteristic equation is:

$$
\lambda^2 + 1 = 0 \implies \lambda_1 = i, \qquad \lambda_2 = -i.
$$

No real roots exist! Complex eigenvalues always appear in conjugate pairs ($a + bi$ and $a - bi$) for real matrices, and they are the unmistakable algebraic fingerprint of **rotation** inside a matrix.

(If we allow complex vectors, $Q$ does have eigenvectors $\begin{bmatrix} 1 \\ -i \end{bmatrix}$ for $\lambda = i$ and $\begin{bmatrix} 1 \\ i \end{bmatrix}$ for $\lambda = -i$, which we will use sparingly later—for now, notice the trace/det check still holds: $i + (-i) = 0$ and $i(-i) = 1$!)

### Surprise 2: Repeated eigenvalues and missing eigenvectors (shears)

Now consider the **shear** matrix:

$$
A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}.
$$

Since $A$ is upper triangular, its eigenvalues are on the diagonal:

$$
\det(A - \lambda I) = (1 - \lambda)^2 = 0 \implies \lambda_1 = 1, \quad \lambda_2 = 1.
$$

The eigenvalue $\lambda = 1$ is repeated twice. Now let's look for eigenvectors by solving $(A - I)\mathbf{x} = \mathbf{0}$:

$$
A - I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} \implies x_2 = 0.
$$

The nullspace is only **one-dimensional**, spanned by $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Every other vector in the plane is pushed sideways by the shear and leaves its line.

So a $2 \times 2$ matrix can have *two* eigenvalues (counting the repeat) yet only **one** independent eigenvector direction! Keep that shear matrix in mind—it will play a starring role in the very next lesson on diagonalization.

---

## 7. Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — A triangular matrix
</div>

<p>Find all eigenvalues and corresponding eigenvectors of</p>

$$
A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}.
$$

<p>Verify with trace and determinant.</p>

<details>

<summary>Show solution</summary>

<p>Since $A$ is upper triangular, its eigenvalues sit on the diagonal:</p>

$$
\lambda_1 = 3 \qquad \text{and} \qquad \lambda_2 = 2.
$$

<p>Check: $\lambda_1 + \lambda_2 = 5 = 3 + 2 = \operatorname{tr}(A)$, and $\lambda_1\lambda_2 = 6 = 3 \cdot 2 - 1 \cdot 0 = \det(A)$. $\checkmark$</p>

<p>For $\lambda_1 = 3$:</p>

$$
A - 3I = \begin{bmatrix} 0 & 1 \\ 0 & -1 \end{bmatrix} \implies x_2 = 0 \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

<p>For $\lambda_2 = 2$:</p>

$$
A - 2I = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix} \implies x_1 + x_2 = 0 \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Check: $A\mathbf{x}_1 = \begin{bmatrix} 3 \\ 0 \end{bmatrix} = 3\mathbf{x}_1$ and $A\mathbf{x}_2 = \begin{bmatrix} 2 \\ -2 \end{bmatrix} = 2\mathbf{x}_2$. $\checkmark$</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Full 2×2 calculation
</div>

<p>Find the eigenvalues and eigenvectors of</p>

$$
B = \begin{bmatrix} 5 & 4 \\ 1 & 2 \end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>We have $\operatorname{tr}(B) = 5 + 2 = 7$ and $\det(B) = 5(2) - 4(1) = 6$. The characteristic equation is:</p>

$$
\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1) = 0,
$$

<p>so $\lambda_1 = 6$ and $\lambda_2 = 1$.</p>

<p>For $\lambda_1 = 6$:</p>

$$
B - 6I = \begin{bmatrix} -1 & 4 \\ 1 & -4 \end{bmatrix} \implies x_1 = 4x_2 \implies \mathbf{x}_1 = \begin{bmatrix} 4 \\ 1 \end{bmatrix}.
$$

<p>For $\lambda_2 = 1$:</p>

$$
B - I = \begin{bmatrix} 4 & 4 \\ 1 & 1 \end{bmatrix} \implies x_1 + x_2 = 0 \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Check: $B\begin{bmatrix} 4 \\ 1 \end{bmatrix} = \begin{bmatrix} 24 \\ 6 \end{bmatrix} = 6\begin{bmatrix} 4 \\ 1 \end{bmatrix}$ and $B\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 1\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. $\checkmark$</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Detective work with trace and determinant
</div>

<p>A $3 \times 3$ matrix $M$ has $\operatorname{tr}(M) = 9$, $\det(M) = 24$, and one known eigenvalue $\lambda_1 = 2$. Find the other two eigenvalues, and state whether $M$ is invertible.</p>

<details>

<summary>Show solution</summary>

<p>Let the other two eigenvalues be $\lambda_2$ and $\lambda_3$. By the trace and determinant formulas:</p>

$$
\lambda_1 + \lambda_2 + \lambda_3 = 9 \implies 2 + \lambda_2 + \lambda_3 = 9 \implies \lambda_2 + \lambda_3 = 7,
$$

$$
\lambda_1 \lambda_2 \lambda_3 = 24 \implies 2\lambda_2 \lambda_3 = 24 \implies \lambda_2 \lambda_3 = 12.
$$

<p>So $\lambda_2$ and $\lambda_3$ are the roots of $\lambda^2 - 7\lambda + 12 = (\lambda - 3)(\lambda - 4) = 0$.</p>

<p>The remaining eigenvalues are $\lambda_2 = 3$ and $\lambda_3 = 4$. Since none of the eigenvalues is $0$ (equivalently, $\det(M) = 24 \neq 0$), the matrix $M$ is <strong>invertible</strong>.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Geometry without expanding the quadratic
</div>

<p>The matrix</p>

$$
P = \frac{1}{5}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}
$$

<p>projects every vector in $\mathbb{R}^2$ onto the line $y = 2x$. Using geometry (and checking by multiplication), find both eigenvalues and eigenvectors of $P$.</p>

<details>

<summary>Show solution</summary>

<p>Any vector on the line $y = 2x$ is unchanged by projection, so $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ is an eigenvector with $\lambda_1 = 1$.</p>

<p>Any vector perpendicular to the line $y = 2x$ is projected to $\mathbf{0}$, so $\mathbf{x}_2 = \begin{bmatrix} 2 \\ -1 \end{bmatrix}$ (check dot product: $1(2) + 2(-1) = 0$) is an eigenvector with $\lambda_2 = 0$.</p>

<p>Verify by multiplication:</p>

$$
P\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 5 \\ 10 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} = 1\begin{bmatrix} 1 \\ 2 \end{bmatrix}, \qquad
P\begin{bmatrix} 2 \\ -1 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 0 \\ 0 \end{bmatrix} = \mathbf{0} = 0\begin{bmatrix} 2 \\ -1 \end{bmatrix}.
$$

<p>And check trace/det: $\operatorname{tr}(P) = \frac{1}{5} + \frac{4}{5} = 1 = 1 + 0$, and $\det(P) = \frac{1}{25}(4 - 4) = 0 = 1 \cdot 0$. $\checkmark$</p>

</details>

</div>

---

## Summary

- An **eigenvector** $\mathbf{x} \neq \mathbf{0}$ stays on its own line under $A$: $A\mathbf{x} = \lambda\mathbf{x}$, where $\lambda$ is its **eigenvalue**.
- Rewriting as $(A - \lambda I)\mathbf{x} = \mathbf{0}$ turns the problem into a nullspace question: $\lambda$ is an eigenvalue exactly when $\det(A - \lambda I) = 0$.
- Geometric matrices often reveal their eigenpairs instantly: projections have eigenvalues $1$ and $0$; reflections across a line have eigenvalues $1$ and $-1$.
- **Trace and determinant checks:** $\sum \lambda_i = \operatorname{tr}(A)$ and $\prod \lambda_i = \det(A)$. In particular, $\lambda = 0$ is an eigenvalue if and only if $A$ is singular.
- Two classic twists: **rotations** produce complex eigenvalues (no real invariant lines), and **shears** produce repeated eigenvalues that can have fewer independent eigenvectors than expected.

---

## What comes next?

Once we find a matrix's special directions, a natural idea follows: **what happens if we switch our point of view to the eigenvector basis?**

In that coordinate system, a complicated matrix becomes breathtakingly simple—it turns into a **diagonal matrix** whose entries are just the eigenvalues.

That factorization, $A = S\Lambda S^{-1}$, is **diagonalization**, and it is the subject of Lesson 30.
