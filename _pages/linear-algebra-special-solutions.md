---
layout: linear-algebra-lesson
title: "Special Solutions"
lesson_number: 15
module: "Module 4 · Basis & Dimension"
description: "Finding the fundamental solutions that build the nullspace."
permalink: /linear-algebra/special-solutions/
---

Welcome to Module 4! In Module 3, we saw that the nullspace $N(A)$ contains every solution to $A\mathbf{x} = \mathbf{0}$, and that free variables are what allow nonzero solutions to exist.

Now we make finding the nullspace effortless and completely mechanical. Instead of doing messy back substitution over and over, we push elimination one step further—all the way to **reduced row echelon form $R$**—and read off a small set of fundamental building blocks called **special solutions**.

---

## 1. Going One Step Further: From $U$ to $R$

Regular elimination takes a matrix $A$ down to an upper triangular echelon form $U$. To get the **reduced row echelon form** $R = \operatorname{rref}(A)$, we perform two quick clean-up steps:

1. **Scale each pivot row** so that every pivot equals $1$.
2. **Eliminate upward** so that every entry *above* each pivot (as well as below it) is $0$.

Why bother doing those extra steps? Because in $R$:

- Every pivot column contains a single $1$ and all zeros everywhere else.
- Every pivot variable is completely isolated from every other pivot variable.
- The **free columns** immediately tell us how each pivot variable depends on the free variables.

And because every step is still a reversible row operation, **$N(A) = N(U) = N(R)$**.

---

## 2. The Special Solutions Recipe

Suppose $R$ has pivot variables and free variables. How do we build the entire nullspace?

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>To find the <strong>special solutions</strong> to $A\mathbf{x} = \mathbf{0}$ (equivalently, $R\mathbf{x} = \mathbf{0}$):</p>

<ol>
  <li>For each free variable in turn, set <strong>that free variable equal to $1$</strong> and set <strong>all other free variables equal to $0$</strong>.</li>
  <li>Solve $R\mathbf{x} = \mathbf{0}$ for the pivot variables.</li>
</ol>

<p>If there are $k$ free variables, you get $k$ special solutions $\mathbf{s}_1, \mathbf{s}_2, \ldots, \mathbf{s}_k$. <strong>Every vector in $N(A)$ is a unique linear combination of these special solutions:</strong></p>

$$
N(A) = \operatorname{span}\{\mathbf{s}_1, \mathbf{s}_2, \ldots, \mathbf{s}_k\}.
$$

</div>

Why does setting one free variable to $1$ and the rest to $0$ work so well? It guarantees that each special solution turns on exactly one free "dial," so the special solutions can never be redundant copies of one another!

---

## 3. Worked $2 \times 4$ Example

Let's see the method in action on a classic $2 \times 4$ matrix:

$$
A
=
\begin{bmatrix}
1 & 2 & 2 & 2 \\
2 & 4 & 6 & 8
\end{bmatrix}.
$$

### Step 1: Reduce $A$ to $U$

Subtract $2$ times row 1 from row 2:

$$
U
=
\begin{bmatrix}
1 & 2 & 2 & 2 \\
0 & 0 & 2 & 4
\end{bmatrix}.
$$

Notice that the pivots sit in **columns 1 and 3** (the first nonzero entries in rows 1 and 2). So:

- **Pivot variables:** $x_1, x_3$
- **Free variables:** $x_2, x_4$

### Step 2: Reduce $U$ to $R$

Divide row 2 by $2$ to make the second pivot equal to $1$:

$$
\begin{bmatrix}
1 & 2 & 2 & 2 \\
0 & 0 & 1 & 2
\end{bmatrix}.
$$

Now subtract $2$ times row 2 from row 1 to clear the entry above the second pivot:

$$
R
=
\begin{bmatrix}
1 & 2 & 0 & -2 \\
0 & 0 & 1 & 2
\end{bmatrix}.
$$

Write out the two equations of $R\mathbf{x} = \mathbf{0}$:

$$
\begin{aligned}
x_1 + 2x_2 - 2x_4 &= 0 \implies x_1 = -2x_2 + 2x_4, \\
x_3 + 2x_4 &= 0 \implies x_3 = -2x_4.
\end{aligned}
$$

### Step 3: Read off the two special solutions

- **Special solution $\mathbf{s}_1$** (set $x_2 = 1$, $x_4 = 0$):
  Then $x_1 = -2$ and $x_3 = 0$, giving

$$
\mathbf{s}_1
=
\begin{bmatrix}
-2 \\ 1 \\ 0 \\ 0
\end{bmatrix}.
$$

- **Special solution $\mathbf{s}_2$** (set $x_2 = 0$, $x_4 = 1$):
  Then $x_1 = 2$ and $x_3 = -2$, giving

$$
\mathbf{s}_2
=
\begin{bmatrix}
2 \\ 0 \\ -2 \\ 1
\end{bmatrix}.
$$

### Step 4: Build the nullspace matrix $N$

Place the special solutions side by side as the columns of a matrix $N$:

$$
N
=
\begin{bmatrix}
-2 & 2 \\
1 & 0 \\
0 & -2 \\
0 & 1
\end{bmatrix}.
$$

Let's verify that $RN = 0$ (and $AN = 0$):

<div class="math-scroll">

$$
RN
=
\begin{bmatrix}
1 & 2 & 0 & -2 \\
0 & 0 & 1 & 2
\end{bmatrix}
\begin{bmatrix}
-2 & 2 \\
1 & 0 \\
0 & -2 \\
0 & 1
\end{bmatrix}
=
\begin{bmatrix}
-2 + 2 + 0 + 0 & 2 + 0 + 0 - 2 \\
0 + 0 + 0 + 0 & 0 + 0 - 2 + 2
\end{bmatrix}
=
\begin{bmatrix}
0 & 0 \\
0 & 0
\end{bmatrix}.
$$

</div>

Every vector in $N(A)$ is simply a combination $c_1\mathbf{s}_1 + c_2\mathbf{s}_2$—a 2D plane inside $\mathbb{R}^4$!

---

## 4. The Secret Pattern: $R = [I \;\; F]$ and $N = \begin{bmatrix} -F \\ I \end{bmatrix}$

Look closely at the signs in $R$ and $N$ from our example above!

The **free columns** of $R$ are columns 2 and 4:

$$
F
=
\begin{bmatrix}
2 & -2 \\
0 & 2
\end{bmatrix}.
$$

And the **pivot rows** of $N$ are rows 1 and 3:

$$
\begin{bmatrix}
-2 & 2 \\
0 & -2
\end{bmatrix}
=
-F!
$$

That is no coincidence. If we picture the columns rearranged so all pivot columns come first and all free columns come last (with zero rows dropped at the bottom), $R$ has the clean block form

$$
R = \begin{bmatrix} I & F \end{bmatrix},
$$

where $I$ is the $r \times r$ identity matrix and $F$ is the $r \times (n - r)$ block of free columns.

Then the nullspace matrix is simply

$$
N = \begin{bmatrix} -F \\ I \end{bmatrix},
$$

where the bottom $I$ has size $(n - r) \times (n - r)$. Check the block product:

$$
RN
=
\begin{bmatrix} I & F \end{bmatrix}
\begin{bmatrix} -F \\ I \end{bmatrix}
=
I(-F) + F(I)
=
-F + F
=
0.
$$

When pivot and free columns are interleaved (as in our $2 \times 4$ example where pivots were in columns 1 and 3), you simply place $-F$ into the pivot rows and $I$ into the free rows. That's the entire trick!

---

## 5. Worked $3 \times 4$ Example and the Complete Solution $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n$

Now let's add a third row to our matrix to get a $3 \times 4$ system—and solve $A\mathbf{x} = \mathbf{b}$ completely!

<div class="example">

<div class="example-title">
Example — Complete solution for a $3 \times 4$ system
</div>

<p>Consider</p>

$$
A
=
\begin{bmatrix}
1 & 2 & 2 & 2 \\
2 & 4 & 6 & 8 \\
3 & 6 & 8 & 10
\end{bmatrix},
\qquad
\mathbf{b}
=
\begin{bmatrix}
2 \\ 8 \\ 10
\end{bmatrix}.
$$

<p>Notice that row 3 of $A$ is the sum of rows 1 and 2 ($1+2=3$, $2+4=6$, $2+6=8$, $2+8=10$). Reduce the augmented matrix $[A \mid \mathbf{b}]$ all the way to $[R \mid \mathbf{d}]$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{cccc|c}
1 & 2 & 2 & 2 & 2 \\
2 & 4 & 6 & 8 & 8 \\
3 & 6 & 8 & 10 & 10
\end{array}\right]
\xrightarrow{\substack{R_2 \leftarrow R_2 - 2R_1 \\ R_3 \leftarrow R_3 - 3R_1}}
\left[\begin{array}{cccc|c}
1 & 2 & 2 & 2 & 2 \\
0 & 0 & 2 & 4 & 4 \\
0 & 0 & 2 & 4 & 4
\end{array}\right]
\xrightarrow{R_3 \leftarrow R_3 - R_2}
\left[\begin{array}{cccc|c}
1 & 2 & 2 & 2 & 2 \\
0 & 0 & 2 & 4 & 4 \\
0 & 0 & 0 & 0 & 0
\end{array}\right]
$$

</div>

<p>Now scale row 2 by $\frac{1}{2}$ and clear above the second pivot:</p>

<div class="math-scroll">

$$
\xrightarrow{R_2 \leftarrow \frac{1}{2}R_2}
\left[\begin{array}{cccc|c}
1 & 2 & 2 & 2 & 2 \\
0 & 0 & 1 & 2 & 2 \\
0 & 0 & 0 & 0 & 0
\end{array}\right]
\xrightarrow{R_1 \leftarrow R_1 - 2R_2}
\left[\begin{array}{cccc|c}
1 & 2 & 0 & -2 & -2 \\
0 & 0 & 1 & 2 & 2 \\
0 & 0 & 0 & 0 & 0
\end{array}\right].
$$

</div>

<p>The bottom row reads $0 = 0$, so the system <strong>is solvable</strong>! (If we had tried $\mathbf{b} = \begin{bmatrix} 2 \\ 8 \\ 11 \end{bmatrix}$ instead, the bottom row would have read $0 = 1$, giving no solution.)</p>

<p>### Step 1: Find one particular solution $\mathbf{x}_p$</p>

<p>Set <strong>all free variables to $0$</strong>: $x_2 = 0$ and $x_4 = 0$.</p>

<p>Then $R\mathbf{x}_p = \mathbf{d}$ immediately hands us the pivot variables:</p>

$$
x_1 = -2, \qquad x_3 = 2.
$$

<p>So</p>

$$
\mathbf{x}_p
=
\begin{bmatrix}
-2 \\ 0 \\ 2 \\ 0
\end{bmatrix}.
$$

<p>Quick check:</p>

$$
A\mathbf{x}_p
=
-2\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}
+
2\begin{bmatrix} 2 \\ 6 \\ 8 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 8 \\ 10 \end{bmatrix}
=
\mathbf{b}.
$$

<p>### Step 2: Add the nullspace solution $\mathbf{x}_n$</p>

<p>The zero row at the bottom does not change the pivot columns (1 and 3) or free columns (2 and 4), so the special solutions are identical to our $2 \times 4$ example:</p>

$$
\mathbf{s}_1 = \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\qquad
\mathbf{s}_2 = \begin{bmatrix} 2 \\ 0 \\ -2 \\ 1 \end{bmatrix}.
$$

<p>### Step 3: Combine them</p>

<p>Every solution to $A\mathbf{x} = \mathbf{b}$ has the form</p>

$$
\mathbf{x}
=
\mathbf{x}_p + \mathbf{x}_n
=
\begin{bmatrix} -2 \\ 0 \\ 2 \\ 0 \end{bmatrix}
+
c_1\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix}
+
c_2\begin{bmatrix} 2 \\ 0 \\ -2 \\ 1 \end{bmatrix},
$$

<p>where $c_1, c_2 \in \mathbb{R}$ are arbitrary constants.</p>

</div>

Why does $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n$ catch *every* solution? Because

$$
A(\mathbf{x}_p + \mathbf{x}_n) = A\mathbf{x}_p + A\mathbf{x}_n = \mathbf{b} + \mathbf{0} = \mathbf{b}.
$$

And conversely, if $\mathbf{x}$ is *any* solution to $A\mathbf{x} = \mathbf{b}$, then $A(\mathbf{x} - \mathbf{x}_p) = \mathbf{b} - \mathbf{b} = \mathbf{0}$, so $\mathbf{x} - \mathbf{x}_p$ must belong to $N(A)$.

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>When $A\mathbf{x} = \mathbf{b}$ is solvable, the <strong>complete solution</strong> is the sum of one particular solution and the entire nullspace:</p>

$$
\mathbf{x}_{\text{complete}} = \mathbf{x}_p + \mathbf{x}_n.
$$

<p>Geometrically, the solution set is the nullspace $N(A)$ <em>shifted away from the origin</em> by the vector $\mathbf{x}_p$.</p>

</div>

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Special Solutions and $N$ for a $2 \times 4$ Matrix
</div>

<p>Reduce</p>

$$
A
=
\begin{bmatrix}
1 & -1 & 2 & 1 \\
2 & -2 & 5 & 4
\end{bmatrix}
$$

<p>to $R$, find all special solutions, and assemble the nullspace matrix $N$. Verify $RN = 0$.</p>

<details>

<summary>Show solution</summary>

<p>Eliminate downward and then upward:</p>

$$
\begin{bmatrix}
1 & -1 & 2 & 1 \\
2 & -2 & 5 & 4
\end{bmatrix}
\xrightarrow{R_2 \leftarrow R_2 - 2R_1}
\begin{bmatrix}
1 & -1 & 2 & 1 \\
0 & 0 & 1 & 2
\end{bmatrix}
\xrightarrow{R_1 \leftarrow R_1 - 2R_2}
\begin{bmatrix}
1 & -1 & 0 & -3 \\
0 & 0 & 1 & 2
\end{bmatrix}
= R.
$$

<p>Pivot columns are 1 and 3; free columns are 2 and 4. The equations are $x_1 = x_2 + 3x_4$ and $x_3 = -2x_4$.</p>

<ul>
  <li>Set $x_2 = 1, x_4 = 0$: $\mathbf{s}_1 = \begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix}$.</li>
  <li>Set $x_2 = 0, x_4 = 1$: $\mathbf{s}_2 = \begin{bmatrix} 3 \\ 0 \\ -2 \\ 1 \end{bmatrix}$.</li>
</ul>

<p>The nullspace matrix is</p>

$$
N
=
\begin{bmatrix}
1 & 3 \\
1 & 0 \\
0 & -2 \\
0 & 1
\end{bmatrix}.
$$

<p>Checking:</p>

$$
RN
=
\begin{bmatrix}
1 & -1 & 0 & -3 \\
0 & 0 & 1 & 2
\end{bmatrix}
\begin{bmatrix}
1 & 3 \\
1 & 0 \\
0 & -2 \\
0 & 1
\end{bmatrix}
=
\begin{bmatrix}
0 & 0 \\
0 & 0
\end{bmatrix}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Complete Solution $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n$
</div>

<p>Find the complete solution to $A\mathbf{x} = \mathbf{b}$ for</p>

$$
A
=
\begin{bmatrix}
1 & 3 & 0 & 2 \\
0 & 0 & 1 & 4 \\
1 & 3 & 1 & 6
\end{bmatrix},
\qquad
\mathbf{b}
=
\begin{bmatrix}
4 \\ 2 \\ 6
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Reduce the augmented matrix $[A \mid \mathbf{b}]$:</p>

<div class="math-scroll">

$$
\left[\begin{array}{cccc|c}
1 & 3 & 0 & 2 & 4 \\
0 & 0 & 1 & 4 & 2 \\
1 & 3 & 1 & 6 & 6
\end{array}\right]
\xrightarrow{R_3 \leftarrow R_3 - R_1}
\left[\begin{array}{cccc|c}
1 & 3 & 0 & 2 & 4 \\
0 & 0 & 1 & 4 & 2 \\
0 & 0 & 1 & 4 & 2
\end{array}\right]
\xrightarrow{R_3 \leftarrow R_3 - R_2}
\left[\begin{array}{cccc|c}
1 & 3 & 0 & 2 & 4 \\
0 & 0 & 1 & 4 & 2 \\
0 & 0 & 0 & 0 & 0
\end{array}\right].
$$

</div>

<p>It is already in reduced row echelon form! Pivots are in columns 1 and 3; free variables are $x_2$ and $x_4$.</p>

<ul>
  <li><strong>Particular solution</strong> (set $x_2 = x_4 = 0$): $x_1 = 4$, $x_3 = 2$, so $\mathbf{x}_p = \begin{bmatrix} 4 \\ 0 \\ 2 \\ 0 \end{bmatrix}$.</li>
  <li><strong>Special solutions</strong> from $x_1 = -3x_2 - 2x_4$ and $x_3 = -4x_4$:</li>
</ul>

$$
\mathbf{s}_1 = \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix},
\qquad
\mathbf{s}_2 = \begin{bmatrix} -2 \\ 0 \\ -4 \\ 1 \end{bmatrix}.
$$

<p>The complete solution is</p>

$$
\mathbf{x}
=
\begin{bmatrix} 4 \\ 0 \\ 2 \\ 0 \end{bmatrix}
+
c_1\begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix}
+
c_2\begin{bmatrix} -2 \\ 0 \\ -4 \\ 1 \end{bmatrix},
\qquad c_1, c_2 \in \mathbb{R}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Only One Pivot, Three Special Solutions
</div>

<p>Find $R$ and the nullspace matrix $N$ for</p>

$$
A
=
\begin{bmatrix}
1 & 2 & -1 & 3 \\
2 & 4 & -2 & 6 \\
-1 & -2 & 1 & -3
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Rows 2 and 3 are multiples of row 1 ($2R_1$ and $-R_1$), so elimination gives</p>

$$
R
=
\begin{bmatrix}
1 & 2 & -1 & 3 \\
0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0
\end{bmatrix}.
$$

<p>There is only $1$ pivot (in column 1), so there are $3$ free variables: $x_2, x_3, x_4$. The single equation gives $x_1 = -2x_2 + x_3 - 3x_4$.</p>

<p>Setting each free variable to $1$ in turn:</p>

<ul>
  <li>$x_2 = 1, x_3 = 0, x_4 = 0 \implies \mathbf{s}_1 = \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix}$</li>
  <li>$x_2 = 0, x_3 = 1, x_4 = 0 \implies \mathbf{s}_2 = \begin{bmatrix} 1 \\ 0 \\ 1 \\ 0 \end{bmatrix}$</li>
  <li>$x_2 = 0, x_3 = 0, x_4 = 1 \implies \mathbf{s}_3 = \begin{bmatrix} -3 \\ 0 \\ 0 \\ 1 \end{bmatrix}$</li>
</ul>

<p>So</p>

$$
N
=
\begin{bmatrix}
-2 & 1 & -3 \\
1 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Reverse-Engineering $R$ from a Special Solution
</div>

<p>Construct a $2 \times 3$ matrix $R$ in reduced row echelon form whose nullspace is spanned by</p>

$$
\mathbf{s}
=
\begin{bmatrix}
-3 \\ 2 \\ 1
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Since $N(R)$ is spanned by one vector with $1$ in position 3, we can take $x_3$ as the free variable and $x_1, x_2$ as the pivot variables.</p>

<p>Then $R$ has the block form $[I_2 \;\; F]$ with $N = \begin{bmatrix} -F \\ 1 \end{bmatrix}$. Comparing with $\mathbf{s} = \begin{bmatrix} -3 \\ 2 \\ 1 \end{bmatrix}$ gives</p>

$$
-F = \begin{bmatrix} -3 \\ 2 \end{bmatrix}
\implies
F = \begin{bmatrix} 3 \\ -2 \end{bmatrix}.
$$

<p>Therefore,</p>

$$
R
=
\begin{bmatrix}
1 & 0 & 3 \\
0 & 1 & -2
\end{bmatrix}.
$$

<p>Check: $R\mathbf{s} = \begin{bmatrix} -3 + 0 + 3 \\ 0 + 2 - 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$.</p>

</details>

</div>

---

## Summary

- Reducing $U$ further to **reduced row echelon form $R$** scales every pivot to $1$ and clears all entries above every pivot.
- To compute the **special solutions**, set one free variable to $1$ and the remaining free variables to $0$, then solve $R\mathbf{x} = \mathbf{0}$ for the pivot variables.
- Putting the special solutions into the columns of $N$ gives the nullspace matrix satisfying $RN = 0$ and $AN = 0$.
- In block form, $R = \begin{bmatrix} I & F \end{bmatrix}$ leads directly to $N = \begin{bmatrix} -F \\ I \end{bmatrix}$.
- Whenever $A\mathbf{x} = \mathbf{b}$ is solvable, the **complete solution** is $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n$, where $\mathbf{x}_p$ sets all free variables to $0$ and $\mathbf{x}_n$ is any linear combination of the special solutions.

---

## What comes next?

Look at the two building blocks we have constructed so far:

- The **pivot columns of $A$** build the column space $C(A)$ with no wasted vectors.
- The **special solutions** build the nullspace $N(A)$ with no wasted vectors.

In Lesson 16, we give this exact gold-standard idea its proper name: a **Basis**.
