---
layout: linear-algebra-lesson
title: "Gram–Schmidt"
lesson_number: 23
module: "Module 5 · Orthogonality & Least Squares"
description: "Turning independent vectors into an orthogonal basis."
permalink: /linear-algebra/gram-schmidt/
---

## Why we wish every basis were perpendicular

In Lesson 21 and Lesson 22, we solved projections and least squares using the normal equations:

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b},
\qquad
P = A(A^T A)^{-1} A^T.
$$

That worked—but forming and inverting $A^T A$ is tedious by hand and can lose accuracy on a computer.

Now watch what happens if you replace the tilted columns of $A$ with **orthonormal** columns $\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_n$ (stored in a matrix $Q$ with $Q^T Q = I$):

- The messy matrix $A^T A$ vanishes and becomes $Q^T Q = I$.
- The least squares solution becomes effortless: $\hat{\mathbf{x}} = Q^T\mathbf{b}$.
- The projection matrix shrinks to $P = QQ^T$.

No inverse. No elimination. Just dot products!

So here is the natural question:

> **Given any linearly independent vectors $\mathbf{a}_1, \mathbf{a}_2, \dots, \mathbf{a}_n$, can we straighten them into an orthonormal basis $\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_n$ for the exact same subspace?**

Yes! The **Gram–Schmidt process** does it one vector at a time, using nothing more than the projection idea we already mastered.

---

## 1. The magic of an orthonormal basis

Before learning *how* to build an orthonormal basis, let us appreciate why it is worth building.

Suppose $\mathbf{q}_1, \dots, \mathbf{q}_n$ is an orthonormal basis for a subspace $V \subseteq \mathbb{R}^m$, and put those vectors into the columns of an $m \times n$ matrix $Q$.

### Finding coordinates takes only dot products

If a vector $\mathbf{b}$ lies in $V$, then $\mathbf{b} = c_1\mathbf{q}_1 + c_2\mathbf{q}_2 + \cdots + c_n\mathbf{q}_n$. Normally, finding the coordinates $c_i$ requires solving a system of linear equations.

Here, just dot both sides with $\mathbf{q}_i$! Because $\mathbf{q}_i^T\mathbf{q}_j = 0$ for $j \ne i$ and $\mathbf{q}_i^T\mathbf{q}_i = 1$, every term drops out except one:

$$
c_i = \mathbf{q}_i^T\mathbf{b}.
$$

So $\mathbf{b}$ splits immediately into its perpendicular components:

$$
\mathbf{b} = (\mathbf{q}_1^T\mathbf{b})\mathbf{q}_1 + (\mathbf{q}_2^T\mathbf{b})\mathbf{q}_2 + \cdots + (\mathbf{q}_n^T\mathbf{b})\mathbf{q}_n.
$$

### Projections collapse to $QQ^T$

If $\mathbf{b}$ is *not* in $V$, its projection onto $V = C(Q)$ drops $(Q^T Q)^{-1} = I^{-1} = I$ completely:

$$
\hat{\mathbf{x}} = Q^T\mathbf{b},
\qquad
\mathbf{p} = QQ^T\mathbf{b} = (\mathbf{q}_1^T\mathbf{b})\mathbf{q}_1 + (\mathbf{q}_2^T\mathbf{b})\mathbf{q}_2 + \cdots + (\mathbf{q}_n^T\mathbf{b})\mathbf{q}_n.
$$

Look at the beauty of that sum: **projecting onto an orthonormal basis is just adding up the separate 1D projections onto each basis vector!** The vectors do not interfere with each other at all.

---

## 2. The core geometric idea: subtract the shadow

Suppose you are handed two independent vectors $\mathbf{a}_1$ and $\mathbf{a}_2$ in $\mathbb{R}^m$. They span a flat 2D plane, probably meeting at an awkward angle.

How do you build two **orthogonal** vectors $\mathbf{v}_1$ and $\mathbf{v}_2$ that span the exact same plane?

1. **Keep the first vector as it is:**
   $$
   \mathbf{v}_1 = \mathbf{a}_1.
   $$
2. **Strip out the part of $\mathbf{a}_2$ that points along $\mathbf{v}_1$:**
   Drop $\mathbf{a}_2$'s shadow (projection) onto $\mathbf{v}_1$, and keep only the perpendicular error vector!

   $$
   \mathbf{v}_2 = \mathbf{a}_2 - \frac{\mathbf{v}_1^T\mathbf{a}_2}{\mathbf{v}_1^T\mathbf{v}_1}\,\mathbf{v}_1.
   $$

Check two things right away:

- **Are $\mathbf{v}_1$ and $\mathbf{v}_2$ orthogonal?**
  $$
  \mathbf{v}_1^T\mathbf{v}_2 = \mathbf{v}_1^T\mathbf{a}_2 - \frac{\mathbf{v}_1^T\mathbf{a}_2}{\mathbf{v}_1^T\mathbf{v}_1}(\mathbf{v}_1^T\mathbf{v}_1) = 0. \quad \checkmark
  $$
- **Do they span the exact same plane?**
  Because $\mathbf{v}_2$ is a combination of $\mathbf{a}_1$ and $\mathbf{a}_2$ (and conversely $\mathbf{a}_2$ is a combination of $\mathbf{v}_1$ and $\mathbf{v}_2$), $\operatorname{span}\{\mathbf{v}_1, \mathbf{v}_2\} = \operatorname{span}\{\mathbf{a}_1, \mathbf{a}_2\}$. $\checkmark$

Visualize pulling off the shadow: $\mathbf{a}_2$ leans over $\mathbf{a}_1$. Subtracting the shadow stands $\mathbf{v}_2$ straight up at $90^\circ$ to $\mathbf{v}_1$ inside the same plane!

---

## 3. Extending to three (or more) vectors

Now bring in a third independent vector $\mathbf{a}_3$. It generally leans over *both* $\mathbf{v}_1$ and $\mathbf{v}_2$.

Because $\mathbf{v}_1$ and $\mathbf{v}_2$ are already orthogonal to each other, we simply subtract $\mathbf{a}_3$'s shadow onto $\mathbf{v}_1$ **and** its shadow onto $\mathbf{v}_2$:

$$
\mathbf{v}_3
=
\mathbf{a}_3
- \frac{\mathbf{v}_1^T\mathbf{a}_3}{\mathbf{v}_1^T\mathbf{v}_1}\,\mathbf{v}_1
- \frac{\mathbf{v}_2^T\mathbf{a}_3}{\mathbf{v}_2^T\mathbf{v}_2}\,\mathbf{v}_2.
$$

Why does $\mathbf{v}_3$ end up perpendicular to both? When you dot $\mathbf{v}_3$ with $\mathbf{v}_1$, the $\mathbf{v}_2$ term vanishes (since $\mathbf{v}_1^T\mathbf{v}_2 = 0$), and the $\mathbf{v}_1$ term cancels $\mathbf{v}_1^T\mathbf{a}_3$—giving $0$! The exact same cancellation happens when you dot with $\mathbf{v}_2$.

### Normalizing at the end

To turn the orthogonal vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ into **orthonormal** vectors $\mathbf{q}_1, \dots, \mathbf{q}_n$, just divide each one by its length:

$$
\mathbf{q}_i = \frac{\mathbf{v}_i}{\|\mathbf{v}_i\|}.
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea · The Gram–Schmidt Algorithm
</div>

<p>Given linearly independent vectors $\mathbf{a}_1, \mathbf{a}_2, \dots, \mathbf{a}_n$:</p>

<ol>
  <li>Build orthogonal vectors one by one by subtracting projections onto all previous $\mathbf{v}_i$:</li>
</ol>

   <div class="math-scroll">

   $$
   \begin{aligned}
   \mathbf{v}_1 &= \mathbf{a}_1, \\
   \mathbf{v}_2 &= \mathbf{a}_2 - \frac{\mathbf{v}_1^T\mathbf{a}_2}{\mathbf{v}_1^T\mathbf{v}_1}\mathbf{v}_1, \\
   \mathbf{v}_k &= \mathbf{a}_k - \sum_{i=1}^{k-1} \frac{\mathbf{v}_i^T\mathbf{a}_k}{\mathbf{v}_i^T\mathbf{v}_i}\mathbf{v}_i \qquad (k = 2, \dots, n).
   \end{aligned}
   $$

   </div>

<ol>
  <li>Normalize each vector to length $1$: $\mathbf{q}_k = \mathbf{v}_k / \|\mathbf{v}_k\|$.</li>
</ol>

<p>At every stage $k$, the new vectors span the exact same subspace as the originals: $\operatorname{span}\{\mathbf{q}_1, \dots, \mathbf{q}_k\} = \operatorname{span}\{\mathbf{a}_1, \dots, \mathbf{a}_k\}$.</p>

</div>

**Tip for calculations:** By hand, it is usually cleaner to leave out square roots until the very last step (using $\mathbf{v}_i$ first, then dividing by $\|\mathbf{v}_i\|$ at the end). If you prefer normalizing at each step as you go, the formula becomes even shorter because $\mathbf{q}_i^T\mathbf{q}_i = 1$:

$$
\mathbf{v}_k = \mathbf{a}_k - \sum_{i=1}^{k-1} (\mathbf{q}_i^T\mathbf{a}_k)\mathbf{q}_i,
\qquad
\mathbf{q}_k = \frac{\mathbf{v}_k}{\|\mathbf{v}_k\|}.
$$

---

## 4. Worked example: orthonormalizing three vectors in $\mathbb{R}^3$

<div class="example">

<div class="example-title">
Example · Gram–Schmidt in $\mathbb{R}^3$
</div>

<p>Apply the Gram–Schmidt process to</p>

$$
\mathbf{a}_1 = \begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix},
\qquad
\mathbf{a}_2 = \begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix},
\qquad
\mathbf{a}_3 = \begin{bmatrix} 5 \\ 1 \\ -1 \end{bmatrix}.
$$

<strong>Step 1: Keep $\mathbf{v}_1 = \mathbf{a}_1$.</strong>

$$
\mathbf{v}_1 = \begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix},
\qquad
\mathbf{v}_1^T\mathbf{v}_1 = 4 + 1 + 4 = 9.
$$

<strong>Step 2: Subtract the projection of $\mathbf{a}_2$ onto $\mathbf{v}_1$.</strong>

$$
\mathbf{v}_1^T\mathbf{a}_2 = (2)(0) + (1)(3) + (2)(3) = 9,
\qquad
\frac{\mathbf{v}_1^T\mathbf{a}_2}{\mathbf{v}_1^T\mathbf{v}_1} = \frac{9}{9} = 1.
$$

<p>So</p>

$$
\mathbf{v}_2
=
\mathbf{a}_2 - 1\mathbf{v}_1
=
\begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix} - \begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix}
=
\begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix}.
$$

<p>Check: $\mathbf{v}_1^T\mathbf{v}_2 = -4 + 2 + 2 = 0$, and $\mathbf{v}_2^T\mathbf{v}_2 = 4 + 4 + 1 = 9$.</p>

<strong>Step 3: Subtract the projections of $\mathbf{a}_3$ onto $\mathbf{v}_1$ and $\mathbf{v}_2$.</strong>

$$
\frac{\mathbf{v}_1^T\mathbf{a}_3}{\mathbf{v}_1^T\mathbf{v}_1} = \frac{10 + 1 - 2}{9} = \frac{9}{9} = 1,
\qquad
\frac{\mathbf{v}_2^T\mathbf{a}_3}{\mathbf{v}_2^T\mathbf{v}_2} = \frac{-10 + 2 - 1}{9} = \frac{-9}{9} = -1.
$$

<p>So</p>

$$
\mathbf{v}_3
=
\mathbf{a}_3 - (1)\mathbf{v}_1 - (-1)\mathbf{v}_2
=
\begin{bmatrix} 5 \\ 1 \\ -1 \end{bmatrix}
- \begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix}
+ \begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 1 \\ 2 \\ -2 \end{bmatrix}.
$$

<p>Check: $\mathbf{v}_1^T\mathbf{v}_3 = 2 + 2 - 4 = 0$, $\mathbf{v}_2^T\mathbf{v}_3 = -2 + 4 - 2 = 0$, and $\mathbf{v}_3^T\mathbf{v}_3 = 1 + 4 + 4 = 9$.</p>

<strong>Step 4: Normalize each vector to length $1$.</strong>

<p>All three vectors have length $\sqrt{9} = 3$, so dividing by $3$ yields the orthonormal basis:</p>

$$
\mathbf{q}_1 = \frac{1}{3}\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix},
\qquad
\mathbf{q}_2 = \frac{1}{3}\begin{bmatrix} -2 \\ 2 \\ 1 \end{bmatrix},
\qquad
\mathbf{q}_3 = \frac{1}{3}\begin{bmatrix} 1 \\ 2 \\ -2 \end{bmatrix}.
$$

<p>Check unit lengths: $\|\mathbf{q}_1\|^2 = \|\mathbf{q}_2\|^2 = \|\mathbf{q}_3\|^2 = \frac{9}{9} = 1$.</p>

<p>Check pairwise orthogonality: $\mathbf{q}_1^T\mathbf{q}_2 = \mathbf{q}_1^T\mathbf{q}_3 = \mathbf{q}_2^T\mathbf{q}_3 = 0$.</p>

</div>

---

## 5. What if the input vectors are linearly dependent?

What happens if we feed Gram–Schmidt a vector $\mathbf{a}_k$ that is **redundant**—meaning $\mathbf{a}_k$ already lies inside $\operatorname{span}\{\mathbf{a}_1, \dots, \mathbf{a}_{k-1}\}$?

Think geometrically: if a vector already lies *flat on the floor*, what is its shadow on the floor? **Itself!** When you subtract a vector from itself, you get the **zero vector**:

$$
\mathbf{v}_k = \mathbf{a}_k - \operatorname{proj}_{\operatorname{span}\{\mathbf{v}_1, \dots, \mathbf{v}_{k-1}\}}(\mathbf{a}_k) = \mathbf{0}.
$$

Since you cannot divide by $\|\mathbf{0}\| = 0$, you simply **discard $\mathbf{v}_k = \mathbf{0}$** and move on to the next input vector $\mathbf{a}_{k+1}$!

So Gram–Schmidt automatically detects linear dependence: the nonzero vectors it keeps form an orthonormal basis for the exact same span as the original list.

---

## 6. Two practical remarks

1. **Order matters.** If you feed the same vectors into Gram–Schmidt in a different order, you get a *different* orthonormal basis—still spanning the exact same subspace, just rotated inside it.
2. **Numerical stability in computers (Modified Gram–Schmidt).** In exact arithmetic, subtracting all projections at once from $\mathbf{a}_k$ gives the exact same $\mathbf{v}_k$ as subtracting them sequentially—updating the working vector $\mathbf{w} \leftarrow \mathbf{w} - (\mathbf{q}_i^T\mathbf{w})\mathbf{q}_i$ after each step $i$. In floating-point arithmetic, updating sequentially (called **modified Gram–Schmidt**) keeps rounding errors from making the final vectors lose orthogonality.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Gram–Schmidt in $\mathbb{R}^2$
</div>

<p>Apply Gram–Schmidt to $\mathbf{a}_1 = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$ and $\mathbf{a}_2 = \begin{bmatrix} -1 \\ 7 \end{bmatrix}$ to obtain an orthonormal basis $\mathbf{q}_1, \mathbf{q}_2$ for $\mathbb{R}^2$. Verify orthonormality.</p>

<details>

<summary>Show solution</summary>

<p>Set $\mathbf{v}_1 = \mathbf{a}_1 = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$, so $\mathbf{v}_1^T\mathbf{v}_1 = 9 + 16 = 25$.</p>

<p>Compute $\mathbf{v}_1^T\mathbf{a}_2 = (3)(-1) + (4)(7) = 25$. Subtract the projection:</p>

$$
\mathbf{v}_2 = \mathbf{a}_2 - \frac{25}{25}\mathbf{v}_1 = \begin{bmatrix} -1 \\ 7 \end{bmatrix} - \begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} -4 \\ 3 \end{bmatrix}.
$$

<p>Both vectors have length $\sqrt{25} = 5$. Normalize:</p>

$$
\mathbf{q}_1 = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix},
\qquad
\mathbf{q}_2 = \frac{1}{5}\begin{bmatrix} -4 \\ 3 \end{bmatrix}.
$$

<p>Verify: $\|\mathbf{q}_1\|^2 = \|\mathbf{q}_2\|^2 = \frac{25}{25} = 1$, and $\mathbf{q}_1^T\mathbf{q}_2 = \frac{-12 + 12}{25} = 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Orthonormal Basis + Effortless Projection
</div>

<ol>
  <li>Find an orthonormal basis $\mathbf{q}_1, \mathbf{q}_2$ for the plane spanned by $\mathbf{a}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$ and $\mathbf{a}_2 = \begin{bmatrix} 3 \\ 3 \\ 0 \end{bmatrix}$.</li>
  <li>Without computing $(A^T A)^{-1}$, project $\mathbf{b} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}$ onto that plane using $QQ^T\mathbf{b}$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Take $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$, with $\mathbf{v}_1^T\mathbf{v}_1 = 9$.</li>
</ol>

<p>Compute $\mathbf{v}_1^T\mathbf{a}_2 = 3 + 6 + 0 = 9$. Subtract the projection:</p>

   $$
   \mathbf{v}_2 = \begin{bmatrix} 3 \\ 3 \\ 0 \end{bmatrix} - \frac{9}{9}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}.
   $$

<p>Since $\|\mathbf{v}_1\| = \|\mathbf{v}_2\| = 3$:</p>

   $$
   \mathbf{q}_1 = \frac{1}{3}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix},
   \qquad
   \mathbf{q}_2 = \frac{1}{3}\begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}.
   $$

<ol>
  <li>Compute the two dot products with $\mathbf{b} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}$:</li>
</ol>

   $$
   \mathbf{q}_1^T\mathbf{b} = \frac{3 + 6 + 6}{3} = 5,
   \qquad
   \mathbf{q}_2^T\mathbf{b} = \frac{6 + 3 - 6}{3} = 1.
   $$

<p>Therefore the projection is:</p>

   $$
   \mathbf{p} = 5\mathbf{q}_1 + 1\mathbf{q}_2
   = \frac{5}{3}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} + \frac{1}{3}\begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}
   = \begin{bmatrix} 7/3 \\ 11/3 \\ 8/3 \end{bmatrix}.
   $$

<p>Quick check: $\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 2/3 \\ -2/3 \\ 1/3 \end{bmatrix}$ satisfies $\mathbf{q}_1^T\mathbf{e} = 0$ and $\mathbf{q}_2^T\mathbf{e} = 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Three Vectors in $\mathbb{R}^3$
</div>

<p>Apply Gram–Schmidt to</p>

$$
\mathbf{a}_1 = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix},
\qquad
\mathbf{a}_2 = \begin{bmatrix} 6 \\ 0 \\ 3 \end{bmatrix},
\qquad
\mathbf{a}_3 = \begin{bmatrix} -1 \\ 5 \\ -1 \end{bmatrix},
$$

<p>and verify that the resulting vectors $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3$ are orthonormal.</p>

<details>

<summary>Show solution</summary>

<ol>
  <li>$\mathbf{v}_1 = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}$, with $\mathbf{v}_1^T\mathbf{v}_1 = 4 + 1 + 4 = 9$.</li>
</ol>

<ol>
  <li>$\mathbf{v}_1^T\mathbf{a}_2 = 12 + 0 + 6 = 18$, so $\frac{18}{9} = 2$:</li>
</ol>

   $$
   \mathbf{v}_2 = \begin{bmatrix} 6 \\ 0 \\ 3 \end{bmatrix} - 2\begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 2 \\ -1 \end{bmatrix},
   \qquad \mathbf{v}_2^T\mathbf{v}_2 = 9.
   $$

<ol>
  <li>$\mathbf{v}_1^T\mathbf{a}_3 = -2 - 5 - 2 = -9$ (ratio $-1$), and $\mathbf{v}_2^T\mathbf{a}_3 = -2 + 10 + 1 = 9$ (ratio $1$):</li>
</ol>

   $$
   \mathbf{v}_3
   = \begin{bmatrix} -1 \\ 5 \\ -1 \end{bmatrix}
   - (-1)\begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}
   - (1)\begin{bmatrix} 2 \\ 2 \\ -1 \end{bmatrix}
   = \begin{bmatrix} -1 \\ 2 \\ 2 \end{bmatrix},
   \qquad \mathbf{v}_3^T\mathbf{v}_3 = 9.
   $$

<ol>
  <li>Normalize by dividing by $3$:</li>
</ol>

   $$
   \mathbf{q}_1 = \frac{1}{3}\begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix},
   \qquad
   \mathbf{q}_2 = \frac{1}{3}\begin{bmatrix} 2 \\ 2 \\ -1 \end{bmatrix},
   \qquad
   \mathbf{q}_3 = \frac{1}{3}\begin{bmatrix} -1 \\ 2 \\ 2 \end{bmatrix}.
   $$

<p>Verify: each has squared norm $\frac{9}{9} = 1$, and $\mathbf{q}_1^T\mathbf{q}_2 = \frac{4-2-2}{9} = 0$, $\mathbf{q}_1^T\mathbf{q}_3 = \frac{-2-2+4}{9} = 0$, $\mathbf{q}_2^T\mathbf{q}_3 = \frac{-2+4-2}{9} = 0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Detecting Dependence with Gram–Schmidt
</div>

<p>Run Gram–Schmidt on</p>

$$
\mathbf{a}_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix},
\qquad
\mathbf{a}_2 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix},
\qquad
\mathbf{a}_3 = \begin{bmatrix} 3 \\ 4 \\ 3 \end{bmatrix}.
$$

<p>Show that $\mathbf{v}_3 = \mathbf{0}$ and explain why.</p>

<details>

<summary>Show solution</summary>

<ol>
  <li>$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}$, with $\mathbf{v}_1^T\mathbf{v}_1 = 2$.</li>
</ol>

<ol>
  <li>$\mathbf{v}_1^T\mathbf{a}_2 = 1 + 0 + 1 = 2$, so</li>
</ol>

   $$
   \mathbf{v}_2 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} - \frac{2}{2}\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 2 \\ 0 \end{bmatrix},
   \qquad \mathbf{v}_2^T\mathbf{v}_2 = 4.
   $$

<ol>
  <li>Compute the projections of $\mathbf{a}_3$ onto $\mathbf{v}_1$ and $\mathbf{v}_2$:</li>
</ol>

   $$
   \frac{\mathbf{v}_1^T\mathbf{a}_3}{\mathbf{v}_1^T\mathbf{v}_1} = \frac{3 + 0 + 3}{2} = 3,
   \qquad
   \frac{\mathbf{v}_2^T\mathbf{a}_3}{\mathbf{v}_2^T\mathbf{v}_2} = \frac{0 + 8 + 0}{4} = 2.
   $$

<p>Subtract both shadows:</p>

   $$
   \mathbf{v}_3
   = \begin{bmatrix} 3 \\ 4 \\ 3 \end{bmatrix}
   - 3\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
   - 2\begin{bmatrix} 0 \\ 2 \\ 0 \end{bmatrix}
   = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}.
   $$

<p>Why did $\mathbf{0}$ appear? Because $\mathbf{a}_3 = \mathbf{a}_1 + 2\mathbf{a}_2$—it already lay inside $\operatorname{span}\{\mathbf{a}_1, \mathbf{a}_2\}$, so the vectors are linearly dependent!</p>

</details>

</div>

---

## Summary

- With an **orthonormal basis** (columns of $Q$, so $Q^T Q = I$), coordinates are simple dot products $c_i = \mathbf{q}_i^T\mathbf{b}$ and projection becomes $P = QQ^T$—no inverse needed.
- **Gram–Schmidt** converts any independent vectors $\mathbf{a}_1, \dots, \mathbf{a}_n$ into orthogonal vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ by subtracting each new vector's projections onto all previous orthogonal vectors.
- Dividing by $\|\mathbf{v}_k\|$ produces orthonormal vectors $\mathbf{q}_k$ spanning the exact same subspaces at every step.
- If a vector $\mathbf{a}_k$ is linearly dependent on the earlier vectors, Gram–Schmidt produces $\mathbf{v}_k = \mathbf{0}$, which you simply discard.

---

## What comes next?

Remember back in Module 2 when we recorded the steps of Gaussian elimination in a matrix factorization **$A = LU$**?

Now we are about to do the exact same magic for Gram–Schmidt! Every coefficient we computed while straightening the columns of $A$ slots neatly into an upper triangular matrix $R$, producing one of the most famous factorizations in numerical linear algebra:

$$
A = QR.
$$

See you in Lesson 24: **QR Factorization**.
