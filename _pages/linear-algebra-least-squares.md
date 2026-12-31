---
layout: linear-algebra-lesson
title: "Least Squares"
lesson_number: 22
module: "Module 5 · Orthogonality & Least Squares"
description: "Solving systems that have no exact solution."
permalink: /linear-algebra/least-squares/
---

## When real data refuses to lie on a line

Back in Module 1, we studied systems $A\mathbf{x} = \mathbf{b}$ where there was usually one clean solution—maybe two equations in two unknowns, or three equations in three unknowns.

Real life is rarely that neat. Imagine measuring a variable four, forty, or four thousand times in a lab or an economy. Each measurement gives one equation, while your model might only have two unknowns—say, an intercept $C$ and a slope $D$ for a line $y = C + Dt$.

You end up with a **tall, overdetermined system**: $m$ equations and $n$ unknowns, with $m > n$. Because of measurement noise and real-world randomness, the points do not sit on a single straight line.

> So $A\mathbf{x} = \mathbf{b}$ has **no exact solution**. Does that mean we give up?

No! We ask for the **best possible approximate solution** $\hat{\mathbf{x}}$—the one that makes the total squared error as small as possible. That method is **least squares**, and thanks to Lesson 21, we already know the exact geometry that solves it.

---

## 1. Why overdetermined systems usually have no solution

Recall the column space picture from Module 3:

$$
A\mathbf{x} = \mathbf{b} \text{ has a solution}
\quad\Longleftrightarrow\quad
\mathbf{b} \in C(A).
$$

When $A$ is $m \times n$ with $m > n$ (more rows than columns), the column space $C(A)$ has dimension at most $n$—strictly smaller than $m$.

Think of $m = 3$ and $n = 2$: the column space $C(A)$ is just a flat 2D plane slicing through 3D space $\mathbb{R}^3$. If you throw a noisy vector $\mathbf{b}$ into $\mathbb{R}^3$, what are the odds it lands *precisely* on that razor-thin plane? Virtually zero!

So instead of trying to solve the impossible equation $A\mathbf{x} = \mathbf{b}$, we **replace $\mathbf{b}$ with its closest point in $C(A)$**—its orthogonal projection $\mathbf{p}$.

---

## 2. Minimizing the squared error

For any candidate vector $\mathbf{x} \in \mathbb{R}^n$, the mismatch (or **residual vector**) is

$$
\mathbf{e} = \mathbf{b} - A\mathbf{x}.
$$

Its individual entries $e_1, e_2, \dots, e_m$ are the errors in each equation. To judge how close $A\mathbf{x}$ is to $\mathbf{b}$ overall, we measure the squared Euclidean length of the error vector:

$$
E(\mathbf{x})
=
\|A\mathbf{x} - \mathbf{b}\|^2
=
e_1^2 + e_2^2 + \cdots + e_m^2.
$$

Why *squared* errors? First, positive and negative errors cannot cancel each other out. Second, squared length is smooth and ties straight into Pythagoras and the dot product!

Now look at the projection $\mathbf{p} = A\hat{\mathbf{x}}$ of $\mathbf{b}$ onto $C(A)$. For any choice of $\mathbf{x}$, write:

$$
\mathbf{b} - A\mathbf{x} = (\mathbf{b} - \mathbf{p}) + (\mathbf{p} - A\mathbf{x}).
$$

Notice that $\mathbf{b} - \mathbf{p}$ is orthogonal to $C(A)$, while $\mathbf{p} - A\mathbf{x}$ lies *inside* $C(A)$. By the Pythagorean theorem:

$$
\|\mathbf{b} - A\mathbf{x}\|^2
=
\|\mathbf{b} - \mathbf{p}\|^2 + \|\mathbf{p} - A\mathbf{x}\|^2.
$$

The first term $\|\mathbf{b} - \mathbf{p}\|^2$ cannot be changed. The second term is always $\ge 0$, and it hits $0$ exactly when $A\mathbf{x} = \mathbf{p}$!

> The **least squares solution** $\hat{\mathbf{x}}$ minimizes the squared error $\|A\mathbf{x} - \mathbf{b}\|^2$—and it is literally the solution to $A\hat{\mathbf{x}} = \mathbf{p}$!

---

## 3. Deriving the normal equations

From Lesson 21, the projection $\mathbf{p} = A\hat{\mathbf{x}}$ is pinned down by the condition that the error vector $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ is orthogonal to every column of $A$:

$$
A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}.
$$

Rearranging gives the **normal equations**:

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}.
$$

Why are they called *normal* equations? In geometry, "normal" is another word for **perpendicular**—the residual vector $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ is normal to the column space $C(A)$!

### A quick calculus check

You can reach the exact same equation with calculus. Expand the squared error:

$$
E(\mathbf{x})
=
(A\mathbf{x} - \mathbf{b})^T(A\mathbf{x} - \mathbf{b})
=
\mathbf{x}^T A^T A\mathbf{x} - 2\mathbf{b}^T A\mathbf{x} + \mathbf{b}^T\mathbf{b}.
$$

Setting the partial derivatives with respect to each entry of $\mathbf{x}$ to zero (the gradient $\nabla E(\hat{\mathbf{x}}) = \mathbf{0}$) gives $2A^T A\hat{\mathbf{x}} - 2A^T\mathbf{b} = \mathbf{0}$, which simplifies right back to:

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}.
$$

Geometry and calculus shake hands on the exact same answer!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>To find the least squares solution $\hat{\mathbf{x}}$ that minimizes $\|A\mathbf{x} - \mathbf{b}\|^2$, simply multiply both sides of $A\mathbf{x} = \mathbf{b}$ on the left by $A^T$ and solve the square $n\times n$ system:</p>

$$
A^T A\hat{\mathbf{x}} = A^T\mathbf{b}.
$$

<p>When $A$ has linearly independent columns, the unique solution is $\hat{\mathbf{x}} = (A^T A)^{-1} A^T\mathbf{b}$, the closest vector in $C(A)$ is $\mathbf{p} = A\hat{\mathbf{x}}$, and the residual $\mathbf{e} = \mathbf{b} - \mathbf{p}$ satisfies $A^T\mathbf{e} = \mathbf{0}$.</p>

</div>

---

## 4. When is $A^T A$ invertible?

Notice that $A^T A$ is always an $n \times n$ **square, symmetric** matrix—even when $A$ itself is tall and rectangular! (Proof of symmetry: $(A^T A)^T = A^T (A^T)^T = A^T A$.)

But when can we actually invert $A^T A$ to guarantee a **unique** least squares solution $\hat{\mathbf{x}}$?

> **$A^T A$ is invertible if and only if the columns of $A$ are linearly independent** (i.e., $A$ has full column rank $r = n$).

Let us prove the core fact behind this: **$A^T A$ and $A$ always share the exact same nullspace**, $N(A^T A) = N(A)$.

- If $A\mathbf{x} = \mathbf{0}$, then multiplying by $A^T$ immediately gives $A^T A\mathbf{x} = \mathbf{0}$. So $N(A) \subseteq N(A^T A)$.
- Conversely, suppose $A^T A\mathbf{x} = \mathbf{0}$. Multiply on the left by $\mathbf{x}^T$:

$$
\mathbf{x}^T A^T A\mathbf{x} = 0
\quad\Longrightarrow\quad
(A\mathbf{x})^T(A\mathbf{x}) = 0
\quad\Longrightarrow\quad
\|A\mathbf{x}\|^2 = 0
\quad\Longrightarrow\quad
A\mathbf{x} = \mathbf{0}.
$$

So $N(A^T A) \subseteq N(A)$, which proves $N(A^T A) = N(A)$!

Therefore:

$$
A^T A \text{ is invertible}
\;\Longleftrightarrow\;
N(A^T A) = \{\mathbf{0}\}
\;\Longleftrightarrow\;
N(A) = \{\mathbf{0}\}
\;\Longleftrightarrow\;
\text{columns of } A \text{ are linearly independent.}
$$

If two columns of $A$ are redundant (dependent), $A\hat{\mathbf{x}} = \mathbf{p}$ still has a unique best projection $\mathbf{p}$, but *infinitely many* parameter vectors $\hat{\mathbf{x}}$ produce that same $\mathbf{p}$.

---

## 5. Worked example: fitting a best-fit line

<div class="example">

<div class="example-title">
Example · Best-Fit Line Through Four Data Points
</div>

<p>Find the line $y = C + Dt$ that best fits the four data points:</p>

$$
(0, 1), \qquad (1, 3), \qquad (2, 4), \qquad (3, 4).
$$

<strong>Step 1: Set up the overdetermined system $A\mathbf{x} = \mathbf{b}$.</strong>

<p>Plug each point $(t_i, y_i)$ into $C + Dt_i = y_i$:</p>

$$
\begin{aligned}
C + 0D &= 1,\\
C + 1D &= 3,\\
C + 2D &= 4,\\
C + 3D &= 4.
\end{aligned}
\qquad\Longrightarrow\qquad
\underbrace{\begin{bmatrix}
1 & 0 \\
1 & 1 \\
1 & 2 \\
1 & 3
\end{bmatrix}}_{A}
\underbrace{\begin{bmatrix} C \\ D \end{bmatrix}}_{\mathbf{x}}
=
\underbrace{\begin{bmatrix} 1 \\ 3 \\ 4 \\ 4 \end{bmatrix}}_{\mathbf{b}}.
$$

<p>Clearly no straight line passes through all four points (the slope jumps from $2$ to $1$ to $0$).</p>

<strong>Step 2: Form the normal equations $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$.</strong>

$$
A^T A
=
\begin{bmatrix}
1 & 1 & 1 & 1 \\
0 & 1 & 2 & 3
\end{bmatrix}
\begin{bmatrix}
1 & 0 \\
1 & 1 \\
1 & 2 \\
1 & 3
\end{bmatrix}
=
\begin{bmatrix}
4 & 6 \\
6 & 14
\end{bmatrix},
\qquad
A^T\mathbf{b}
=
\begin{bmatrix}
1 & 1 & 1 & 1 \\
0 & 1 & 2 & 3
\end{bmatrix}
\begin{bmatrix}
1 \\ 3 \\ 4 \\ 4
\end{bmatrix}
=
\begin{bmatrix}
12 \\ 23
\end{bmatrix}.
$$

<p>So the $2\times 2$ normal system is:</p>

$$
\begin{aligned}
4\hat{C} + 6\hat{D} &= 12,\\
6\hat{C} + 14\hat{D} &= 23.
\end{aligned}
$$

<strong>Step 3: Solve for $\hat{C}$ and $\hat{D}$.</strong>

<p>The determinant of $A^T A$ is $(4)(14) - (6)(6) = 56 - 36 = 20$. Using the $2\times 2$ inverse:</p>

$$
\begin{bmatrix} \hat{C} \\ \hat{D} \end{bmatrix}
=
\frac{1}{20}
\begin{bmatrix}
14 & -6 \\
-6 & 4
\end{bmatrix}
\begin{bmatrix}
12 \\ 23
\end{bmatrix}
=
\frac{1}{20}
\begin{bmatrix}
168 - 138 \\
-72 + 92
\end{bmatrix}
=
\frac{1}{20}
\begin{bmatrix}
30 \\ 20
\end{bmatrix}
=
\begin{bmatrix}
3/2 \\ 1
\end{bmatrix}.
$$

<p>The best-fit line is</p>

$$
\hat{y} = \frac{3}{2} + t.
$$

<strong>Step 4: Compute the fitted values, residuals, and minimum squared error.</strong>

$$
\mathbf{p} = A\hat{\mathbf{x}}
=
\begin{bmatrix}
3/2 \\ 5/2 \\ 7/2 \\ 9/2
\end{bmatrix},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{p}
=
\begin{bmatrix}
1 \\ 3 \\ 4 \\ 4
\end{bmatrix}
-
\begin{bmatrix}
3/2 \\ 5/2 \\ 7/2 \\ 9/2
\end{bmatrix}
=
\begin{bmatrix}
-1/2 \\ 1/2 \\ 1/2 \\ -1/2
\end{bmatrix}.
$$

<p>Verify orthogonality ($A^T\mathbf{e} = \mathbf{0}$):</p>

<ul>
  <li>First entry (column of $1$'s): $-\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - \frac{1}{2} = 0$ (the residuals sum to zero!).</li>
  <li>Second entry (column of $t$'s): $(0)(-\frac{1}{2}) + (1)(\frac{1}{2}) + (2)(\frac{1}{2}) + (3)(-\frac{1}{2}) = 0$.</li>
</ul>

<p>The minimum possible sum of squared errors is</p>

$$
\|\mathbf{e}\|^2
=
\left(-\frac{1}{2}\right)^2 + \left(\frac{1}{2}\right)^2 + \left(\frac{1}{2}\right)^2 + \left(-\frac{1}{2}\right)^2
=
\frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4}
=
1.
$$

<p>No other line in the entire plane can beat a total squared error of $1$!</p>

</div>

---

## 6. Fitting a parabola (preview)

What if your data curves instead of following a straight line? Say you want to fit a **parabola**:

$$
y = C + Dt + Et^2
$$

to four data points $(t_1, y_1), (t_2, y_2), (t_3, y_3), (t_4, y_4)$.

Here is the pleasant surprise: **fitting a parabola is still linear least squares!** Why? Because the equation is *linear in the unknown parameters* $C, D, E$—even though it contains $t^2$. You know the $t_i$ numbers already; they are just entries of the matrix $A$:

$$
\underbrace{\begin{bmatrix}
1 & t_1 & t_1^2 \\
1 & t_2 & t_2^2 \\
1 & t_3 & t_3^2 \\
1 & t_4 & t_4^2
\end{bmatrix}}_{A}
\begin{bmatrix} C \\ D \\ E \end{bmatrix}
=
\begin{bmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{bmatrix}.
$$

Once $A$ is written down, the exact same normal equations $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$ (now a $3\times 3$ system) hand you the best-fit parabola! The same trick fits cubics, sine/cosine waves, and virtually any model built as a linear combination of chosen basis functions.

---

## 7. Connection to linear regression and econometrics

If you have taken—or plan to take—statistics or econometrics, you just derived **Ordinary Least Squares (OLS)** from scratch!

In econometrics, we usually rename the symbols:

| Linear Algebra | Econometrics / Statistics |
| :--- | :--- |
| $A$ ($m \times n$ matrix) | $X$ ($n \times k$ design matrix of regressors) |
| $\mathbf{b}$ | $\mathbf{y}$ (outcome vector) |
| $\hat{\mathbf{x}}$ | $\hat{\boldsymbol{\beta}}$ (estimated coefficients) |
| $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ | $\hat{\boldsymbol{\varepsilon}} = \mathbf{y} - X\hat{\boldsymbol{\beta}}$ (residuals) |

So the famous OLS formula

$$
\hat{\boldsymbol{\beta}} = (X^T X)^{-1} X^T \mathbf{y}
$$

is literally our projection coefficient $\hat{\mathbf{x}} = (A^T A)^{-1} A^T \mathbf{b}$ in a different outfit! Look at the immediate payoffs:

1. **The residuals are orthogonal to every regressor:** $X^T\hat{\boldsymbol{\varepsilon}} = \mathbf{0}$. Whenever the model includes an intercept (a column of $1$'s in $X$), the first row of $X^T\hat{\boldsymbol{\varepsilon}} = \mathbf{0}$ guarantees that **the residuals always sum to zero**: $\sum \hat{\varepsilon}_i = 0$.
2. **No perfect multicollinearity = full column rank:** The textbook OLS assumption that $X$ has no redundant columns (no perfect multicollinearity) is literally the exact condition that $N(X) = \{\mathbf{0}\}$, which guarantees $X^T X$ is invertible!
3. **Predicted values $\hat{\mathbf{y}} = P\mathbf{y}$:** Statisticians call the projection matrix $P = X(X^T X)^{-1} X^T$ the **hat matrix** $H$—because it "puts the hat" on $\mathbf{y}$!

---

## Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Best-Fit Line Through Three Points
</div>

<p>Find the least squares line $y = C + Dt$ through $(0, 1)$, $(1, 1)$, and $(2, 4)$. Compute the residual vector $\mathbf{e}$, check that $A^T\mathbf{e} = \mathbf{0}$, and find the minimum squared error $\|\mathbf{e}\|^2$.</p>

<details>

<summary>Show solution</summary>

<p>Set up $A\mathbf{x} = \mathbf{b}$:</p>

$$
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix},
\qquad
\mathbf{b} = \begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix}.
$$

<p>Form the normal equations:</p>

$$
A^T A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix},
\qquad
A^T\mathbf{b} = \begin{bmatrix} 6 \\ 9 \end{bmatrix}.
$$

<p>The determinant is $(3)(5) - (3)(3) = 6$, so</p>

$$
\begin{bmatrix} \hat{C} \\ \hat{D} \end{bmatrix}
=
\frac{1}{6}
\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}
\begin{bmatrix} 6 \\ 9 \end{bmatrix}
=
\frac{1}{6}
\begin{bmatrix} 3 \\ 9 \end{bmatrix}
=
\begin{bmatrix} 1/2 \\ 3/2 \end{bmatrix}.
$$

<p>The best-fit line is $\hat{y} = \frac{1}{2} + \frac{3}{2}t$.</p>

<p>Compute fitted values and residuals:</p>

$$
\mathbf{p} = \begin{bmatrix} 1/2 \\ 2 \\ 7/2 \end{bmatrix},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 1/2 \\ -1 \\ 1/2 \end{bmatrix}.
$$

<p>Check orthogonality:</p>

$$
A^T\mathbf{e}
=
\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix}
\begin{bmatrix} 1/2 \\ -1 \\ 1/2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

<p>Minimum squared error: $\|\mathbf{e}\|^2 = \frac{1}{4} + 1 + \frac{1}{4} = \frac{3}{2}$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Best-Fit Horizontal Line Gives the Mean
</div>

<p>Fit the constant model $y = C$ (a horizontal line) to arbitrary data points $y_1, y_2, \dots, y_m$ using least squares. Show that $\hat{C}$ is always the sample average $\bar{y}$.</p>

<details>

<summary>Show solution</summary>

<p>The system $A\mathbf{x} = \mathbf{b}$ has a single column of ones:</p>

$$
A = \begin{bmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{bmatrix},
\qquad
\mathbf{x} = [C],
\qquad
\mathbf{b} = \begin{bmatrix} y_1 \\ y_2 \\ \vdots \\ y_m \end{bmatrix}.
$$

<p>Compute $A^T A$ and $A^T\mathbf{b}$:</p>

$$
A^T A = 1^2 + 1^2 + \cdots + 1^2 = m,
\qquad
A^T\mathbf{b} = y_1 + y_2 + \cdots + y_m.
$$

<p>The normal equation $m\hat{C} = \sum_{i=1}^m y_i$ gives</p>

$$
\hat{C} = \frac{y_1 + y_2 + \cdots + y_m}{m} = \bar{y}.
$$

<p>So the sample mean is literally the 1D least squares projection of $\mathbf{y}$ onto the line of all ones!</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Fitting a Parabola
</div>

<p>Find the best-fit parabola $y = C + Dt + Et^2$ through the five symmetric points</p>

$$
(-2, 5), \qquad (-1, 1), \qquad (0, 2), \qquad (1, 1), \qquad (2, 5).
$$

<p>Also compute the residual vector $\mathbf{e}$ and the sum of squared errors $\|\mathbf{e}\|^2$.</p>

<details>

<summary>Show solution</summary>

<p>Set up the $5\times 3$ design matrix:</p>

$$
A = \begin{bmatrix}
1 & -2 & 4 \\
1 & -1 & 1 \\
1 & 0 & 0 \\
1 & 1 & 1 \\
1 & 2 & 4
\end{bmatrix},
\qquad
\mathbf{b} = \begin{bmatrix} 5 \\ 1 \\ 2 \\ 1 \\ 5 \end{bmatrix}.
$$

<p>Compute $A^T A$ and $A^T\mathbf{b}$ (watch how symmetry makes column 2 orthogonal to columns 1 and 3!):</p>

$$
A^T A = \begin{bmatrix}
5 & 0 & 10 \\
0 & 10 & 0 \\
10 & 0 & 34
\end{bmatrix},
\qquad
A^T\mathbf{b} = \begin{bmatrix} 14 \\ 0 \\ 42 \end{bmatrix}.
$$

<p>From row 2, $10\hat{D} = 0 \implies \hat{D} = 0$. Rows 1 and 3 give:</p>

$$
\begin{aligned}
5\hat{C} + 10\hat{E} &= 14,\\
10\hat{C} + 34\hat{E} &= 42.
\end{aligned}
$$

<p>Subtract twice the first equation from the second: $14\hat{E} = 14 \implies \hat{E} = 1$. Substitute back: $5\hat{C} + 10 = 14 \implies \hat{C} = \frac{4}{5}$.</p>

<p>So the best-fit parabola is $\hat{y} = \frac{4}{5} + t^2$.</p>

<p>The fitted values are $\mathbf{p} = \begin{bmatrix} 24/5 \\ 9/5 \\ 4/5 \\ 9/5 \\ 24/5 \end{bmatrix}$, so the residuals are</p>

$$
\mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 1/5 \\ -4/5 \\ 6/5 \\ -4/5 \\ 1/5 \end{bmatrix}.
$$

<p>And the squared error is</p>

$$
\|\mathbf{e}\|^2 = \frac{1 + 16 + 36 + 16 + 1}{25} = \frac{70}{25} = \frac{14}{5}.
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Invertibility of $A^T A$ (Full Column Rank vs. Multicollinearity)
</div>

<p>For each matrix below, decide whether $A^T A$ is invertible <em>without</em> computing $A^T A$ first. Then explain what that means for the least squares problem $A\mathbf{x} = \mathbf{b}$.</p>

$$
A_1 = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix},
\qquad
A_2 = \begin{bmatrix} 1 & 2 & 3 \\ 1 & 3 & 4 \\ 1 & 4 & 5 \\ 1 & 5 & 6 \end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<ul>
  <li>For $A_1$: the two columns are not multiples of each other, so they are linearly independent (full column rank $r = 2 = n$). Therefore $N(A_1) = \{\mathbf{0}\}$, so $A_1^T A_1$ <strong>is invertible</strong>, and the least squares problem has a <strong>unique</strong> solution $\hat{\mathbf{x}}$.</li>
  <li>For $A_2$: notice that $(\text{column } 1) + (\text{column } 2) = (\text{column } 3)$ in every row! Thus the columns are linearly dependent (rank $r = 2 < 3$), and $\mathbf{n} = \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix}$ lies in $N(A_2) = N(A_2^T A_2)$. Therefore $A_2^T A_2$ is <strong>not invertible (singular)</strong>. (In econometrics, this is called <em>perfect multicollinearity</em>.) The projection $\mathbf{p}$ is still unique, but infinitely many vectors $\hat{\mathbf{x}}$ achieve the same minimum squared error.</li>
</ul>

</details>

</div>

---

## Summary

- Overdetermined systems $A\mathbf{x} = \mathbf{b}$ ($m > n$) usually have no exact solution because $\mathbf{b} \notin C(A)$.
- **Least squares** finds $\hat{\mathbf{x}}$ to minimize $\|A\mathbf{x} - \mathbf{b}\|^2$ by projecting $\mathbf{b}$ onto $C(A)$ so that $A\hat{\mathbf{x}} = \mathbf{p}$.
- Requiring $\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}$ to be orthogonal to $C(A)$ produces the **normal equations** $A^T A\hat{\mathbf{x}} = A^T\mathbf{b}$.
- $A^T A$ is always square and symmetric, shares the same nullspace as $A$, and is **invertible if and only if $A$ has linearly independent columns** (full column rank).
- Fitting lines, parabolas, and higher-degree polynomials are all examples of linear least squares—because the model is linear in the unknown parameters.
- In statistics and econometrics, least squares is **OLS regression**: $\hat{\boldsymbol{\beta}} = (X^T X)^{-1} X^T\mathbf{y}$.

---

## What comes next?

Have you noticed the one annoying step in projections and least squares? Computing and inverting $A^T A$!

Now ask yourself: **what if the columns of our basis were already orthonormal?** Then $Q^T Q = I$—no matrix inverse at all!

In Lesson 23, **Gram–Schmidt**, we learn a simple, step-by-step recipe that takes *any* list of independent vectors and straightens them into an orthonormal basis for the exact same space.
