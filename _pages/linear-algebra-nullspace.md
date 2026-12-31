---
layout: linear-algebra-lesson
title: "Nullspace"
lesson_number: 14
module: "Module 3 · Vector Spaces"
description: "Understanding all solutions to Ax = 0."
permalink: /linear-algebra/nullspace/
---

In Lesson 13, we asked which vectors $\mathbf{b}$ a matrix $A$ can *produce*—that gave us the column space $C(A)$ inside $\mathbb{R}^m$.

Now we flip the question around and look at the *inputs* $\mathbf{x}$ in $\mathbb{R}^n$. Specifically, which vectors get mapped straight to zero? Every solution to $A\mathbf{x} = \mathbf{0}$ tells us something hidden about redundancy among the columns of $A$, and together they form the **nullspace**.

---

## 1. The Homogeneous Equation $A\mathbf{x} = \mathbf{0}$

An equation with zero on the right-hand side,

$$
A\mathbf{x} = \mathbf{0},
$$

is called a **homogeneous** linear system. Notice that it *always* has at least one solution: the trivial solution $\mathbf{x} = \mathbf{0}$, because $A\mathbf{0} = \mathbf{0}$.

The interesting question is whether there are *other*, nonzero vectors $\mathbf{x}$ that $A$ also sends to zero.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>The <strong>nullspace</strong> of an $m \times n$ matrix $A$, written $N(A)$, is the set of all solutions to the homogeneous equation $A\mathbf{x} = \mathbf{0}$:</p>

$$
N(A) = \{ \mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0} \}.
$$

<p>Because $\mathbf{x}$ has $n$ entries, $N(A)$ lives inside $\mathbb{R}^n$.</p>

</div>

Pay close attention to the ambient spaces:

- $C(A)$ contains outputs $\mathbf{b}$, so $C(A) \subseteq \mathbb{R}^m$.
- $N(A)$ contains inputs $\mathbf{x}$, so $N(A) \subseteq \mathbb{R}^n$.

When $A$ is rectangular ($m \neq n$), the column space and nullspace do not even live in the same space!

---

## 2. Why $N(A)$ Is a Subspace of $\mathbb{R}^n$

Does the set of solutions to $A\mathbf{x} = \mathbf{0}$ form a genuine vector space inside $\mathbb{R}^n$? Let's check the three subspace conditions from Lesson 12:

1. **Contains the zero vector:** Since $A\mathbf{0} = \mathbf{0}$, we always have $\mathbf{0} \in N(A)$.
2. **Closed under addition:** Suppose $\mathbf{x}_1, \mathbf{x}_2 \in N(A)$, meaning $A\mathbf{x}_1 = \mathbf{0}$ and $A\mathbf{x}_2 = \mathbf{0}$. Then

$$
A(\mathbf{x}_1 + \mathbf{x}_2)
=
A\mathbf{x}_1 + A\mathbf{x}_2
=
\mathbf{0} + \mathbf{0}
=
\mathbf{0}.
$$

So $\mathbf{x}_1 + \mathbf{x}_2 \in N(A)$.

3. **Closed under scalar multiplication:** For any scalar $c \in \mathbb{R}$ and any $\mathbf{x} \in N(A)$,

$$
A(c\mathbf{x}) = c(A\mathbf{x}) = c\mathbf{0} = \mathbf{0}.
$$

So $c\mathbf{x} \in N(A)$.

Therefore, $N(A)$ is *always* a subspace of $\mathbb{R}^n$.

> **Contrast with $A\mathbf{x} = \mathbf{b}$ when $\mathbf{b} \neq \mathbf{0}$:** The solutions to a *nonhomogeneous* equation $A\mathbf{x} = \mathbf{b}$ ($\mathbf{b} \neq \mathbf{0}$) do **not** form a subspace! Why? Because $\mathbf{x} = \mathbf{0}$ gives $A\mathbf{0} = \mathbf{0} \neq \mathbf{b}$, so the solution set misses the origin.

---

## 3. Row Operations Do Not Change $N(A)$

Here is one of the biggest contrasts between the column space and the nullspace.

When we perform elimination on $A$ to reach an echelon form $U$ (or reduced row echelon form $R$):

- We combine rows, swap rows, and scale rows.
- Every row operation is **reversible** (it multiplies on the left by an invertible elimination matrix $E$).
- Because $A\mathbf{x} = \mathbf{0} \iff EA\mathbf{x} = E\mathbf{0} = \mathbf{0}$, the equation $A\mathbf{x} = \mathbf{0}$ and the simplified equation $U\mathbf{x} = \mathbf{0}$ have the **exact same solutions**.

<div class="example">

<div class="example-title">
Example — Same nullspace, different column space
</div>

<p>Consider</p>

$$
A
=
\begin{bmatrix}
1 & 2 \\
2 & 4
\end{bmatrix}.
$$

<p>Subtract $2$ times row 1 from row 2 to reach echelon form $U$:</p>

$$
U
=
\begin{bmatrix}
1 & 2 \\
0 & 0
\end{bmatrix}.
$$

<p>Compare the two subspaces for $A$ and $U$:</p>

<ul>
  <li><strong>Nullspace:</strong> $A\mathbf{x} = \mathbf{0}$ asks for $x_1 + 2x_2 = 0$ and $2x_1 + 4x_2 = 0$. The simplified system $U\mathbf{x} = \mathbf{0}$ asks for $x_1 + 2x_2 = 0$. Both describe the exact same line $x_1 = -2x_2$:</li>
</ul>

$$
N(A) = N(U) = \operatorname{span}\left\{\begin{bmatrix} -2 \\ 1 \end{bmatrix}\right\}.
$$

<ul>
  <li><strong>Column space:</strong> The columns of $A$ span the tilted line $y = 2x$, while the columns of $U$ span the $x$-axis $y = 0$:</li>
</ul>

$$
C(A) \neq C(U)!
$$

</div>

This is worth remembering: **row operations preserve $N(A)$, while changing $C(A)$.** That is why we are always free to eliminate $A$ down to $U$ or $R$ when solving for the nullspace.

---

## 4. Pivot Variables and Free Variables

When we reduce $A$ to echelon form $U$, every column falls into one of two groups:

- Columns containing a pivot correspond to **pivot variables**.
- Columns without a pivot correspond to **free variables**.

Each **free variable** can be chosen to be *any* real number you want. Once you pick values for the free variables, back substitution determines all the pivot variables uniquely.

- If there are **no free variables** (every column has a pivot), then back substitution forces every variable to be $0$, so $N(A) = \{\mathbf{0}\}$.
- If there is **at least one free variable**, you can choose it to be nonzero and produce infinitely many nonzero vectors in $N(A)$.

---

## 5. Visualizing $N(A)$ in $\mathbb{R}^3$

Let's see the three most common geometric shapes for the nullspace inside $\mathbb{R}^3$.

### Case 1: Just the Origin $\{\mathbf{0}\}$

<div class="example">

<div class="example-title">
Example — Only the zero vector
</div>

<p>Let</p>

$$
A
=
\begin{bmatrix}
1 & 0 & 0 \\
0 & 2 & 1 \\
0 & 0 & 3
\end{bmatrix}.
$$

<p>This matrix is already in echelon form, with pivots in all three columns ($1, 2, 3$). There are no free variables.</p>

<p>Solving $A\mathbf{x} = \mathbf{0}$ from the bottom up gives $3x_3 = 0 \implies x_3 = 0$, then $2x_2 + 0 = 0 \implies x_2 = 0$, and finally $x_1 = 0$.</p>

<p>So $N(A) = \{\mathbf{0}\}$—a single point at the origin.</p>

</div>

### Case 2: A Line Through the Origin

<div class="example">

<div class="example-title">
Example — One free variable gives a line
</div>

<p>Let</p>

$$
B
=
\begin{bmatrix}
1 & 2 & 1 \\
0 & 1 & 2
\end{bmatrix}.
$$

<p>Pivots are in columns 1 and 2, so $x_1$ and $x_2$ are pivot variables and $x_3$ is <strong>free</strong>.</p>

<p>From row 2: $x_2 + 2x_3 = 0 \implies x_2 = -2x_3$.</p>

<p>From row 1: $x_1 + 2(-2x_3) + x_3 = 0 \implies x_1 - 3x_3 = 0 \implies x_1 = 3x_3$.</p>

<p>So every vector in $N(B)$ looks like</p>

$$
\mathbf{x}
=
\begin{bmatrix} 3x_3 \\ -2x_3 \\ x_3 \end{bmatrix}
=
x_3 \begin{bmatrix} 3 \\ -2 \\ 1 \end{bmatrix}.
$$

<p>Because $x_3$ can be any real number, $N(B)$ is a <strong>line through the origin</strong> in $\mathbb{R}^3$ pointing in the direction $\begin{bmatrix} 3 \\ -2 \\ 1 \end{bmatrix}$.</p>

</div>

### Case 3: A Plane Through the Origin

<div class="example">

<div class="example-title">
Example — Two free variables give a plane
</div>

<p>Let</p>

$$
C
=
\begin{bmatrix}
1 & 2 & -1 \\
2 & 4 & -2
\end{bmatrix}.
$$

<p>Row 2 is twice row 1, so elimination leaves just one nonzero row:</p>

$$
U
=
\begin{bmatrix}
1 & 2 & -1 \\
0 & 0 & 0
\end{bmatrix}.
$$

<p>The single equation is $x_1 + 2x_2 - x_3 = 0$, which defines a <strong>plane through the origin</strong> in $\mathbb{R}^3$. Here $x_1$ is the only pivot variable, while $x_2$ and $x_3$ are both free:</p>

$$
\mathbf{x}
=
\begin{bmatrix} -2x_2 + x_3 \\ x_2 \\ x_3 \end{bmatrix}
=
x_2 \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}
+
x_3 \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}.
$$

<p>Two independent free variables sweep out a 2D plane inside $\mathbb{R}^3$.</p>

</div>

---

## 6. The Connection to Linear Independence

Look back at the definition of **linear independence** from Lesson 11. The columns $\mathbf{a}_1, \ldots, \mathbf{a}_n$ of $A$ are linearly independent when the equation

$$
x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \cdots + x_n\mathbf{a}_n = \mathbf{0}
$$

has *only* the trivial solution $x_1 = x_2 = \cdots = x_n = 0$.

Rewrite the left-hand side as $A\mathbf{x}$. That equation is literally $A\mathbf{x} = \mathbf{0}$!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>The columns of $A$ are <strong>linearly independent</strong> if and only if the nullspace contains only the zero vector:</p>

$$
N(A) = \{\mathbf{0}\}.
$$

<p>Equivalently, every column of $A$ has a pivot (there are no free variables).</p>

</div>

Whenever you find a *nonzero* vector $\mathbf{x} \in N(A)$, you have actually discovered a recipe for combining the columns of $A$ to cancel each other out—proving they are linearly dependent!

For example, in Case 2 above, $\begin{bmatrix} 3 \\ -2 \\ 1 \end{bmatrix} \in N(B)$ means

$$
3\begin{bmatrix} 1 \\ 0 \end{bmatrix}
-
2\begin{bmatrix} 2 \\ 1 \end{bmatrix}
+
1\begin{bmatrix} 1 \\ 2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

The nullspace is literally the catalog of all dependencies among the columns of $A$.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Is a Nonhomogeneous Solution Set a Subspace?
</div>

<p>Let $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$. Is the set</p>

$$
S = \left\{ \mathbf{x} \in \mathbb{R}^2 : A\mathbf{x} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} \right\}
$$

<p>a subspace of $\mathbb{R}^2$?</p>

<details>

<summary>Show solution</summary>

<p>No. Every subspace must contain the zero vector $\mathbf{0}$. Testing $\mathbf{x} = \mathbf{0}$ gives</p>

$$
A\mathbf{0} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \neq \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

<p>Because $\mathbf{0} \notin S$, the set $S$ is <strong>not</strong> a subspace. (In fact, $S$ is just the single point $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$.)</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Comparing $N(A)$ and $C(A)$ Under Elimination
</div>

<p>For</p>

$$
A
=
\begin{bmatrix}
1 & 3 \\
2 & 6
\end{bmatrix},
$$

<p>reduce $A$ to echelon form $U$. Find $N(A)$ and $N(U)$, and compare $C(A)$ with $C(U)$.</p>

<details>

<summary>Show solution</summary>

<p>Subtract $2$ times row 1 from row 2:</p>

$$
U
=
\begin{bmatrix}
1 & 3 \\
0 & 0
\end{bmatrix}.
$$

<ul>
  <li><strong>Nullspaces:</strong> Both $A\mathbf{x} = \mathbf{0}$ and $U\mathbf{x} = \mathbf{0}$ reduce to $x_1 + 3x_2 = 0$, so $x_1 = -3x_2$. Thus</li>
</ul>

$$
N(A) = N(U) = \operatorname{span}\left\{\begin{bmatrix} -3 \\ 1 \end{bmatrix}\right\},
$$

<p>the exact same line through the origin.</p>

<ul>
  <li><strong>Column spaces:</strong> $C(A)$ is the line $y = 2x$ spanned by $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$, whereas $C(U)$ is the $x$-axis ($y = 0$) spanned by $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$. So $C(A) \neq C(U)$.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Nullspace and Column Independence
</div>

<p>Find $N(A)$ for</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 3 \\
2 & 5 & 7 \\
1 & 1 & 2
\end{bmatrix},
$$

<p>and decide whether the columns of $A$ are linearly independent.</p>

<details>

<summary>Show solution</summary>

<p>Eliminate $A$ to echelon form:</p>

$$
\begin{bmatrix}
1 & 2 & 3 \\
2 & 5 & 7 \\
1 & 1 & 2
\end{bmatrix}
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - R_1}}
\begin{bmatrix}
1 & 2 & 3 \\
0 & 1 & 1 \\
0 & -1 & -1
\end{bmatrix}
\xrightarrow{R_3 \leftarrow R_3 + R_2}
\begin{bmatrix}
1 & 2 & 3 \\
0 & 1 & 1 \\
0 & 0 & 0
\end{bmatrix}.
$$

<p>Pivots are in columns 1 and 2, so $x_3$ is a free variable.</p>

<ul>
  <li>From row 2: $x_2 + x_3 = 0 \implies x_2 = -x_3$.</li>
  <li>From row 1: $x_1 + 2(-x_3) + 3x_3 = 0 \implies x_1 + x_3 = 0 \implies x_1 = -x_3$.</li>
</ul>

<p>Thus</p>

$$
N(A) = \operatorname{span}\left\{\begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}\right\}.
$$

<p>Since $N(A)$ contains nonzero vectors (not just $\{\mathbf{0}\}$), the columns of $A$ are <strong>linearly dependent</strong>. Indeed, $\mathbf{a}_3 = \mathbf{a}_1 + \mathbf{a}_2$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — A Wide Matrix Always Has a Nontrivial Nullspace
</div>

<p>Can a $3 \times 4$ matrix $A$ ever have $N(A) = \{\mathbf{0}\}$? Explain using pivot and free variables.</p>

<details>

<summary>Show solution</summary>

<p>No. A $3 \times 4$ matrix has $3$ rows and $4$ columns.</p>

<p>Each row can contain at most one pivot, so there can be <strong>at most $3$ pivots</strong>. Because there are $4$ columns, at least $4 - 3 = 1$ column must lack a pivot.</p>

<p>That means there is always <strong>at least one free variable</strong>, so $A\mathbf{x} = \mathbf{0}$ always has infinitely many nonzero solutions. Hence $N(A) \neq \{\mathbf{0}\}$. (In terms of columns: $4$ vectors in $\mathbb{R}^3$ must be linearly dependent!)</p>

</details>

</div>

---

## Summary

- The **nullspace** $N(A) = \{ \mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0} \}$ is the set of all solutions to the homogeneous equation $A\mathbf{x} = \mathbf{0}$.
- $N(A)$ is always a **subspace of $\mathbb{R}^n$** (whereas solutions to $A\mathbf{x} = \mathbf{b}$ with $\mathbf{b} \neq \mathbf{0}$ miss the origin and are not subspaces).
- **Row operations do not change $N(A)$**, even though they change $C(A)$: $N(A) = N(U) = N(R)$.
- Eliminating to $U$ splits variables into **pivot variables** and **free variables**. Free variables generate nonzero vectors in $N(A)$.
- Geometrically, $N(A)$ can be $\{\mathbf{0}\}$, a line, a plane, or a larger subspace through the origin in $\mathbb{R}^n$.
- The columns of $A$ are **linearly independent** if and only if $N(A) = \{\mathbf{0}\}$.

---

## What comes next?

That wraps up Module 3! We now know what vector spaces, subspaces, column spaces, and nullspaces are.

In Module 4 (**Basis & Dimension**), we turn these ideas into a sharp computational toolkit. In Lesson 15, **Special Solutions**, we will learn how to reduce $A$ all the way to reduced row echelon form $R$, read off one clean building-block solution for each free variable, assemble the nullspace matrix $N$, and write the complete solution $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n$ to *any* system $A\mathbf{x} = \mathbf{b}$.
