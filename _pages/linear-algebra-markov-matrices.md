---
layout: linear-algebra-lesson
title: "Markov Matrices"
lesson_number: 40
module: "Module 9 · Applications"
description: "Linear algebra and long-run probabilities."
permalink: /linear-algebra/markov-matrices/
---

Imagine tracking the weather in a city every day. If today is **Sunny**, maybe there is an $80\%$ chance tomorrow is also Sunny and a $20\%$ chance it turns **Rainy**. If today is **Rainy**, maybe there is a $30\%$ chance tomorrow clears up to Sunny and a $70\%$ chance it stays Rainy.

If today is Sunny, what is the probability it rains **tomorrow**? Easy: $20\%$. What about **10 days from now**? Or **1,000 days from now**?

This is a **Markov process**—a system that hops between states step by step, where the probabilities for the *next* step depend only on the *current* state. Linear algebra turns this long-run prediction problem into a clean, gorgeous calculation involving **powers of a matrix** and **eigenvalues**.

---

## 1. Modeling State Transitions With a Matrix

Let $\mathbf{u}_k$ be the probability (or population-fraction) vector on day $k$:

$$
\mathbf{u}_k =
\begin{bmatrix}
p_k(\text{Sunny}) \\
p_k(\text{Rainy})
\end{bmatrix}.
$$

Its entries are nonnegative and sum to $1$—after all, the weather has to be *something*!

To find tomorrow's probabilities $\mathbf{u}_{k+1}$ from today's $\mathbf{u}_k$:

- $p_{k+1}(\text{Sunny}) = 0.8\,p_k(\text{Sunny}) + 0.3\,p_k(\text{Rainy})$
- $p_{k+1}(\text{Rainy}) = 0.2\,p_k(\text{Sunny}) + 0.7\,p_k(\text{Rainy})$

Write that in matrix form:

$$
\mathbf{u}_{k+1} = A\mathbf{u}_k,
\qquad
A =
\begin{bmatrix}
0.8 & 0.3 \\
0.2 & 0.7
\end{bmatrix}.
$$

Read the columns from the *current* state to the *next* state:
- **Column 1** (starting Sunny): $0.8$ stay Sunny, $0.2$ become Rainy. Sum $= 1$.
- **Column 2** (starting Rainy): $0.3$ become Sunny, $0.7$ stay Rainy. Sum $= 1$.

After $k$ steps starting from $\mathbf{u}_0$, we simply multiply by $A$ a total of $k$ times:

$$
\mathbf{u}_k = A^k \mathbf{u}_0.
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>A square matrix $A$ is a <strong>Markov matrix</strong> (or <strong>column-stochastic matrix</strong>) if it obeys two rules:</p>

<ol>
  <li><strong>Nonnegative entries:</strong> every $a_{ij} \ge 0$ (probabilities cannot be negative).</li>
  <li><strong>Every column sums to $1$:</strong> $\sum_{i=1}^n a_{ij} = 1$ (total probability is conserved at every step).</li>
</ol>

</div>

Because every column sums to $1$, if $\mathbf{u}_0$ is a probability vector (entries $\ge 0$ summing to $1$), then $\mathbf{u}_1 = A\mathbf{u}_0$ is *automatically* a probability vector too! And the product $A^k$ of Markov matrices is still a Markov matrix.

---

## 2. Why $\lambda = 1$ Is Always an Eigenvalue

Before computing anything specific, let us prove an astonishing universal fact about **every** Markov matrix $A$.

Look at $A - I$. Subtracting $1$ from each diagonal entry turns every column sum from $1$ into **$0$**!

For our weather matrix:

$$
A - I =
\begin{bmatrix}
-0.2 &  0.3 \\
 0.2 & -0.3
\end{bmatrix}.
$$

In *every* Markov matrix, if you add all the rows of $A - I$ together, you get a row of all zeros! That means:

$$
(A - I)^T \begin{bmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{bmatrix} = \mathbf{0}.
$$

So the rows of $A - I$ are linearly dependent, which means $A - I$ is **singular**! And a singular matrix $A - I$ implies:

$$
\det(A - I) = 0 \implies \mathbf{\lambda = 1 \text{ is always an eigenvalue of } A.}
$$

Since $A$ and $A^T$ share the exact same eigenvalues (Lesson 29), there is guaranteed to be a nonzero eigenvector $\mathbf{u}_\infty$ satisfying:

$$
A\mathbf{u}_\infty = \mathbf{u}_\infty.
$$

What does $A\mathbf{u}_\infty = \mathbf{u}_\infty$ mean? If the system ever reaches $\mathbf{u}_\infty$, then tomorrow's distribution equals today's distribution. It has stopped changing! We call it the **steady state** (or **stationary distribution**).

### Why do all other eigenvalues satisfy $|\lambda| \le 1$?

Here is the intuition. Suppose a Markov matrix had an eigenvalue with $|\lambda| > 1$, with eigenvector $\mathbf{v}$. Then $A^k \mathbf{v} = \lambda^k \mathbf{v}$ would blow up to infinity as $k \to \infty$!

That is impossible because every entry of $A^k$ is a probability, trapped between $0$ and $1$. The entries of $A^k \mathbf{v}$ are bounded (their sum of absolute values can never exceed the sum of absolute values of $\mathbf{v}$—in fact, for any Markov matrix, $\|A\mathbf{x}\|_1 \le \|\mathbf{x}\|_1$). Therefore:

$$
|\lambda| \le 1 \quad \text{for every eigenvalue } \lambda \text{ of a Markov matrix.}
$$

*(Note: when a matrix has zeros in certain patterns, another eigenvalue can sit on the boundary $|\lambda| = 1$, such as $\lambda = -1$ in a swap matrix $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ that bounces back and forth forever.)*

---

## 3. Worked Example: Long-Run Weather

Let us analyze our weather matrix completely:

$$
A =
\begin{bmatrix}
0.8 & 0.3 \\
0.2 & 0.7
\end{bmatrix}.
$$

### Step 1: Find the eigenvalues

Use the trace and determinant shortcuts (Lesson 29):
- $\operatorname{tr}(A) = 0.8 + 0.7 = 1.5 = \lambda_1 + \lambda_2$.
- $\det(A) = (0.8)(0.7) - (0.3)(0.2) = 0.56 - 0.06 = 0.5 = \lambda_1 \lambda_2$.

Since we already know $\lambda_1 = 1$, the second eigenvalue jumps right out:

$$
\lambda_2 = 1.5 - 1 = 0.5.
$$

(Quick check: $1 \times 0.5 = 0.5 = \det(A)$. Exact!)

### Step 2: Find the eigenvectors

**For $\lambda_1 = 1$**, solve $(A - I)\mathbf{x} = \mathbf{0}$:

$$
\begin{bmatrix}
-0.2 &  0.3 \\
 0.2 & -0.3
\end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
\implies 0.2\,x_1 = 0.3\,x_2 \implies x_1 = \frac{3}{2} x_2.
$$

Choosing clean numbers gives $\mathbf{x}_1 = \begin{bmatrix} 3 \\ 2 \end{bmatrix}$. To make it a valid probability vector (the **steady state**), **normalize** so the entries sum to $1$: divide by $3 + 2 = 5$:

$$
\mathbf{u}_\infty =
\begin{bmatrix}
3/5 \\ 2/5
\end{bmatrix}
=
\begin{bmatrix}
0.6 \\ 0.4
\end{bmatrix}.
$$

In the long run, $60\%$ of days are Sunny and $40\%$ are Rainy!

**For $\lambda_2 = 0.5$**, solve $(A - 0.5I)\mathbf{x} = \mathbf{0}$:

$$
\begin{bmatrix}
0.3 & 0.3 \\
0.2 & 0.2
\end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
\implies x_1 + x_2 = 0 \implies
\mathbf{x}_2 =
\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

Notice a neat general trick: every eigenvector with $\lambda \neq 1$ has entries that **sum to $0$**! It moves probability from one state to another without changing the total.

---

## 4. Watching Convergence With Diagonalization

Remember **Powers of a Matrix** (Lesson 31)? If we expand *any* starting vector $\mathbf{u}_0$ in the eigenvector basis:

$$
\mathbf{u}_0 = c_1 \mathbf{x}_1 + c_2 \mathbf{x}_2,
$$

then multiplying by $A^k$ simply scales each eigenvector by $\lambda^k$:

$$
\mathbf{u}_k = A^k \mathbf{u}_0 = c_1 \lambda_1^k \mathbf{x}_1 + c_2 \lambda_2^k \mathbf{x}_2 = c_1 (1)^k \mathbf{x}_1 + c_2 (0.5)^k \mathbf{x}_2.
$$

<div class="example">

<div class="example-title">
Example — Starting on a Sunny Day
</div>

<p>Suppose today (day $0$) is definitely Sunny, so $\mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Write it using $\mathbf{u}_\infty = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}$ and $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$:</p>

$$
\begin{bmatrix} 1 \\ 0 \end{bmatrix}
=
1 \cdot \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
+
0.4 \cdot \begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

<p>(Notice $c_1 = 1$ automatically, because $\mathbf{u}_0$ and $\mathbf{u}_\infty$ both sum to $1$ while $\mathbf{x}_2$ sums to $0$!)</p>

<p>Therefore, on day $k$:</p>

$$
\mathbf{u}_k =
\begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
+
0.4 (0.5)^k
\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

</div>

Watch the $(0.5)^k$ term vanish as the days pass:

| Day $k$ | $P(\text{Sunny})$ | $P(\text{Rainy})$ | Distance from steady state |
| :--- | :--- | :--- | :--- |
| $0$ | $1.0000$ | $0.0000$ | $0.4000$ |
| $1$ | $0.8000$ | $0.2000$ | $0.2000$ |
| $2$ | $0.7000$ | $0.3000$ | $0.1000$ |
| $3$ | $0.6500$ | $0.3500$ | $0.0500$ |
| $5$ | $0.6125$ | $0.3875$ | $0.0125$ |
| $10$ | $0.6004$ | $0.3996$ | $0.0004$ |
| $\infty$ | $0.6000$ | $0.4000$ | $0$ |

The memory of day $0$ shrinks by half every single day. By day $10$, the weather has almost completely forgotten how it started!

That is the diagonalization picture in action: writing $A = S\Lambda S^{-1}$, we get $A^k = S\Lambda^k S^{-1}$. As $k \to \infty$, every eigenvalue with $|\lambda_i| < 1$ dies out ($\lambda_i^k \to 0$), leaving only the $\lambda_1 = 1$ piece behind!

---

## 5. Finding the Steady State Directly

Notice that if you only want the **long-run steady state** $\mathbf{u}_\infty$, you do not need to compute the other eigenvalues at all! Just follow two steps:

1. Solve $(A - I)\mathbf{u} = \mathbf{0}$.
2. Normalize $\mathbf{u}$ (divide by the sum of its entries) so its entries add up to $1$.

Equivalently, you can replace one redundant row of $A - I$ with the normalization constraint $u_1 + u_2 + \cdots + u_n = 1$ and solve the resulting square system.

---

## 6. Positive Matrices and PageRank

When can we be **100% sure** that a Markov matrix converges to a *unique* strictly positive steady state from *every* starting vector?

**Perron–Frobenius intuition:** If every entry of $A$ is **strictly positive** ($a_{ij} > 0$)—or more generally, if every entry of some power $A^k$ is strictly positive (meaning you can eventually reach any state from any other state without getting stuck in a loop)—then:

- $\lambda_1 = 1$ is a simple (non-repeated) eigenvalue with a unique strictly positive steady state $\mathbf{u}_\infty$.
- **Every other eigenvalue** satisfies the strict inequality $|\lambda_i| < 1$.
- Therefore $A^k \mathbf{u}_0 \to \mathbf{u}_\infty$ no matter where you start!

### The Billion-Dollar Application: Google PageRank

In 1998, Larry Page and Sergey Brin turned the entire World Wide Web into one giant Markov matrix!

Picture a "random surfer" clicking links at random. If webpage $j$ has $L_j$ outgoing links, the surfer jumps to each linked page with probability $1/L_j$. That defines a giant column-stochastic link matrix $G$.

What happens on a tiny 3-page web where page $1$ links to $2$ and $3$, page $2$ links to $3$, and page $3$ links to $1$?

$$
G =
\begin{bmatrix}
0   & 0 & 1 \\
1/2 & 0 & 0 \\
1/2 & 1 & 0
\end{bmatrix}.
$$

Solve $G\mathbf{u} = \mathbf{u}$ with $u_1 + u_2 + u_3 = 1$:
- $u_1 = u_3$
- $u_2 = \frac{1}{2} u_1$
- Sum: $u_1 + \frac{1}{2} u_1 + u_1 = \frac{5}{2} u_1 = 1 \implies \mathbf{u}_\infty = \begin{bmatrix} 0.4 & 0.2 & 0.4 \end{bmatrix}^T$.

Page $1$ and Page $3$ tie for highest importance—Page $3$ has two incoming links, and Page $1$ receives *all* the authority flowing out of Page $3$!

Real web graphs have dead ends and trapped loops (so $G$ might have zeros and non-unique steady states). Google's brilliant fix: with probability $0.85$ follow a link, and with probability $0.15$ teleport to a uniformly random page:

$$
M = 0.85\,G + 0.15\,\frac{1}{n}
\begin{bmatrix}
1 & \cdots & 1 \\
\vdots & \ddots & \vdots \\
1 & \cdots & 1
\end{bmatrix}.
$$

Every single entry of $M$ is now **strictly positive**! By Perron–Frobenius, a unique positive steady-state vector $\mathbf{u}_\infty$ is *guaranteed* to exist—and its entries are the **PageRank** scores. (For our 3-page web, $M$'s steady state shifts slightly to $\approx \begin{bmatrix} 0.388 & 0.215 & 0.397 \end{bmatrix}^T$.)

---

## 7. Practice Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — City and Suburb Migration
</div>

<p>Each year, $90\%$ of city residents stay in the city and $10\%$ move to the suburbs. Meanwhile, $80\%$ of suburban residents stay in the suburbs and $20\%$ move to the city.</p>

<ol>
  <li>Write the Markov transition matrix $A$ (order: city, suburb).</li>
  <li>If the population starts split evenly at $\mathbf{u}_0 = \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$, find $\mathbf{u}_1$ and $\mathbf{u}_2$.</li>
  <li>Find the eigenvalues and the long-run steady state $\mathbf{u}_\infty$.</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>Transition matrix:</li>
</ol>
   $$A = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}.$$
<p>Both columns are nonnegative and sum to $1$.</p>

<ol>
  <li>Multiply step by step:</li>
</ol>
   $$\mathbf{u}_1 = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix} \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix} = \begin{bmatrix} 0.55 \\ 0.45 \end{bmatrix},$$
   $$\mathbf{u}_2 = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix} \begin{bmatrix} 0.55 \\ 0.45 \end{bmatrix} = \begin{bmatrix} 0.585 \\ 0.415 \end{bmatrix}.$$

<ol>
  <li>Since $\lambda_1 = 1$ and $\operatorname{tr}(A) = 0.9 + 0.8 = 1.7$, we get $\lambda_2 = 0.7$. For the steady state, solve $(A - I)\mathbf{u} = \mathbf{0}$:</li>
</ol>
   $$\begin{bmatrix} -0.1 & 0.2 \\ 0.1 & -0.2 \end{bmatrix} \begin{bmatrix} c \\ s \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies c = 2s.$$
<p>Normalizing $c + s = 1$ gives $s = 1/3$ and $c = 2/3$, so $\mathbf{u}_\infty = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix}$ (two-thirds in the city, one-third in the suburbs).</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — A $3 \times 3$ Steady State
</div>

<p>Find the steady-state probability vector $\mathbf{u}_\infty$ for the positive Markov matrix:</p>

$$
A =
\begin{bmatrix}
0.5 & 0.2 & 0.3 \\
0.3 & 0.6 & 0.2 \\
0.2 & 0.2 & 0.5
\end{bmatrix}.
$$

<details>

<summary>Show solution</summary>

<p>First verify each column sums to $1$: $0.5+0.3+0.2=1$, $0.2+0.6+0.2=1$, $0.3+0.2+0.5=1$.</p>

<p>Solve $(A - I)\mathbf{u} = \mathbf{0}$:</p>
$$
\begin{bmatrix}
-0.5 &  0.2 &  0.3 \\
 0.3 & -0.4 &  0.2 \\
 0.2 &  0.2 & -0.5
\end{bmatrix}
\begin{bmatrix} u_1 \\ u_2 \\ u_3 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}.
$$

<p>Multiply the first two equations by $10$ (the third is their negative sum) and include $u_1 + u_2 + u_3 = 1$:</p>
<ul>
  <li>$-5u_1 + 2u_2 + 3u_3 = 0$</li>
  <li>$3u_1 - 4u_2 + 2u_3 = 0$</li>
  <li>$u_1 + u_2 + u_3 = 1$</li>
</ul>

<p>Eliminate $u_3$ using $u_3 = 1 - u_1 - u_2$:</p>
<ul>
  <li>$-5u_1 + 2u_2 + 3(1 - u_1 - u_2) = 0 \implies -8u_1 - u_2 = -3 \implies 8u_1 + u_2 = 3$.</li>
  <li>$3u_1 - 4u_2 + 2(1 - u_1 - u_2) = 0 \implies u_1 - 6u_2 = -2$.</li>
</ul>

<p>From the second, $u_1 = 6u_2 - 2$. Plug into the first:</p>
$$8(6u_2 - 2) + u_2 = 3 \implies 49u_2 = 19 \implies u_2 = \frac{19}{49}.$$

<p>Then:</p>
$$u_1 = 6\left(\frac{19}{49}\right) - 2 = \frac{114 - 98}{49} = \frac{16}{49},$$
$$u_3 = 1 - \frac{16}{49} - \frac{19}{49} = \frac{14}{49} = \frac{2}{7}.$$

<p>So $\mathbf{u}_\infty = \begin{bmatrix} 16/49 & 19/49 & 14/49 \end{bmatrix}^T \approx \begin{bmatrix} 0.327 & 0.388 & 0.286 \end{bmatrix}^T$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — When Convergence Fails
</div>

<p>Consider the Markov matrix $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.</p>

<ol>
  <li>Check that $A$ is a valid Markov matrix.</li>
  <li>Find its eigenvalues and its steady state $\mathbf{u}_\infty$.</li>
  <li>Starting from $\mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, describe what $\mathbf{u}_k = A^k \mathbf{u}_0$ does as $k \to \infty$. Why does this not violate Perron–Frobenius?</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>All entries are $\ge 0$ and both columns sum to $1$, so $A$ is a valid Markov matrix.</li>
  <li>$\operatorname{tr}(A) = 0$ and $\det(A) = -1$, so the eigenvalues are $\lambda_1 = 1$ and $\lambda_2 = -1$. The steady state (from $A\mathbf{u} = \mathbf{u}$) is $\mathbf{u}_\infty = \begin{bmatrix} 0.5 \\ 0.5 \end{bmatrix}$.</li>
  <li>For even $k$, $\mathbf{u}_k = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$; for odd $k$, $\mathbf{u}_k = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$. It flips back and forth forever instead of converging! This does not violate Perron–Frobenius because $A$ has zero entries—and in fact every power $A^k$ still has zero entries ($A$ is either $I$ or $A$).</li>
</ol>

</details>

</div>

---

## Summary

- A **Markov matrix** $A$ has nonnegative entries and every column summing to $1$. It evolves probability vectors via $\mathbf{u}_{k+1} = A\mathbf{u}_k$, so $\mathbf{u}_k = A^k\mathbf{u}_0$.
- Because every column of $A - I$ sums to $0$, the rows are dependent, so **$\lambda = 1$ is always an eigenvalue**.
- All other eigenvalues satisfy **$|\lambda| \le 1$** (probabilities cannot blow up).
- To find the **steady state** $\mathbf{u}_\infty$, solve $(A - I)\mathbf{u} = \mathbf{0}$ and normalize its entries to sum to $1$.
- Expanding $\mathbf{u}_0$ in the eigenvector basis reveals why $\mathbf{u}_k \to \mathbf{u}_\infty$: every mode with $|\lambda_i| < 1$ decays as $\lambda_i^k \to 0$.
- For **positive** Markov matrices (like Google's damped PageRank matrix), Perron–Frobenius guarantees $|\lambda_i| < 1$ for all $i \ge 2$ and a unique strictly positive steady state.

---

## What comes next?

Markov chains jump forward in **discrete steps** ($k = 0, 1, 2, \dots$), powered by $\lambda^k$. What if a system evolves smoothly in **continuous time** $t$—like springs, circuits, chemical reactions, or populations?

In the next lesson, **Differential Equations and Eigenvalues**, $\lambda^k$ transforms seamlessly into **$e^{\lambda t}$**, and the exact same eigenvector machinery solves coupled differential equations!
