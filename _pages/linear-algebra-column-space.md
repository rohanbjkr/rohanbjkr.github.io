---
layout: linear-algebra-lesson
title: "Column Space"
lesson_number: 13
module: "Module 3 · Vector Spaces"
description: "The set of vectors that can be produced by a matrix."
permalink: /linear-algebra/column-space/
---

In the previous lesson, we stepped back from columns of numbers and discovered what makes something a **vector space**—a collection of objects closed under addition and scalar multiplication, always containing the zero vector.

Now we return to matrices with that fresh perspective. Whenever a matrix $A$ multiplies a vector $\mathbf{x}$, it produces an output $A\mathbf{x}$. Asking *which outputs are actually reachable* leads us to one of the most important subspaces in all of linear algebra: the **column space** of $A$.

---

## 1. $A\mathbf{x}$ Is a Linear Combination of Columns

Suppose $A$ is an $m \times n$ matrix with columns $\mathbf{a}_1, \mathbf{a}_2, \ldots, \mathbf{a}_n$. Each column lives in $\mathbb{R}^m$ because it has $m$ entries.

When we multiply $A$ by a vector $\mathbf{x} \in \mathbb{R}^n$, we are really taking a weighted sum of those columns:

<div class="math-scroll">

$$
A\mathbf{x}
=
\begin{bmatrix}
\mathbf{a}_1 & \mathbf{a}_2 & \cdots & \mathbf{a}_n
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{bmatrix}
=
x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \cdots + x_n\mathbf{a}_n.
$$

</div>

This column picture is worth keeping front and center. The components $x_1, \ldots, x_n$ are simply the dials you turn to mix the columns of $A$ together.

Every single output $A\mathbf{x}$ that $A$ can ever generate is a linear combination of its columns.

---

## 2. Defining the Column Space $C(A)$

If you let $\mathbf{x}$ range over *every* vector in $\mathbb{R}^n$, you collect every possible linear combination of the columns of $A$. That collection has a name.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>The <strong>column space</strong> of an $m \times n$ matrix $A$, written $C(A)$, is the set of all possible outputs $A\mathbf{x}$:</p>

$$
C(A)
=
\{ A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n \}
=
\operatorname{span}\{\mathbf{a}_1, \mathbf{a}_2, \ldots, \mathbf{a}_n\}.
$$

<p>Because every column has $m$ entries, $C(A)$ sits inside $\mathbb{R}^m$.</p>

</div>

Notice how cleanly this connects Module 3 together:

- Every matrix $A$ defines a collection of column vectors.
- Their linear combinations produce the outputs $A\mathbf{x}$.
- The **span** of those columns is the column space $C(A)$.

---

## 3. Why $C(A)$ Is a Subspace of $\mathbb{R}^m$

In Lesson 12, we saw a quick three-part test for whether a subset inside $\mathbb{R}^m$ is a subspace: it must contain $\mathbf{0}$, be closed under addition, and be closed under scalar multiplication.

Let's check all three for $C(A)$:

1. **Contains the zero vector:** Choose $\mathbf{x} = \mathbf{0} \in \mathbb{R}^n$. Then $A\mathbf{0} = \mathbf{0}$, so $\mathbf{0} \in C(A)$.
2. **Closed under addition:** Suppose $\mathbf{b}_1, \mathbf{b}_2 \in C(A)$. Then $\mathbf{b}_1 = A\mathbf{x}_1$ and $\mathbf{b}_2 = A\mathbf{x}_2$ for some $\mathbf{x}_1, \mathbf{x}_2 \in \mathbb{R}^n$. By linearity,

$$
\mathbf{b}_1 + \mathbf{b}_2
=
A\mathbf{x}_1 + A\mathbf{x}_2
=
A(\mathbf{x}_1 + \mathbf{x}_2).
$$

So $\mathbf{b}_1 + \mathbf{b}_2$ is also an output of $A$, which means $\mathbf{b}_1 + \mathbf{b}_2 \in C(A)$.

3. **Closed under scalar multiplication:** For any scalar $c \in \mathbb{R}$ and any $\mathbf{b} = A\mathbf{x} \in C(A)$,

$$
c\mathbf{b} = c(A\mathbf{x}) = A(c\mathbf{x}) \in C(A).
$$

All three conditions hold automatically. For *every* matrix $A$, its column space $C(A)$ is a genuine subspace of $\mathbb{R}^m$.

---

## 4. The Solvability Condition for $A\mathbf{x} = \mathbf{b}$

This gives us a beautifully direct way to restate the central problem of Module 1.

When does the linear system $A\mathbf{x} = \mathbf{b}$ have at least one solution?

- If there is a vector $\mathbf{x}$ with $A\mathbf{x} = \mathbf{b}$, then $\mathbf{b}$ is an output of $A$—so $\mathbf{b} \in C(A)$.
- Conversely, if $\mathbf{b} \in C(A)$, then by definition $\mathbf{b}$ can be written as a linear combination of the columns of $A$, and the weights give a solution $\mathbf{x}$ to $A\mathbf{x} = \mathbf{b}$.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>The system $A\mathbf{x} = \mathbf{b}$ has at least one solution <strong>if and only if</strong> $\mathbf{b}$ lies in the column space $C(A)$.</p>

</div>

Instead of thinking of solvability as just "no contradiction row after elimination," we can now *see* it geometrically: the system is solvable exactly when the target vector $\mathbf{b}$ lies inside the space spanned by the columns of $A$.

---

## 5. Visualizing $C(A)$ in $\mathbb{R}^2$ and $\mathbb{R}^3$

Depending on the columns of $A$, the column space can be the zero vector $\{\mathbf{0}\}$, a line through the origin, a plane through the origin, or the entire space $\mathbb{R}^m$.

### Whole Space in $\mathbb{R}^2$

<div class="example">

<div class="example-title">
Example — Filling all of $\mathbb{R}^2$
</div>

<p>Consider</p>

$$
A
=
\begin{bmatrix}
1 & 2 \\
3 & 1
\end{bmatrix}.
$$

<p>Its columns $\begin{bmatrix} 1 \\ 3 \end{bmatrix}$ and $\begin{bmatrix} 2 \\ 1 \end{bmatrix}$ do not point along the same line—they are linearly independent. By mixing them with scalars $x_1$ and $x_2$, you can reach <strong>every</strong> vector in the plane. For instance,</p>

$$
A\begin{bmatrix} 2 \\ 1 \end{bmatrix}
=
2\begin{bmatrix} 1 \\ 3 \end{bmatrix}
+
1\begin{bmatrix} 2 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 7 \end{bmatrix}.
$$

<p>Therefore, $C(A) = \mathbb{R}^2$, and $A\mathbf{x} = \mathbf{b}$ is solvable for every $\mathbf{b} \in \mathbb{R}^2$.</p>

</div>

### A Line in $\mathbb{R}^2$

<div class="example">

<div class="example-title">
Example — Collapsed onto a line
</div>

<p>Now consider</p>

$$
B
=
\begin{bmatrix}
1 & 2 \\
2 & 4
\end{bmatrix}.
$$

<p>Notice that the second column is twice the first:</p>

$$
\begin{bmatrix} 2 \\ 4 \end{bmatrix}
=
2\begin{bmatrix} 1 \\ 2 \end{bmatrix}.
$$

<p>Turning the dial on column 2 gives us no new direction. Every linear combination is still a multiple of $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$, so $C(B)$ is just the line $y = 2x$ through the origin.</p>

<ul>
  <li>$\mathbf{b}_1 = \begin{bmatrix} 3 \\ 6 \end{bmatrix}$ lies on this line, so $B\mathbf{x} = \mathbf{b}_1$ has a solution (in fact, infinitely many: for example $\mathbf{x} = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$ or $\mathbf{x} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$).</li>
  <li>$\mathbf{b}_2 = \begin{bmatrix} 3 \\ 5 \end{bmatrix}$ lies off the line, so $B\mathbf{x} = \mathbf{b}_2$ has <strong>no solution</strong>.</li>
</ul>

</div>

### A Plane in $\mathbb{R}^3$

<div class="example">

<div class="example-title">
Example — A plane inside $\mathbb{R}^3$
</div>

<p>Consider the $3 \times 2$ matrix</p>

$$
A
=
\begin{bmatrix}
1 & 0 \\
0 & 1 \\
1 & 1
\end{bmatrix}.
$$

<p>Its columns lie in $\mathbb{R}^3$, and they are not multiples of each other. Every output has the form</p>

$$
A\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
=
x_1\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
+
x_2\begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}
=
\begin{bmatrix} x_1 \\ x_2 \\ x_1 + x_2 \end{bmatrix}.
$$

<p>Look at the third entry: it is always the sum of the first two! Geometrically, $C(A)$ is the tilted <strong>plane</strong> $z = x + y$ passing through the origin in $\mathbb{R}^3$.</p>

<ul>
  <li>$\begin{bmatrix} 2 \\ 3 \\ 5 \end{bmatrix} \in C(A)$ because $5 = 2 + 3$.</li>
  <li>$\begin{bmatrix} 2 \\ 3 \\ 4 \end{bmatrix} \notin C(A)$ because $4 \neq 2 + 3$.</li>
</ul>

</div>

With only two columns, a matrix can never fill all of $\mathbb{R}^3$—at best, its columns span a flat 2D plane inside 3D space.

---

## 6. Eliminating Redundant Columns with Pivots

A matrix might have three columns and still only span a plane. How do we systematically identify which columns give genuinely new directions and check whether $\mathbf{b} \in C(A)$?

Row reduction! Let's work through a $3 \times 3$ example.

<div class="example">

<div class="example-title">
Example — A $3 \times 3$ matrix with a redundant column
</div>

<p>Let</p>

$$
M
=
\begin{bmatrix}
1 & 1 & 2 \\
2 & 1 & 3 \\
3 & 1 & 4
\end{bmatrix}.
$$

<p>Notice that column 3 is the sum of columns 1 and 2:</p>

$$
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
+
\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 3 \\ 4 \end{bmatrix}.
$$

<p>Let's apply elimination to the augmented matrix $[M \mid \mathbf{b}]$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{ccc|c}
1 & 1 & 2 & b_1 \\
2 & 1 & 3 & b_2 \\
3 & 1 & 4 & b_3
\end{array}\right]
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - 3R_1}}
\left[\begin{array}{ccc|c}
1 & 1 & 2 & b_1 \\
0 & -1 & -1 & b_2 - 2b_1 \\
0 & -2 & -2 & b_3 - 3b_1
\end{array}\right]
\xrightarrow{R_3 \leftarrow R_3 - 2R_2}
\left[\begin{array}{ccc|c}
1 & 1 & 2 & b_1 \\
0 & -1 & -1 & b_2 - 2b_1 \\
0 & 0 & 0 & b_1 - 2b_2 + b_3
\end{array}\right].
$$

</div>

<p>Look at the bottom row! It reads $0 = b_1 - 2b_2 + b_3$. So $M\mathbf{x} = \mathbf{b}$ is solvable <strong>if and only if</strong></p>

$$
b_1 - 2b_2 + b_3 = 0 \qquad (\text{i.e. } b_3 = 2b_2 - b_1).
$$

<ul>
  <li>For $\mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$: $1 - 2(2) + 3 = 0$, so $\mathbf{b} \in C(M)$.</li>
  <li>For $\mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 4 \end{bmatrix}$: $1 - 2(2) + 4 = 1 \neq 0$, so $\mathbf{b} \notin C(M)$.</li>
</ul>

<p>Geometrically, $C(M)$ is the plane $x - 2y + z = 0$ in $\mathbb{R}^3$.</p>

<p>Now look at the <strong>pivot columns</strong> in the echelon form $U$: pivots sit in <strong>columns 1 and 2</strong>, while column 3 has no pivot.</p>

<p>That tells us column 3 is redundant, and the first two columns of the <strong>original</strong> matrix $M$ form a minimal generating set—a <strong>basis</strong>—for $C(M)$:</p>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},
\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}
\right\}.
$$

</div>

> **Important preview:** Row operations *change* the column space! In the example above, the columns of $U$ all have $0$ as their third entry, so $C(U)$ is the flat $xy$-plane $z = 0$—completely different from the tilted plane $C(M)$ defined by $x - 2y + z = 0$.
>
> However, row operations preserve *which* columns are dependent on the earlier ones. So to build a basis for $C(A)$, we locate the pivot positions using elimination, and then grab the corresponding columns from the **original matrix $A$**. We will study bases in full detail in Lesson 16.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Membership in $C(A)$
</div>

<p>Let</p>

$$
A
=
\begin{bmatrix}
1 & 2 \\
2 & 4 \\
-1 & -2
\end{bmatrix}.
$$

<p>Determine whether each vector belongs to $C(A)$:</p>

$$
\mathbf{b}_1 = \begin{bmatrix} 3 \\ 6 \\ -3 \end{bmatrix},
\qquad
\mathbf{b}_2 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>The second column is twice the first column, so $C(A)$ is the line spanned by $\begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix}$:</p>

$$
C(A)
=
\left\{
c \begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix}
: c \in \mathbb{R}
\right\}.
$$

<ul>
  <li>For $\mathbf{b}_1$: we have $\mathbf{b}_1 = 3 \begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix} = A \begin{bmatrix} 3 \\ 0 \end{bmatrix}$. Since it is a scalar multiple of the first column, $\mathbf{b}_1 \in C(A)$.</li>
  <li>For $\mathbf{b}_2$: matching the first component requires $c = 1$, which gives $\begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix} \neq \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}$. So $\mathbf{b}_2 \notin C(A)$.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Geometry of $C(A)$
</div>

<p>Describe the column space $C(A)$ geometrically for</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 3 \\
0 & 1 & 2 \\
0 & 0 & 0
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Every output of $A$ has the form</p>

$$
A\mathbf{x}
=
\begin{bmatrix}
x_1 + 2x_2 + 3x_3 \\
x_2 + 2x_3 \\
0
\end{bmatrix}.
$$

<p>The third entry is always $0$, so every vector in $C(A)$ lies in the $xy$-plane.</p>

<p>Can we reach <em>every</em> point $\begin{bmatrix} b_1 \\ b_2 \\ 0 \end{bmatrix}$ in that plane? Yes! Set $x_3 = 0$, $x_2 = b_2$, and $x_1 = b_1 - 2b_2$. Then</p>

$$
A\begin{bmatrix} b_1 - 2b_2 \\ b_2 \\ 0 \end{bmatrix}
=
\begin{bmatrix} b_1 \\ b_2 \\ 0 \end{bmatrix}.
$$

<p>Therefore, $C(A)$ is the entire <strong>$xy$-plane</strong> ($z = 0$) in $\mathbb{R}^3$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Finding the Solvability Condition
</div>

<p>For which vectors $\mathbf{b} = \begin{bmatrix} b_1 \\ b_2 \\ b_3 \end{bmatrix}$ does the system $A\mathbf{x} = \mathbf{b}$ have a solution, where</p>

$$
A
=
\begin{bmatrix}
1 & 2 \\
3 & 5 \\
2 & 3
\end{bmatrix}?
$$

<details>

<summary>Show solution</summary>

<p>Reduce the augmented matrix $[A \mid \mathbf{b}]$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{cc|c}
1 & 2 & b_1 \\
3 & 5 & b_2 \\
2 & 3 & b_3
\end{array}\right]
\xrightarrow{\substack{R_2 \leftarrow R_2 - 3R_1 \\ R_3 \leftarrow R_3 - 2R_1}}
\left[\begin{array}{cc|c}
1 & 2 & b_1 \\
0 & -1 & b_2 - 3b_1 \\
0 & -1 & b_3 - 2b_1
\end{array}\right]
\xrightarrow{R_3 \leftarrow R_3 - R_2}
\left[\begin{array}{cc|c}
1 & 2 & b_1 \\
0 & -1 & b_2 - 3b_1 \\
0 & 0 & b_1 - b_2 + b_3
\end{array}\right].
$$

</div>

<p>The last row requires $0 = b_1 - b_2 + b_3$. Thus $A\mathbf{x} = \mathbf{b}$ is solvable (equivalently, $\mathbf{b} \in C(A)$) if and only if</p>

$$
b_1 - b_2 + b_3 = 0 \qquad (\text{or } b_3 = b_2 - b_1).
$$

<p>You can verify that both columns satisfy this rule: for $\begin{bmatrix} 1 \\ 3 \\ 2 \end{bmatrix}$, $1 - 3 + 2 = 0$; for $\begin{bmatrix} 2 \\ 5 \\ 3 \end{bmatrix}$, $2 - 5 + 3 = 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Selecting Pivot Columns for a Basis
</div>

<p>Find the pivot columns of</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 1 \\
2 & 4 & 5 \\
3 & 6 & 6
\end{bmatrix}
$$

<p>and write down a basis (a minimal independent spanning set) for $C(A)$.</p>

<details>

<summary>Show solution</summary>

<p>Apply elimination to $A$:</p>

$$
\begin{bmatrix}
1 & 2 & 1 \\
2 & 4 & 5 \\
3 & 6 & 6
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - 3R_1}}
\begin{bmatrix}
1 & 2 & 1 \\
0 & 0 & 3 \\
0 & 0 & 3
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 - R_2}
\begin{bmatrix}
1 & 2 & 1 \\
0 & 0 & 3 \\
0 & 0 & 0
\end{bmatrix}.
$$

<p>The pivots are in <strong>columns 1 and 3</strong> (column 2 is simply twice column 1, so it has no pivot).</p>

<p>Taking columns 1 and 3 from the <strong>original</strong> matrix $A$ gives a basis for $C(A)$:</p>

$$
\left\{
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},
\begin{bmatrix} 1 \\ 5 \\ 6 \end{bmatrix}
\right\}.
$$

<p>These two vectors are linearly independent and span the exact same plane in $\mathbb{R}^3$ as all three columns of $A$.</p>

</details>

</div>

---

## Summary

- For an $m \times n$ matrix $A$, the product $A\mathbf{x}$ is a linear combination of the columns of $A$.
- The **column space** $C(A) = \{ A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n \} = \operatorname{span}\{\mathbf{a}_1, \ldots, \mathbf{a}_n\}$ is the set of all reachable outputs.
- $C(A)$ is always a **subspace of $\mathbb{R}^m$**: it contains $\mathbf{0}$ and is closed under addition and scalar multiplication.
- The system $A\mathbf{x} = \mathbf{b}$ has a solution **if and only if** $\mathbf{b} \in C(A)$.
- Geometrically, $C(A)$ is $\{\mathbf{0}\}$, a line, a plane, or a higher-dimensional subspace through the origin inside $\mathbb{R}^m$.
- Row operations change $C(A)$, but they keep the pivot locations intact—so the **pivot columns of the original matrix $A$** give a minimal spanning set (basis) for $C(A)$.

---

## What comes next?

The column space answers *"Which outputs $\mathbf{b}$ can $A$ produce?"*

The natural twin question is: *"Which inputs $\mathbf{x}$ does $A$ crush all the way down to $\mathbf{0}$?"*

In Lesson 14, we will explore the **Nullspace** $N(A)$—the set of all solutions to $A\mathbf{x} = \mathbf{0}$—and discover why it lives in $\mathbb{R}^n$, why row operations leave it completely unchanged, and how it unlocks linear independence in a single line.
