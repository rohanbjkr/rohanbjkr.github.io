---
layout: linear-algebra-lesson
title: "Linear Transformations"
lesson_number: 34
module: "Module 8 · Linear Transformations"
description: "Thinking of matrices as functions between vector spaces."
permalink: /linear-algebra/linear-transformations/
---

## From static grids of numbers to moving machines

In Module 7, we studied eigenvalues, eigenvectors, diagonalization, symmetric matrices, and positive definite matrices. Throughout all of that, a subtle shift happened in how we think about a matrix $A$.

When you first met a matrix back in Module 1, it was a compact way to store a system of linear equations $A\mathbf{x} = \mathbf{b}$. By Module 7, we were asking questions like *"Which directions does $A$ stretch without rotating?"* and *"When does $\mathbf{x}^T A \mathbf{x}$ stay positive for every nonzero input?"*

Those questions treat a matrix as an **action**—a rule that takes a vector in, transforms it, and produces a new vector out.

This module makes that perspective official. Instead of thinking of matrices only as tables of numbers, we think of them as **functions between vector spaces**, called **linear transformations**.

The payoff is huge: once you see the rule behind matrices, you can recognize linear algebra in geometry, calculus, data compression, computer graphics, and far beyond $\mathbb{R}^n$.

---

## 1. Functions between vector spaces

In calculus, a function $f : \mathbb{R} \to \mathbb{R}$ takes a number in and outputs a number:

$$
x \longmapsto f(x).
$$

A **transformation** $T : V \to W$ does the same thing for vector spaces. It takes a vector $\mathbf{v}$ from the input space $V$ (the **domain**) and maps it to a unique vector $T(\mathbf{v})$ in the output space $W$ (the **codomain**):

$$
\mathbf{v} \longmapsto T(\mathbf{v}).
$$

Think of $T$ as a machine. You feed in a vector from $V$, the machine processes it, and a vector from $W$ pops out.

For any $m \times n$ matrix $A$, the rule

$$
T(\mathbf{x}) = A\mathbf{x}
$$

is a transformation from $\mathbb{R}^n$ to $\mathbb{R}^m$.

Not every transformation deserves the word *linear*, though. To be linear, the machine has to respect the two fundamental operations that define a vector space: **addition** and **scalar multiplication**.

---

## 2. The two linearity rules

Imagine a flat coordinate grid drawn on a sheet of rubber. You stretch, rotate, or tilt the sheet—keeping the grid lines straight, parallel, and evenly spaced, with the origin pinned down.

That geometric intuition corresponds to exactly two algebraic rules.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Definition of a Linear Transformation
</div>

<p>A transformation $T : V \to W$ between two vector spaces is <strong>linear</strong> if for all vectors $\mathbf{v}, \mathbf{w} \in V$ and all scalars $c \in \mathbb{R}$:</p>

<ol>
  <li><strong>Additivity:</strong> $T(\mathbf{v} + \mathbf{w}) = T(\mathbf{v}) + T(\mathbf{w})$</li>
  <li><strong>Homogeneity (scaling):</strong> $T(c\mathbf{v}) = c\,T(\mathbf{v})$</li>
</ol>

<p>These two rules can be combined into one compact test:</p>

$$
T(c\mathbf{v} + d\mathbf{w}) = c\,T(\mathbf{v}) + d\,T(\mathbf{w})
$$

<p>for all $\mathbf{v}, \mathbf{w} \in V$ and all scalars $c, d \in \mathbb{R}$.</p>

</div>

In plain language:

> It does not matter whether you **combine vectors first and then transform**, or **transform first and then combine**. You get the exact same result.

And by applying the combined rule repeatedly, a linear transformation preserves **all linear combinations**:

<div class="math-scroll">

$$
T(c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k)
=
c_1 T(\mathbf{v}_1) + c_2 T(\mathbf{v}_2) + \cdots + c_k T(\mathbf{v}_k).
$$

</div>

Notice immediately why every matrix defines a linear transformation. For any $m \times n$ matrix $A$, matrix multiplication obeys

$$
A(\mathbf{v} + \mathbf{w}) = A\mathbf{v} + A\mathbf{w}
\qquad\text{and}\qquad
A(c\mathbf{v}) = c(A\mathbf{v}).
$$

So $T(\mathbf{x}) = A\mathbf{x}$ automatically satisfies both rules!

---

## 3. Immediate geometric consequences

The two linearity rules force every linear transformation to behave in remarkably predictable ways:

1. **The origin stays fixed:** Set $c = 0$ in the scaling rule:

   $$
   T(\mathbf{0}) = T(0\mathbf{v}) = 0\,T(\mathbf{v}) = \mathbf{0}.
   $$

   That gives you a super-fast screening test: if $T(\mathbf{0}) \neq \mathbf{0}$, then $T$ is **not** linear. (Careful: $T(\mathbf{0}) = \mathbf{0}$ is necessary, not sufficient!)

2. **Opposites stay opposites:** Set $c = -1$:

   $$
   T(-\mathbf{v}) = -T(\mathbf{v}).
   $$

3. **Lines stay lines (or collapse to a point):** A line through $\mathbf{p}$ in direction $\mathbf{d}$ is the set of points $\mathbf{p} + t\mathbf{d}$ for $t \in \mathbb{R}$. After applying $T$:

   $$
   T(\mathbf{p} + t\mathbf{d}) = T(\mathbf{p}) + t\,T(\mathbf{d}).
   $$

   If $T(\mathbf{d}) \neq \mathbf{0}$, that is a straight line through $T(\mathbf{p})$ in direction $T(\mathbf{d})$. If $T(\mathbf{d}) = \mathbf{0}$, the entire line collapses to the single point $T(\mathbf{p})$.

4. **Parallel lines stay parallel:** Two parallel lines $\mathbf{p} + t\mathbf{d}$ and $\mathbf{q} + t\mathbf{d}$ share the same direction vector $\mathbf{d}$, so their images share the same direction vector $T(\mathbf{d})$.

5. **Even spacing is preserved:** The midpoint $\frac{1}{2}(\mathbf{v} + \mathbf{w})$ maps to $\frac{1}{2}(T(\mathbf{v}) + T(\mathbf{w}))$, the midpoint of the outputs.

Picture the square grid in $\mathbb{R}^2$ again. Under any linear transformation, the origin stays anchored, straight grid lines stay straight, parallel lines stay parallel, and every grid square turns into an identical parallelogram (or collapses flat onto a line or the origin).

---

## 4. Five fundamental geometric examples in $\mathbb{R}^2$

Most classic 2D geometric operations are linear transformations. Here are five you will meet everywhere in physics, robotics, and computer graphics:

- **Rotation** counterclockwise by an angle $\theta$ about the origin: spinning a rigid sheet of paper around the origin keeps lines straight, parallel, and evenly spaced, and keeps $(0, 0)$ pinned down.

- **Reflection** across a line through the origin (such as the $x$-axis or the line $y = x$):

  $$
  T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x \\ -y \end{bmatrix}
  \qquad\text{(reflection across the $x$-axis)}.
  $$

- **Scaling** along the axes (or uniformly in every direction):

  $$
  T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 2x \\ 3y \end{bmatrix}.
  $$

  Horizontal lengths double and vertical lengths triple, while the origin stays fixed.

- **Shear**, which slides layers sideways in proportion to their height—like pushing the top of a deck of cards to the right:

  $$
  T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x + ky \\ y \end{bmatrix}.
  $$

  Points on the $x$-axis ($y = 0$) stay put, while points higher up shift further right.

- **Orthogonal projection** onto a line through the origin, such as casting a straight-down shadow onto the $x$-axis:

  $$
  T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x \\ 0 \end{bmatrix}.
  $$

  Notice that this transformation *loses information*: the entire $y$-axis collapses to the origin. Even so, it is completely linear.

<div class="example">

<div class="example-title">
Example — Checking that a shear is linear
</div>

<p>Let $T : \mathbb{R}^2 \to \mathbb{R}^2$ be the horizontal shear $T(x, y) = (x + 2y, y)$.</p>

<p>Take any two vectors $\mathbf{v} = \begin{bmatrix} x_1 \\ y_1 \end{bmatrix}$, $\mathbf{w} = \begin{bmatrix} x_2 \\ y_2 \end{bmatrix}$ and scalars $c, d \in \mathbb{R}$. Then:</p>

<div class="math-scroll">

$$
\begin{aligned}
T(c\mathbf{v} + d\mathbf{w})
&= T\begin{bmatrix} cx_1 + dx_2 \\ cy_1 + dy_2 \end{bmatrix} \\
&= \begin{bmatrix} (cx_1 + dx_2) + 2(cy_1 + dy_2) \\ cy_1 + dy_2 \end{bmatrix} \\
&= c\begin{bmatrix} x_1 + 2y_1 \\ y_1 \end{bmatrix} + d\begin{bmatrix} x_2 + 2y_2 \\ y_2 \end{bmatrix} \\
&= c\,T(\mathbf{v}) + d\,T(\mathbf{w}).
\end{aligned}
$$

</div>

<p>Both linearity rules hold simultaneously, so the shear is a linear transformation.</p>

</div>

---

## 5. Non-examples: transformations that break linearity

Seeing what *fails* the linearity test sharpens your intuition just as much as seeing what passes.

### Translation: $T(\mathbf{x}) = \mathbf{x} + \mathbf{b}$ with $\mathbf{b} \neq \mathbf{0}$

Shifting every point in the plane by a fixed vector $\mathbf{b}$ preserves straight lines and distances, so it *feels* simple—but it is **not** linear!

Why? Because it moves the origin:

$$
T(\mathbf{0}) = \mathbf{0} + \mathbf{b} = \mathbf{b} \neq \mathbf{0}.
$$

(In graphics and geometry, a linear transformation followed by a translation, $T(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$, is called an **affine** transformation. It is linear if and only if $\mathbf{b} = \mathbf{0}$.)

### Squaring: $T(x) = x^2$

Even in $\mathbb{R}^1$, the parabola $T(x) = x^2$ fixes zero ($0^2 = 0$), yet it fails additivity:

$$
T(1 + 1) = 2^2 = 4 \neq 1^2 + 1^2 = 2 = T(1) + T(1).
$$

It also fails scaling: $T(2x) = 4x^2 \neq 2x^2 = 2T(x)$.

### Vector norm (length): $T(\mathbf{x}) = \|\mathbf{x}\|$

Length maps $\mathbb{R}^n \to \mathbb{R}$ and sends $\mathbf{0}$ to $0$, yet it fails homogeneity for negative scalars! For $\mathbf{v} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $c = -1$:

$$
T(-1\,\mathbf{v}) = \|-\mathbf{v}\| = 1 \neq -1 = (-1)\|\mathbf{v}\| = -1\,T(\mathbf{v}).
$$

It also fails additivity in general (the triangle inequality says $\|\mathbf{v} + \mathbf{w}\| \le \|\mathbf{v}\| + \|\mathbf{w}\|$, not equality).

### Constant nonzero map: $T(\mathbf{x}) = \mathbf{c}$ with $\mathbf{c} \neq \mathbf{0}$

Once again, $T(\mathbf{0}) = \mathbf{c} \neq \mathbf{0}$, so it fails immediately. (Notice that the *zero* transformation $T(\mathbf{x}) = \mathbf{0}$ **is** linear, though!)

---

## 6. Linear transformations beyond $\mathbb{R}^n$

Here is where the abstract view of vector spaces from Module 3 really pays off. A linear transformation does not need its inputs or outputs to be columns of numbers!

### Differentiation on polynomials: $D : P_n \to P_{n-1}$

Recall that $P_n$ is the vector space of polynomials of degree at most $n$. Define $D(p) = p'(x)$, the ordinary derivative from calculus.

Because the derivative satisfies the sum rule and constant-multiple rule,

$$
(p + q)' = p' + q'
\qquad\text{and}\qquad
(cp)' = c\,p',
$$

**differentiation is a linear transformation!** For example, if $p(x) = a_0 + a_1 x + a_2 x^2 \in P_2$, then

$$
D(p) = a_1 + 2a_2 x \in P_1.
$$

### Integration on polynomials

Definite integration $I : P_n \to \mathbb{R}$, given by

$$
I(p) = \int_0^1 p(x)\,dx,
$$

is also linear:

$$
\int_0^1 \big(cp(x) + dq(x)\big)\,dx
= c\int_0^1 p(x)\,dx + d\int_0^1 q(x)\,dx.
$$

Likewise, taking the antiderivative starting at $0$,

$$
F(p)(x) = \int_0^x p(t)\,dt,
$$

is a linear transformation from $P_n$ to $P_{n+1}$.

### Evaluation and matrix transpose

- **Evaluation at a point:** $E_2 : P_n \to \mathbb{R}$ defined by $E_2(p) = p(2)$ is linear because $(cp + dq)(2) = c\,p(2) + d\,q(2)$.
- **Transpose:** $T : \mathbb{R}^{m\times n} \to \mathbb{R}^{n\times m}$ defined by $T(A) = A^T$ is linear because $(cA + dB)^T = cA^T + dB^T$.

In the very next lesson, we will discover something remarkable: even abstract transformations like $d/dx$ on polynomials can be written as ordinary matrices!

---

## 7. Kernel and range: nullspace and column space reborn

For any linear transformation $T : V \to W$, two subspaces tell us almost everything about what $T$ does.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Kernel and Range
</div>

<p>Let $T : V \to W$ be a linear transformation.</p>

<ul>
  <li>The <strong>kernel</strong> of $T$ is the set of all input vectors sent to zero:</li>
</ul>

  $$
  \ker(T) = \{\mathbf{v} \in V : T(\mathbf{v}) = \mathbf{0}\}.
  $$

<ul>
  <li>The <strong>range</strong> (or <strong>image</strong>) of $T$ is the set of all vectors that can be produced as outputs:</li>
</ul>

  $$
  \operatorname{range}(T) = \{T(\mathbf{v}) : \mathbf{v} \in V\} \subseteq W.
  $$

</div>

Let us check why both are subspaces:

- **$\ker(T)$ is a subspace of $V$:** First, $T(\mathbf{0}) = \mathbf{0}$, so $\mathbf{0} \in \ker(T)$. Second, if $\mathbf{u}, \mathbf{v} \in \ker(T)$, then $T(c\mathbf{u} + d\mathbf{v}) = cT(\mathbf{u}) + dT(\mathbf{v}) = c\mathbf{0} + d\mathbf{0} = \mathbf{0}$, so $c\mathbf{u} + d\mathbf{v} \in \ker(T)$.
- **$\operatorname{range}(T)$ is a subspace of $W$:** First, $\mathbf{0} = T(\mathbf{0}) \in \operatorname{range}(T)$. Second, if $\mathbf{y}_1 = T(\mathbf{v}_1)$ and $\mathbf{y}_2 = T(\mathbf{v}_2)$ are in the range, then $c\mathbf{y}_1 + d\mathbf{y}_2 = cT(\mathbf{v}_1) + dT(\mathbf{v}_2) = T(c\mathbf{v}_1 + d\mathbf{v}_2)$, which is also an output of $T$.

Now connect these words straight back to Modules 3 and 4! When $T(\mathbf{x}) = A\mathbf{x}$ for an $m \times n$ matrix $A$:

| Transformation concept | Matrix concept | Lives in |
| :--- | :--- | :--- |
| $\ker(T) = \{\mathbf{x} : A\mathbf{x} = \mathbf{0}\}$ | Nullspace $N(A)$ | Domain $\mathbb{R}^n$ |
| $\operatorname{range}(T) = \{A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n\}$ | Column space $C(A)$ | Codomain $\mathbb{R}^m$ |
| $\dim(\ker T)$ | Nullity $= n - r$ | — |
| $\dim(\operatorname{range} T)$ | Rank $= r$ | — |

And the counting relationship from Module 4 becomes the **Rank–Nullity Theorem**:

$$
\dim(\ker T) + \dim(\operatorname{range} T) = \dim(V).
$$

Every input dimension either survives into the range or gets crushed into the kernel.

<div class="example">

<div class="example-title">
Example — Kernel and range of two very different transformations
</div>

<p><strong>1. Projection onto the $x$-axis:</strong> $P\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} x \\ 0 \end{bmatrix}$ from $\mathbb{R}^2$ to $\mathbb{R}^2$.</p>

<ul>
  <li><strong>Kernel:</strong> $P(x, y) = (0, 0)$ means $x = 0$ while $y$ is free. So $\ker(P)$ is the <strong>$y$-axis</strong>, dimension $1$.</li>
  <li><strong>Range:</strong> The outputs are all vectors $(x, 0)$, which is the <strong>$x$-axis</strong>, dimension $1$.</li>
  <li><strong>Check:</strong> $\dim(\ker P) + \dim(\operatorname{range} P) = 1 + 1 = 2 = \dim(\mathbb{R}^2)$.</li>
</ul>

<p><strong>2. Differentiation:</strong> $D : P_2 \to P_1$ given by $D(a_0 + a_1 x + a_2 x^2) = a_1 + 2a_2 x$.</p>

<ul>
  <li><strong>Kernel:</strong> $D(p) = 0$ means $a_1 = 0$ and $a_2 = 0$, while $a_0$ is free. So $\ker(D)$ is the space of <strong>constant polynomials</strong> $\{a_0\}$, dimension $1$.</li>
  <li><strong>Range:</strong> By choosing $a_1 = b_0$ and $a_2 = b_1 / 2$, we can hit <em>any</em> polynomial $b_0 + b_1 x \in P_1$. So $\operatorname{range}(D) = P_1$, dimension $2$.</li>
  <li><strong>Check:</strong> $\dim(\ker D) + \dim(\operatorname{range} D) = 1 + 2 = 3 = \dim(P_2)$.</li>
</ul>

</div>

The kernel also tells us when $T$ is **one-to-one** (injective): if $T(\mathbf{u}) = T(\mathbf{v})$, then by linearity $T(\mathbf{u} - \mathbf{v}) = \mathbf{0}$, so $\mathbf{u} - \mathbf{v} \in \ker(T)$. Therefore, $T$ is one-to-one if and only if $\ker(T) = \{\mathbf{0}\}$.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Linearity Check in $\mathbb{R}^2$
</div>

<p>Determine whether each transformation $T : \mathbb{R}^2 \to \mathbb{R}^2$ is linear. Justify your answer.</p>

<ol>
  <li>$T(x, y) = (x - y,\; 3x)$</li>
  <li>$T(x, y) = (x + 1,\; y)$</li>
  <li>$T(x, y) = (xy,\; y)$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li><strong>Linear.</strong> For $\mathbf{v} = (x_1, y_1)$, $\mathbf{w} = (x_2, y_2)$ and scalars $c, d$:</li>
</ol>

   <div class="math-scroll">

   $$
   T(c\mathbf{v} + d\mathbf{w})
   = \big((cx_1 + dx_2) - (cy_1 + dy_2),\; 3(cx_1 + dx_2)\big)
   = c(x_1 - y_1,\; 3x_1) + d(x_2 - y_2,\; 3x_2)
   = cT(\mathbf{v}) + dT(\mathbf{w}).
   $$

   </div>

<p>In fact, $T(\mathbf{x}) = \begin{bmatrix} 1 & -1 \\ 3 & 0 \end{bmatrix}\mathbf{x}$.</p>

<ol>
  <li><strong>Not linear.</strong> It shifts the origin: $T(0, 0) = (1, 0) \neq (0, 0)$.</li>
</ol>

<ol>
  <li><strong>Not linear.</strong> Although $T(0, 0) = (0, 0)$, scaling fails. Take $\mathbf{v} = (1, 1)$ and $c = 2$:</li>
</ol>

   $$
   T(2\mathbf{v}) = T(2, 2) = (4, 2) \neq (2, 2) = 2(1, 1) = 2T(\mathbf{v}).
   $$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Using Linearity Without a Formula
</div>

<p>Suppose $T : \mathbb{R}^2 \to \mathbb{R}^3$ is a linear transformation such that</p>

$$
T\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix}
\qquad\text{and}\qquad
T\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ 1 \\ 0 \end{bmatrix}.
$$

<p>Find $T\begin{bmatrix} 3 \\ -2 \end{bmatrix}$.</p>

<details>

<summary>Show solution</summary>

<p>Write the input as a linear combination of the two vectors whose outputs we know:</p>

$$
\begin{bmatrix} 3 \\ -2 \end{bmatrix}
= 3\begin{bmatrix} 1 \\ 0 \end{bmatrix} - 2\begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

<p>Apply linearity:</p>

$$
T\begin{bmatrix} 3 \\ -2 \end{bmatrix}
= 3T\begin{bmatrix} 1 \\ 0 \end{bmatrix} - 2T\begin{bmatrix} 0 \\ 1 \end{bmatrix}
= 3\begin{bmatrix} 2 \\ -1 \\ 3 \end{bmatrix} - 2\begin{bmatrix} 4 \\ 1 \\ 0 \end{bmatrix}
= \begin{bmatrix} 6 - 8 \\ -3 - 2 \\ 9 - 0 \end{bmatrix}
= \begin{bmatrix} -2 \\ -5 \\ 9 \end{bmatrix}.
$$

<p>Notice how powerful this is: knowing $T$ on just two basis vectors determined its value on an entirely new vector!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Kernel and Range of Evaluation
</div>

<p>Consider the evaluation map $E_3 : P_2 \to \mathbb{R}$ defined by $E_3(p) = p(3)$.</p>

<ol>
  <li>Prove that $E_3$ is linear.</li>
  <li>Describe $\ker(E_3)$ and find its dimension.</li>
  <li>Find $\operatorname{range}(E_3)$ and check the Rank–Nullity Theorem.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>For any $p, q \in P_2$ and $c, d \in \mathbb{R}$:</li>
</ol>

   $$
   E_3(cp + dq) = (cp + dq)(3) = c\,p(3) + d\,q(3) = c\,E_3(p) + d\,E_3(q).
   $$

<p>So $E_3$ is linear.</p>

<ol>
  <li>A polynomial $p \in P_2$ satisfies $p(3) = 0$ if and only if $(x - 3)$ is a factor of $p(x)$. That is,</li>
</ol>

   $$
   \ker(E_3) = \{a(x - 3) + bx(x - 3) : a, b \in \mathbb{R}\} = \operatorname{span}\{x - 3,\; x(x - 3)\}.
   $$

<p>Since $x - 3$ (degree 1) and $x(x - 3)$ (degree 2) are linearly independent, $\dim(\ker E_3) = 2$.</p>

<ol>
  <li>For any real number $r \in \mathbb{R}$, the constant polynomial $p(x) = r$ is in $P_2$ and satisfies $E_3(p) = r$. Thus $\operatorname{range}(E_3) = \mathbb{R}$, with $\dim(\operatorname{range} E_3) = 1$.</li>
</ol>

<p>Check Rank–Nullity: $2 + 1 = 3 = \dim(P_2)$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — A Trace Transformation on Matrices
</div>

<p>Let $V = \mathbb{R}^{2\times 2}$ be the vector space of $2 \times 2$ matrices, and define $\operatorname{tr} : V \to \mathbb{R}$ by</p>

$$
\operatorname{tr}\begin{bmatrix} a & b \\ c & d \end{bmatrix} = a + d.
$$

<p>Verify that $\operatorname{tr}$ is a linear transformation, and find $\dim(\ker(\operatorname{tr}))$ and $\dim(\operatorname{range}(\operatorname{tr}))$.</p>

<details>

<summary>Show solution</summary>

<p>For any matrices $A = \begin{bmatrix} a_1 & b_1 \\ c_1 & d_1 \end{bmatrix}$, $B = \begin{bmatrix} a_2 & b_2 \\ c_2 & d_2 \end{bmatrix}$ and scalars $s, t$:</p>

$$
\operatorname{tr}(sA + tB)
= (sa_1 + ta_2) + (sd_1 + td_2)
= s(a_1 + d_1) + t(a_2 + d_2)
= s\operatorname{tr}(A) + t\operatorname{tr}(B).
$$

<p>So $\operatorname{tr}$ is linear.</p>

<ul>
  <li><strong>Range:</strong> For any real number $r$, $\operatorname{tr}\begin{bmatrix} r & 0 \\ 0 & 0 \end{bmatrix} = r$, so $\operatorname{range}(\operatorname{tr}) = \mathbb{R}$ and $\dim(\operatorname{range}(\operatorname{tr})) = 1$.</li>
  <li><strong>Kernel:</strong> Matrices with $a + d = 0$, i.e. $d = -a$:</li>
</ul>

  $$
  \begin{bmatrix} a & b \\ c & -a \end{bmatrix}
  = a\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
  + b\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}
  + c\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}.
  $$

<p>These three matrices are linearly independent, so $\dim(\ker(\operatorname{tr})) = 3$.</p>

<p>Check Rank–Nullity: $3 + 1 = 4 = \dim(\mathbb{R}^{2\times 2})$.</p>

</details>

</div>

---

## Summary

- A **linear transformation** $T : V \to W$ is a function between vector spaces that preserves addition and scalar multiplication: $T(c\mathbf{v} + d\mathbf{w}) = c\,T(\mathbf{v}) + d\,T(\mathbf{w})$.
- Every matrix multiplication $T(\mathbf{x}) = A\mathbf{x}$ is linear, and every linear transformation fixes the origin ($T(\mathbf{0}) = \mathbf{0}$) and maps lines to lines (or points) while preserving parallelism.
- Classic 2D linear transformations include **rotation, reflection, scaling, shear, and projection**. Non-examples include **translation** ($T(\mathbf{x}) = \mathbf{x} + \mathbf{b}$ with $\mathbf{b} \neq \mathbf{0}$), squaring, and the vector norm.
- Linear transformations extend far beyond $\mathbb{R}^n$: **differentiation, integration, evaluation, and matrix transpose** are all linear transformations.
- The **kernel** $\ker(T)$ and **range** $\operatorname{range}(T)$ generalize the nullspace $N(A)$ and column space $C(A)$, and satisfy $\dim(\ker T) + \dim(\operatorname{range} T) = \dim(V)$.

---

## What comes next?

In Exercise 2, we only needed to know where $T$ sent $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $\begin{bmatrix} 0 \\ 1 \end{bmatrix}$ to compute $T$ on any other vector in $\mathbb{R}^2$.

That hints at one of the most useful theorems in all of linear algebra: **every** linear transformation between finite-dimensional vector spaces can be encoded as a matrix—once you pick a basis for the input space and a basis for the output space.

In **Lesson 35: Matrices of Linear Transformations**, we will learn how to build that matrix for geometric transformations, for non-standard bases, and even for the derivative operator $d/dx$ on polynomials.
