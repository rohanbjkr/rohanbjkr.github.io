---
layout: linear-algebra-lesson
title: "Basis"
lesson_number: 16
module: "Module 4 · Basis & Dimension"
description: "A linearly independent set that spans a space."
permalink: /linear-algebra/basis/
---

Suppose you want to give someone directions to reach *every* point in a city. You need enough streets so that no neighborhood is unreachable—but you don't want redundant shortcuts cluttering the map.

That exact balance—**enough vectors to reach everywhere, and zero redundant vectors**—is one of the most central concepts in linear algebra: a **basis**.

---

## 1. Intuition: No Missing Directions, No Redundant Directions

Think about two opposite failure modes when choosing a set of vectors to describe a space $V$:

- **Too few vectors:** You can't reach every vector in $V$. Some directions are *missing*. (The set does not span $V$.)
- **Too many vectors:** Some vectors can already be built from the others. There are *redundant* directions. (The set is linearly dependent.)

A **basis** hits the sweet spot right in the middle: it has *just enough* vectors to generate the entire space, and not a single one can be removed without losing part of the space.

---

## 2. The Formal Definition

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>A set of vectors $\{\mathbf{v}_1, \mathbf{v}_2, \ldots, \mathbf{v}_k\}$ in a vector space $V$ is a <strong>basis</strong> for $V$ if it satisfies two conditions:</p>

<ol>
  <li><strong>It spans $V$:</strong> every vector in $V$ is a linear combination of $\mathbf{v}_1, \ldots, \mathbf{v}_k$.</li>
  <li><strong>It is linearly independent:</strong> the only solution to $c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k = \mathbf{0}$ is $c_1 = \cdots = c_k = 0$.</li>
</ol>

</div>

Think of a basis as the minimal **building-block kit** for a vector space—a custom coordinate system tailored to $V$.

---

## 3. Why Coordinates Are Unique

A basis does something remarkable: it guarantees that **every vector in $V$ can be written as a linear combination of the basis vectors in exactly one way.**

Let's see why. Suppose $\mathbf{w} \in V$ could be written in two different ways using the basis $\{\mathbf{v}_1, \ldots, \mathbf{v}_k\}$:

$$
\mathbf{w} = c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k
\qquad\text{and}\qquad
\mathbf{w} = d_1\mathbf{v}_1 + \cdots + d_k\mathbf{v}_k.
$$

Subtract the second equation from the first:

$$
\mathbf{0} = (c_1 - d_1)\mathbf{v}_1 + \cdots + (c_k - d_k)\mathbf{v}_k.
$$

Because the basis vectors are **linearly independent**, every coefficient must be zero:

$$
c_1 - d_1 = 0, \quad \ldots, \quad c_k - d_k = 0.
$$

Therefore $c_1 = d_1, \ldots, c_k = d_k$. The two representations are identical!

Those unique numbers $(c_1, c_2, \ldots, c_k)$ are called the **coordinates** of $\mathbf{w}$ relative to that basis.

---

## 4. Standard Bases

Every familiar vector space comes with a natural "default" basis—its **standard basis**.

- **In $\mathbb{R}^2$:** $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ and $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.
- **In $\mathbb{R}^3$:** $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$, $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}$, and $\mathbf{e}_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$.
- **In $\mathbb{R}^n$:** the $n$ columns of the $n \times n$ identity matrix $I_n$.
- **In $P_2$** (polynomials of degree at most $2$): $\{1, x, x^2\}$, since every polynomial is uniquely written as $a(1) + b(x) + c(x^2)$.
- **In $P_n$** (polynomials of degree at most $n$): $\{1, x, x^2, \ldots, x^n\}$—which has **$n + 1$** basis vectors!

For any vector $\begin{bmatrix} x \\ y \end{bmatrix} \in \mathbb{R}^2$, its coordinates in the standard basis are simply $x$ and $y$ themselves, because

$$
\begin{bmatrix} x \\ y \end{bmatrix}
=
x\begin{bmatrix} 1 \\ 0 \end{bmatrix}
+
y\begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

---

## 5. A Space Has Many Different Bases

A basis is **not** unique! Almost any choice of independent directions that covers the space works just as well.

<div class="example">

<div class="example-title">
Example — A non-standard basis for $\mathbb{R}^2$
</div>

<p>Consider the tilted pair of vectors</p>

$$
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},
\qquad
\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Neither vector is a scalar multiple of the other, so they are linearly independent. Put them into a matrix $B = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ and eliminate:</p>

$$
\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
\xrightarrow{R_2 \leftarrow R_2 - R_1}
\begin{bmatrix} 1 & 1 \\ 0 & -2 \end{bmatrix}.
$$

<p>With $2$ pivots in $2$ rows and $2$ columns, $B$ is invertible—so its columns both span $\mathbb{R}^2$ and are linearly independent. Therefore $\{\mathbf{v}_1, \mathbf{v}_2\}$ is a <strong>basis for $\mathbb{R}^2$</strong>!</p>

<p>What are the coordinates of $\mathbf{w} = \begin{bmatrix} 4 \\ 2 \end{bmatrix}$ in this new basis? We solve $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{w}$:</p>

$$
c_1 + c_2 = 4, \qquad c_1 - c_2 = 2 \implies c_1 = 3, \quad c_2 = 1.
$$

<p>Check:</p>

$$
3\begin{bmatrix} 1 \\ 1 \end{bmatrix}
+
1\begin{bmatrix} 1 \\ -1 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 2 \end{bmatrix}.
$$

<p>In the standard basis, the vector's coordinates are $(4, 2)$. In the basis $\{\mathbf{v}_1, \mathbf{v}_2\}$, the <em>exact same vector</em> has coordinates $(3, 1)$!</p>

</div>

Notice the huge computational lesson: **the columns of an $n \times n$ matrix $A$ form a basis for $\mathbb{R}^n$ if and only if $A$ is invertible** (it has $n$ pivots).

---

## 6. Finding Bases for the Subspaces of a Matrix

Now let's bring in our $3 \times 4$ matrix from Lesson 15 and extract a basis for each of its subspaces: the **column space**, the **nullspace**, and a brand-new third space—the **row space**.

Recall:

$$
A
=
\begin{bmatrix}
1 & 2 & 2 & 2 \\
2 & 4 & 6 & 8 \\
3 & 6 & 8 & 10
\end{bmatrix}
\;\xrightarrow{\text{elimination}}\;
R
=
\begin{bmatrix}
1 & 2 & 0 & -2 \\
0 & 0 & 1 & 2 \\
0 & 0 & 0 & 0
\end{bmatrix}.
$$

The pivot columns are **columns 1 and 3**; the free columns are **columns 2 and 4**.

### Basis for the Column Space $C(A)$

A set of columns is linearly independent when there are no free variables among them, and every non-pivot column is a combination of the pivot columns. That tells us which columns to pick—**but we must take them from the ORIGINAL matrix $A$, not from $R$!**

$$
\text{Basis for } C(A):
\quad
\left\{
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},
\begin{bmatrix} 2 \\ 6 \\ 8 \end{bmatrix}
\right\}.
$$

> **Common mistake to avoid:** Why can't we use the pivot columns of $R$, which are $\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$ and $\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}$?
>
> Look at every vector in $C(A)$: the third row of $A$ is the sum of the first two rows ($r_3 = r_1 + r_2$), so every vector in $C(A)$ satisfies $b_3 = b_1 + b_2$. Does $\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$ satisfy $b_3 = b_1 + b_2$? **No** ($0 \neq 1 + 0$)! It isn't even *inside* $C(A)$!
>
> Always use $R$ to *locate* the pivot column numbers, then pull those columns from the **original $A$**.

### Basis for the Nullspace $N(A)$

Because row operations do *not* change the nullspace, the **special solutions** read off from $R$ span $N(A)$—and they are guaranteed to be linearly independent because each puts a $1$ in its own free-variable slot and $0$ in all the other free-variable slots!

$$
\text{Basis for } N(A):
\quad
\left\{
\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\begin{bmatrix} 2 \\ 0 \\ -2 \\ 1 \end{bmatrix}
\right\}.
$$

### Basis for the Row Space $C(A^T)$

The **row space** of $A$ is the subspace of $\mathbb{R}^n$ spanned by all rows of $A$ (written as column vectors, it is the column space of the transpose, $C(A^T)$).

Here, row operations work *in our favor*: taking linear combinations of rows does **not** change the space spanned by the rows! (Every row of $R$ is a combination of the rows of $A$, and since row operations are reversible, every row of $A$ is a combination of the rows of $R$.)

Therefore, the **nonzero rows of $U$ or $R$** form a basis for the row space $C(A^T)$! Using $R$:

$$
\text{Basis for } C(A^T):
\quad
\left\{
\begin{bmatrix} 1 \\ 2 \\ 0 \\ -2 \end{bmatrix},
\begin{bmatrix} 0 \\ 0 \\ 1 \\ 2 \end{bmatrix}
\right\}.
$$

(They are guaranteed independent because each nonzero row has a $1$ in its own pivot column and zeros in every other pivot column!)

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Three Bases from One Elimination
</div>

<p>After reducing $A$ to $R$:</p>

<ul>
  <li><strong>Column space $C(A)$:</strong> take the <strong>pivot columns of the original $A$</strong>.</li>
  <li><strong>Nullspace $N(A)$:</strong> take the <strong>special solutions</strong> from $R$.</li>
  <li><strong>Row space $C(A^T)$:</strong> take the <strong>nonzero rows of $R$</strong> (or of $U$).</li>
</ul>

</div>

Notice the stunning pattern in our example: $C(A)$ has $2$ basis vectors, $C(A^T)$ has $2$ basis vectors, and $N(A)$ has $2$ basis vectors ($2 + 2 = 4$ columns)! We are about to give this count its official name in Lesson 17: **Dimension**.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Checking a Basis and Finding Coordinates
</div>

<p>Show that</p>

$$
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix},
\qquad
\mathbf{v}_2 = \begin{bmatrix} 3 \\ 5 \end{bmatrix}
$$

<p>form a basis for $\mathbb{R}^2$, and find the unique coordinates of $\mathbf{w} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ in this basis.</p>

<details>

<summary>Show solution</summary>

<p>Form the matrix $B = \begin{bmatrix} 1 & 3 \\ 2 & 5 \end{bmatrix}$ and augment with $\mathbf{w}$:</p>

$$
\left[\begin{array}{cc|c}
1 & 3 & 1 \\
2 & 5 & -1
\end{array}\right]
\xrightarrow{R_2 \leftarrow R_2 - 2R_1}
\left[\begin{array}{cc|c}
1 & 3 & 1 \\
0 & -1 & -3
\end{array}\right].
$$

<p>Because $B$ has $2$ pivots (full rank), its columns are linearly independent and span all of $\mathbb{R}^2$, so $\{\mathbf{v}_1, \mathbf{v}_2\}$ is a basis for $\mathbb{R}^2$.</p>

<p>Back substitution gives $-c_2 = -3 \implies c_2 = 3$, and $c_1 + 3(3) = 1 \implies c_1 = -8$.</p>

<p>Check:</p>

$$
-8\begin{bmatrix} 1 \\ 2 \end{bmatrix}
+
3\begin{bmatrix} 3 \\ 5 \end{bmatrix}
=
\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>So the coordinates of $\mathbf{w}$ in this basis are $(-8, 3)$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Bases for $C(A)$, $N(A)$, and $C(A^T)$
</div>

<p>Find a basis for the column space $C(A)$, the nullspace $N(A)$, and the row space $C(A^T)$ of</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 0 & 1 \\
2 & 4 & 1 & 4 \\
1 & 2 & -1 & -1
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Reduce $A$ to $R$:</p>

$$
\begin{bmatrix}
1 & 2 & 0 & 1 \\
2 & 4 & 1 & 4 \\
1 & 2 & -1 & -1
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - R_1}}
\begin{bmatrix}
1 & 2 & 0 & 1 \\
0 & 0 & 1 & 2 \\
0 & 0 & -1 & -2
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 + R_2}
\begin{bmatrix}
1 & 2 & 0 & 1 \\
0 & 0 & 1 & 2 \\
0 & 0 & 0 & 0
\end{bmatrix}
= R.
$$

<p>Pivots are in <strong>columns 1 and 3</strong>; free variables are $x_2$ and $x_4$.</p>

<ul>
  <li><strong>Basis for $C(A)$</strong> (pivot columns 1 and 3 of <strong>original $A$</strong>):</li>
</ul>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix},
\begin{bmatrix} 0 \\ 1 \\ -1 \end{bmatrix}
\right\}.
$$

<ul>
  <li><strong>Basis for $N(A)$</strong> (special solutions from $x_1 = -2x_2 - x_4$ and $x_3 = -2x_4$):</li>
</ul>

$$
\left\{
\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\begin{bmatrix} -1 \\ 0 \\ -2 \\ 1 \end{bmatrix}
\right\}.
$$

<ul>
  <li><strong>Basis for $C(A^T)$</strong> (nonzero rows of $R$, written as column vectors):</li>
</ul>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 0 \\ 1 \end{bmatrix},
\begin{bmatrix} 0 \\ 0 \\ 1 \\ 2 \end{bmatrix}
\right\}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — A Non-Standard Basis for $P_2$
</div>

<p>Show that $\{1 + x, 1 - x, x^2\}$ is a basis for $P_2$, and find the coordinates of $p(x) = 4 + 2x + 3x^2$ in this basis.</p>

<details>

<summary>Show solution</summary>

<p>Let $c_1(1 + x) + c_2(1 - x) + c_3(x^2) = a + bx + cx^2$. Grouping by powers of $x$ gives</p>

$$
(c_1 + c_2) + (c_1 - c_2)x + c_3 x^2 = a + bx + cx^2.
$$

<p>Matching coefficients gives the system</p>

$$
c_1 + c_2 = a, \qquad c_1 - c_2 = b, \qquad c_3 = c.
$$

<p>This has the <strong>unique</strong> solution</p>

$$
c_1 = \frac{a + b}{2}, \qquad c_2 = \frac{a - b}{2}, \qquad c_3 = c.
$$

<ul>
  <li>When $a = b = c = 0$, the only solution is $c_1 = c_2 = c_3 = 0$, so the polynomials are <strong>linearly independent</strong>.</li>
  <li>For any $a, b, c \in \mathbb{R}$, a solution exists, so they <strong>span</strong> $P_2$.</li>
</ul>

<p>Hence $\{1 + x, 1 - x, x^2\}$ is a basis for $P_2$. For $p(x) = 4 + 2x + 3x^2$, we plug in $a = 4, b = 2, c = 3$:</p>

$$
c_1 = \frac{4 + 2}{2} = 3, \qquad c_2 = \frac{4 - 2}{2} = 1, \qquad c_3 = 3.
$$

<p>Check: $3(1 + x) + 1(1 - x) + 3x^2 = 4 + 2x + 3x^2$. The coordinates are $(3, 1, 3)$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Not Every Set of Three Vectors Forms a Basis for $\mathbb{R}^3$
</div>

<p>Can the vectors</p>

$$
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix},
\qquad
\mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix},
\qquad
\mathbf{v}_3 = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}
$$

<p>form a basis for $\mathbb{R}^3$?</p>

<details>

<summary>Show solution</summary>

<p>No. Notice that $\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2$, which means</p>

$$
\mathbf{v}_1 + \mathbf{v}_2 - \mathbf{v}_3 = \mathbf{0}.
$$

<p>Because the vectors are <strong>linearly dependent</strong>, they fail the independence requirement. (Row reduction yields only $2$ pivots, so their span is merely a plane in $\mathbb{R}^3$, not all of $\mathbb{R}^3$.)</p>

</details>

</div>

---

## Summary

- A **basis** of a vector space $V$ is a set of vectors that is **linearly independent** and **spans $V$**—no missing directions, no redundant directions.
- Every vector in $V$ has a **unique** representation (unique coordinates) in terms of a chosen basis.
- Standard bases include $\{\mathbf{e}_1, \ldots, \mathbf{e}_n\}$ for $\mathbb{R}^n$ and $\{1, x, \ldots, x^n\}$ for $P_n$.
- A vector space has infinitely many valid bases; changing basis changes the coordinates of a vector without changing the vector itself.
- From $R = \operatorname{rref}(A)$, we immediately get bases for three key subspaces:
  - $C(A)$: pivot columns of the **original $A$** (not $R$!).
  - $N(A)$: special solutions from $R$.
  - $C(A^T)$: nonzero rows of $U$ or $R$.

---

## What comes next?

A vector space can have infinitely many different bases—but something miraculous stays constant across *all* of them: the **number of vectors** in each basis.

In Lesson 17, **Dimension**, we will see why that number is always the same, compute the dimensions of $\mathbb{R}^n$, $P_n$, matrix spaces, and subspaces of $A$, and see why $n + 1$ vectors in $\mathbb{R}^n$ can never be independent.
