---
layout: linear-algebra-lesson
title: "What Is a Determinant?"
lesson_number: 25
module: "Module 6 · Determinants"
description: "Area, volume, and the geometry of a matrix."
permalink: /linear-algebra/determinants/
---

## From orthogonal shapes to scaling

In Module 5, we factored a matrix as

$$
A = QR,
$$

where $Q$ has orthonormal columns and $R$ is upper triangular. An orthogonal matrix $Q$ keeps lengths and angles completely rigid—it rotates or reflects vectors without stretching or squashing anything.

Now we ask a new, surprisingly powerful question about *any* square matrix $A$:

> When $A$ transforms space, **how much does it stretch or shrink area (in 2D) or volume (in 3D)?**

The single number that answers this question is called the **determinant** of $A$, written $\det(A)$ or $|A|$.

It looks simple on the surface—just one number summarizing an entire matrix—yet it tells us whether a matrix is invertible, whether it flips orientation like a mirror, and how much it scales space.

---

## 1. Start with the unit square

In $\mathbb{R}^2$, the standard basis vectors are

$$
\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix},
\qquad
\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

Together, they form a **unit square**: width $1$, height $1$, and area

$$
\text{Area} = 1.
$$

Think of this unit square as a single tile on a grid covering the entire plane.

Now multiply $\mathbf{e}_1$ and $\mathbf{e}_2$ by a $2 \times 2$ matrix

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}.
$$

Where do the two edges of the unit square land?

$$
A\mathbf{e}_1 = \begin{bmatrix} a \\ c \end{bmatrix} = \mathbf{a}_1,
\qquad
A\mathbf{e}_2 = \begin{bmatrix} b \\ d \end{bmatrix} = \mathbf{a}_2.
$$

They land on the **columns of $A$**! And because matrix multiplication is linear, the corner $\mathbf{e}_1 + \mathbf{e}_2$ lands on $\mathbf{a}_1 + \mathbf{a}_2$.

So $A$ transforms the unit square into a **parallelogram** spanned by its columns $\mathbf{a}_1$ and $\mathbf{a}_2$.

<svg
  width="640"
  height="270"
  viewBox="0 0 640 270"
  style="max-width:100%;display:block;margin:24px auto;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <defs>
    <marker id="det-arr-dark" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#111827"/>
    </marker>
    <marker id="det-arr-slate" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#64748b"/>
    </marker>
  </defs>

  <!-- Left grid (unit = 44px, origin = 40,215) -->
  <g stroke="#e2e8f0" stroke-width="1">
    <line x1="40" y1="83" x2="40" y2="215"/>
    <line x1="84" y1="83" x2="84" y2="215"/>
    <line x1="128" y1="83" x2="128" y2="215"/>
    <line x1="172" y1="83" x2="172" y2="215"/>
    <line x1="216" y1="83" x2="216" y2="215"/>
    <line x1="40" y1="215" x2="216" y2="215"/>
    <line x1="40" y1="171" x2="216" y2="171"/>
    <line x1="40" y1="127" x2="216" y2="127"/>
    <line x1="40" y1="83" x2="216" y2="83"/>
  </g>

  <!-- Unit square -->
  <polygon points="40,215 84,215 84,171 40,171" fill="#e2e8f0" fill-opacity="0.7" stroke="#334155" stroke-width="1.5"/>
  <line x1="40" y1="215" x2="82" y2="215" stroke="#111827" stroke-width="2.5" marker-end="url(#det-arr-dark)"/>
  <line x1="40" y1="215" x2="40" y2="173" stroke="#64748b" stroke-width="2.5" marker-end="url(#det-arr-slate)"/>
  <text x="62" y="198" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">Area = 1</text>
  <text x="86" y="232" font-size="12" fill="#111827" text-anchor="middle">e₁</text>
  <text x="26" y="175" font-size="12" fill="#64748b" text-anchor="middle">e₂</text>
  <text x="128" y="60" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">Before: Unit Square</text>

  <!-- Transform arrow -->
  <line x1="242" y1="149" x2="314" y2="149" stroke="#111827" stroke-width="2" marker-end="url(#det-arr-dark)"/>
  <text x="278" y="137" font-size="12" font-weight="700" fill="#111827" text-anchor="middle">Matrix A</text>
  <text x="278" y="168" font-size="11" fill="#64748b" text-anchor="middle">[3  1; 1  2]</text>

  <!-- Right grid (unit = 44px, origin = 345,215) -->
  <g stroke="#e2e8f0" stroke-width="1">
    <line x1="345" y1="39" x2="345" y2="215"/>
    <line x1="389" y1="39" x2="389" y2="215"/>
    <line x1="433" y1="39" x2="433" y2="215"/>
    <line x1="477" y1="39" x2="477" y2="215"/>
    <line x1="521" y1="39" x2="521" y2="215"/>
    <line x1="565" y1="39" x2="565" y2="215"/>
    <line x1="345" y1="215" x2="565" y2="215"/>
    <line x1="345" y1="171" x2="565" y2="171"/>
    <line x1="345" y1="127" x2="565" y2="127"/>
    <line x1="345" y1="83" x2="565" y2="83"/>
    <line x1="345" y1="39" x2="565" y2="39"/>
  </g>

  <!-- Parallelogram: (0,0), (3,1), (4,3), (1,2) -->
  <polygon points="345,215 477,171 521,83 389,127" fill="#cbd5e1" fill-opacity="0.65" stroke="#334155" stroke-width="1.5"/>
  <line x1="345" y1="215" x2="474" y2="172" stroke="#111827" stroke-width="2.5" marker-end="url(#det-arr-dark)"/>
  <line x1="345" y1="215" x2="388" y2="130" stroke="#64748b" stroke-width="2.5" marker-end="url(#det-arr-slate)"/>
  <text x="433" y="153" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">Area = 5</text>
  <text x="498" y="176" font-size="12" fill="#111827">a₁ = (3, 1)</text>
  <text x="394" y="118" font-size="12" fill="#475569">a₂ = (1, 2)</text>
  <text x="455" y="25" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">After: Parallelogram (det = 5)</text>
</svg>

Notice something wonderful: because a matrix transforms the entire grid uniformly, **every** region in the plane—a circle, a house, a triangle—gets its area multiplied by the exact same factor.

---

## 2. Finding the area formula: $ad - bc$

Let us find the area of the parallelogram formed by $\mathbf{a}_1 = \begin{bmatrix} a \\ c \end{bmatrix}$ and $\mathbf{a}_2 = \begin{bmatrix} b \\ d \end{bmatrix}$.

Suppose first that all four entries are positive and $\mathbf{a}_2$ lies counterclockwise from $\mathbf{a}_1$. Surround the parallelogram tightly inside a rectangle of width $(a + b)$ and height $(c + d)$.

The total area of the enclosing rectangle is

$$
(a + b)(c + d) = ac + ad + bc + bd.
$$

Around the parallelogram, there are empty regions sitting inside the rectangle:

- two right triangles of legs $a$ and $c$ (combined area $ac$),
- two right triangles of legs $b$ and $d$ (combined area $bd$),
- two small corner rectangles of sides $b$ and $c$ (combined area $2bc$).

Subtract those empty regions from the enclosing rectangle:

<div class="math-scroll">

$$
\text{Area}
=
(ac + ad + bc + bd) - ac - bd - 2bc
=
ad - bc.
$$

</div>

That famous expression $ad - bc$ is the **determinant of a $2 \times 2$ matrix**!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>For any $2 \times 2$ matrix, the determinant is</p>

$$
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix}
=
ad - bc.
$$

<p>Its <strong>absolute value</strong> $|ad - bc|$ is the area scaling factor of the transformation (the area of the parallelogram spanned by the columns).</p>

</div>

---

## 3. Computing $2 \times 2$ determinants

Let us test this formula on a few matrices and check whether it matches our geometric intuition.

<div class="example">

<div class="example-title">
Example 1 — A general transformation
</div>

<p>For the matrix in our diagram above,</p>

$$
A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix},
$$

<p>we compute</p>

$$
\det(A) = (3)(2) - (1)(1) = 6 - 1 = 5.
$$

<p>Every square of area $1$ becomes a parallelogram of area $5$.</p>

</div>

<div class="example">

<div class="example-title">
Example 2 — Pure stretching along the axes
</div>

<p>Consider the diagonal matrix</p>

$$
D = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}.
$$

<p>It stretches the $x$-direction by $2$ and the $y$-direction by $3$. A unit square becomes a $2 \times 3$ rectangle of area $6$. The formula agrees:</p>

$$
\det(D) = (2)(3) - (0)(0) = 6.
$$

</div>

<div class="example">

<div class="example-title">
Example 3 — Swapping the two axes
</div>

<p>Now look at the permutation matrix</p>

$$
P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}.
$$

<p>This matrix swaps $\mathbf{e}_1$ and $\mathbf{e}_2$, reflecting the plane across the line $y = x$. The unit square still has area $1$, yet the formula gives</p>

$$
\det(P) = (0)(0) - (1)(1) = -1.
$$

<p>Why the minus sign? That leads us straight to <strong>orientation</strong>.</p>

</div>

---

## 4. What does a negative determinant mean?

Area itself is never negative. So what is the minus sign telling us?

Look at the order of the two basis vectors $\mathbf{e}_1$ and $\mathbf{e}_2$. To turn from $\mathbf{e}_1$ to $\mathbf{e}_2$, you sweep **counterclockwise**.

- If $\det(A) > 0$, turning from $A\mathbf{e}_1$ to $A\mathbf{e}_2$ still sweeps **counterclockwise**. The matrix **preserves orientation**.
- If $\det(A) < 0$, turning from $A\mathbf{e}_1$ to $A\mathbf{e}_2$ now sweeps **clockwise**. The matrix **flips orientation**—like turning a flat sheet of paper upside down in a mirror.

For instance, consider

$$
A = \begin{bmatrix} 1 & 3 \\ 2 & 1 \end{bmatrix}.
$$

Its determinant is

$$
\det(A) = (1)(1) - (3)(2) = 1 - 6 = -5.
$$

The parallelogram has area $5$, and the negative sign tells us the matrix flipped the plane inside out (orientation reversed).

Similarly, the reflection across the $x$-axis,

$$
R = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix},
$$

has $\det(R) = (1)(-1) - 0 = -1$: same area ($1$), opposite orientation.

<svg
  width="660"
  height="215"
  viewBox="0 0 660 215"
  style="max-width:100%;display:block;margin:24px auto;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <defs>
    <marker id="ori-dark" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <polygon points="0 0, 7 3, 0 6" fill="#111827"/>
    </marker>
    <marker id="ori-slate" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <polygon points="0 0, 7 3, 0 6" fill="#64748b"/>
    </marker>
    <marker id="ori-arc" markerWidth="6" markerHeight="6" refX="4" refY="3" orient="auto">
      <polygon points="0 0, 6 3, 0 6" fill="#334155"/>
    </marker>
  </defs>

  <!-- Panel 1: det > 0 -->
  <g>
    <polygon points="55,155 135,155 155,80 75,80" fill="#e2e8f0" fill-opacity="0.7" stroke="#94a3b8" stroke-width="1"/>
    <line x1="55" y1="155" x2="132" y2="155" stroke="#111827" stroke-width="2.5" marker-end="url(#ori-dark)"/>
    <line x1="55" y1="155" x2="74" y2="83" stroke="#64748b" stroke-width="2.5" marker-end="url(#ori-slate)"/>
    <path d="M 96 155 A 41 41 0 0 0 68 117" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#ori-arc)"/>
    <text x="139" y="160" font-size="11" font-weight="700" fill="#111827">a₁</text>
    <text x="61" y="75" font-size="11" font-weight="700" fill="#475569">a₂</text>
    <text x="105" y="183" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">det(A) &gt; 0</text>
    <text x="105" y="199" font-size="11" fill="#64748b" text-anchor="middle">Same orientation (CCW)</text>
  </g>

  <line x1="215" y1="25" x2="215" y2="195" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Panel 2: det < 0 -->
  <g>
    <polygon points="275,155 355,155 375,80 295,80" fill="#e2e8f0" fill-opacity="0.7" stroke="#94a3b8" stroke-width="1"/>
    <line x1="275" y1="155" x2="294" y2="83" stroke="#111827" stroke-width="2.5" marker-end="url(#ori-dark)"/>
    <line x1="275" y1="155" x2="352" y2="155" stroke="#64748b" stroke-width="2.5" marker-end="url(#ori-slate)"/>
    <path d="M 288 117 A 41 41 0 0 1 316 155" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#ori-arc)"/>
    <text x="281" y="75" font-size="11" font-weight="700" fill="#111827">a₁</text>
    <text x="359" y="160" font-size="11" font-weight="700" fill="#475569">a₂</text>
    <text x="325" y="183" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">det(A) &lt; 0</text>
    <text x="325" y="199" font-size="11" fill="#64748b" text-anchor="middle">Flipped orientation (CW)</text>
  </g>

  <line x1="435" y1="25" x2="435" y2="195" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Panel 3: det = 0 -->
  <g>
    <line x1="485" y1="155" x2="605" y2="95" stroke="#cbd5e1" stroke-width="7" stroke-linecap="round"/>
    <line x1="485" y1="155" x2="597" y2="99" stroke="#64748b" stroke-width="2.5" marker-end="url(#ori-slate)"/>
    <line x1="485" y1="155" x2="541" y2="127" stroke="#111827" stroke-width="2.5" marker-end="url(#ori-dark)"/>
    <text x="530" y="118" font-size="11" font-weight="700" fill="#111827">a₁</text>
    <text x="598" y="92" font-size="11" font-weight="700" fill="#475569">a₂</text>
    <text x="545" y="183" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">det(A) = 0</text>
    <text x="545" y="199" font-size="11" fill="#64748b" text-anchor="middle">Flattened to a line (Area = 0)</text>
  </g>
</svg>

---

## 5. What does a zero determinant mean?

Now imagine shrinking the parallelogram until the two columns $\mathbf{a}_1$ and $\mathbf{a}_2$ point along the **same line**.

For example, consider

$$
A = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}.
$$

Its second column is simply twice its first column ($\mathbf{a}_2 = 2\mathbf{a}_1$). The parallelogram collapses flat onto a line segment, so its area is zero!

Let us check the formula:

$$
\det(A) = (2)(2) - (4)(1) = 4 - 4 = 0.
$$

In fact, whenever $\det(A) = 0$, the matrix flattens the entire 2D plane onto a 1D line (or even all the way to the origin point $\mathbf{0}$ if $A = 0$).

And once you squash a 2D plane onto a 1D line, information is **permanently lost**. You cannot un-squash a line back into a full plane—many different inputs landed on the exact same output!

That means $A$ has **no inverse**.

---

## 6. Connection to invertibility

Look back at the inverse formula for a $2 \times 2$ matrix from Module 2:

$$
A^{-1}
=
\frac{1}{ad - bc}
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
=
\frac{1}{\det(A)}
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.
$$

There it is, sitting right in the denominator! You can divide by $\det(A)$ if and only if $\det(A) \neq 0$.

And this same deep connection holds for **every** square $n \times n$ matrix—not just $2 \times 2$:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>A square matrix $A$ is <strong>invertible</strong> if and only if</p>

$$
\det(A) \neq 0.
$$

<p>Equivalently, $A$ is <strong>singular</strong> (non-invertible, linearly dependent columns, non-trivial nullspace) if and only if</p>

$$
\det(A) = 0.
$$

</div>

Notice how this ties together every major idea we have seen so far:

- $\det(A) \neq 0 \iff A$ has full rank ($r = n$) $\iff$ columns are linearly independent $\iff A\mathbf{x} = \mathbf{b}$ has a unique solution.
- $\det(A) = 0 \iff$ the columns collapse into a smaller space $\iff$ the nullspace contains nonzero vectors $\iff$ $A$ squashes volume to zero.

---

## 7. Stepping up to $3 \times 3$: volume of a box

The geometry works identically in three dimensions.

Start with the **unit cube** in $\mathbb{R}^3$ formed by $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$, which has volume $1$.

When you apply a $3 \times 3$ matrix $A$, its columns $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ form a slanted 3D box called a **parallelepiped**.

- $|\det(A)|$ is the **volume** of that parallelepiped (the volume scaling factor of $A$).
- The **sign** tells you whether $A$ preserves handedness (right-hand rule $\to$ right-hand rule, positive) or flips it like a mirror (right-hand rule $\to$ left-hand rule, negative).
- $\det(A) = 0$ means the 3D box has been squashed flat into a 2D plane, a 1D line, or a single point—zero volume, singular matrix!

We will learn general methods for computing $3 \times 3$ and $n \times n$ determinants in the next two lessons. For now, there is one family of matrices where the determinant is effortless to read off: **diagonal and triangular matrices**.

### Diagonal matrices

A diagonal matrix stretches the $x$-, $y$-, and $z$-axes independently, turning the unit cube into a rectangular box:

$$
D = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 4 \end{bmatrix}
\quad\Longrightarrow\quad
\det(D) = 2 \cdot 3 \cdot 4 = 24.
$$

### Triangular matrices

What about an upper triangular matrix—like the $R$ in $A = QR$, or the $U$ in $A = LU$?

<div class="example">

<div class="example-title">
Example 4 — An upper triangular $3 \times 3$ matrix
</div>

<p>Consider</p>

$$
U = \begin{bmatrix} 2 & 5 & -1 \\ 0 & 3 & 4 \\ 0 & 0 & -2 \end{bmatrix}.
$$

<p>The off-diagonal entries only slant (shear) the box parallel to its base and sides, leaving its volume completely unchanged! So the determinant is simply the <strong>product of the diagonal entries</strong>:</p>

$$
\det(U) = (2)(3)(-2) = -12.
$$

<p>The unit cube becomes a slanted box of volume $12$, with its orientation flipped.</p>

</div>

We will prove exactly *why* shearing does not change determinants in Lesson 26.

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Area, orientation, and invertibility
</div>

<p>For the matrix</p>

$$
A = \begin{bmatrix} 4 & 2 \\ 1 & 5 \end{bmatrix},
$$

<p>compute $\det(A)$. What does this tell you about (a) how $A$ scales areas, (b) whether $A$ flips orientation, and (c) whether $A$ is invertible?</p>

<details>

<summary>Show solution</summary>

<p>Using $\det(A) = ad - bc$:</p>

$$
\det(A) = (4)(5) - (2)(1) = 20 - 2 = 18.
$$

<ul>
  <li><strong>(a) Area scaling:</strong> Every region in the plane has its area multiplied by $18$. In particular, the parallelogram spanned by $\begin{bmatrix} 4 \\ 1 \end{bmatrix}$ and $\begin{bmatrix} 2 \\ 5 \end{bmatrix}$ has area $18$.</li>
  <li><strong>(b) Orientation:</strong> Since $18 > 0$, $A$ <strong>preserves orientation</strong>.</li>
  <li><strong>(c) Invertibility:</strong> Since $\det(A) = 18 \neq 0$, $A$ is <strong>invertible</strong>.</li>
</ul>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Making a matrix singular
</div>

<p>Find the value of $k$ that makes the matrix</p>

$$
A = \begin{bmatrix} k & 3 \\ 2 & 6 \end{bmatrix}
$$

<p>singular (not invertible), and verify geometrically that its columns become dependent.</p>

<details>

<summary>Show solution</summary>

<p>A matrix is singular precisely when its determinant is zero:</p>

$$
\det(A) = 6k - (3)(2) = 6k - 6 = 0.
$$

<p>Solving gives $k = 1$.</p>

<p>When $k = 1$, the matrix becomes</p>

$$
A = \begin{bmatrix} 1 & 3 \\ 2 & 6 \end{bmatrix}.
$$

<p>Its second column $\begin{bmatrix} 3 \\ 6 \end{bmatrix}$ is $3$ times its first column $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$. Both vectors lie on the same line, so the parallelogram collapses to area $0$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Predict first, calculate second
</div>

<p>Without doing any algebra first, predict the determinant of each transformation from its geometry. Then check with $ad - bc$:</p>

<ol>
  <li>A $90^\circ$ counterclockwise rotation: $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.</li>
  <li>A horizontal shear: $S = \begin{bmatrix} 1 & 4 \\ 0 & 1 \end{bmatrix}$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li><strong>Rotation $R$:</strong> Rotating a square does not change its area (still $1$) and does not flip it upside down (same orientation). So we predict $\det(R) = +1$. Checking the formula:</li>
</ol>

   $$
   \det(R) = (0)(0) - (-1)(1) = 1.
   $$

<ol>
  <li><strong>Horizontal shear $S$:</strong> A shear keeps the base $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ fixed and slides the top edge horizontally to $\begin{bmatrix} 4 \\ 1 \end{bmatrix}$. The height is still $1$, so the area is still $1$, and orientation is preserved. We predict $\det(S) = +1$. Checking the formula:</li>
</ol>

   $$
   \det(S) = (1)(1) - (4)(0) = 1.
   $$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Volume of a lower triangular transformation
</div>

<p>Compute the determinant of the lower triangular matrix</p>

$$
L = \begin{bmatrix} 5 & 0 & 0 \\ -3 & 2 & 0 \\ 7 & 1 & -4 \end{bmatrix}.
$$

<p>Interpret the result geometrically for the unit cube in $\mathbb{R}^3$.</p>

<details>

<summary>Show solution</summary>

<p>For any triangular matrix (upper or lower), the determinant is the product of its diagonal entries:</p>

$$
\det(L) = (5)(2)(-4) = -40.
$$

<p>Geometrically, $L$ maps the unit cube to a slanted box (parallelepiped) of <strong>volume $40$</strong> and <strong>flips its orientation</strong> (handedness), because the determinant is negative. Since $-40 \neq 0$, $L$ is invertible.</p>

</details>

</div>

---

## Summary

- The **determinant** $\det(A)$ is a single number that measures how a square matrix scales area (2D), volume (3D), or hypervolume ($n$D).
- For a $2 \times 2$ matrix, $\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc$.
- The **magnitude** $|\det(A)|$ is the scaling factor; the **sign** tells you whether orientation is preserved ($+$) or flipped ($-$).
- $\det(A) = 0$ means $A$ collapses space into a lower dimension (area or volume $0$), which happens **if and only if** $A$ is **singular**.
- For any diagonal or triangular matrix, $\det(A)$ is simply the product of its diagonal entries.

---

## What comes next?

We know what a determinant *means* geometrically, and we can compute it immediately for $2 \times 2$ and triangular matrices.

But how do we compute the determinant of any $3 \times 3$, $4 \times 4$, or $n \times n$ matrix—and what happens to the determinant when we perform row operations like elimination?

In **Lesson 26: Properties of Determinants**, we will discover the **three simple defining rules** that completely control determinants, unlock Gaussian elimination as a fast way to compute them, and see why $\det(AB) = \det(A)\det(B)$!
