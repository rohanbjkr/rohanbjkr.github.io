---
layout: linear-algebra-lesson
title: "Powers of a Matrix"
lesson_number: 31
module: "Module 7 · Eigenvalues & Eigenvectors"
description: "Using eigenvalues to understand repeated matrix operations."
permalink: /linear-algebra/powers-of-matrices/
---

## Why multiply a matrix 100 times?

Many real-world systems evolve in discrete steps:

- A population grows or shifts between cities each year.
- A web surfer clicks randomly from page to page.
- A recurrence relation like the Fibonacci sequence builds each term from the previous two.

Each step multiplies the current state vector $\mathbf{u}_k$ by a fixed matrix $A$:

$$
\mathbf{u}_{k+1} = A\mathbf{u}_k.
$$

After $k$ steps, the state is $\mathbf{u}_k = A^k \mathbf{u}_0$.

Computing $A^{20}$ or $A^{100}$ by brute-force matrix multiplication is miserable—and worse, the raw numbers hide *why* the system grows, shrinks, or settles down.

With diagonalization from Lesson 30, both problems disappear at once.

---

## 1. The miracle of $A^k = S\Lambda^k S^{-1}$

Suppose $A$ is diagonalizable: $A = S\Lambda S^{-1}$. Multiply $A$ by itself:

$$
A^2 = (S\Lambda S^{-1})(S\Lambda S^{-1}) = S\Lambda \underbrace{(S^{-1}S)}_{I} \Lambda S^{-1} = S\Lambda^2 S^{-1}.
$$

All the inner $S^{-1}S$ pairs cancel to the identity! Repeating $k$ times gives:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Powers of a Diagonalizable Matrix
</div>

<p>If $A = S\Lambda S^{-1}$, then for any positive integer $k$:</p>

$$
A^k = S \Lambda^k S^{-1} = S \begin{bmatrix} \lambda_1^k & & \\ & \ddots & \\ & & \lambda_n^k \end{bmatrix} S^{-1}.
$$

<p>(And if all $\lambda_i \neq 0$, this even works for negative integers: $A^{-1} = S\Lambda^{-1}S^{-1}$!)</p>

<p>Thus <strong>$A^k$ has the exact same eigenvectors as $A$, and its eigenvalues are $\lambda_1^k, \lambda_2^k, \ldots, \lambda_n^k$.</strong></p>

</div>

Look how easy it is to raise a diagonal matrix to the 100th power: you just raise each diagonal number to the 100th power!

<div class="example">

<div class="example-title">
Example — Exact formula for $A^k$
</div>

<p>Return to our familiar matrix $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, which we diagonalized in Lesson 30:</p>

$$
S = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \qquad
\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}, \qquad
S^{-1} = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}.
$$

<p>For <em>any</em> integer $k \ge 0$:</p>

<div class="math-scroll">

$$
A^k = S\Lambda^k S^{-1}
= \frac{1}{3}\begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 5^k & 2^k \\ 5^k & -2\cdot 2^k \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}
= \frac{1}{3}\begin{bmatrix} 2\cdot 5^k + 2^k & 5^k - 2^k \\ 2\cdot 5^k - 2\cdot 2^k & 5^k + 2\cdot 2^k \end{bmatrix}.
$$

</div>

<p>Let's test this formula on small powers:</p>

<ul>
  <li>$k = 2$: $\frac{1}{3}\begin{bmatrix} 54 & 21 \\ 42 & 33 \end{bmatrix} = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}$. Check directly: $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}^2 = \begin{bmatrix} 16+2 & 4+3 \\ 8+6 & 2+9 \end{bmatrix} = \begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}$. $\checkmark$</li>
  <li>$k = 3$: $\frac{1}{3}\begin{bmatrix} 258 & 117 \\ 234 & 141 \end{bmatrix} = \begin{bmatrix} 86 & 39 \\ 78 & 47 \end{bmatrix}$. Check directly: $\begin{bmatrix} 18 & 7 \\ 14 & 11 \end{bmatrix}\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 86 & 39 \\ 78 & 47 \end{bmatrix}$. $\checkmark$</li>
  <li>$k = 10$: without multiplying 10 times, since $5^{10} = 9{,}765{,}625$ and $2^{10} = 1{,}024$, we get $A^{10} = \begin{bmatrix} 6{,}510{,}758 & 3{,}254{,}867 \\ 6{,}509{,}734 & 3{,}255{,}891 \end{bmatrix}$ in one line!</li>
</ul>

</div>

---

## 2. Tracking a vector over time: stability

When we apply $A^k$ to a starting vector $\mathbf{u}_0$, there is an even cleaner way to see what happens—without writing $S^{-1}$ at all!

Since the eigenvectors $\mathbf{x}_1, \ldots, \mathbf{x}_n$ form a basis of $\mathbb{R}^n$, write $\mathbf{u}_0$ as a linear combination of them:

$$
\mathbf{u}_0 = c_1\mathbf{x}_1 + c_2\mathbf{x}_2 + \cdots + c_n\mathbf{x}_n.
$$

(Notice the vector $\mathbf{c}$ of coefficients is literally $S^{-1}\mathbf{u}_0$.)

Now apply $A$ once: each eigenvector just picks up its eigenvalue $\lambda_i$. Apply $A$ **$k$ times**: each eigenvector picks up $\lambda_i^k$!

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Evolution in the Eigenvector Basis
</div>

<p>If $\mathbf{u}_0 = c_1\mathbf{x}_1 + c_2\mathbf{x}_2 + \cdots + c_n\mathbf{x}_n$, then after $k$ steps:</p>

$$
\mathbf{u}_k = A^k\mathbf{u}_0 = c_1 \lambda_1^k \mathbf{x}_1 + c_2 \lambda_2^k \mathbf{x}_2 + \cdots + c_n \lambda_n^k \mathbf{x}_n.
$$

</div>

That single formula immediately reveals the **long-run stability** of $\mathbf{u}_k$ as $k \to \infty$:

| Eigenvalue size | Behavior of $\lambda_i^k$ as $k \to \infty$ | Effect on $\mathbf{u}_k$ |
| --- | --- | --- |
| $\lvert \lambda_i \rvert < 1$ | Shrinks to $0$ | That component **dies out** (stable decay) |
| $\lvert \lambda_i \rvert = 1$ | Stays at magnitude $1$ | **Persists** forever (steady state if $\lambda_i = 1$, oscillates if $-1$ or complex) |
| $\lvert \lambda_i \rvert > 1$ | Grows exponentially | **Explodes** and dominates everything else |

In particular, **$A^k \to 0$ as $k \to \infty$ for every starting vector if and only if every eigenvalue satisfies $\lvert \lambda_i \rvert < 1$.**

---

## 3. Classic example: Fibonacci numbers and Binet's formula

The Fibonacci sequence starts with $F_0 = 0, F_1 = 1$, and every new term is the sum of the two before it:

$$
0,\; 1,\; 1,\; 2,\; 3,\; 5,\; 8,\; 13,\; 21,\; 34,\; 55,\; \ldots
$$

That recurrence is $F_{k+2} = F_{k+1} + F_k$. To use linear algebra, pair two consecutive terms into a state vector:

$$
\mathbf{u}_k = \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}, \qquad \mathbf{u}_0 = \begin{bmatrix} F_1 \\ F_0 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

Then one step forward is:

$$
\mathbf{u}_{k+1} = \begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix}
= \begin{bmatrix} F_{k+1} + F_k \\ F_{k+1} \end{bmatrix}
= \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}
= A\mathbf{u}_k.
$$

So $\mathbf{u}_k = A^k \mathbf{u}_0$ for the Fibonacci matrix $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$!

<div class="example">

<div class="example-title">
Example — Deriving Binet's formula with eigenvalues
</div>

<p><strong>Step 1: Find the eigenvalues of $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$.</strong></p>

<p>Here $\operatorname{tr}(A) = 1$ and $\det(A) = -1$, so:</p>

$$
\lambda^2 - \lambda - 1 = 0.
$$

<p>By the quadratic formula:</p>

$$
\lambda_1 = \frac{1 + \sqrt{5}}{2} \approx 1.6180, \qquad
\lambda_2 = \frac{1 - \sqrt{5}}{2} \approx -0.6180.
$$

<p>The larger root $\lambda_1 = \varphi = \frac{1+\sqrt{5}}{2}$ is the famous <strong>golden ratio</strong>! Notice that $\lvert \lambda_1 \rvert > 1$ while $\lvert \lambda_2 \rvert < 1$.</p>

<p><strong>Step 2: Find the eigenvectors.</strong></p>

<p>Since $A - \lambda I = \begin{bmatrix} 1 - \lambda & 1 \\ 1 & -\lambda \end{bmatrix}$, the second row says $x_1 - \lambda x_2 = 0$, so $x_1 = \lambda x_2$. Choosing $x_2 = 1$ gives:</p>

$$
\mathbf{x}_1 = \begin{bmatrix} \lambda_1 \\ 1 \end{bmatrix}, \qquad
\mathbf{x}_2 = \begin{bmatrix} \lambda_2 \\ 1 \end{bmatrix}.
$$

<p><strong>Step 3: Write $\mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ in the eigenvector basis.</strong></p>

<p>Solve $c_1\mathbf{x}_1 + c_2\mathbf{x}_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$:</p>

$$
\begin{cases} c_1\lambda_1 + c_2\lambda_2 = 1, \\ c_1 + c_2 = 0. \end{cases}
$$

<p>From the second equation, $c_2 = -c_1$. Substitute into the first:</p>

$$
c_1(\lambda_1 - \lambda_2) = 1.
$$

<p>Since $\lambda_1 - \lambda_2 = \frac{1+\sqrt{5}}{2} - \frac{1-\sqrt{5}}{2} = \sqrt{5}$, we get:</p>

$$
c_1 = \frac{1}{\sqrt{5}}, \qquad c_2 = -\frac{1}{\sqrt{5}}.
$$

<p><strong>Step 4: Read off $F_k$ from $\mathbf{u}_k = c_1\lambda_1^k\mathbf{x}_1 + c_2\lambda_2^k\mathbf{x}_2$.</strong></p>

$$
\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}
= \frac{1}{\sqrt{5}}\lambda_1^k \begin{bmatrix} \lambda_1 \\ 1 \end{bmatrix}
- \frac{1}{\sqrt{5}}\lambda_2^k \begin{bmatrix} \lambda_2 \\ 1 \end{bmatrix}.
$$

<p>The bottom entry gives <strong>Binet's closed-form formula</strong> for the $k$-th Fibonacci number:</p>

$$
F_k = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^k - \left(\frac{1 - \sqrt{5}}{2}\right)^k\right].
$$

</div>

Look at the stunning bonus hidden in our stability table: because $\lvert \lambda_2 \rvert \approx 0.618 < 1$, the second term vanishes rapidly as $k$ grows! For large $k$:

$$
F_k \approx \frac{\varphi^k}{\sqrt{5}} \qquad \text{(rounded to the nearest integer!)}.
$$

For example, at $k = 10$, $\varphi^{10}/\sqrt{5} \approx 55.0036$, which rounds right to $F_{10} = 55$! And the ratio of consecutive Fibonacci numbers converges straight to the dominant eigenvalue:

$$
\frac{F_{k+1}}{F_k} \longrightarrow \lambda_1 = \varphi = \frac{1+\sqrt{5}}{2} \approx 1.6180.
$$

---

## 4. A preview of Markov matrices: eigenvalue 1 dominates

Now look at a second kind of repeated operation—where total probability (or total population) stays conserved at $100\%$.

<div class="example">

<div class="example-title">
Example — People moving between a city and its suburbs
</div>

<p>Each year, suppose:</p>

<ul>
  <li>Of city residents, $80\%$ stay in the city and $20\%$ move to the suburbs.</li>
  <li>Of suburban residents, $30\%$ move to the city and $70\%$ stay in the suburbs.</li>
</ul>

<p>If $\mathbf{u}_k = \begin{bmatrix} \text{city share} \\ \text{suburb share} \end{bmatrix}$, then $\mathbf{u}_{k+1} = P\mathbf{u}_k$, where</p>

$$
P = \begin{bmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{bmatrix}.
$$

<p>Notice every entry is nonnegative and every <strong>column adds up to $1$</strong>. That makes $P$ a <strong>Markov (transition) matrix</strong>.</p>

<p>Find its eigenvalues: $\operatorname{tr}(P) = 0.8 + 0.7 = 1.5$ and $\det(P) = 0.56 - 0.06 = 0.5$, so:</p>

$$
\lambda^2 - 1.5\lambda + 0.5 = (\lambda - 1)(\lambda - 0.5) = 0 \implies \lambda_1 = 1, \quad \lambda_2 = 0.5.
$$

<p>Find the eigenvectors:</p>

<ul>
  <li>For $\lambda_1 = 1$: $P - I = \begin{bmatrix} -0.2 & 0.3 \\ 0.2 & -0.3 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 3 \\ 2 \end{bmatrix}$ (or normalized to sum to $1$: $\begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}$).</li>
  <li>For $\lambda_2 = 0.5$: $P - 0.5I = \begin{bmatrix} 0.3 & 0.3 \\ 0.2 & 0.2 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</li>
</ul>

<p>Suppose everyone starts in the city: $\mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} = 0.2\begin{bmatrix} 3 \\ 2 \end{bmatrix} + 0.4\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. After $k$ years:</p>

$$
\mathbf{u}_k = 0.2(1)^k\begin{bmatrix} 3 \\ 2 \end{bmatrix} + 0.4(0.5)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix}
= \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix} + 0.4(0.5)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>Watch the progression:</p>

<ul>
  <li>$k = 1$: $\mathbf{u}_1 = \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix}$</li>
  <li>$k = 2$: $\mathbf{u}_2 = \begin{bmatrix} 0.7 \\ 0.3 \end{bmatrix}$</li>
  <li>$k = 3$: $\mathbf{u}_3 = \begin{bmatrix} 0.65 \\ 0.35 \end{bmatrix}$</li>
  <li>$k = 4$: $\mathbf{u}_4 = \begin{bmatrix} 0.625 \\ 0.375 \end{bmatrix}$</li>
  <li>$k \to \infty$: $(0.5)^k \to 0$, so $\mathbf{u}_k \longrightarrow \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}$!</li>
</ul>

<p>Even better: <strong>no matter what starting split</strong> $\mathbf{u}_0$ you pick (as long as its entries sum to $1$), the coefficient on $\mathbf{x}_1 = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}$ is always $1$ (since the entries of $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ sum to $0$!). So the population <em>always</em> settles to the steady state $60\%$ city, $40\%$ suburbs!</p>

</div>

We will explore Markov matrices in full depth in Module 9—for now, notice how the eigenvalue $\lambda_1 = 1$ literally *is* the long-run equilibrium.

---

## 5. Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Compute $A^k$ and $A^4$
</div>

<p>Using the diagonalization of $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ from Lesson 30, find a closed formula for $A^k$ and evaluate $A^4$.</p>

<details>

<summary>Show solution</summary>

<p>From Lesson 30,</p>

$$
S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \qquad
\Lambda = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}, \qquad
S^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}.
$$

<p>Therefore:</p>

$$
A^k = S\Lambda^k S^{-1}
= \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2^k & 0 \\ 0 & 3^k \end{bmatrix}\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 2^k & 3^k \\ 0 & 3^k \end{bmatrix}\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 2^k & 3^k - 2^k \\ 0 & 3^k \end{bmatrix}.
$$

<p>For $k = 4$:</p>

$$
A^4 = \begin{bmatrix} 16 & 81 - 16 \\ 0 & 81 \end{bmatrix} = \begin{bmatrix} 16 & 65 \\ 0 & 81 \end{bmatrix}. \quad \checkmark
$$

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — A shrinking system
</div>

<p>Let</p>

$$
A = \begin{bmatrix} 0.4 & 0.1 \\ 0.2 & 0.3 \end{bmatrix} \qquad \text{and} \qquad \mathbf{u}_0 = \begin{bmatrix} 3 \\ 0 \end{bmatrix}.
$$

<p>Find a formula for $\mathbf{u}_k = A^k\mathbf{u}_0$ and determine $\lim_{k \to \infty} \mathbf{u}_k$.</p>

<details>

<summary>Show solution</summary>

<p>We have $\operatorname{tr}(A) = 0.7$ and $\det(A) = (0.4)(0.3) - (0.1)(0.2) = 0.10$, so</p>

$$
\lambda^2 - 0.7\lambda + 0.10 = (\lambda - 0.5)(\lambda - 0.2) = 0 \implies \lambda_1 = 0.5, \quad \lambda_2 = 0.2.
$$

<p>Eigenvectors:</p>

<ul>
  <li>For $\lambda_1 = 0.5$: $A - 0.5I = \begin{bmatrix} -0.1 & 0.1 \\ 0.2 & -0.2 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = 0.2$: $A - 0.2I = \begin{bmatrix} 0.2 & 0.1 \\ 0.2 & 0.1 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$.</li>
</ul>

<p>Decompose $\mathbf{u}_0 = \begin{bmatrix} 3 \\ 0 \end{bmatrix} = c_1\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2\begin{bmatrix} 1 \\ -2 \end{bmatrix}$. Here $c_1 = 2$ and $c_2 = 1$ check directly: $2\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 1\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 3 \\ 0 \end{bmatrix}$.</p>

<p>Therefore:</p>

$$
\mathbf{u}_k = 2(0.5)^k \begin{bmatrix} 1 \\ 1 \end{bmatrix} + (0.2)^k \begin{bmatrix} 1 \\ -2 \end{bmatrix}.
$$

<p>Since both $\lvert 0.5 \rvert < 1$ and $\lvert 0.2 \rvert < 1$, we have $\lim_{k \to \infty} \mathbf{u}_k = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Lucas numbers
</div>

<p>The <strong>Lucas numbers</strong> follow the exact same rule as Fibonacci ($L_{k+2} = L_{k+1} + L_k$), but start with $L_0 = 2$ and $L_1 = 1$:</p>

$$
2,\; 1,\; 3,\; 4,\; 7,\; 11,\; 18,\; 29,\; \ldots
$$

<p>Use the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ from Section 3 to find a closed formula for $L_k$.</p>

<details>

<summary>Show solution</summary>

<p>Here $\mathbf{u}_0 = \begin{bmatrix} L_1 \\ L_0 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$. Using the eigenvectors $\mathbf{x}_1 = \begin{bmatrix} \lambda_1 \\ 1 \end{bmatrix}$ and $\mathbf{x}_2 = \begin{bmatrix} \lambda_2 \\ 1 \end{bmatrix}$, notice that</p>

$$
\mathbf{x}_1 + \mathbf{x}_2 = \begin{bmatrix} \lambda_1 + \lambda_2 \\ 1 + 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \mathbf{u}_0!
$$

<p>So $c_1 = 1$ and $c_2 = 1$ immediately! Therefore $\mathbf{u}_k = \lambda_1^k\mathbf{x}_1 + \lambda_2^k\mathbf{x}_2$, and reading the bottom entry gives the astonishingly clean formula:</p>

$$
L_k = \lambda_1^k + \lambda_2^k = \left(\frac{1 + \sqrt{5}}{2}\right)^k + \left(\frac{1 - \sqrt{5}}{2}\right)^k.
$$

<p>Check: $L_0 = 1 + 1 = 2$, $L_1 = \lambda_1 + \lambda_2 = 1$, $L_2 = \lambda_1^2 + \lambda_2^2 = (\lambda_1 + 1) + (\lambda_2 + 1) = 3$. $\checkmark$</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Steady state of a transition matrix
</div>

<p>Find the eigenvalues, eigenvectors, and long-run steady state (as $k \to \infty$) for $\mathbf{u}_k = M^k\mathbf{u}_0$, where</p>

$$
M = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix} \qquad \text{and} \qquad \mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>Here $\operatorname{tr}(M) = 1.7$ and $\det(M) = 0.72 - 0.02 = 0.7$, so</p>

$$
\lambda^2 - 1.7\lambda + 0.7 = (\lambda - 1)(\lambda - 0.7) = 0 \implies \lambda_1 = 1, \quad \lambda_2 = 0.7.
$$

<p>Eigenvectors:</p>

<ul>
  <li>For $\lambda_1 = 1$: $M - I = \begin{bmatrix} -0.1 & 0.2 \\ 0.1 & -0.2 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = 0.7$: $M - 0.7I = \begin{bmatrix} 0.2 & 0.2 \\ 0.1 & 0.1 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</li>
</ul>

<p>Decompose $\mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \\ 1 \end{bmatrix} + \frac{1}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. Thus:</p>

$$
\mathbf{u}_k = \frac{1}{3}\begin{bmatrix} 2 \\ 1 \end{bmatrix} + \frac{1}{3}(0.7)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>As $k \to \infty$, $(0.7)^k \to 0$, so $\mathbf{u}_k \longrightarrow \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}$.</p>

</details>

</div>

---

## Summary

- Diagonalization turns matrix powers into scalar powers: **$A^k = S\Lambda^k S^{-1}$**. The eigenvectors stay the same, and the eigenvalues become $\lambda_i^k$.
- Expanding $\mathbf{u}_0 = c_1\mathbf{x}_1 + \cdots + c_n\mathbf{x}_n$ gives **$\mathbf{u}_k = c_1\lambda_1^k\mathbf{x}_1 + \cdots + c_n\lambda_n^k\mathbf{x}_n$**.
- Long-run behavior depends purely on $\lvert \lambda_i \rvert$: components with $\lvert \lambda_i \rvert < 1$ die out, $\lvert \lambda_i \rvert = 1$ persist, and $\lvert \lambda_i \rvert > 1$ explode.
- Applying this to the Fibonacci matrix $\begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ yields **Binet's formula** and shows why $F_{k+1}/F_k$ approaches the golden ratio $\varphi = \frac{1+\sqrt{5}}{2}$.
- For Markov transition matrices, $\lambda = 1$ produces the steady-state equilibrium while smaller eigenvalues fade away.

---

## What comes next?

So far, eigenvectors could be tilted at awkward angles—and sometimes a matrix didn't even have enough of them, or gave us complex eigenvalues!

In the next lesson, we meet the most well-behaved, celebrated matrices in all of mathematics: **Symmetric Matrices** ($A = A^T$). They *never* have complex eigenvalues, they are *always* diagonalizable, and their eigenvectors stand neatly at right angles to one another!
