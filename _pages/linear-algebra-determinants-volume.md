---
layout: linear-algebra-lesson
title: "Determinants and Volume"
lesson_number: 28
module: "Module 6 · Determinants"
description: "Determinants as geometric scaling factors."
permalink: /linear-algebra/determinants-volume/
---

## Closing the loop

We began Module 6 with a geometric picture: for a $2 \times 2$ matrix, $|\det(A)|$ is the area of the parallelogram spanned by its columns.

Then we stepped back and built the algebra from three simple rules: $\det(I) = 1$, row swaps flip the sign, and linearity in each row separately.

Now let us bring geometry and algebra completely together! In this final lesson of Module 6, we will see:

1. **why** $|\det(A)|$ equals the volume of the box in *every* dimension,
2. why orthogonal matrices have $|\det(Q)| = 1$ (and how that links to $A = QR$),
3. how **Cramer's rule** solves $A\mathbf{x} = \mathbf{b}$ as a ratio of volumes, and
4. how determinants power the **cross product** in 3D and the **Jacobian** in calculus.

---

## 1. Why $|\det(A)|$ equals the volume of the box

Take any $n \times n$ matrix $A$ and think of its rows as $n$ edge vectors starting at the origin. Together they form an $n$-dimensional box—a parallelogram in 2D, a parallelepiped in 3D, and a hyper-box in $\mathbb{R}^n$.

Let $V(A)$ be the **signed volume** of that box (positive or negative depending on orientation). Now check whether $V(A)$ obeys the **exact three defining rules** from Lesson 26!

1. **Rule 1 — Unit box:** When $A = I$, the edges are the standard unit vectors $\mathbf{e}_1, \ldots, \mathbf{e}_n$. They form the unit cube, whose volume is $1$:

   $$
   V(I) = 1.
   $$

2. **Rule 2 — Swapping two edges:** Exchanging two edge vectors produces the exact same physical box, but reverses its orientation (handedness), so $V(A)$ flips sign.
3. **Rule 3 — Linearity in one edge:**
   - Stretch one edge by a factor $t$ while keeping all others fixed, and the volume stretches by $t$.
   - Even better: **shearing**—sliding the top edge parallel to the base—does not change the base or the perpendicular height, so **volume stays completely unchanged**!

<svg
  width="600"
  height="230"
  viewBox="0 0 600 230"
  style="max-width:100%;display:block;margin:24px auto;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <defs>
    <marker id="vol-dark" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#111827"/>
    </marker>
    <marker id="vol-slate" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#64748b"/>
    </marker>
  </defs>

  <!-- Left panel: Rectangle (base = 2u = 84px, height = 2u = 84px) -->
  <polygon points="65,175 149,175 149,91 65,91" fill="#e2e8f0" fill-opacity="0.7" stroke="#334155" stroke-width="1.5"/>
  <line x1="65" y1="175" x2="146" y2="175" stroke="#111827" stroke-width="2.5" marker-end="url(#vol-dark)"/>
  <line x1="65" y1="175" x2="65" y2="94" stroke="#64748b" stroke-width="2.5" marker-end="url(#vol-slate)"/>
  <text x="107" y="138" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">Area = 4</text>
  <text x="107" y="195" font-size="11" fill="#111827" text-anchor="middle">base u = 2</text>
  <text x="45" y="137" font-size="11" fill="#64748b" text-anchor="middle">h = 2</text>
  <text x="107" y="65" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Rectangle</text>

  <!-- Middle arrow -->
  <line x1="195" y1="133" x2="275" y2="133" stroke="#111827" stroke-width="2" marker-end="url(#vol-dark)"/>
  <text x="235" y="121" font-size="12" font-weight="700" fill="#111827" text-anchor="middle">Shear</text>
  <text x="235" y="151" font-size="11" fill="#64748b" text-anchor="middle">v → v + u</text>

  <!-- Right panel: Parallelogram (base = 2u = 84px, shear +2u = 84px, height = 2u = 84px) -->
  <polygon points="325,175 409,175 493,91 409,91" fill="#cbd5e1" fill-opacity="0.65" stroke="#334155" stroke-width="1.5"/>
  <line x1="325" y1="175" x2="406" y2="175" stroke="#111827" stroke-width="2.5" marker-end="url(#vol-dark)"/>
  <line x1="325" y1="175" x2="407" y2="93" stroke="#64748b" stroke-width="2.5" marker-end="url(#vol-slate)"/>
  <!-- Height line -->
  <line x1="409" y1="91" x2="409" y2="175" stroke="#334155" stroke-width="1.5" stroke-dasharray="4,4"/>
  <rect x="401" y="167" width="8" height="8" fill="none" stroke="#334155" stroke-width="1"/>
  <text x="415" y="138" font-size="11" fill="#334155">h = 2</text>
  <text x="438" y="114" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">Area = 4</text>
  <text x="367" y="195" font-size="11" fill="#111827" text-anchor="middle">base u = 2</text>
  <text x="409" y="65" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Sheared Parallelogram</text>
</svg>

Because those three properties **uniquely** define the determinant, signed volume $V(A)$ *must* equal $\det(A)$!

And since $\det(A^T) = \det(A)$, it doesn't matter whether you build the box from the **rows** of $A$ or the **columns** of $A$—both boxes have the exact same volume!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For any square $n \times n$ matrix $A$, the volume of the box spanned by its rows (or its columns) is</p>

$$
\text{Volume} = |\det(A)|.
$$

<p>In 2D, the <strong>triangle</strong> formed by the origin and two vectors $\mathbf{u}, \mathbf{v}$ is half a parallelogram, so its area is $\frac{1}{2}|\det[\mathbf{u}\ \mathbf{v}]|$.</p>

</div>

<div class="example">

<div class="example-title">
Example 1 — Volume of a 3D parallelepiped
</div>

<p>Find the volume of the box in $\mathbb{R}^3$ formed by the three vectors</p>

$$
\mathbf{w} = \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix},
\qquad
\mathbf{u} = \begin{bmatrix} 1 \\ 3 \\ 0 \end{bmatrix},
\qquad
\mathbf{v} = \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix}.
$$

<p>Place them as the rows of a matrix and expand along Row 1:</p>

$$
\det \begin{bmatrix}
2 & 0 & 1 \\
1 & 3 & 0 \\
0 & 1 & 2
\end{bmatrix}
=
2(6 - 0) - 0 + 1(1 - 0)
=
12 + 1
=
13.
$$

<p>The box has volume $13$!</p>

</div>

---

## 2. Composition multiplies scaling factors

In Lesson 26, we learned the product rule:

$$
\det(AB) = \det(A)\det(B).
$$

Now look at what it says geometrically! Take *any* region $\Omega$ in $\mathbb{R}^n$ with volume $\operatorname{Vol}(\Omega)$.

- First, apply $B$: the new region $B(\Omega)$ has volume $|\det(B)| \cdot \operatorname{Vol}(\Omega)$.
- Next, apply $A$: the final region $A(B(\Omega))$ has volume $|\det(A)| \cdot |\det(B)| \cdot \operatorname{Vol}(\Omega)$.

So the combined transformation $AB$ scales every volume by $|\det(A)\det(B)| = |\det(AB)|$!

---

## 3. Orthogonal matrices: $|\det(Q)| = 1$

In Module 5, we met **orthogonal matrices** $Q$, which satisfy

$$
Q^T Q = I.
$$

Taking determinants of both sides (as we proved in Lesson 26, Exercise 4):

$$
\det(Q^T)\det(Q) = \det(I) = 1
\quad\Longrightarrow\quad
\bigl(\det(Q)\bigr)^2 = 1
\quad\Longrightarrow\quad
\det(Q) = \pm 1.
$$

This matches our intuition perfectly! Orthogonal matrices preserve all lengths and angles, so they **never change area or volume**:

- **$\det(Q) = +1$:** a **rotation** (rigid motion that preserves orientation). For example, in 2D:

  $$
  R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix},
  \qquad
  \det(R_\theta) = \cos^2\theta + \sin^2\theta = +1.
  $$

- **$\det(Q) = -1$:** a **reflection** (or rotation combined with an odd number of reflections—flips orientation). For example,

  $$
  F = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix},
  \qquad
  \det(F) = -1.
  $$

### Connection to QR factorization

In Module 5, we factored $A = QR$ using Gram–Schmidt. Now take determinants!

$$
|\det(A)| = |\det(Q)|\,|\det(R)| = 1 \cdot |r_{11} r_{22} \cdots r_{nn}| = |r_{11} r_{22} \cdots r_{nn}|.
$$

Why is that so beautiful? Because the diagonal entries of $R$ are literally the **perpendicular heights** of each new column vector above the subspace spanned by the previous columns! Volume equals base $\times$ height $\times$ height $\times \cdots$, which is $|r_{11} r_{22} \cdots r_{nn}|$!

---

## 4. Cramer's rule: solving $A\mathbf{x} = \mathbf{b}$ with volumes

Determinants even give a direct formula for every single unknown $x_j$ in $A\mathbf{x} = \mathbf{b}$ (assuming $\det(A) \neq 0$).

Replace **column $j$** of the identity matrix $I$ with the solution vector $\mathbf{x}$. For example, in $3 \times 3$ with $j = 1$:

<div class="math-scroll">

$$
\begin{bmatrix}
\mathbf{a}_1 & \mathbf{a}_2 & \mathbf{a}_3
\end{bmatrix}
\begin{bmatrix}
x_1 & 0 & 0 \\
x_2 & 1 & 0 \\
x_3 & 0 & 1
\end{bmatrix}
=
\begin{bmatrix}
A\mathbf{x} & \mathbf{a}_2 & \mathbf{a}_3
\end{bmatrix}
=
\begin{bmatrix}
\mathbf{b} & \mathbf{a}_2 & \mathbf{a}_3
\end{bmatrix}
=
B_1.
$$

</div>

Now take the determinant of both sides using $\det(AB) = \det(A)\det(B)$!

- The middle matrix is lower triangular with diagonal entries $x_1, 1, 1$, so its determinant is simply $x_1$!
- Therefore, $\det(A) \cdot x_1 = \det(B_1)$!

The exact same trick works for any column $j$:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Cramer's Rule
</div>

<p>If $A$ is invertible ($\det(A) \neq 0$), the solution to $A\mathbf{x} = \mathbf{b}$ is</p>

$$
x_j = \frac{\det(B_j)}{\det(A)},
$$

<p>where $B_j$ is the matrix $A$ with its <strong>$j$-th column replaced by $\mathbf{b}$</strong>.</p>

</div>

### Why does this look like a ratio of volumes?

Think of $2 \times 2$! Since $\mathbf{b} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2$, the parallelogram formed by $(\mathbf{b}, \mathbf{a}_2)$ is just $(x_1\mathbf{a}_1, \mathbf{a}_2)$ **sheared** by adding $x_2\mathbf{a}_2$. Shearing preserves area! So:

$$
\frac{\det(B_1)}{\det(A)}
=
\frac{\text{signed area}(\mathbf{b}, \mathbf{a}_2)}{\text{signed area}(\mathbf{a}_1, \mathbf{a}_2)}
=
\frac{x_1 \cdot \text{signed area}(\mathbf{a}_1, \mathbf{a}_2)}{\text{signed area}(\mathbf{a}_1, \mathbf{a}_2)}
=
x_1.
$$

<div class="example">

<div class="example-title">
Example 2 — Solving a $2 \times 2$ system with Cramer's rule
</div>

<p>Solve</p>

$$
\begin{aligned}
2x + y &= 7, \\
x + 3y &= 6.
\end{aligned}
$$

<p>Here $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$ and $\mathbf{b} = \begin{bmatrix} 7 \\ 6 \end{bmatrix}$. Compute three tiny determinants:</p>

$$
\det(A) = (2)(3) - (1)(1) = 5,
$$

$$
\det(B_1) = \det \begin{bmatrix} 7 & 1 \\ 6 & 3 \end{bmatrix} = 21 - 6 = 15,
\qquad
\det(B_2) = \det \begin{bmatrix} 2 & 7 \\ 1 & 6 \end{bmatrix} = 12 - 7 = 5.
$$

<p>Divide:</p>

$$
x = \frac{15}{5} = 3,
\qquad
y = \frac{5}{5} = 1.
$$

<p>Quick check: $2(3) + 1 = 7$ and $3 + 3(1) = 6$. Exact!</p>

</div>

*(Practical note: just like the adjugate formula, Cramer's rule is great for theory, geometry, and small symbolic systems—but Gaussian elimination is far faster for large numerical systems!)*

---

## 5. Two famous bridges: cross product and Jacobian

Determinants show up everywhere beyond linear algebra. Here are two of the most famous appearances.

### The cross product in $\mathbb{R}^3$

Given two vectors $\mathbf{u} = (u_1, u_2, u_3)$ and $\mathbf{v} = (v_1, v_2, v_3)$ in $\mathbb{R}^3$, their **cross product** $\mathbf{u} \times \mathbf{v}$ is a vector perpendicular to both $\mathbf{u}$ and $\mathbf{v}$, whose length equals the area of the parallelogram they form!

It is neatly remembered as a formal $3 \times 3$ determinant:

$$
\mathbf{u} \times \mathbf{v}
=
\det \begin{bmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
u_1 & u_2 & u_3 \\
v_1 & v_2 & v_3
\end{bmatrix}.
$$

Take the dot product with a third vector $\mathbf{w} = (w_1, w_2, w_3)$—replacing the top row $\mathbf{i}, \mathbf{j}, \mathbf{k}$ with $w_1, w_2, w_3$—and you get the **scalar triple product**:

$$
\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})
=
\det \begin{bmatrix}
w_1 & w_2 & w_3 \\
u_1 & u_2 & u_3 \\
v_1 & v_2 & v_3
\end{bmatrix},
$$

which is literally the **signed volume** of the parallelepiped! Check with Example 1: for $\mathbf{u} = (1, 3, 0)$ and $\mathbf{v} = (0, 1, 2)$,

$$
\mathbf{u} \times \mathbf{v} = (6, -2, 1),
\qquad
\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v}) = 2(6) + 0(-2) + 1(1) = 13!
$$

### The Jacobian in multivariable calculus

When a curved coordinate transformation changes variables from $(r, \theta)$ to $(x, y) = (r\cos\theta, r\sin\theta)$, zoom in very closely on a tiny rectangle of sides $dr$ and $d\theta$.

Up close, every smooth transformation looks **linear**—it acts just like its matrix of partial derivatives, called the **Jacobian matrix** $J$:

$$
J
=
\begin{bmatrix}
\dfrac{\partial x}{\partial r} & \dfrac{\partial x}{\partial \theta} \\[8pt]
\dfrac{\partial y}{\partial r} & \dfrac{\partial y}{\partial \theta}
\end{bmatrix}
=
\begin{bmatrix}
\cos\theta & -r\sin\theta \\
\sin\theta & r\cos\theta
\end{bmatrix}.
$$

Its determinant measures how the tiny patch's area stretches:

$$
\det(J) = r\cos^2\theta + r\sin^2\theta = r.
$$

That is the exact geometric reason polar-coordinate integrals have **$r\,dr\,d\theta$** instead of just $dr\,d\theta$: the tiny patch of area stretches by $|\det(J)| = r$!

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Areas and volumes
</div>

<ol>
  <li>Find the area of the <strong>parallelogram</strong> and the <strong>triangle</strong> with vertices $(0, 0)$, $(4, 1)$, and $(2, 5)$.</li>
  <li>Find the volume of the parallelepiped formed by the rows of</li>
</ol>

   $$
   A = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 2 & 1 \\ 1 & 0 & 4 \end{bmatrix}.
   $$

<details>

<summary>Show solution</summary>

<ol>
  <li>Put the two vectors as columns:</li>
</ol>

   $$
   \det \begin{bmatrix} 4 & 2 \\ 1 & 5 \end{bmatrix} = (4)(5) - (2)(1) = 18.
   $$

<p>So the <strong>parallelogram area is $18$</strong>, and the <strong>triangle area is $\frac{1}{2}(18) = 9$</strong>.</p>

<ol>
  <li>Expand along Row 1:</li>
</ol>

   $$
   \det(A)
   =
   3\bigl((2)(4) - (1)(0)\bigr) - 1\bigl((0)(4) - (1)(1)\bigr) + 0
   =
   3(8) - 1(-1)
   =
   25.
   $$

<p>So the <strong>volume of the parallelepiped is $25$</strong>.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Cramer's rule
</div>

<p>Use Cramer's rule to solve the system</p>

$$
\begin{aligned}
3x - y &= 5, \\
2x + 4y &= 8.
\end{aligned}
$$

<p>Verify your answer by substituting back into both equations.</p>

<details>

<summary>Show solution</summary>

<p>Compute the three determinants:</p>

$$
\det(A) = \det \begin{bmatrix} 3 & -1 \\ 2 & 4 \end{bmatrix} = 12 - (-2) = 14,
$$

$$
\det(B_1) = \det \begin{bmatrix} 5 & -1 \\ 8 & 4 \end{bmatrix} = 20 - (-8) = 28,
\qquad
\det(B_2) = \det \begin{bmatrix} 3 & 5 \\ 2 & 8 \end{bmatrix} = 24 - 10 = 14.
$$

<p>Therefore,</p>

$$
x = \frac{28}{14} = 2,
\qquad
y = \frac{14}{14} = 1.
$$

<p>Check: $3(2) - 1 = 5$ and $2(2) + 4(1) = 8$. Both hold!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Volume through QR factorization
</div>

<p>Verify that $|\det(A)| = |r_{11} r_{22}|$ for the QR factorization</p>

$$
A = \begin{bmatrix} 3 & 2 \\ 4 & 11 \end{bmatrix}
=
\underbrace{\begin{bmatrix} 3/5 & -4/5 \\ 4/5 & 3/5 \end{bmatrix}}_{Q}
\underbrace{\begin{bmatrix} 5 & 10 \\ 0 & 5 \end{bmatrix}}_{R}.
$$

<p>Confirm that $Q$ is orthogonal and compute $\det(Q)$, $\det(R)$, and $\det(A)$.</p>

<details>

<summary>Show solution</summary>

<p>Check orthogonality of $Q$: its columns have unit length $(3/5)^2 + (4/5)^2 = 25/25 = 1$, and their dot product is $(3/5)(-4/5) + (4/5)(3/5) = 0$. So $Q^T Q = I$.</p>

<p>Now compute the three determinants:</p>

<ul>
  <li>$\det(Q) = (3/5)(3/5) - (-4/5)(4/5) = 9/25 + 16/25 = 1$ (a rotation!).</li>
  <li>$\det(R) = (5)(5) = 25$.</li>
  <li>$\det(A) = (3)(11) - (2)(4) = 33 - 8 = 25$.</li>
</ul>

<p>Indeed, $|\det(A)| = 25 = 1 \cdot 25 = |r_{11} r_{22}|$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Cross product and volume scaling
</div>

<ol>
  <li>Given $\mathbf{u} = (1, 2, 0)$, $\mathbf{v} = (0, 1, 3)$, and $\mathbf{w} = (2, 0, 1)$, compute $\mathbf{u} \times \mathbf{v}$ and the scalar triple product $\mathbf{w} \cdot (\mathbf{u} \times \mathbf{v})$. What is the volume of the box they form?</li>
  <li>A $3 \times 3$ matrix $M$ has $\det(M) = -6$. If you apply $M$ to a solid sculpture of volume $10$, what is the volume of the transformed sculpture, and what does the minus sign mean?</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Using the determinant formula for $\mathbf{u} \times \mathbf{v}$:</li>
</ol>

   $$
   \mathbf{u} \times \mathbf{v}
   =
   \bigl((2)(3) - (0)(1),\ -(1)(3) + (0)(0),\ (1)(1) - (2)(0)\bigr)
   =
   (6, -3, 1).
   $$

<p>Now dot with $\mathbf{w} = (2, 0, 1)$:</p>

   $$
   \mathbf{w} \cdot (\mathbf{u} \times \mathbf{v}) = 2(6) + 0(-3) + 1(1) = 13.
   $$

<p>The volume of the parallelepiped is $|13| = 13$.</p>

<ol>
  <li>Volume scales by $|\det(M)| = |-6| = 6$, so the transformed sculpture has volume $6 \times 10 = 60$. The negative sign means $M$ <strong>flips orientation</strong> (turns the sculpture into a mirror-image version of itself).</li>
</ol>

</details>

</div>

---

## Summary

- Because signed volume obeys the exact three defining properties of the determinant (unit cube $= 1$, swapping edges flips sign, linear/shear-invariant in each edge), **$|\det(A)|$ equals the volume of the box** formed by the rows (or columns) of $A$.
- **Composition:** $\det(AB) = \det(A)\det(B)$ multiplies scaling factors.
- **Orthogonal matrices:** $\det(Q) = \pm 1$ ($+1$ rotation, $-1$ reflection). With $A = QR$, $|\det(A)| = |r_{11} \cdots r_{nn}|$.
- **Cramer's rule:** $x_j = \det(B_j) / \det(A)$ expresses each solution component as a ratio of signed volumes.
- **Beyond linear algebra:** the cross product's scalar triple product gives signed 3D volume, and the **Jacobian determinant** $|\det J|$ scales tiny area/volume patches in multivariable calculus.

---

## What comes next?

Congratulations—you have completed **Module 6: Determinants**! You now know what determinants mean geometrically, how row operations transform them, how cofactors expand them, and why they control volume, orientation, and invertibility.

Now we put this exact tool to work in one of the most celebrated chapters in all of mathematics: **Module 7 — Eigenvalues & Eigenvectors**!

In **Lesson 29: Eigenvalues and Eigenvectors**, we will hunt for the special directions $\mathbf{x}$ that a matrix merely stretches ($A\mathbf{x} = \lambda \mathbf{x}$) without rotating—and the master equation that reveals them uses the determinant directly:

$$
\det(A - \lambda I) = 0.
$$
