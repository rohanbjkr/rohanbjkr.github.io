---
layout: linear-algebra-lesson
title: "Orthogonal Vectors"
lesson_number: 20
module: "Module 5 · Orthogonality & Least Squares"
description: "Perpendicularity through the dot product."
permalink: /linear-algebra/orthogonal-vectors/
---

## Why right angles change everything

In Module 4, we uncovered the structural skeleton of every matrix $A$: its **four fundamental subspaces**—column space $C(A)$, nullspace $N(A)$, row space $C(A^T)$, and left nullspace $N(A^T)$—and saw how **rank** counts their dimensions.

So far, we have described subspaces using only algebra: combinations, span, independence, and dimension. We have not yet asked how vectors *measure* against one another.

- How long is a vector?
- What is the angle between two vectors?
- When do two vectors—or two entire subspaces—meet at a **right angle**?

Right angles (orthogonality) are the superpower of linear algebra. When directions are perpendicular, they do not interfere with each other. Coordinates fall out effortlessly, shortest distances drop straight down, and messy matrix equations untangle themselves.

Let us start with the single operation that unlocks all of this geometry: the **dot product**.

---

## 1. The dot product: $\mathbf{x}^T\mathbf{y}$

Given two column vectors $\mathbf{x}$ and $\mathbf{y}$ in $\mathbb{R}^n$, we multiply their matching entries and add the results:

$$
\mathbf{x}
=
\begin{bmatrix}
x_1\\
x_2\\
\vdots\\
x_n
\end{bmatrix},
\qquad
\mathbf{y}
=
\begin{bmatrix}
y_1\\
y_2\\
\vdots\\
y_n
\end{bmatrix}
\quad\Longrightarrow\quad
\mathbf{x}^T\mathbf{y}
=
x_1y_1 + x_2y_2 + \cdots + x_ny_n.
$$

Notice how naturally matrix multiplication writes this! Turning $\mathbf{x}$ into a row vector $\mathbf{x}^T$ (a $1\times n$ matrix) and multiplying by the column vector $\mathbf{y}$ (an $n\times 1$ matrix) produces a $1\times 1$ matrix—just a single real number (a scalar).

You will also see the dot product written as $\mathbf{x}\cdot\mathbf{y}$. In this course we favor $\mathbf{x}^T\mathbf{y}$ because it connects seamlessly to matrix algebra and transposes.

<div class="example">

<div class="example-title">
Example · Computing a Dot Product
</div>

<p>Suppose</p>

$$
\mathbf{x}
=
\begin{bmatrix}
2\\
-1\\
3
\end{bmatrix},
\qquad
\mathbf{y}
=
\begin{bmatrix}
4\\
5\\
-2
\end{bmatrix}.
$$

<p>Then</p>

$$
\mathbf{x}^T\mathbf{y}
=
(2)(4) + (-1)(5) + (3)(-2)
=
8 - 5 - 6
=
-3.
$$

<p>Notice that $\mathbf{y}^T\mathbf{x} = (4)(2) + (5)(-1) + (-2)(3) = -3$ as well.</p>

</div>

The dot product obeys four simple rules for all vectors $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^n$ and scalars $c \in \mathbb{R}$:

1. **Symmetry:** $\mathbf{x}^T\mathbf{y} = \mathbf{y}^T\mathbf{x}$.
2. **Additivity:** $(\mathbf{x}+\mathbf{y})^T\mathbf{z} = \mathbf{x}^T\mathbf{z} + \mathbf{y}^T\mathbf{z}$.
3. **Scaling:** $(c\mathbf{x})^T\mathbf{y} = c(\mathbf{x}^T\mathbf{y})$.
4. **Positivity:** $\mathbf{x}^T\mathbf{x} \ge 0$, with $\mathbf{x}^T\mathbf{x} = 0$ if and only if $\mathbf{x} = \mathbf{0}$.

The last rule is worth pausing on: when you dot a vector with itself, you add up squares of real numbers—and squares can never be negative.

---

## 2. Length (norm) and unit vectors

By the Pythagorean theorem, the length of a 2D vector $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$ is $\sqrt{x_1^2 + x_2^2}$. In $\mathbb{R}^n$, the exact same idea defines the **Euclidean length** (or **norm**) $\|\mathbf{x}\|$:

$$
\|\mathbf{x}\|
=
\sqrt{x_1^2 + x_2^2 + \cdots + x_n^2}
=
\sqrt{\mathbf{x}^T\mathbf{x}}.
$$

Squaring both sides gives the identity we use constantly in proofs:

$$
\|\mathbf{x}\|^2 = \mathbf{x}^T\mathbf{x}.
$$

A vector of length $1$ is called a **unit vector**. Any nonzero vector $\mathbf{x}$ can be turned into a unit vector pointing in the exact same direction simply by dividing by its length—a step called **normalizing**:

$$
\mathbf{u} = \frac{\mathbf{x}}{\|\mathbf{x}\|}.
$$

Let us check its length: $\|\mathbf{u}\| = \frac{\|\mathbf{x}\|}{\|\mathbf{x}\|} = 1$.

<div class="example">

<div class="example-title">
Example · Length and Normalization
</div>

<p>Consider</p>

$$
\mathbf{x}
=
\begin{bmatrix}
2\\
1\\
2
\end{bmatrix}.
$$

<p>First compute $\mathbf{x}^T\mathbf{x} = 2^2 + 1^2 + 2^2 = 4 + 1 + 4 = 9$.</p>

<p>So its length is $\|\mathbf{x}\| = \sqrt{9} = 3$.</p>

<p>Dividing by $3$ produces the unit vector</p>

$$
\mathbf{u}
=
\frac{1}{3}
\begin{bmatrix}
2\\
1\\
2
\end{bmatrix}
=
\begin{bmatrix}
2/3\\
1/3\\
2/3
\end{bmatrix},
$$

<p>whose squared length is $\left(\frac{2}{3}\right)^2 + \left(\frac{1}{3}\right)^2 + \left(\frac{2}{3}\right)^2 = \frac{4+1+4}{9} = 1$.</p>

</div>

---

## 3. Perpendicularity and the Pythagorean theorem

Visualize two arrows $\mathbf{x}$ and $\mathbf{y}$ starting at the origin. Place $\mathbf{y}$ tip-to-tail at the end of $\mathbf{x}$ to form the diagonal vector $\mathbf{x} + \mathbf{y}$.

When do $\mathbf{x}$ and $\mathbf{y}$ meet at a $90^\circ$ right angle? Precisely when $\mathbf{x}$, $\mathbf{y}$, and $\mathbf{x}+\mathbf{y}$ form a right triangle—meaning the Pythagorean theorem holds:

$$
\|\mathbf{x} + \mathbf{y}\|^2 = \|\mathbf{x}\|^2 + \|\mathbf{y}\|^2.
$$

Now let us expand the left-hand side using $\mathbf{x}^T\mathbf{y} = \mathbf{y}^T\mathbf{x}$:

<div class="math-scroll">

$$
\begin{aligned}
\|\mathbf{x} + \mathbf{y}\|^2
&= (\mathbf{x} + \mathbf{y})^T(\mathbf{x} + \mathbf{y}) \\
&= \mathbf{x}^T\mathbf{x} + \mathbf{x}^T\mathbf{y} + \mathbf{y}^T\mathbf{x} + \mathbf{y}^T\mathbf{y} \\
&= \|\mathbf{x}\|^2 + 2\mathbf{x}^T\mathbf{y} + \|\mathbf{y}\|^2.
\end{aligned}
$$

</div>

Compare that line with $\|\mathbf{x}\|^2 + \|\mathbf{y}\|^2$. The two sides are equal **if and only if** the cross term vanishes:

$$
2\mathbf{x}^T\mathbf{y} = 0
\quad\Longleftrightarrow\quad
\mathbf{x}^T\mathbf{y} = 0.
$$

That gives us the algebraic definition of perpendicularity in *any* dimension—even $\mathbb{R}^{1000}$, where we can no longer draw a triangle.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Two vectors $\mathbf{x}$ and $\mathbf{y}$ in $\mathbb{R}^n$ are <strong>orthogonal</strong> (written $\mathbf{x} \perp \mathbf{y}$) if and only if</p>

$$
\mathbf{x}^T\mathbf{y} = 0.
$$

<p>Equivalently, they satisfy the Pythagorean theorem: $\|\mathbf{x}+\mathbf{y}\|^2 = \|\mathbf{x}\|^2 + \|\mathbf{y}\|^2$. Notice also that $\mathbf{0}^T\mathbf{y} = 0$ for every vector $\mathbf{y}$, so the zero vector is orthogonal to every vector in $\mathbb{R}^n$.</p>

</div>

---

## 4. Angles and the Cauchy–Schwarz inequality

What if $\mathbf{x}^T\mathbf{y}$ is *not* zero? The exact same expansion tells us the angle $\theta$ between two nonzero vectors $\mathbf{x}$ and $\mathbf{y}$ (with $0 \le \theta \le \pi$).

Look at the triangle with sides $\mathbf{x}$, $\mathbf{y}$, and $\mathbf{x} - \mathbf{y}$. By the **law of cosines**:

$$
\|\mathbf{x} - \mathbf{y}\|^2 = \|\mathbf{x}\|^2 + \|\mathbf{y}\|^2 - 2\|\mathbf{x}\|\|\mathbf{y}\|\cos\theta.
$$

By expanding the dot product, we also have:

$$
\|\mathbf{x} - \mathbf{y}\|^2 = (\mathbf{x}-\mathbf{y})^T(\mathbf{x}-\mathbf{y}) = \|\mathbf{x}\|^2 + \|\mathbf{y}\|^2 - 2\mathbf{x}^T\mathbf{y}.
$$

Canceling $\|\mathbf{x}\|^2 + \|\mathbf{y}\|^2$ and dividing by $-2$ reveals the famous **angle formula**:

$$
\cos\theta = \frac{\mathbf{x}^T\mathbf{y}}{\|\mathbf{x}\|\|\mathbf{y}\|}.
$$

Look at what the **sign** of the dot product instantly tells you:

- $\mathbf{x}^T\mathbf{y} > 0 \implies \cos\theta > 0 \implies$ **acute angle** ($\theta < 90^\circ$): the vectors point generally the same way.
- $\mathbf{x}^T\mathbf{y} = 0 \implies \cos\theta = 0 \implies$ **right angle** ($\theta = 90^\circ$): the vectors are orthogonal.
- $\mathbf{x}^T\mathbf{y} < 0 \implies \cos\theta < 0 \implies$ **obtuse angle** ($\theta > 90^\circ$): the vectors point generally opposite ways.

### The Cauchy–Schwarz inequality

Because $-1 \le \cos\theta \le 1$, the angle formula immediately suggests one of the most important inequalities in all of mathematics:

$$
|\mathbf{x}^T\mathbf{y}| \le \|\mathbf{x}\|\|\mathbf{y}\|.
$$

Intuitively, the dot product measures how much two vectors align multiplied by their lengths. You get the biggest possible alignment when the two vectors lie on the same line ($\theta = 0$ or $\theta = \pi$, so $|\cos\theta| = 1$). Any angle between them reduces the overlap.

Even better, we can prove Cauchy–Schwarz purely algebraically without assuming the angle formula first (in fact, mathematicians usually prove Cauchy–Schwarz *first* so that $\cos\theta$ is guaranteed to sit inside $[-1, 1]$!).

Assume $\mathbf{y} \ne \mathbf{0}$ (if $\mathbf{y} = \mathbf{0}$, both sides are $0$). For every real number $t$, the vector $\mathbf{x} - t\mathbf{y}$ has nonnegative squared length:

$$
0 \le \|\mathbf{x} - t\mathbf{y}\|^2 = \|\mathbf{x}\|^2 - 2t(\mathbf{x}^T\mathbf{y}) + t^2\|\mathbf{y}\|^2.
$$

Pick the smart value $t = \frac{\mathbf{x}^T\mathbf{y}}{\|\mathbf{y}\|^2}$ (in the next lesson, you will recognize $t\mathbf{y}$ as the *projection* of $\mathbf{x}$ onto $\mathbf{y}$!). Substitute it in:

$$
0 \le \|\mathbf{x}\|^2 - \frac{2(\mathbf{x}^T\mathbf{y})^2}{\|\mathbf{y}\|^2} + \frac{(\mathbf{x}^T\mathbf{y})^2}{\|\mathbf{y}\|^2}
= \|\mathbf{x}\|^2 - \frac{(\mathbf{x}^T\mathbf{y})^2}{\|\mathbf{y}\|^2}.
$$

Multiply by $\|\mathbf{y}\|^2$ and rearrange: $(\mathbf{x}^T\mathbf{y})^2 \le \|\mathbf{x}\|^2\|\mathbf{y}\|^2$. Taking square roots gives $|\mathbf{x}^T\mathbf{y}| \le \|\mathbf{x}\|\|\mathbf{y}\|$, with **equality** if and only if $\mathbf{x} = t\mathbf{y}$—meaning one vector is a scalar multiple of the other.

---

## 5. Orthogonal subspaces

So far we checked pairs of vectors. Now let us step up to pairs of **subspaces**.

Two subspaces $V$ and $W$ of $\mathbb{R}^n$ are **orthogonal** (written $V \perp W$) if *every* vector in $V$ is orthogonal to *every* vector in $W$:

$$
\mathbf{v}^T\mathbf{w} = 0
\qquad \text{for all } \mathbf{v} \in V \text{ and } \mathbf{w} \in W.
$$

Think carefully about what this means in $\mathbb{R}^3$. Two walls of a room meeting at a corner are **not** orthogonal subspaces—their line of intersection contains nonzero vectors that are NOT perpendicular to themselves! A **line** going straight up from the floor (the $z$-axis) and the **floor** itself (the $xy$-plane) *are* orthogonal subspaces: every arrow on the floor meets every vertical arrow at $90^\circ$.

Now comes the breathtaking payoff that connects Module 4 to Module 5. Look at the **Fundamental Theorem of Linear Algebra, Part 2**:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For every $m \times n$ matrix $A$:</p>

<ol>
  <li>In $\mathbb{R}^n$: the <strong>row space is orthogonal to the nullspace</strong>: $C(A^T) \perp N(A)$.</li>
  <li>In $\mathbb{R}^m$: the <strong>column space is orthogonal to the left nullspace</strong>: $C(A) \perp N(A^T)$.</li>
</ol>

</div>

The proofs are astonishingly short—each takes just two lines!

**Why is $C(A^T) \perp N(A)$?**

Take any $\mathbf{x} \in N(A)$. By definition, $A\mathbf{x} = \mathbf{0}$. Write $A$ in terms of its rows $\mathbf{r}_1^T, \mathbf{r}_2^T, \dots, \mathbf{r}_m^T$:

$$
A\mathbf{x}
=
\begin{bmatrix}
\text{---} & \mathbf{r}_1^T & \text{---} \\
\text{---} & \mathbf{r}_2^T & \text{---} \\
 & \vdots & \\
\text{---} & \mathbf{r}_m^T & \text{---}
\end{bmatrix}
\mathbf{x}
=
\begin{bmatrix}
\mathbf{r}_1^T\mathbf{x} \\
\mathbf{r}_2^T\mathbf{x} \\
\vdots \\
\mathbf{r}_m^T\mathbf{x}
\end{bmatrix}
=
\begin{bmatrix}
0 \\ 0 \\ \vdots \\ 0
\end{bmatrix}.
$$

Every single row $\mathbf{r}_i$ has $\mathbf{r}_i^T\mathbf{x} = 0$! Because the dot product is linear, *every linear combination* of the rows—that is, every vector in the row space $C(A^T)$—is also orthogonal to $\mathbf{x}$. (Algebraically: if $\mathbf{v} = A^T\mathbf{z} \in C(A^T)$, then $\mathbf{v}^T\mathbf{x} = (A^T\mathbf{z})^T\mathbf{x} = \mathbf{z}^T(A\mathbf{x}) = \mathbf{z}^T\mathbf{0} = 0$.)

**Why is $C(A) \perp N(A^T)$?**

Apply the exact same argument to $A^T$! Take any $\mathbf{y} \in N(A^T)$, so $A^T\mathbf{y} = \mathbf{0}$, and any $\mathbf{w} = A\mathbf{c} \in C(A)$. Then:

$$
\mathbf{w}^T\mathbf{y} = (A\mathbf{c})^T\mathbf{y} = \mathbf{c}^T(A^T\mathbf{y}) = \mathbf{c}^T\mathbf{0} = 0.
$$

Not only are these pairs orthogonal—remember from Module 4 that their dimensions add up to the whole space:

$$
\dim C(A^T) + \dim N(A) = r + (n - r) = n,
\qquad
\dim C(A) + \dim N(A^T) = r + (m - r) = m.
$$

So they are **orthogonal complements**: $N(A)$ contains *every* vector in $\mathbb{R}^n$ perpendicular to the row space, and $N(A^T)$ contains *every* vector in $\mathbb{R}^m$ perpendicular to the column space!

<div class="example">

<div class="example-title">
Example · Checking the Fundamental Subspaces
</div>

<p>Consider the $3\times 3$ matrix</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 1\\
2 & 4 & 2\\
1 & 0 & 1
\end{bmatrix}.
$$

<p>Since row 2 is twice row 1, the rank is $r = 2$.</p>

<ul>
  <li>A basis for the row space $C(A^T)$ is $\mathbf{r}_1 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}$ and $\mathbf{r}_3 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}$.</li>
  <li>Solving $A\mathbf{x} = \mathbf{0}$ gives $x_1 + 2x_2 + x_3 = 0$ and $x_1 + x_3 = 0$, so $x_2 = 0$ and $x_1 = -x_3$. The nullspace $N(A)$ is spanned by $\mathbf{n} = \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}$.</li>
</ul>

<p>Check the dot products:</p>

$$
\mathbf{r}_1^T\mathbf{n} = -1 + 0 + 1 = 0,
\qquad
\mathbf{r}_3^T\mathbf{n} = -1 + 0 + 1 = 0.
$$

<p>Indeed, $C(A^T) \perp N(A)$ in $\mathbb{R}^3$ (a plane and its perpendicular line!).</p>

<p>Now check $\mathbb{R}^m = \mathbb{R}^3$:</p>

<ul>
  <li>A basis for the column space $C(A)$ is $\mathbf{c}_1 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}$ and $\mathbf{c}_2 = \begin{bmatrix} 2 \\ 4 \\ 0 \end{bmatrix}$.</li>
  <li>Solving $A^T\mathbf{y} = \mathbf{0}$ gives $y_1 + 2y_2 + y_3 = 0$ and $2y_1 + 4y_2 = 0$, so $y_3 = 0$ and $y_1 = -2y_2$. The left nullspace $N(A^T)$ is spanned by $\mathbf{y} = \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}$.</li>
</ul>

<p>Check the dot products:</p>

$$
\mathbf{c}_1^T\mathbf{y} = -2 + 2 + 0 = 0,
\qquad
\mathbf{c}_2^T\mathbf{y} = -4 + 4 + 0 = 0.
$$

<p>Indeed, $C(A) \perp N(A^T)$!</p>

</div>

---

## 6. Orthogonal vs. orthonormal vectors

A set of vectors $\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k$ is:

- **orthogonal** if every *different* pair is perpendicular: $\mathbf{v}_i^T\mathbf{v}_j = 0$ whenever $i \ne j$.
- **orthonormal** if it is orthogonal *and* every vector has unit length:

$$
\mathbf{q}_i^T\mathbf{q}_j
=
\begin{cases}
0 & \text{if } i \ne j,\\
1 & \text{if } i = j.
\end{cases}
$$

Notice that *orthonormal* simply means "orthogonal + normalized." You can turn any orthogonal set of nonzero vectors into an orthonormal set by dividing each vector $\mathbf{v}_i$ by its length $\|\mathbf{v}_i\|$.

Why do mathematicians love orthogonal nonzero vectors so much? First, they are **automatically linearly independent**!

Here is the quick proof. Suppose $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = \mathbf{0}$. Take the dot product of both sides with a single vector $\mathbf{v}_i$. Every term with $j \ne i$ turns into $0$ because $\mathbf{v}_i^T\mathbf{v}_j = 0$, leaving only:

$$
c_i(\mathbf{v}_i^T\mathbf{v}_i) = 0.
$$

Since $\mathbf{v}_i \ne \mathbf{0}$, we have $\mathbf{v}_i^T\mathbf{v}_i = \|\mathbf{v}_i\|^2 > 0$, so $c_i$ **must** equal $0$. This holds for every $i = 1, \dots, k$, so the vectors are linearly independent.

---

## 7. Orthogonal matrices $Q$

Suppose we pack orthonormal vectors $\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_n$ as the columns of an $m \times n$ matrix $Q$:

$$
Q
=
\begin{bmatrix}
| & | & & | \\
\mathbf{q}_1 & \mathbf{q}_2 & \cdots & \mathbf{q}_n \\
| & | & & |
\end{bmatrix}.
$$

Now compute the matrix product $Q^T Q$. The $(i, j)$ entry is simply the dot product of row $i$ of $Q^T$ (which is $\mathbf{q}_i^T$) with column $j$ of $Q$ (which is $\mathbf{q}_j$):

<div class="math-scroll">

$$
Q^T Q
=
\begin{bmatrix}
\mathbf{q}_1^T\mathbf{q}_1 & \mathbf{q}_1^T\mathbf{q}_2 & \cdots & \mathbf{q}_1^T\mathbf{q}_n \\
\mathbf{q}_2^T\mathbf{q}_1 & \mathbf{q}_2^T\mathbf{q}_2 & \cdots & \mathbf{q}_2^T\mathbf{q}_n \\
\vdots & \vdots & \ddots & \vdots \\
\mathbf{q}_n^T\mathbf{q}_1 & \mathbf{q}_n^T\mathbf{q}_2 & \cdots & \mathbf{q}_n^T\mathbf{q}_n
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 & \cdots & 0 \\
0 & 1 & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & 1
\end{bmatrix}
=
I.
$$

</div>

When $Q$ is **square** ($m = n$) and has orthonormal columns, it is called an **orthogonal matrix** (the standard name—even though "orthonormal matrix" would be more descriptive!). Because $Q$ is square and $Q^T Q = I$:

$$
Q^{-1} = Q^T.
$$

Think about how remarkable that is: inverting an orthogonal matrix requires zero elimination and zero arithmetic—you just transpose it! (A *rectangular* matrix $Q$ with $m > n$ and orthonormal columns still satisfies $Q^T Q = I_n$, though $QQ^T$ is an $m\times m$ matrix that is *not* equal to $I_m$—in fact, you will meet $QQ^T$ as a projection matrix very soon!)

### Orthogonal matrices preserve geometry

Multiplying any vector by a matrix $Q$ with orthonormal columns never stretches, shrinks, or distorts angles:

1. **Lengths are preserved:**
   $$
   \|Q\mathbf{x}\|^2 = (Q\mathbf{x})^T(Q\mathbf{x}) = \mathbf{x}^T(Q^T Q)\mathbf{x} = \mathbf{x}^T I \mathbf{x} = \mathbf{x}^T\mathbf{x} = \|\mathbf{x}\|^2,
   $$
   so $\|Q\mathbf{x}\| = \|\mathbf{x}\|$.

2. **Dot products are preserved:**
   $$
   (Q\mathbf{x})^T(Q\mathbf{y}) = \mathbf{x}^T(Q^T Q)\mathbf{y} = \mathbf{x}^T\mathbf{y}.
   $$

3. **Angles are preserved:** Because both dot products and lengths are unchanged,
   $$
   \frac{(Q\mathbf{x})^T(Q\mathbf{y})}{\|Q\mathbf{x}\|\|Q\mathbf{y}\|}
   =
   \frac{\mathbf{x}^T\mathbf{y}}{\|\mathbf{x}\|\|\mathbf{y}\|}.
   $$

Geometrically, square orthogonal matrices are **rigid motions** that fix the origin: **rotations**, **reflections**, and **permutations** of coordinates.

<div class="example">

<div class="example-title">
Example · A Rotation Matrix Is Orthogonal
</div>

<p>The 2D counterclockwise rotation by angle $\alpha$ is</p>

$$
Q
=
\begin{bmatrix}
\cos\alpha & -\sin\alpha \\
\sin\alpha & \cos\alpha
\end{bmatrix}.
$$

<p>Check $Q^T Q$:</p>

$$
Q^T Q
=
\begin{bmatrix}
\cos\alpha & \sin\alpha \\
-\sin\alpha & \cos\alpha
\end{bmatrix}
\begin{bmatrix}
\cos\alpha & -\sin\alpha \\
\sin\alpha & \cos\alpha
\end{bmatrix}
=
\begin{bmatrix}
\cos^2\alpha + \sin^2\alpha & 0 \\
0 & \sin^2\alpha + \cos^2\alpha
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 \\
0 & 1
\end{bmatrix}.
$$

<p>And its inverse is simply $Q^{-1} = Q^T$, which is rotation by $-\alpha$!</p>

</div>

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Dot Product, Norms, and Angle
</div>

<p>Let</p>

$$
\mathbf{u} = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix},
\qquad
\mathbf{v} = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}.
$$

<p>Compute $\mathbf{u}^T\mathbf{v}$, $\|\mathbf{u}\|$, $\|\mathbf{v}\|$, and $\cos\theta$ for the angle $\theta$ between them. Is $\theta$ acute, right, or obtuse?</p>

<details>

<summary>Show solution</summary>

<p>First compute the dot product:</p>

$$
\mathbf{u}^T\mathbf{v} = (1)(2) + (2)(-1) + (2)(2) = 2 - 2 + 4 = 4.
$$

<p>Next compute the norms:</p>

$$
\|\mathbf{u}\| = \sqrt{1^2 + 2^2 + 2^2} = \sqrt{9} = 3,
\qquad
\|\mathbf{v}\| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{9} = 3.
$$

<p>So</p>

$$
\cos\theta = \frac{\mathbf{u}^T\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|} = \frac{4}{3 \cdot 3} = \frac{4}{9}.
$$

<p>Because $\mathbf{u}^T\mathbf{v} = 4 > 0$ (and $\cos\theta > 0$), the angle $\theta$ is <strong>acute</strong> (about $63.6^\circ$). Notice Cauchy–Schwarz holds: $|4| \le 9$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Enforcing Orthogonality
</div>

<p>Find the value of $k$ that makes</p>

$$
\mathbf{u} = \begin{bmatrix} 2 \\ -3 \\ 1 \end{bmatrix}
\qquad \text{and} \qquad
\mathbf{v} = \begin{bmatrix} k \\ 2 \\ 4 \end{bmatrix}
$$

<p>orthogonal. Then verify the Pythagorean theorem $\|\mathbf{u}+\mathbf{v}\|^2 = \|\mathbf{u}\|^2 + \|\mathbf{v}\|^2$ for that value of $k$.</p>

<details>

<summary>Show solution</summary>

<p>Set $\mathbf{u}^T\mathbf{v} = 0$:</p>

$$
2k + (-3)(2) + (1)(4) = 0
\implies
2k - 6 + 4 = 0
\implies
2k = 2
\implies
k = 1.
$$

<p>Now with $\mathbf{v} = \begin{bmatrix} 1 \\ 2 \\ 4 \end{bmatrix}$, we have $\mathbf{u} + \mathbf{v} = \begin{bmatrix} 3 \\ -1 \\ 5 \end{bmatrix}$. Check squared lengths:</p>

$$
\|\mathbf{u}\|^2 = 2^2 + (-3)^2 + 1^2 = 14,
\qquad
\|\mathbf{v}\|^2 = 1^2 + 2^2 + 4^2 = 21,
$$

<p>and</p>

$$
\|\mathbf{u} + \mathbf{v}\|^2 = 3^2 + (-1)^2 + 5^2 = 9 + 1 + 25 = 35 = 14 + 21.
$$

<p>The Pythagorean theorem holds exactly!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Orthogonal Fundamental Subspaces
</div>

<p>For the matrix</p>

$$
A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 2 & 1 \end{bmatrix},
$$

<p>find a basis for $N(A)$ and a basis for $N(A^T)$. Verify directly that every basis vector of $N(A)$ is orthogonal to every row of $A$, and every basis vector of $N(A^T)$ is orthogonal to every column of $A$.</p>

<details>

<summary>Show solution</summary>

<p>Since row 3 equals row 1 plus row 2, $A$ has rank $2$, so $\dim N(A) = 1$ and $\dim N(A^T) = 1$.</p>

<p>For $N(A)$, solve $A\mathbf{x} = \mathbf{0}$: the equations $x_1 + x_2 = 0$ and $x_2 + x_3 = 0$ give $x_1 = -x_2$ and $x_3 = -x_2$. Setting $x_2 = -1$ gives the basis vector</p>

$$
\mathbf{n} = \begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}.
$$

<p>Dot $\mathbf{n}$ with each row of $A$: $(1)(1)+(1)(-1)+(0)(1) = 0$, $(0)(1)+(1)(-1)+(1)(1) = 0$, and $(1)(1)+(2)(-1)+(1)(1) = 0$.</p>

<p>For $N(A^T)$, solve $A^T\mathbf{y} = \mathbf{0}$: we have $y_1 + y_3 = 0$, $y_1 + y_2 + 2y_3 = 0$, and $y_2 + y_3 = 0$. Setting $y_3 = -1$ gives $y_1 = 1$ and $y_2 = 1$, so the basis vector is</p>

$$
\mathbf{y} = \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix}.
$$

<p>Dot $\mathbf{y}$ with each column of $A$: $(1)(1)+(1)(0)+(-1)(1) = 0$, $(1)(1)+(1)(1)+(-1)(2) = 0$, and $(1)(0)+(1)(1)+(-1)(1) = 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Working with an Orthogonal Matrix
</div>

<p>Consider</p>

$$
Q
=
\frac{1}{3}
\begin{bmatrix}
2 & -2 & 1 \\
1 & 2 & 2 \\
2 & 1 & -2
\end{bmatrix}.
$$

<ol>
  <li>Verify that $Q^T Q = I$.</li>
  <li>For $\mathbf{x} = \begin{bmatrix} 1 \\ 2 \\ -2 \end{bmatrix}$, compute $Q\mathbf{x}$ and check that $\|Q\mathbf{x}\| = \|\mathbf{x}\|$.</li>
  <li>Solve $Q\mathbf{x} = \begin{bmatrix} 3 \\ 6 \\ 0 \end{bmatrix}$ without row reduction.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Each column has squared norm $\frac{4+1+4}{9} = 1$, and the pairwise dot products are:</li>
</ol>
<ul>
  <li>col 1 · col 2: $\frac{-4 + 2 + 2}{9} = 0$,</li>
  <li>col 1 · col 3: $\frac{2 + 2 - 4}{9} = 0$,</li>
  <li>col 2 · col 3: $\frac{-2 + 4 - 2}{9} = 0$.</li>
</ul>

<p>Therefore $Q^T Q = I_3$.</p>

<ol>
  <li>Compute $Q\mathbf{x}$:</li>
</ol>

   $$
   Q\mathbf{x}
   =
   \frac{1}{3}
   \begin{bmatrix}
   2(1) - 2(2) + 1(-2) \\
   1(1) + 2(2) + 2(-2) \\
   2(1) + 1(2) - 2(-2)
   \end{bmatrix}
   =
   \frac{1}{3}
   \begin{bmatrix}
   -4 \\ 1 \\ 8
   \end{bmatrix}.
   $$

<p>Check squared norms:</p>

   $$
   \|Q\mathbf{x}\|^2 = \frac{16 + 1 + 64}{9} = \frac{81}{9} = 9,
   \qquad
   \|\mathbf{x}\|^2 = 1 + 4 + 4 = 9.
   $$

<p>So $\|Q\mathbf{x}\| = \|\mathbf{x}\| = 3$.</p>

<ol>
  <li>Because $Q^{-1} = Q^T$, multiply $\mathbf{b} = \begin{bmatrix} 3 \\ 6 \\ 0 \end{bmatrix}$ by $Q^T$:</li>
</ol>

   $$
   \mathbf{x}
   =
   Q^T\mathbf{b}
   =
   \frac{1}{3}
   \begin{bmatrix}
   2 & 1 & 2 \\
   -2 & 2 & 1 \\
   1 & 2 & -2
   \end{bmatrix}
   \begin{bmatrix}
   3 \\ 6 \\ 0
   \end{bmatrix}
   =
   \begin{bmatrix}
   2 & 1 & 2 \\
   -2 & 2 & 1 \\
   1 & 2 & -2
   \end{bmatrix}
   \begin{bmatrix}
   1 \\ 2 \\ 0
   \end{bmatrix}
   =
   \begin{bmatrix}
   4 \\ 2 \\ 5
   \end{bmatrix}.
   $$

<p>Quick check: $Q\begin{bmatrix} 4 \\ 2 \\ 5 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 8 - 4 + 5 \\ 4 + 4 + 10 \\ 8 + 2 - 10 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 9 \\ 18 \\ 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 6 \\ 0 \end{bmatrix}$.</p>

</details>

</div>

---

## Summary

- The **dot product** $\mathbf{x}^T\mathbf{y} = \sum_{i=1}^n x_i y_i$ turns vector geometry into simple multiplication and addition.
- The **length (norm)** of $\mathbf{x}$ is $\|\mathbf{x}\| = \sqrt{\mathbf{x}^T\mathbf{x}}$. Dividing a nonzero vector by $\|\mathbf{x}\|$ produces a **unit vector**.
- By the Pythagorean theorem, $\mathbf{x} \perp \mathbf{y} \iff \mathbf{x}^T\mathbf{y} = 0$.
- Angles obey $\cos\theta = \frac{\mathbf{x}^T\mathbf{y}}{\|\mathbf{x}\|\|\mathbf{y}\|}$, and the **Cauchy–Schwarz inequality** states $|\mathbf{x}^T\mathbf{y}| \le \|\mathbf{x}\|\|\mathbf{y}\|$.
- The four fundamental subspaces pair up orthogonally: $C(A^T) \perp N(A)$ in $\mathbb{R}^n$, and $C(A) \perp N(A^T)$ in $\mathbb{R}^m$.
- **Orthonormal vectors** satisfy $\mathbf{q}_i^T\mathbf{q}_j = 0$ ($i\ne j$) and $\mathbf{q}_i^T\mathbf{q}_i = 1$. Any orthogonal set of nonzero vectors is automatically linearly independent.
- An **orthogonal matrix** $Q$ is square with orthonormal columns, so $Q^T Q = I$, $Q^{-1} = Q^T$, and $Q$ preserves lengths, dot products, and angles.

---

## What comes next?

Now that we know how to recognize and measure right angles, we can ask one of the most practical questions in all of applied mathematics:

> **If a point $\mathbf{b}$ does not lie on a line or subspace, what point *inside* the subspace is closest to $\mathbf{b}$?**

The answer is found by dropping a straight perpendicular shadow—a **projection**. That brings us straight to Lesson 21: **Projections**.
