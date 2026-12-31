---
layout: linear-algebra-lesson
title: "Matrices of Linear Transformations"
lesson_number: 35
module: "Module 8 · Linear Transformations"
description: "Representing transformations using matrices."
permalink: /linear-algebra/matrices-of-transformations/
---

## One secret unlocks every input

In Lesson 34, we saw that a linear transformation $T : V \to W$ preserves every linear combination:

<div class="math-scroll">

$$
T(c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_n\mathbf{v}_n)
= c_1 T(\mathbf{v}_1) + c_2 T(\mathbf{v}_2) + \cdots + c_n T(\mathbf{v}_n).
$$

</div>

Think about what this means if $\mathcal{B} = \{\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_n\}$ is a **basis** of $V$.

Every single vector $\mathbf{v} \in V$ can be written uniquely as a linear combination of the basis vectors:

$$
\mathbf{v} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_n\mathbf{v}_n.
$$

Apply $T$, and linearity takes over:

$$
T(\mathbf{v}) = c_1 T(\mathbf{v}_1) + c_2 T(\mathbf{v}_2) + \cdots + c_n T(\mathbf{v}_n).
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — A Basis Determines the Entire Transformation
</div>

<p>A linear transformation $T : V \to W$ is <strong>completely determined</strong> by where it sends the vectors of a basis of $V$.</p>

<p>If you tell me $T(\mathbf{v}_1), T(\mathbf{v}_2), \ldots, T(\mathbf{v}_n)$, I can compute $T(\mathbf{v})$ for <em>every</em> vector $\mathbf{v} \in V$—and I can package all of those outputs into the columns of a single matrix.</p>

</div>

This is why matrices are so ubiquitous. Even an abstract transformation like differentiating a polynomial becomes an ordinary matrix once we pick a basis!

---

## 1. The standard matrix in $\mathbb{R}^n$

Start with the most familiar setting: a linear transformation $T : \mathbb{R}^n \to \mathbb{R}^m$ using the standard basis

$$
\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{bmatrix},
\qquad
\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \\ \vdots \\ 0 \end{bmatrix},
\qquad \ldots, \qquad
\mathbf{e}_n = \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 1 \end{bmatrix}.
$$

Any input vector $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}$ splits as $\mathbf{x} = x_1 \mathbf{e}_1 + x_2 \mathbf{e}_2 + \cdots + x_n \mathbf{e}_n$. Applying $T$ gives:

$$
T(\mathbf{x}) = x_1 T(\mathbf{e}_1) + x_2 T(\mathbf{e}_2) + \cdots + x_n T(\mathbf{e}_n).
$$

Remember the **column picture** of matrix multiplication from Module 1: a matrix times $\mathbf{x}$ is literally a linear combination of its columns, weighted by the entries of $\mathbf{x}$!

So if we build the $m \times n$ matrix $A$ whose columns are $T(\mathbf{e}_1), T(\mathbf{e}_2), \ldots, T(\mathbf{e}_n)$,

<div class="math-scroll">

$$
A = \begin{bmatrix}
| & | & & | \\
T(\mathbf{e}_1) & T(\mathbf{e}_2) & \cdots & T(\mathbf{e}_n) \\
| & | & & |
\end{bmatrix},
$$

</div>

then

$$
T(\mathbf{x}) = A\mathbf{x} \qquad \text{for every } \mathbf{x} \in \mathbb{R}^n.
$$

> **Column $j$ of $A$ is where the transformation sends the $j$-th standard basis vector $\mathbf{e}_j$.**

Let us use this single recipe to construct the standard matrices for every geometric transformation from Lesson 34!

---

## 2. Building the classic 2D transformation matrices

To find the $2 \times 2$ matrix for any linear transformation in $\mathbb{R}^2$, you only have to answer two visual questions:

1. **Where does $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ land?** → That is column 1.
2. **Where does $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ land?** → That is column 2.

### Rotation counterclockwise by $\theta$

- The unit vector $\mathbf{e}_1$ along the positive $x$-axis rotates to $(\cos\theta, \sin\theta)$.
- The unit vector $\mathbf{e}_2$ along the positive $y$-axis rotates to $(-\sin\theta, \cos\theta)$.

Put those two vectors in the columns:

$$
R_\theta = \begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}.
$$

For a $90^\circ$ counterclockwise rotation ($\theta = \pi/2$), $\cos\theta = 0$ and $\sin\theta = 1$, giving

$$
R_{90^\circ} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}.
$$

### Reflection across the $x$-axis

- $\mathbf{e}_1 = (1, 0)$ lies on the mirror, so it stays at $(1, 0)$.
- $\mathbf{e}_2 = (0, 1)$ flips to $(0, -1)$.

$$
F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}.
$$

### Reflection across the line $y = x$

- Reflecting across $y = x$ swaps the $x$- and $y$-coordinates.
- $\mathbf{e}_1 = (1, 0) \mapsto (0, 1)$, and $\mathbf{e}_2 = (0, 1) \mapsto (1, 0)$.

$$
F_{y=x} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.
$$

### Horizontal shear by factor $k$

- $\mathbf{e}_1 = (1, 0)$ has $y = 0$, so it stays at $(1, 0)$.
- $\mathbf{e}_2 = (0, 1)$ has $y = 1$, so it slides sideways to $(k, 1)$.

$$
S_k = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}.
$$

### Orthogonal projection onto the $x$-axis

- $\mathbf{e}_1 = (1, 0)$ is already on the $x$-axis, so it stays at $(1, 0)$.
- $\mathbf{e}_2 = (0, 1)$ drops straight down to $(0, 0)$.

$$
P_x = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}.
$$

And more generally, to project orthogonally onto *any* line through the origin with unit direction vector $\mathbf{u} = \begin{bmatrix} u_1 \\ u_2 \end{bmatrix}$, recall from Module 5 that $P(\mathbf{x}) = (\mathbf{u}^T\mathbf{x})\mathbf{u} = (\mathbf{u}\mathbf{u}^T)\mathbf{x}$, so

$$
P = \mathbf{u}\mathbf{u}^T = \begin{bmatrix} u_1^2 & u_1 u_2 \\ u_1 u_2 & u_2^2 \end{bmatrix}.
$$

### Scaling

Scaling horizontally by $a$ and vertically by $b$ sends $\mathbf{e}_1 \mapsto (a, 0)$ and $\mathbf{e}_2 \mapsto (0, b)$:

$$
D = \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}.
$$

Notice how every single one of these matrices came straight from drawing two arrows and reading off where they land!

---

## 3. Matrix representation for arbitrary bases

Now suppose $T : V \to W$ is a linear transformation between *any* two finite-dimensional vector spaces, with:

- an ordered **input basis** $\mathcal{B} = \{\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_n\}$ of $V$ ($\dim V = n$), and
- an ordered **output basis** $\mathcal{C} = \{\mathbf{w}_1, \mathbf{w}_2, \ldots, \mathbf{w}_m\}$ of $W$ ($\dim W = m$).

How do we turn a vector into a column of numbers? By recording its **coordinates** in the chosen basis!

If $\mathbf{v} = c_1\mathbf{v}_1 + \cdots + c_n\mathbf{v}_n$, we write its coordinate vector in $\mathcal{B}$ as

$$
[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} c_1 \\ \vdots \\ c_n \end{bmatrix} \in \mathbb{R}^n.
$$

Similarly, every vector in $W$ has a coordinate vector $[\mathbf{w}]_{\mathcal{C}} \in \mathbb{R}^m$.

Now build the $m \times n$ matrix $[T]_{\mathcal{C} \leftarrow \mathcal{B}}$ by doing the exact same thing we did before, just expressed in the output basis $\mathcal{C}$:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Matrix of $T$ Relative to Bases $\mathcal{B}$ and $\mathcal{C}$
</div>

<p>For each input basis vector $\mathbf{v}_j \in \mathcal{B}$, apply $T$ and write the result $T(\mathbf{v}_j)$ as a coordinate vector in the output basis $\mathcal{C}$. Place that coordinate vector in <strong>column $j$</strong>:</p>

<div class="math-scroll">

$$
[T]_{\mathcal{C} \leftarrow \mathcal{B}}
=
\begin{bmatrix}
| & | & & | \\
[T(\mathbf{v}_1)]_{\mathcal{C}} & [T(\mathbf{v}_2)]_{\mathcal{C}} & \cdots & [T(\mathbf{v}_n)]_{\mathcal{C}} \\
| & | & & |
\end{bmatrix}.
$$

</div>

<p>Then for every vector $\mathbf{v} \in V$, matrix multiplication computes $T$:</p>

$$
[T(\mathbf{v})]_{\mathcal{C}} = [T]_{\mathcal{C} \leftarrow \mathcal{B}}\, [\mathbf{v}]_{\mathcal{B}}.
$$

</div>

When $V = W$ and we use the same basis $\mathcal{B}$ for both input and output, we shorten the notation to $[T]_{\mathcal{B}}$.

Notice the dimensions match automatically: $m$ rows (for the $m$ vectors in $\mathcal{C}$) and $n$ columns (for the $n$ vectors in $\mathcal{B}$).

<div class="example">

<div class="example-title">
Example — A transformation in a non-standard basis of $\mathbb{R}^2$
</div>

<p>Let $T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 2x + y \\ x + 2y \end{bmatrix}$, and choose the basis $\mathcal{B} = \left\{\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\; \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}\right\}$.</p>

<p>Apply $T$ to each basis vector, then express the result in terms of $\mathbf{v}_1$ and $\mathbf{v}_2$:</p>

<ul>
  <li>$T(\mathbf{v}_1) = T\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\mathbf{v}_1 + 0\mathbf{v}_2 \implies [T(\mathbf{v}_1)]_{\mathcal{B}} = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$.</li>
  <li>$T(\mathbf{v}_2) = T\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix} = 0\mathbf{v}_1 + 1\mathbf{v}_2 \implies [T(\mathbf{v}_2)]_{\mathcal{B}} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.</li>
</ul>

<p>So the matrix of $T$ in basis $\mathcal{B}$ is</p>

$$
[T]_{\mathcal{B}} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}.
$$

<p>In the right basis, a coupled matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ suddenly became <strong>diagonal</strong>! (Of course—$\mathbf{v}_1$ and $\mathbf{v}_2$ are the eigenvectors of $A$! In the next two lessons, we will make this connection crystal clear.)</p>

</div>

---

## 4. Worked example: differentiation as a matrix!

Let us turn the derivative operator from calculus into an honest-to-goodness matrix.

### Part A: $D : P_2 \to P_1$

Consider $D(p) = p'(x)$ mapping polynomials of degree at most $2$ into polynomials of degree at most $1$. Pick the standard monomial bases:

- Input basis of $P_2$: $\mathcal{B} = \{1,\; x,\; x^2\}$ (dimension $3$)
- Output basis of $P_1$: $\mathcal{C} = \{1,\; x\}$ (dimension $2$)

So the matrix $[D]_{\mathcal{C}\leftarrow\mathcal{B}}$ will be **$2 \times 3$**.

Apply $D$ to each input basis vector and write the answer in the output basis $\{1, x\}$:

1. $D(1) = 0 = 0(1) + 0(x) \implies \text{column } 1 = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$
2. $D(x) = 1 = 1(1) + 0(x) \implies \text{column } 2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$
3. $D(x^2) = 2x = 0(1) + 2(x) \implies \text{column } 3 = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$

Assemble the columns:

$$
[D]_{\mathcal{C}\leftarrow\mathcal{B}}
=
\begin{bmatrix}
0 & 1 & 0 \\
0 & 0 & 2
\end{bmatrix}.
$$

**Watch it differentiate a polynomial by matrix multiplication!** Take $p(x) = 3 + 5x - 2x^2$. Its coordinate vector in $\mathcal{B}$ is $[p]_{\mathcal{B}} = \begin{bmatrix} 3 \\ 5 \\ -2 \end{bmatrix}$. Multiply:

$$
\begin{bmatrix}
0 & 1 & 0 \\
0 & 0 & 2
\end{bmatrix}
\begin{bmatrix} 3 \\ 5 \\ -2 \end{bmatrix}
=
\begin{bmatrix} 5 \\ -4 \end{bmatrix}.
$$

Decode $\begin{bmatrix} 5 \\ -4 \end{bmatrix}$ in the basis $\mathcal{C} = \{1, x\}$: that is $5 - 4x$. And indeed, $\frac{d}{dx}(3 + 5x - 2x^2) = 5 - 4x$!

### Part B: $D : P_3 \to P_2$

With input basis $\mathcal{B}_3 = \{1, x, x^2, x^3\}$ and output basis $\mathcal{C}_2 = \{1, x, x^2\}$, we simply add one more column for $D(x^3) = 3x^2$:

$$
[D]_{\mathcal{C}_2 \leftarrow \mathcal{B}_3}
=
\begin{bmatrix}
0 & 1 & 0 & 0 \\
0 & 0 & 2 & 0 \\
0 & 0 & 0 & 3
\end{bmatrix}.
$$

Check it on $q(x) = 1 + 4x - 3x^2 + 2x^3$:

$$
\begin{bmatrix}
0 & 1 & 0 & 0 \\
0 & 0 & 2 & 0 \\
0 & 0 & 0 & 3
\end{bmatrix}
\begin{bmatrix} 1 \\ 4 \\ -3 \\ 2 \end{bmatrix}
=
\begin{bmatrix} 4 \\ -6 \\ 6 \end{bmatrix}
\longleftrightarrow 4 - 6x + 6x^2 = q'(x).
$$

Bonus observation: the **nullspace** of this matrix is spanned by $\begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}$—the constant polynomials! And the **column space** is all of $\mathbb{R}^3$, matching $\operatorname{range}(D) = P_2$.

---

## 5. Composition of transformations = matrix multiplication

Suppose $T : \mathbb{R}^n \to \mathbb{R}^p$ has matrix $A$ ($p \times n$) and $S : \mathbb{R}^p \to \mathbb{R}^m$ has matrix $B$ ($m \times p$).

What happens if we do $T$ **first**, and then apply $S$ to the result?

$$
(S \circ T)(\mathbf{x}) = S\big(T(\mathbf{x})\big) = S(A\mathbf{x}) = B(A\mathbf{x}) = (BA)\mathbf{x}.
$$

This is the deep reason matrix multiplication is defined the way it is! Matrix multiplication is **composition of linear transformations**.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Read Right to Left, and Order Matters!
</div>

<p>To apply <strong>$T$ first, then $S$</strong>, multiply <strong>$B$ on the left of $A$</strong>:</p>

$$
[S \circ T] = BA.
$$

<p>Because doing two geometric actions in the opposite order usually gives a different final picture, $BA$ is usually <strong>not</strong> equal to $AB$.</p>

</div>

<div class="example">

<div class="example-title">
Example — Rotate then reflect vs. reflect then rotate
</div>

<p>Let $R_{90^\circ} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ (counterclockwise rotation by $90^\circ$) and $F_x = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ (reflection across the $x$-axis).</p>

<ol>
  <li><strong>Rotate first, then reflect across the $x$-axis:</strong></li>
</ol>

   $$
   F_x R_{90^\circ}
   = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
     \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
   = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}.
   $$

<p>This sends $(1, 0) \mapsto (0, -1)$ and $(0, 1) \mapsto (-1, 0)$, which is reflection across the line <strong>$y = -x$</strong>.</p>

<ol>
  <li><strong>Reflect across the $x$-axis first, then rotate:</strong></li>
</ol>

   $$
   R_{90^\circ} F_x
   = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
     \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
   = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.
   $$

<p>This sends $(1, 0) \mapsto (0, 1)$ and $(0, 1) \mapsto (1, 0)$, which is reflection across the line <strong>$y = +x$</strong>.</p>

<p>Same two building blocks, opposite order, completely different mirror line!</p>

</div>

The same rule works for general bases: if $\mathcal{B}, \mathcal{C}, \mathcal{D}$ are bases of $U, V, W$, then

$$
[S \circ T]_{\mathcal{D}\leftarrow\mathcal{B}}
= [S]_{\mathcal{D}\leftarrow\mathcal{C}}\,[T]_{\mathcal{C}\leftarrow\mathcal{B}}.
$$

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Build a Projection Matrix
</div>

<p>Find the standard $2 \times 2$ matrix for orthogonal projection onto the line $y = 2x$ in $\mathbb{R}^2$. Verify your matrix on $\begin{bmatrix} 5 \\ 0 \end{bmatrix}$ and on $\begin{bmatrix} 2 \\ -1 \end{bmatrix}$ (which is perpendicular to the line).</p>

<details>

<summary>Show solution</summary>

<p>A direction vector along $y = 2x$ is $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$, which has length $\sqrt{1^2 + 2^2} = \sqrt{5}$. So the unit direction vector is</p>

$$
\mathbf{u} = \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ 2 \end{bmatrix}.
$$

<p>The projection matrix is</p>

$$
P = \mathbf{u}\mathbf{u}^T
= \frac{1}{5}\begin{bmatrix} 1 \\ 2 \end{bmatrix}\begin{bmatrix} 1 & 2 \end{bmatrix}
= \frac{1}{5}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}.
$$

<p>Check:</p>
<ul>
  <li>$P\begin{bmatrix} 5 \\ 0 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 5 \\ 10 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$, which lies on $y = 2x$. (And the error $\begin{bmatrix} 5 \\ 0 \end{bmatrix} - \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 4 \\ -2 \end{bmatrix}$ is perpendicular to $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$!)</li>
  <li>$P\begin{bmatrix} 2 \\ -1 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 2 - 2 \\ 4 - 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$, as expected since $\begin{bmatrix} 2 \\ -1 \end{bmatrix}$ is orthogonal to the line.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Different Input and Output Bases
</div>

<p>Let $T : \mathbb{R}^2 \to \mathbb{R}^2$ be defined by $T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x + 2y \\ 3x \end{bmatrix}$.</p>

<p>Find the matrix $[T]_{\mathcal{C}\leftarrow\mathcal{B}}$ where</p>

$$
\mathcal{B} = \left\{\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix},\; \mathbf{v}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}\right\}
\qquad\text{and}\qquad
\mathcal{C} = \left\{\mathbf{w}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\; \mathbf{w}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}\right\}.
$$

<details>

<summary>Show solution</summary>

<p>Apply $T$ to each vector in $\mathcal{B}$ and write the output in terms of $\mathbf{w}_1, \mathbf{w}_2$:</p>

<ol>
  <li>$T(\mathbf{v}_1) = T\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \end{bmatrix} = 1\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 2\begin{bmatrix} 0 \\ 1 \end{bmatrix} \implies [T(\mathbf{v}_1)]_{\mathcal{C}} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$.</li>
</ol>

<ol>
  <li>$T(\mathbf{v}_2) = T\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 0\begin{bmatrix} 0 \\ 1 \end{bmatrix} \implies [T(\mathbf{v}_2)]_{\mathcal{C}} = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$.</li>
</ol>

<p>Therefore,</p>

$$
[T]_{\mathcal{C}\leftarrow\mathcal{B}} = \begin{bmatrix} 1 & 3 \\ 2 & 0 \end{bmatrix}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Matrix of the Antiderivative Operator
</div>

<p>Define $F : P_1 \to P_2$ by $F(p)(x) = \int_0^x p(t)\,dt$. Find $[F]_{\mathcal{C}\leftarrow\mathcal{B}}$ using the standard bases $\mathcal{B} = \{1, x\}$ and $\mathcal{C} = \{1, x, x^2\}$, and test it on $p(x) = 3 + 4x$.</p>

<details>

<summary>Show solution</summary>

<p>Apply $F$ to each basis vector of $P_1$ and write the result in $\{1, x, x^2\}$:</p>

<ul>
  <li>$F(1) = \int_0^x 1\,dt = x = 0(1) + 1(x) + 0(x^2) \implies \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}$.</li>
  <li>$F(x) = \int_0^x t\,dt = \frac{1}{2}x^2 = 0(1) + 0(x) + \frac{1}{2}(x^2) \implies \begin{bmatrix} 0 \\ 0 \\ 1/2 \end{bmatrix}$.</li>
</ul>

<p>So $[F]_{\mathcal{C}\leftarrow\mathcal{B}}$ is the $3 \times 2$ matrix</p>

$$
[F]_{\mathcal{C}\leftarrow\mathcal{B}} = \begin{bmatrix}
0 & 0 \\
1 & 0 \\
0 & 1/2
\end{bmatrix}.
$$

<p>Test on $p(x) = 3 + 4x$, whose coordinate vector is $\begin{bmatrix} 3 \\ 4 \end{bmatrix}$:</p>

$$
\begin{bmatrix}
0 & 0 \\
1 & 0 \\
0 & 1/2
\end{bmatrix}
\begin{bmatrix} 3 \\ 4 \end{bmatrix}
= \begin{bmatrix} 0 \\ 3 \\ 2 \end{bmatrix}
\longleftrightarrow 3x + 2x^2 = \int_0^x (3 + 4t)\,dt.
$$

<p>Bonus: multiply $[D][F]$ from Section 4! You get $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_2$—the Fundamental Theorem of Calculus as a matrix product!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Composition of Two Rotations
</div>

<p>Show by matrix multiplication that rotating counterclockwise by $\alpha$ and then by $\beta$ produces the rotation matrix for $\alpha + \beta$.</p>

<details>

<summary>Show solution</summary>

<p>Multiply $R_\beta R_\alpha$:</p>

<div class="math-scroll">

$$
\begin{aligned}
R_\beta R_\alpha
&= \begin{bmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{bmatrix}
   \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix} \\
&= \begin{bmatrix}
   \cos\beta\cos\alpha - \sin\beta\sin\alpha & -\cos\beta\sin\alpha - \sin\beta\cos\alpha \\
   \sin\beta\cos\alpha + \cos\beta\sin\alpha & -\sin\beta\sin\alpha + \cos\beta\cos\alpha
   \end{bmatrix} \\
&= \begin{bmatrix}
   \cos(\alpha + \beta) & -\sin(\alpha + \beta) \\
   \sin(\alpha + \beta) & \cos(\alpha + \beta)
   \end{bmatrix}
= R_{\alpha + \beta}.
\end{aligned}
$$

</div>

<p>Unlike general 2D transformations, two rotations in the plane <em>do</em> commute: $R_\beta R_\alpha = R_{\alpha + \beta} = R_\alpha R_\beta$.</p>

</details>

</div>

---

## Summary

- A linear transformation $T : V \to W$ is **completely determined** by its action on a basis of $V$.
- In standard coordinates on $\mathbb{R}^n \to \mathbb{R}^m$, column $j$ of the matrix $A$ is $T(\mathbf{e}_j)$.
- For arbitrary input basis $\mathcal{B}$ and output basis $\mathcal{C}$, column $j$ of $[T]_{\mathcal{C}\leftarrow\mathcal{B}}$ is the coordinate vector $[T(\mathbf{v}_j)]_{\mathcal{C}}$.
- Even calculus operators like differentiation $d/dx : P_n \to P_{n-1}$ become clean, sparse matrices in the monomial basis.
- **Composition of linear transformations is matrix multiplication:** applying $T$ first and $S$ second corresponds to $BA$ (order matters!).

---

## What comes next?

We just saw something tantalizing in Section 3: the very same transformation $T(x, y) = (2x + y, x + 2y)$ had matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ in the standard basis, and the much simpler matrix $\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$ in the basis $\left\{\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ -1 \end{bmatrix}\right\}$.

In **Lesson 36: Change of Basis**, we will learn how to translate vectors and transformation matrices smoothly between *any* two coordinate systems.
