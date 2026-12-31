---
layout: linear-algebra-lesson
title: "Projections"
lesson_number: 21
module: "Module 5 · Orthogonality & Least Squares"
description: "Finding the closest point on a line or subspace."
permalink: /linear-algebra/projections/
---

## Shadows and closest points

Imagine standing on a flat floor while a bright light shines straight down from directly overhead. Your body casts a shadow on the floor. The tip of that shadow is the point on the floor **directly beneath** you—and therefore the **closest point** on the floor to your head.

In linear algebra, dropping a perpendicular from a vector $\mathbf{b}$ onto a line or subspace is called **orthogonal projection** (or simply **projection**).

And look at the geometry behind that word "directly beneath":

> The error vector $\mathbf{e} = \mathbf{b} - \mathbf{p}$ joining the target $\mathbf{b}$ to its projection $\mathbf{p}$ must be **orthogonal** to the subspace!

Everything in this lesson—every formula, every matrix property, and even the entire theory of least squares in the next lesson—grows out of that single perpendicularity condition.

---

## 1. Projecting onto a line

Start with the simplest possible subspace: a line through the origin spanned by a nonzero vector $\mathbf{a} \in \mathbb{R}^m$.

Given another vector $\mathbf{b} \in \mathbb{R}^m$, we want to find the point $\mathbf{p}$ on the line that sits closest to $\mathbf{b}$. Because $\mathbf{p}$ lies on the line through $\mathbf{a}$, it must be some scalar multiple of $\mathbf{a}$:

$$
\mathbf{p} = \hat{x}\mathbf{a}.
$$

The unknown number $\hat{x}$ (pronounced "x-hat") tells us how far along $\mathbf{a}$ to slide.

Now define the **error vector** (the line segment connecting $\mathbf{p}$ to $\mathbf{b}$):

$$
\mathbf{e} = \mathbf{b} - \mathbf{p} = \mathbf{b} - \hat{x}\mathbf{a}.
$$

For $\mathbf{p}$ to be directly beneath $\mathbf{b}$, the error $\mathbf{e}$ must be **orthogonal to $\mathbf{a}$**:

$$
\mathbf{a}^T\mathbf{e} = 0
\quad\Longrightarrow\quad
\mathbf{a}^T(\mathbf{b} - \hat{x}\mathbf{a}) = 0.
$$

Distribute $\mathbf{a}^T$:

$$
\mathbf{a}^T\mathbf{b} - \hat{x}(\mathbf{a}^T\mathbf{a}) = 0.
$$

Solve for the scalar $\hat{x}$:

$$
\hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}},
\qquad
\mathbf{p} = \mathbf{a}\hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}\,\mathbf{a}.
$$

### Why is $\mathbf{p}$ truly the closest point?

Pick *any* other point $c\mathbf{a}$ on the line. Write $\mathbf{b} - c\mathbf{a} = (\mathbf{b} - \mathbf{p}) + (\mathbf{p} - c\mathbf{a}) = \mathbf{e} + (\hat{x} - c)\mathbf{a}$. Because $\mathbf{e} \perp \mathbf{a}$, the Pythagorean theorem applies:

$$
\|\mathbf{b} - c\mathbf{a}\|^2
=
\|\mathbf{e}\|^2 + \|\mathbf{p} - c\mathbf{a}\|^2.
$$

The first term $\|\mathbf{e}\|^2$ is fixed, and the second term is always $\ge 0$. It hits its minimum ($0$) precisely when $c = \hat{x}$—that is, at $\mathbf{p}$!

<div class="example">

<div class="example-title">
Example · Projecting onto a Line in $\mathbb{R}^2$
</div>

<p>Let us project $\mathbf{b} = \begin{bmatrix} 5 \\ 0 \end{bmatrix}$ onto the line spanned by $\mathbf{a} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$.</p>

<p>Compute the two dot products:</p>

$$
\mathbf{a}^T\mathbf{b} = (1)(5) + (2)(0) = 5,
\qquad
\mathbf{a}^T\mathbf{a} = 1^2 + 2^2 = 5.
$$

<p>Therefore:</p>

$$
\hat{x} = \frac{5}{5} = 1,
\qquad
\mathbf{p} = 1\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}.
$$

<p>The error vector is</p>

$$
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 5 \\ 0 \end{bmatrix} - \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 4 \\ -2 \end{bmatrix}.
$$

<p>Quick check: $\mathbf{a}^T\mathbf{e} = (1)(4) + (2)(-2) = 0$. The error is perfectly perpendicular to $\mathbf{a}$!</p>

<p>And Pythagoras confirms the split: $\|\mathbf{p}\|^2 + \|\mathbf{e}\|^2 = 5 + 20 = 25 = \|\mathbf{b}\|^2$.</p>

</div>

Notice one more nice feature of $\hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}$: if you double $\mathbf{b}$, then $\mathbf{p}$ doubles too. And if you double $\mathbf{a}$ (which keeps the **same line**!), the numerator doubles and the denominator quadruples—so $\mathbf{p} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}\mathbf{a}$ does not change at all! Projection depends on the *line*, not on how long $\mathbf{a}$ happens to be.

---

## 2. The 1D projection matrix

Look closely at our formula for $\mathbf{p}$:

$$
\mathbf{p}
=
\mathbf{a}\,\frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}
=
\left(\frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}\right)\mathbf{b}.
$$

Because matrix multiplication is associative, we can move the parentheses to isolate the **projection matrix** $P$:

$$
P = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}.
$$

Watch the shapes carefully! The numerator $\mathbf{a}\mathbf{a}^T$ is $(m \times 1)(1 \times m) = m \times m$—a full **outer product** matrix—while the denominator $\mathbf{a}^T\mathbf{a}$ is just a scalar ($1\times 1$).

For our 2D example with $\mathbf{a} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$:

$$
P
=
\frac{1}{5}
\begin{bmatrix} 1 \\ 2 \end{bmatrix}
\begin{bmatrix} 1 & 2 \end{bmatrix}
=
\frac{1}{5}
\begin{bmatrix}
1 & 2 \\
2 & 4
\end{bmatrix}
=
\begin{bmatrix}
1/5 & 2/5 \\
2/5 & 4/5
\end{bmatrix}.
$$

Check $P\mathbf{b}$ for $\mathbf{b} = \begin{bmatrix} 5 \\ 0 \end{bmatrix}$:

$$
P\mathbf{b}
=
\begin{bmatrix}
1/5 & 2/5 \\
2/5 & 4/5
\end{bmatrix}
\begin{bmatrix} 5 \\ 0 \end{bmatrix}
=
\begin{bmatrix} 1 \\ 2 \end{bmatrix}
=
\mathbf{p}.
$$

Three properties jump straight out of this matrix $P$:

1. **Rank 1:** Every column of $P$ is a multiple of $\mathbf{a}$, so $C(P)$ is the 1D line spanned by $\mathbf{a}$.
2. **Symmetric ($P^T = P$):** Because $(\mathbf{a}\mathbf{a}^T)^T = (\mathbf{a}^T)^T\mathbf{a}^T = \mathbf{a}\mathbf{a}^T$.
3. **Idempotent ($P^2 = P$):** Projecting a shadow *a second time* onto the same line does not move it! Algebraically:

$$
P^2
=
\frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}
\frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}
=
\frac{\mathbf{a}(\mathbf{a}^T\mathbf{a})\mathbf{a}^T}{(\mathbf{a}^T\mathbf{a})^2}
=
\frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}
=
P.
$$

<div class="example">

<div class="example-title">
Example · Projecting onto a Line in $\mathbb{R}^3$
</div>

<p>Project $\mathbf{b} = \begin{bmatrix} 3 \\ 0 \\ 3 \end{bmatrix}$ onto the line spanned by $\mathbf{a} = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$.</p>

<p>We find $\mathbf{a}^T\mathbf{b} = 3 + 0 + 6 = 9$ and $\mathbf{a}^T\mathbf{a} = 1 + 4 + 4 = 9$.</p>

<p>So</p>

$$
\hat{x} = \frac{9}{9} = 1,
\qquad
\mathbf{p} = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 2 \\ -2 \\ 1 \end{bmatrix}.
$$

<p>Check orthogonality: $\mathbf{a}^T\mathbf{e} = 2 - 4 + 2 = 0$.</p>

<p>And the shortest distance from $\mathbf{b}$ to the line is $\|\mathbf{e}\| = \sqrt{4 + 4 + 1} = 3$.</p>

</div>

---

## 3. Projecting onto a subspace $C(A)$

Now suppose we want to project $\mathbf{b} \in \mathbb{R}^m$ not just onto a line, but onto a higher-dimensional subspace—such as a plane inside $\mathbb{R}^3$, or any $n$-dimensional subspace inside $\mathbb{R}^m$.

Represent that subspace as the **column space $C(A)$** of an $m \times n$ matrix $A$ whose columns $\mathbf{a}_1, \dots, \mathbf{a}_n$ are linearly independent (so they form a basis for the subspace).

Every vector in $C(A)$ has the form $A\mathbf{x}$. We want the special combination $\mathbf{p} = A\hat{\mathbf{x}}$ that makes the error vector

$$
\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}
$$

**orthogonal to the entire subspace $C(A)$**.

In Lesson 20, we learned the exact name for the set of all vectors orthogonal to $C(A)$: it is the **left nullspace $N(A^T)$**!

So the geometric condition "$\mathbf{e}$ is perpendicular to every column of $A$" translates directly into:

$$
A^T\mathbf{e} = \mathbf{0}
\quad\Longrightarrow\quad
A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}.
$$

Expanding and moving $A^T A\hat{\mathbf{x}}$ to the left gives the famous **normal equations**:

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}.
$$

Notice how $A^T A$ is a square ($n \times n$) symmetric matrix. Because the columns of $A$ are linearly independent, $A^T A$ is invertible (we will prove why in Lesson 22!). Multiplying both sides by $(A^T A)^{-1}$ gives all three formulas at once:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>When $A$ has linearly independent columns, the orthogonal projection of $\mathbf{b}$ onto the column space $C(A)$ is governed by:</p>

$$
\hat{\mathbf{x}} = (A^T A)^{-1} A^T \mathbf{b},
\qquad
\mathbf{p} = A\hat{\mathbf{x}} = A(A^T A)^{-1} A^T \mathbf{b},
\qquad
P = A(A^T A)^{-1} A^T.
$$

<p>Look closely at the 1D case ($A = \mathbf{a}$): $(A^T A)^{-1}$ is just $1/(\mathbf{a}^T\mathbf{a})$, and $A(A^T A)^{-1} A^T$ becomes $\mathbf{a}\mathbf{a}^T / (\mathbf{a}^T\mathbf{a})$! The exact same formula works in every dimension.</p>

</div>

One tempting mistake to avoid: when $A$ is rectangular ($m > n$), you **cannot** distribute $(A^T A)^{-1}$ as $A^{-1}(A^T)^{-1}$ because rectangular matrices do not have inverses! If $A$ *happened* to be square and invertible, then $C(A) = \mathbb{R}^m$ and $P = A A^{-1}(A^T)^{-1} A^T = I$—every vector is already in the space, so its shadow is itself.

---

## 4. Two key properties of every projection matrix

Just like the 1D case, the general projection matrix $P = A(A^T A)^{-1} A^T$ obeys two defining algebraic identities:

1. **Symmetry: $P^T = P$.**
   First note that $(A^T A)^T = A^T(A^T)^T = A^T A$, so $A^T A$ is symmetric—and therefore its inverse $(A^T A)^{-1}$ is symmetric too. Now take the transpose of $P$ (reversing the order of factors):

   $$
   P^T
   =
   \bigl(A(A^T A)^{-1} A^T\bigr)^T
   =
   (A^T)^T \bigl((A^T A)^{-1}\bigr)^T A^T
   =
   A(A^T A)^{-1} A^T
   =
   P.
   $$

2. **Idempotence: $P^2 = P$.**
   Geometrically, once a vector lands on $C(A)$, projecting it again leaves it in place. Algebraically, watch $(A^T A)^{-1}$ and $(A^T A)$ cancel in the middle:

   <div class="math-scroll">

   $$
   P^2
   =
   A(A^T A)^{-1}\underbrace{(A^T A)\, (A^T A)^{-1}}_{I} A^T
   =
   A(A^T A)^{-1} A^T
   =
   P.
   $$

   </div>

### The complementary projection $I - P$

Every vector $\mathbf{b} \in \mathbb{R}^m$ splits cleanly into two perpendicular pieces:

$$
\mathbf{b} = \mathbf{p} + \mathbf{e} = P\mathbf{b} + (I - P)\mathbf{b}.
$$

Since $P\mathbf{b} \in C(A)$ and $\mathbf{e} \in N(A^T)$, the matrix $I - P$ is the **projection matrix onto $N(A^T)$**! It also satisfies $(I - P)^T = I - P$ and $(I - P)^2 = I - 2P + P^2 = I - P$.

---

## 5. Worked 3D example: projecting onto a plane

<div class="example">

<div class="example-title">
Example · Projecting onto a Plane in $\mathbb{R}^3$
</div>

<p>Let us project $\mathbf{b} = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix}$ onto the plane $C(A)$ spanned by the columns of</p>

$$
A
=
\begin{bmatrix}
1 & 0 \\
1 & 1 \\
0 & 1
\end{bmatrix}.
$$

<strong>Step 1: Compute $A^T A$ and $A^T\mathbf{b}$.</strong>

$$
A^T A
=
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1
\end{bmatrix}
\begin{bmatrix}
1 & 0 \\
1 & 1 \\
0 & 1
\end{bmatrix}
=
\begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix},
\qquad
A^T\mathbf{b}
=
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1
\end{bmatrix}
\begin{bmatrix}
3 \\ 0 \\ 0
\end{bmatrix}
=
\begin{bmatrix}
3 \\ 0
\end{bmatrix}.
$$

<strong>Step 2: Solve the normal equations $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$.</strong>

<p>The inverse of $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ is $\frac{1}{4-1}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.</p>

$$
\hat{\mathbf{x}}
=
\frac{1}{3}
\begin{bmatrix}
2 & -1 \\
-1 & 2
\end{bmatrix}
\begin{bmatrix}
3 \\ 0
\end{bmatrix}
=
\begin{bmatrix}
2 \\ -1
\end{bmatrix}.
$$

<strong>Step 3: Compute the projection $\mathbf{p}$ and error $\mathbf{e}$.</strong>

$$
\mathbf{p}
=
A\hat{\mathbf{x}}
=
2\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}
-
1\begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 1 \\ -1 \end{bmatrix},
\qquad
\mathbf{e}
=
\mathbf{b} - \mathbf{p}
=
\begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}.
$$

<strong>Step 4: Verify orthogonality.</strong>

$$
A^T\mathbf{e}
=
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1
\end{bmatrix}
\begin{bmatrix}
1 \\ -1 \\ 1
\end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

<p>The error vector $\mathbf{e}$ is orthogonal to both basis vectors—and therefore to the entire plane! Notice also $\|\mathbf{p}\|^2 + \|\mathbf{e}\|^2 = (4+1+1) + (1+1+1) = 6 + 3 = 9 = \|\mathbf{b}\|^2$.</p>

<strong>Bonus: Build the full projection matrix $P$.</strong>

<div class="math-scroll">

$$
P
=
A(A^T A)^{-1} A^T
=
\frac{1}{3}
\begin{bmatrix}
1 & 0 \\
1 & 1 \\
0 & 1
\end{bmatrix}
\begin{bmatrix}
2 & -1 \\
-1 & 2
\end{bmatrix}
\begin{bmatrix}
1 & 1 & 0 \\
0 & 1 & 1
\end{bmatrix}
=
\frac{1}{3}
\begin{bmatrix}
2 & 1 & -1 \\
1 & 2 & 1 \\
-1 & 1 & 2
\end{bmatrix}.
$$

</div>

<p>Clearly $P^T = P$! And check $P\mathbf{b}$: the first column of $P$ multiplied by $3$ is $\begin{bmatrix} 2 \\ 1 \\ -1 \end{bmatrix} = \mathbf{p}$.</p>

</div>

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Projection onto a Line in $\mathbb{R}^2$
</div>

<p>Project $\mathbf{b} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$ onto the line spanned by $\mathbf{a} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$. Find $\hat{x}$, $\mathbf{p}$, $\mathbf{e}$, and the projection matrix $P$. Verify $\mathbf{a}^T\mathbf{e} = 0$, $P^T = P$, and $P^2 = P$.</p>

<details>

<summary>Show solution</summary>

<p>Compute dot products:</p>

$$
\mathbf{a}^T\mathbf{b} = (2)(3) + (1)(4) = 10,
\qquad
\mathbf{a}^T\mathbf{a} = 2^2 + 1^2 = 5.
$$

<p>Thus:</p>

$$
\hat{x} = \frac{10}{5} = 2,
\qquad
\mathbf{p} = 2\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ 2 \end{bmatrix},
\qquad
\mathbf{e} = \begin{bmatrix} 3 \\ 4 \end{bmatrix} - \begin{bmatrix} 4 \\ 2 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \end{bmatrix}.
$$

<p>Check $\mathbf{a}^T\mathbf{e} = (2)(-1) + (1)(2) = 0$.</p>

<p>The projection matrix is</p>

$$
P = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}
= \frac{1}{5}\begin{bmatrix} 2 \\ 1 \end{bmatrix}\begin{bmatrix} 2 & 1 \end{bmatrix}
= \frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}.
$$

<p>Clearly $P^T = P$. Check $P^2$:</p>

$$
P^2 = \frac{1}{25}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}
= \frac{1}{25}\begin{bmatrix} 20 & 10 \\ 10 & 5 \end{bmatrix}
= \frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} = P.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Shortest Distance to a Line in $\mathbb{R}^3$
</div>

<p>Project $\mathbf{b} = \begin{bmatrix} 6 \\ 4 \\ -1 \end{bmatrix}$ onto the line spanned by $\mathbf{a} = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}$, and find the shortest distance from $\mathbf{b}$ to that line.</p>

<details>

<summary>Show solution</summary>

$$
\mathbf{a}^T\mathbf{b} = (2)(6) + (1)(4) + (-2)(-1) = 12 + 4 + 2 = 18,
\qquad
\mathbf{a}^T\mathbf{a} = 4 + 1 + 4 = 9.
$$

<p>Therefore $\hat{x} = \frac{18}{9} = 2$, so</p>

$$
\mathbf{p} = 2\begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 4 \\ 2 \\ -4 \end{bmatrix},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 2 \\ 2 \\ 3 \end{bmatrix}.
$$

<p>Verify orthogonality: $\mathbf{a}^T\mathbf{e} = 4 + 2 - 6 = 0$.</p>

<p>The shortest distance from $\mathbf{b}$ to the line is</p>

$$
\|\mathbf{e}\| = \sqrt{2^2 + 2^2 + 3^2} = \sqrt{4 + 4 + 9} = \sqrt{17}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Projecting onto a 2D Subspace in $\mathbb{R}^3$
</div>

<p>Find the projection $\mathbf{p}$ of $\mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 6 \end{bmatrix}$ onto the column space of</p>

$$
A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}.
$$

<p>Also find $\hat{\mathbf{x}}$ and the error $\mathbf{e}$, and check $A^T\mathbf{e} = \mathbf{0}$.</p>

<details>

<summary>Show solution</summary>

<p>Compute $A^T A$ and $A^T\mathbf{b}$:</p>

$$
A^T A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix},
\qquad
A^T\mathbf{b} = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}\begin{bmatrix} 1 \\ 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 7 \\ 8 \end{bmatrix}.
$$

<p>Since $(A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$,</p>

$$
\hat{\mathbf{x}} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}\begin{bmatrix} 7 \\ 8 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 6 \\ 9 \end{bmatrix}
= \begin{bmatrix} 2 \\ 3 \end{bmatrix}.
$$

<p>Therefore:</p>

$$
\mathbf{p} = A\hat{\mathbf{x}} = \begin{bmatrix} 2 \\ 3 \\ 5 \end{bmatrix},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 1 \\ 2 \\ 6 \end{bmatrix} - \begin{bmatrix} 2 \\ 3 \\ 5 \end{bmatrix} = \begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}.
$$

<p>Check: $A^T\mathbf{e} = \begin{bmatrix} -1 + 0 + 1 \\ 0 - 1 + 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Extreme Cases and the Complementary Matrix
</div>

<p>Let $P = A(A^T A)^{-1} A^T$ be the projection matrix onto $C(A)$ (with $A$ having linearly independent columns).</p>

<ol>
  <li>Show directly that if $\mathbf{b} \in C(A)$, then $P\mathbf{b} = \mathbf{b}$.</li>
  <li>Show directly that if $\mathbf{b} \in N(A^T)$, then $P\mathbf{b} = \mathbf{0}$.</li>
  <li>Verify algebraically that $(I - P)^T = I - P$ and $(I - P)^2 = I - P$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>If $\mathbf{b} \in C(A)$, then $\mathbf{b} = A\mathbf{c}$ for some vector $\mathbf{c}$. Then</li>
</ol>
   $$
   P\mathbf{b} = A(A^T A)^{-1}(A^T A)\mathbf{c} = A I \mathbf{c} = A\mathbf{c} = \mathbf{b}.
   $$
<ol>
  <li>If $\mathbf{b} \in N(A^T)$, then $A^T\mathbf{b} = \mathbf{0}$. Therefore</li>
</ol>
   $$
   P\mathbf{b} = A(A^T A)^{-1}(A^T\mathbf{b}) = A(A^T A)^{-1}\mathbf{0} = \mathbf{0}.
   $$
<ol>
  <li>Since $P^T = P$ and $P^2 = P$:</li>
</ol>
   $$
   (I - P)^T = I^T - P^T = I - P,
   $$
<p>and</p>
   $$
   (I - P)^2 = I - P - P + P^2 = I - 2P + P = I - P.
   $$

</details>

</div>

---

## Summary

- Projecting $\mathbf{b}$ onto a subspace finds the **closest point** $\mathbf{p}$ in that subspace by forcing the error $\mathbf{e} = \mathbf{b} - \mathbf{p}$ to be **orthogonal** to the subspace.
- **Line spanned by $\mathbf{a}$:** $\hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}$, $\mathbf{p} = \hat{x}\mathbf{a}$, and the rank-1 projection matrix is $P = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}$.
- **Subspace $C(A)$ (independent columns):** normal equations $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$ yield
  $$
  \hat{\mathbf{x}} = (A^T A)^{-1} A^T\mathbf{b}, \qquad \mathbf{p} = P\mathbf{b}, \qquad P = A(A^T A)^{-1} A^T.
  $$
- Every orthogonal projection matrix is **symmetric** ($P^T = P$) and **idempotent** ($P^2 = P$).
- The complementary matrix $I - P$ projects onto $N(A^T)$, splitting every vector into orthogonal components: $\mathbf{b} = P\mathbf{b} + (I - P)\mathbf{b}$.

---

## What comes next?

Now pause and think about an equation $A\mathbf{x} = \mathbf{b}$ that has **no exact solution** because there are more measurements than unknowns.

We cannot hit $\mathbf{b}$—so what is the single best compromise? Replace $\mathbf{b}$ by its projection $\mathbf{p}$ onto $C(A)$, and solve $A\hat{\mathbf{x}} = \mathbf{p}$! That single idea powers **linear regression**, data science, and econometrics, and it is the subject of Lesson 22: **Least Squares**.
