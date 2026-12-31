---
layout: linear-algebra-lesson
title: "Change of Basis"
lesson_number: 36
module: "Module 8 · Linear Transformations"
description: "Describing the same vector in different coordinate systems."
permalink: /linear-algebra/change-of-basis/
---

## Same point, different map

Imagine standing at a coffee shop in a city. You text a friend your location in two different ways:

- Using GPS: *"2 km east, 1 km north."*
- Using the city's tilted avenue grid: *"1 block up Broadway, 2 blocks down Park."*

Did the coffee shop move? Of course not. It is the exact same physical point in the city. What changed was the **coordinate system** you used to describe it.

It is the same with money: 100 dollars and 92 euros (say) are two different numbers representing the exact same purchasing power, translated by an exchange rate.

In linear algebra, a **vector** $\mathbf{v}$ is an arrow in space (or an abstract object like a polynomial). A **coordinate vector** is just the recipe for building $\mathbf{v}$ out of your chosen basis. Change the basis, and the numbers in the recipe change—even though the vector itself never moves!

---

## 1. Coordinate vectors $[\mathbf{v}]_{\mathcal{B}}$

Let $\mathcal{B} = \{\mathbf{b}_1, \mathbf{b}_2, \ldots, \mathbf{b}_n\}$ be an ordered basis of a vector space $V$.

Because a basis spans $V$ and is linearly independent, every vector $\mathbf{v} \in V$ can be written in **one and only one** way as a linear combination of the basis vectors:

$$
\mathbf{v} = c_1\mathbf{b}_1 + c_2\mathbf{b}_2 + \cdots + c_n\mathbf{b}_n.
$$

We collect those unique weights into a column vector called the **coordinate vector of $\mathbf{v}$ relative to $\mathcal{B}$**:

$$
[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} c_1 \\ c_2 \\ \vdots \\ c_n \end{bmatrix}.
$$

In $\mathbb{R}^n$, when we write an ordinary vector like $\mathbf{v} = \begin{bmatrix} 5 \\ 3 \end{bmatrix}$, we are silently using the standard basis $\mathcal{E} = \{\mathbf{e}_1, \mathbf{e}_2\}$:

$$
\begin{bmatrix} 5 \\ 3 \end{bmatrix} = 5\mathbf{e}_1 + 3\mathbf{e}_2.
$$

Notice that the **order** of the basis vectors matters: swapping $\mathbf{b}_1$ and $\mathbf{b}_2$ swaps the entries of $[\mathbf{v}]_{\mathcal{B}}$.

---

## 2. The change-of-basis matrix $P$

Now let $\mathcal{B} = \{\mathbf{b}_1, \mathbf{b}_2, \ldots, \mathbf{b}_n\}$ be a new basis of $\mathbb{R}^n$.

Pack the new basis vectors (written in standard coordinates) into the columns of an $n \times n$ matrix $P$:

<div class="math-scroll">

$$
P = \begin{bmatrix}
| & | & & | \\
\mathbf{b}_1 & \mathbf{b}_2 & \cdots & \mathbf{b}_n \\
| & | & & |
\end{bmatrix}.
$$

</div>

Because the columns of $P$ form a basis of $\mathbb{R}^n$, they are linearly independent, so **$P$ is always invertible**.

Now multiply $P$ by $[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} c_1 \\ \vdots \\ c_n \end{bmatrix}$:

$$
P[\mathbf{v}]_{\mathcal{B}}
= c_1\mathbf{b}_1 + c_2\mathbf{b}_2 + \cdots + c_n\mathbf{b}_n
= \mathbf{v}!
$$

And because $P$ is invertible, we can solve immediately for $[\mathbf{v}]_{\mathcal{B}}$ by multiplying both sides on the left by $P^{-1}$:

$$
[\mathbf{v}]_{\mathcal{B}} = P^{-1}\mathbf{v}.
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Keeping the Direction of $P$ and $P^{-1}$ Straight
</div>

<p>Put the new basis vectors $\mathbf{b}_1, \ldots, \mathbf{b}_n$ as the <strong>columns</strong> of $P$. Then:</p>

<ul>
  <li><strong>$\mathcal{B} \longrightarrow$ standard:</strong> $\mathbf{v} = P[\mathbf{v}]_{\mathcal{B}}$ <em>(expand the recipe into standard coordinates)</em></li>
  <li><strong>standard $\longrightarrow \mathcal{B}$:</strong> $[\mathbf{v}]_{\mathcal{B}} = P^{-1}\mathbf{v}$ <em>(translate standard coordinates into the $\mathcal{B}$-recipe)</em></li>
</ul>

<p>A quick sanity check prevents sign/inverse mix-ups every single time:</p>

$$
P\mathbf{e}_1 = P\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \mathbf{b}_1.
$$

<p>In $\mathcal{B}$-coordinates, the first basis vector is $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Multiplying by $P$ returns $\mathbf{b}_1$ in standard coordinates!</p>

</div>

---

## 3. Worked 2D example with a clean integer inverse

Let our new basis of $\mathbb{R}^2$ be

$$
\mathcal{B} = \left\{
\mathbf{b}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix},\;
\mathbf{b}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}
\right\}.
$$

Build the change-of-basis matrix $P$ by putting $\mathbf{b}_1$ and $\mathbf{b}_2$ in the columns:

$$
P = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}.
$$

Check its determinant: $\det(P) = 2(1) - 1(1) = 1$. That gives a spotless integer inverse:

$$
P^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}.
$$

Now take the vector $\mathbf{v} = \begin{bmatrix} 5 \\ 3 \end{bmatrix}$ (in standard coordinates). What are its coordinates in basis $\mathcal{B}$?

$$
[\mathbf{v}]_{\mathcal{B}}
= P^{-1}\mathbf{v}
= \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}
  \begin{bmatrix} 5 \\ 3 \end{bmatrix}
= \begin{bmatrix} 5 - 3 \\ -5 + 6 \end{bmatrix}
= \begin{bmatrix} 2 \\ 1 \end{bmatrix}.
$$

Let us check by going back to standard coordinates:

$$
P[\mathbf{v}]_{\mathcal{B}}
= 2\mathbf{b}_1 + 1\mathbf{b}_2
= 2\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 1\begin{bmatrix} 1 \\ 1 \end{bmatrix}
= \begin{bmatrix} 5 \\ 3 \end{bmatrix} = \mathbf{v}.
$$

Exact match! To reach the point $(5, 3)$, you can walk *"5 steps east, 3 steps north"*, or you can walk *"2 steps along $\mathbf{b}_1$, 1 step along $\mathbf{b}_2$"*.

---

## 4. Converting between two non-standard bases $\mathcal{B}$ and $\mathcal{C}$

What if your friend is using basis $\mathcal{B}$ and you are using another non-standard basis $\mathcal{C}$?

Think of the standard basis $\mathcal{E}$ as the "hub" (just like converting euros to yen by converting euros → dollars → yen).

Let:
- $B$ be the matrix whose columns are the vectors of $\mathcal{B}$, so $\mathbf{v} = B[\mathbf{v}]_{\mathcal{B}}$.
- $C$ be the matrix whose columns are the vectors of $\mathcal{C}$, so $\mathbf{v} = C[\mathbf{v}]_{\mathcal{C}}$.

Since both expressions describe the **exact same vector** $\mathbf{v}$,

$$
C[\mathbf{v}]_{\mathcal{C}} = B[\mathbf{v}]_{\mathcal{B}}.
$$

Multiply both sides on the left by $C^{-1}$:

$$
[\mathbf{v}]_{\mathcal{C}} = C^{-1} B\, [\mathbf{v}]_{\mathcal{B}}.
$$

Read right to left:
1. Multiply by $B$ to translate from $\mathcal{B}$ to standard coordinates.
2. Multiply by $C^{-1}$ to translate from standard coordinates to $\mathcal{C}$.

<div class="example">

<div class="example-title">
Example — From basis $\mathcal{B}$ directly to basis $\mathcal{C}$
</div>

<p>Keep $\mathcal{B} = \left\{\begin{bmatrix} 2 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \end{bmatrix}\right\}$ from Section 3, and introduce a second basis</p>

$$
\mathcal{C} = \left\{\begin{bmatrix} 1 \\ 2 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix}\right\}.
$$

<p>Then $C = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$ has $\det(C) = 1$, so $C^{-1} = \begin{bmatrix} 1 & 0 \\ -2 & 1 \end{bmatrix}$.</p>

<p>The transition matrix from $\mathcal{B}$ to $\mathcal{C}$ is</p>

$$
C^{-1}B
= \begin{bmatrix} 1 & 0 \\ -2 & 1 \end{bmatrix}
  \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}
= \begin{bmatrix} 2 & 1 \\ -3 & -1 \end{bmatrix}.
$$

<p>Test it on our vector $\mathbf{v} = \begin{bmatrix} 5 \\ 3 \end{bmatrix}$, which had $[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$:</p>

$$
[\mathbf{v}]_{\mathcal{C}}
= \begin{bmatrix} 2 & 1 \\ -3 & -1 \end{bmatrix}
  \begin{bmatrix} 2 \\ 1 \end{bmatrix}
= \begin{bmatrix} 5 \\ -7 \end{bmatrix}.
$$

<p>Check directly:</p>

$$
5\begin{bmatrix} 1 \\ 2 \end{bmatrix} - 7\begin{bmatrix} 0 \\ 1 \end{bmatrix}
= \begin{bmatrix} 5 \\ 10 - 7 \end{bmatrix}
= \begin{bmatrix} 5 \\ 3 \end{bmatrix} = \mathbf{v}!
$$

</div>

---

## 5. How a transformation matrix changes with the basis

Now for the headline formula of this entire module!

Suppose a linear transformation $T : \mathbb{R}^n \to \mathbb{R}^n$ has matrix $A$ in the standard basis:

$$
T(\mathbf{v}) = A\mathbf{v}.
$$

We want the matrix $B = [T]_{\mathcal{B}}$ that represents the **exact same transformation** $T$, but takes its input in $\mathcal{B}$-coordinates and returns its output in $\mathcal{B}$-coordinates.

Let $M$ be the change-of-basis matrix whose columns are the vectors of $\mathcal{B}$ (we switch to the letter $M$ here so it never clashes with the output matrix $B$!).

How do we compute $[T(\mathbf{v})]_{\mathcal{B}}$ starting from $[\mathbf{v}]_{\mathcal{B}}$? Take the three-step detour through the standard basis:

```text
   [v]_B   ───────── B = M⁻¹ A M ─────────►   [T(v)]_B
     │                                           ▲
     │ M  (to standard)                          │ M⁻¹  (back to B)
     ▼                                           │
     v     ────────────── A ──────────────►    T(v)
```

Read that detour right to left:

1. Start with $[\mathbf{v}]_{\mathcal{B}}$.
2. Multiply by **$M$** to translate into standard coordinates: $\mathbf{v} = M[\mathbf{v}]_{\mathcal{B}}$.
3. Multiply by **$A$** to apply the transformation: $T(\mathbf{v}) = A(M[\mathbf{v}]_{\mathcal{B}})$.
4. Multiply by **$M^{-1}$** to translate the output back into $\mathcal{B}$-coordinates: $[T(\mathbf{v})]_{\mathcal{B}} = M^{-1} A M [\mathbf{v}]_{\mathcal{B}}$.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Change of Basis for a Transformation Matrix
</div>

<p>If $A$ is the matrix of $T$ in standard coordinates, and $M$ has the vectors of a new basis $\mathcal{B}$ as its columns, then the matrix of $T$ in the basis $\mathcal{B}$ is</p>

$$
B = M^{-1} A M.
$$

<p>Think of $M^{-1} A M$ as a <strong>sandwich</strong>: <em>translate in ($M$), apply $A$, translate back out ($M^{-1}$)</em>.</p>

</div>

Notice also that multiplying out gives $A = M B M^{-1}$: if you know the simple matrix $B$ in basis $\mathcal{B}$, you can recover $A$ in standard coordinates by translating from standard to $\mathcal{B}$ ($M^{-1}$), applying $B$, and translating back to standard ($M$).

<div class="example">

<div class="example-title">
Example — Watching a messy matrix become diagonal
</div>

<p>Consider the transformation whose standard matrix is</p>

$$
A = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix},
$$

<p>and use our same clean basis $\mathcal{B} = \left\{\begin{bmatrix} 2 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \end{bmatrix}\right\}$, so</p>

$$
M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}
\qquad\text{and}\qquad
M^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}.
$$

<p>Compute $B = M^{-1} A M$ in two steps. First:</p>

$$
AM = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}
     \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}
   = \begin{bmatrix} 6 & 1 \\ 3 & 1 \end{bmatrix}.
$$

<p>Then multiply on the left by $M^{-1}$:</p>

$$
B = M^{-1}(AM)
  = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}
    \begin{bmatrix} 6 & 1 \\ 3 & 1 \end{bmatrix}
  = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}!
$$

<p>What a revelation! That mysterious matrix $A = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}$ is really just a simple stretch: <strong>stretch by $3$ along $\mathbf{b}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$, and leave $\mathbf{b}_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ unchanged!</strong></p>

<p>Let us double-check on $\mathbf{v} = \begin{bmatrix} 5 \\ 3 \end{bmatrix}$ (where $[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$):</p>

<ul>
  <li><strong>Direct route (standard coords):</strong> $A\mathbf{v} = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}\begin{bmatrix} 5 \\ 3 \end{bmatrix} = \begin{bmatrix} 13 \\ 7 \end{bmatrix}$.</li>
  <li><strong>Detour route ($\mathcal{B}$-coords):</strong> $B[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 6 \\ 1 \end{bmatrix}$, and translating back gives $M\begin{bmatrix} 6 \\ 1 \end{bmatrix} = 6\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 1\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 13 \\ 7 \end{bmatrix}$.</li>
</ul>

<p>Identical!</p>

</div>

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Finding Coordinates with a Determinant-$-1$ Basis
</div>

<p>Let $\mathcal{B} = \left\{\begin{bmatrix} 1 \\ 2 \end{bmatrix}, \begin{bmatrix} 2 \\ 3 \end{bmatrix}\right\}$. Find the change-of-basis matrix $P$, its inverse $P^{-1}$, and the coordinate vector $[\mathbf{v}]_{\mathcal{B}}$ for $\mathbf{v} = \begin{bmatrix} 7 \\ 11 \end{bmatrix}$.</p>

<details>

<summary>Show solution</summary>

$$
P = \begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix}.
$$

<p>Its determinant is $\det(P) = 1(3) - 2(2) = -1$, so</p>

$$
P^{-1} = \frac{1}{-1}\begin{bmatrix} 3 & -2 \\ -2 & 1 \end{bmatrix} = \begin{bmatrix} -3 & 2 \\ 2 & -1 \end{bmatrix}.
$$

<p>Multiply by $\mathbf{v}$:</p>

$$
[\mathbf{v}]_{\mathcal{B}} = P^{-1}\mathbf{v}
= \begin{bmatrix} -3 & 2 \\ 2 & -1 \end{bmatrix}\begin{bmatrix} 7 \\ 11 \end{bmatrix}
= \begin{bmatrix} -21 + 22 \\ 14 - 11 \end{bmatrix}
= \begin{bmatrix} 1 \\ 3 \end{bmatrix}.
$$

<p>Check: $1\begin{bmatrix} 1 \\ 2 \end{bmatrix} + 3\begin{bmatrix} 2 \\ 3 \end{bmatrix} = \begin{bmatrix} 7 \\ 11 \end{bmatrix}$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Reflection Across $y = x$ in a Tilted Basis
</div>

<p>Let $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ be reflection across the line $y = x$, and let $\mathcal{B} = \left\{\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ -1 \end{bmatrix}\right\}$.</p>

<ol>
  <li>Compute $B = M^{-1} A M$.</li>
  <li>Explain geometrically why the answer makes complete sense!</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Here $M = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, which has $\det(M) = -2$, so</li>
</ol>

   $$
   M^{-1} = -\frac{1}{2}\begin{bmatrix} -1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}.
   $$

<p>Compute $AM = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$, and then</p>

   $$
   B = M^{-1}(AM)
   = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}
   = \frac{1}{2}\begin{bmatrix} 2 & 0 \\ 0 & -2 \end{bmatrix}
   = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}.
   $$

<ol>
  <li>The first basis vector $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ lies <em>on</em> the mirror line $y = x$, so reflection fixes it ($\times 1$). The second basis vector $\begin{bmatrix} 1 \\ -1 \end{bmatrix}$ is <em>perpendicular</em> to the mirror, so reflection flips it ($\times -1$). In the tilted basis, reflection across $y = x$ looks exactly like reflection across the $x$-axis!</li>
</ol>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Change of Basis in a Polynomial Space
</div>

<p>In $P_1$, consider the standard basis $\mathcal{E} = \{1, x\}$ and the new basis $\mathcal{B} = \{1 + x,\; 1 - x\}$. Find the coordinates of $p(x) = 5 + x$ in the basis $\mathcal{B}$.</p>

<details>

<summary>Show solution</summary>

<p>In standard coordinates $\{1, x\}$, we have $1 + x \leftrightarrow \begin{bmatrix} 1 \\ 1 \end{bmatrix}$, $1 - x \leftrightarrow \begin{bmatrix} 1 \\ -1 \end{bmatrix}$, and $p(x) = 5 + x \leftrightarrow \begin{bmatrix} 5 \\ 1 \end{bmatrix}$.</p>

<p>The change-of-basis matrix is $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, with $P^{-1} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Therefore,</p>

$$
[p]_{\mathcal{B}} = P^{-1}\begin{bmatrix} 5 \\ 1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 5 \\ 1 \end{bmatrix}
= \frac{1}{2}\begin{bmatrix} 6 \\ 4 \end{bmatrix}
= \begin{bmatrix} 3 \\ 2 \end{bmatrix}.
$$

<p>Check: $3(1 + x) + 2(1 - x) = (3 + 2) + (3 - 2)x = 5 + x$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Going Backwards Between Two Bases
</div>

<p>In Section 4, we found the transition matrix from $\mathcal{B}$ to $\mathcal{C}$ was $Q = C^{-1}B = \begin{bmatrix} 2 & 1 \\ -3 & -1 \end{bmatrix}$. Find the transition matrix from $\mathcal{C}$ back to $\mathcal{B}$, and verify it sends $[\mathbf{v}]_{\mathcal{C}} = \begin{bmatrix} 5 \\ -7 \end{bmatrix}$ back to $[\mathbf{v}]_{\mathcal{B}} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.</p>

<details>

<summary>Show solution</summary>

<p>The transition matrix from $\mathcal{C}$ to $\mathcal{B}$ is $B^{-1}C = (C^{-1}B)^{-1} = Q^{-1}$.</p>

<p>Here $\det(Q) = 2(-1) - 1(-3) = -2 + 3 = 1$, so</p>

$$
Q^{-1} = \begin{bmatrix} -1 & -1 \\ 3 & 2 \end{bmatrix}.
$$

<p>Check on $[\mathbf{v}]_{\mathcal{C}} = \begin{bmatrix} 5 \\ -7 \end{bmatrix}$:</p>

$$
Q^{-1}\begin{bmatrix} 5 \\ -7 \end{bmatrix}
= \begin{bmatrix} -1 & -1 \\ 3 & 2 \end{bmatrix}\begin{bmatrix} 5 \\ -7 \end{bmatrix}
= \begin{bmatrix} -5 + 7 \\ 15 - 14 \end{bmatrix}
= \begin{bmatrix} 2 \\ 1 \end{bmatrix} = [\mathbf{v}]_{\mathcal{B}}.
$$

</details>

</div>

---

## Summary

- A **coordinate vector** $[\mathbf{v}]_{\mathcal{B}}$ records the unique weights that build $\mathbf{v}$ from the ordered basis $\mathcal{B}$.
- If $P$ has the basis vectors of $\mathcal{B}$ as its columns, then **$\mathbf{v} = P[\mathbf{v}]_{\mathcal{B}}$** (to standard) and **$[\mathbf{v}]_{\mathcal{B}} = P^{-1}\mathbf{v}$** (to $\mathcal{B}$).
- To convert between two non-standard bases $\mathcal{B}$ and $\mathcal{C}$, route through the standard basis: **$[\mathbf{v}]_{\mathcal{C}} = C^{-1} B\,[\mathbf{v}]_{\mathcal{B}}$**.
- When you switch to a new basis with column matrix $M$, the matrix of a linear transformation changes from $A$ to **$B = M^{-1} A M$** (*translate in, apply $A$, translate back out*).

---

## What comes next?

Look at the relationship we just uncovered:

$$
B = M^{-1} A M.
$$

Two matrices connected this way look completely different entry by entry, yet they are wearing different outfits for the **exact same linear transformation**.

In **Lesson 37: Similar Matrices**, we will discover what stays rock-solid invariant whenever you change basis—and see that diagonalization $A = S\Lambda S^{-1}$ is simply the art of finding the cleanest possible matrix similar to $A$.
