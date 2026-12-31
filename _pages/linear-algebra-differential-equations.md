---
layout: linear-algebra-lesson
title: "Differential Equations and Eigenvalues"
lesson_number: 41
module: "Module 9 · Applications"
description: "Using eigenvalues to understand dynamic systems."
permalink: /linear-algebra/differential-equations/
---

In the previous lesson, we watched discrete systems evolve one step at a time:

$$
\mathbf{u}_{k+1} = A\mathbf{u}_k \implies \mathbf{u}_k = A^k \mathbf{u}_0.
$$

Each eigenvector moved independently along its own line, multiplying by $\lambda$ at every step.

Real-world physics rarely ticks in discrete jumps. Temperatures cool continuously, pendulums swing smoothly, and populations grow from instant to instant. Instead of a step-by-step rule, nature writes a **differential equation**:

$$
\frac{d\mathbf{u}}{dt} = A\mathbf{u}.
$$

Remarkably, the *exact same* eigenvalues and eigenvectors solve this problem—only the discrete power $\lambda^k$ turns into the continuous exponential **$e^{\lambda t}$**!

---

## 1. Start With One Equation

Forget matrices for a moment and recall a single scalar differential equation:

$$
\frac{du}{dt} = a u, \qquad u(0) = u_0.
$$

Which function has the property that its derivative is $a$ times itself? The exponential function!

$$
u(t) = e^{at} u_0.
$$

Look at how $a$ controls the entire future of the system:
- If $a < 0$, $u(t) \to 0$ (**exponential decay**).
- If $a = 0$, $u(t) = u_0$ stays constant (**steady**).
- If $a > 0$, $|u(t)| \to \infty$ (**exponential growth**).

---

## 2. Guessing Exponential Solutions for a System

Now suppose we have $n$ **coupled** quantities $\mathbf{u}(t) = \begin{bmatrix} u_1(t) & \cdots & u_n(t) \end{bmatrix}^T$ whose rates of change depend on one another:

$$
\frac{d\mathbf{u}}{dt} = A\mathbf{u}.
$$

Because the rows are mixed together, we cannot solve $u_1$ alone and $u_2$ alone. So let us borrow the idea from Section 1 and **try a pure exponential solution** where every component moves at the same rate $\lambda$:

$$
\mathbf{u}(t) = e^{\lambda t} \mathbf{x},
$$

where $\mathbf{x}$ is a constant nonzero vector. Plug this guess into $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$:

$$
\lambda e^{\lambda t} \mathbf{x} = A\left(e^{\lambda t} \mathbf{x}\right) = e^{\lambda t} (A\mathbf{x}).
$$

Since $e^{\lambda t}$ is *never* zero, cancel it from both sides! What remains?

$$
A\mathbf{x} = \lambda \mathbf{x}.
$$

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea
</div>

<p>Substituting $\mathbf{u}(t) = e^{\lambda t}\mathbf{x}$ into $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$ produces the <strong>eigenvalue equation</strong> $A\mathbf{x} = \lambda\mathbf{x}$!</p>

<ul>
  <li>The <strong>eigenvalues</strong> $\lambda_i$ tell you the <em>rates</em> (growth, decay, or oscillation).</li>
  <li>The <strong>eigenvectors</strong> $\mathbf{x}_i$ tell you the <em>directions</em> (modes) that evolve independently.</li>
</ul>

</div>

Because the equation $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$ is **linear**, any linear combination of solutions is still a solution. If $A$ has $n$ independent eigenvectors $\mathbf{x}_1, \dots, \mathbf{x}_n$, the **general solution** is:

$$
\mathbf{u}(t) = c_1 e^{\lambda_1 t}\mathbf{x}_1 + c_2 e^{\lambda_2 t}\mathbf{x}_2 + \cdots + c_n e^{\lambda_n t}\mathbf{x}_n,
$$

where the constants $c_1, \dots, c_n$ are chosen to match the initial state $\mathbf{u}(0) = c_1\mathbf{x}_1 + \cdots + c_n\mathbf{x}_n$.

---

## 3. A Fully Worked $2 \times 2$ Example

Solve the coupled system with initial condition $\mathbf{u}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$:

$$
\frac{d\mathbf{u}}{dt} = A\mathbf{u},
\qquad
A =
\begin{bmatrix}
 0 &  1 \\
-2 & -3
\end{bmatrix}.
$$

### Step 1: Find the eigenvalues

Compute the characteristic polynomial:

$$
\det(A - \lambda I) = (-\lambda)(-3 - \lambda) - (1)(-2) = \lambda^2 + 3\lambda + 2 = (\lambda + 1)(\lambda + 2) = 0.
$$

The eigenvalues are clean negative integers:

$$
\lambda_1 = -1, \qquad \lambda_2 = -2.
$$

### Step 2: Find the eigenvectors

**For $\lambda_1 = -1$:**

$$
A - (-1)I =
\begin{bmatrix}
 1 &  1 \\
-2 & -2
\end{bmatrix}
\implies x_1 + x_2 = 0 \implies
\mathbf{x}_1 =
\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

**For $\lambda_2 = -2$:**

$$
A - (-2)I =
\begin{bmatrix}
 2 &  1 \\
-2 & -1
\end{bmatrix}
\implies 2x_1 + x_2 = 0 \implies
\mathbf{x}_2 =
\begin{bmatrix} 1 \\ -2 \end{bmatrix}.
$$

### Step 3: Write the general solution

$$
\mathbf{u}(t) =
c_1 e^{-t} \begin{bmatrix} 1 \\ -1 \end{bmatrix}
+
c_2 e^{-2t} \begin{bmatrix} 1 \\ -2 \end{bmatrix}.
$$

### Step 4: Match the initial condition $\mathbf{u}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$

Plug in $t = 0$ (so $e^0 = 1$):

$$
\begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}
\begin{bmatrix} c_1 \\ c_2 \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \end{bmatrix}.
$$

From the first row, $c_1 + c_2 = 1$. From the second, $c_1 = -2c_2$. Plugging in gives $-c_2 = 1$, so:

$$
c_2 = -1, \qquad c_1 = 2.
$$

Therefore, the exact solution for all $t$ is:

$$
\mathbf{u}(t) =
2e^{-t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
-
e^{-2t}\begin{bmatrix} 1 \\ -2 \end{bmatrix}
=
\begin{bmatrix}
2e^{-t} - e^{-2t} \\
-2e^{-t} + 2e^{-2t}
\end{bmatrix}.
$$

<div class="example">

<div class="example-title">
Example — Sanity Check!
</div>

<p>Always check both $t = 0$ and the derivative:</p>
<ul>
  <li>At $t = 0$: $\mathbf{u}(0) = \begin{bmatrix} 2 - 1 \\ -2 + 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$. Exact!</li>
  <li>Derivative: $u_1'(t) = -2e^{-t} + 2e^{-2t}$, which equals $u_2(t)$ (matching row 1 of $A$: $0\cdot u_1 + 1\cdot u_2$).</li>
  <li>Derivative: $u_2'(t) = 2e^{-t} - 4e^{-2t}$. Check row 2: $-2u_1 - 3u_2 = -2(2e^{-t} - e^{-2t}) - 3(-2e^{-t} + 2e^{-2t}) = 2e^{-t} - 4e^{-2t}$. Exact!</li>
</ul>

<p>Notice that both $e^{-t}$ and $e^{-2t}$ shrink to $0$ as $t \to \infty$, so the system settles peacefully to the origin $\mathbf{0}$!</p>

</div>

---

## 4. Stability From the Eigenvalues Alone

What if an eigenvalue is **complex**, $\lambda = \alpha + i\beta$? Remember Euler's formula:

$$
e^{(\alpha + i\beta)t} = e^{\alpha t}\big(\cos(\beta t) + i\sin(\beta t)\big).
$$

- The **imaginary part** $\beta$ creates **oscillation** (spinning, waves, vibrations).
- The **real part** $\alpha = \operatorname{Re}(\lambda)$ controls the **amplitude** (whether the oscillation shrinks, holds steady, or explodes).

This gives us one of the most important rules in all of engineering and science:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Stability Rules for $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$
</div>

<ul>
  <li><strong>$\operatorname{Re}(\lambda_i) < 0$ for every $i$:</strong> <strong>Stable (decay).</strong> Every solution approaches $\mathbf{0}$ as $t \to \infty$.</li>
  <li><strong>$\operatorname{Re}(\lambda_i) = 0$ (and none $> 0$):</strong> <strong>Neutrally stable.</strong> Pure oscillations (like $\lambda = \pm i$) or constant steady modes ($\lambda = 0$).</li>
  <li><strong>At least one $\operatorname{Re}(\lambda_i) > 0$:</strong> <strong>Unstable (growth).</strong> Typical solutions blow up to infinity as $t \to \infty$.</li>
</ul>

</div>

<div style="display:flex;justify-content:center;margin:35px 0;">

<svg
  width="500"
  height="240"
  viewBox="0 0 500 240"
  style="max-width:100%;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <!-- Shaded stable left half-plane -->
  <rect x="40" y="38" width="210" height="162" fill="#f1f5f9"/>

  <!-- Axes -->
  <line x1="40" y1="119" x2="460" y2="119" stroke="#64748b" stroke-width="1.8"/>
  <line x1="250" y1="38" x2="250" y2="200" stroke="#0f172a" stroke-width="2.2" stroke-dasharray="5,4"/>

  <!-- Axis labels -->
  <text x="456" y="136" text-anchor="end" font-size="12" font-weight="700" fill="#475569">Re(λ)</text>
  <text x="258" y="52" text-anchor="start" font-size="12" font-weight="700" fill="#475569">Im(λ)</text>

  <!-- Region labels -->
  <text x="145" y="64" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">STABLE (Re(λ) &lt; 0)</text>
  <text x="145" y="82" text-anchor="middle" font-size="12" fill="#475569">solutions decay to 0</text>

  <text x="355" y="64" text-anchor="middle" font-size="13" font-weight="800" fill="#0f172a">UNSTABLE (Re(λ) &gt; 0)</text>
  <text x="355" y="82" text-anchor="middle" font-size="12" fill="#475569">solutions grow to ∞</text>

  <!-- Example eigenvalue markers -->
  <!-- -1, -2 from worked example -->
  <circle cx="195" cy="119" r="5" fill="#111827"/>
  <text x="195" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">-1</text>
  <circle cx="140" cy="119" r="5" fill="#111827"/>
  <text x="140" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">-2</text>

  <!-- +-i from harmonic oscillator -->
  <circle cx="250" cy="84" r="5" fill="#475569"/>
  <text x="260" y="88" text-anchor="start" font-size="11" font-weight="700" fill="#475569">+i (oscillate)</text>
  <circle cx="250" cy="154" r="5" fill="#475569"/>
  <text x="260" y="158" text-anchor="start" font-size="11" font-weight="700" fill="#475569">-i</text>

  <!-- Caption -->
  <text x="250" y="222" text-anchor="middle" font-size="12" fill="#64748b">
    Compare discrete vs. continuous: Markov needs |λ| &lt; 1 (unit circle); ODEs need Re(λ) &lt; 0 (left half-plane).
  </text>

</svg>

</div>

Notice the stunning parallel! For discrete steps $\mathbf{u}_k = A^k\mathbf{u}_0$, stability means $\lambda$ lives **inside the unit circle** ($|\lambda| < 1$). For continuous time $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$, stability means $\lambda$ lives **in the left half-plane** ($\operatorname{Re}(\lambda) < 0$).

---

## 5. The Matrix Exponential $e^{At}$

For a single variable, the solution is $u(t) = e^{at} u(0)$. Can we write the matrix solution the exact same way?

$$
\mathbf{u}(t) = e^{At} \mathbf{u}(0).
$$

**Yes!** Using the Taylor series of the exponential function, we define:

$$
e^{At} = I + At + \frac{(At)^2}{2!} + \frac{(At)^3}{3!} + \cdots.
$$

You would not want to sum infinitely many matrix powers by hand. Fortunately, if $A$ is diagonalizable, $A = S\Lambda S^{-1}$, then $A^k = S\Lambda^k S^{-1}$, so the entire series collapses into:

$$
e^{At} = S e^{\Lambda t} S^{-1},
\qquad
e^{\Lambda t} =
\begin{bmatrix}
e^{\lambda_1 t} & & \\
& \ddots & \\
& & e^{\lambda_n t}
\end{bmatrix}.
$$

For our worked example $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, we have:

$$
S = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix},
\qquad
S^{-1} = \begin{bmatrix} 2 & 1 \\ -1 & -1 \end{bmatrix},
\qquad
e^{\Lambda t} = \begin{bmatrix} e^{-t} & 0 \\ 0 & e^{-2t} \end{bmatrix}.
$$

Multiplying them out gives the exact matrix exponential:

<div class="math-scroll">

$$
e^{At} = S e^{\Lambda t} S^{-1} =
\begin{bmatrix}
2e^{-t} - e^{-2t} & e^{-t} - e^{-2t} \\
-2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t}
\end{bmatrix}.
$$

</div>

Check the first column: $e^{At}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 2e^{-t} - e^{-2t} \\ -2e^{-t} + 2e^{-2t} \end{bmatrix}$—the *exact* solution we found in Section 3! And at $t = 0$, $e^{A \cdot 0} = I$.

---

## 6. Turning Second-Order ODEs Into $2 \times 2$ Systems

What about famous second-order equations like Newton's law $F = ma$, where acceleration $y''$ appears?

Take our old friend:

$$
y'' + 3y' + 2y = 0.
$$

Introduce a state vector containing **position and velocity**:

$$
\mathbf{u} =
\begin{bmatrix} y \\ y' \end{bmatrix}.
$$

Now differentiate both components:
- $u_1' = y' = u_2$,
- $u_2' = y'' = -2y - 3y' = -2u_1 - 3u_2$.

In matrix form:

$$
\frac{d}{dt}
\begin{bmatrix} y \\ y' \end{bmatrix}
=
\begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}
\begin{bmatrix} y \\ y' \end{bmatrix}.
$$

That is the **exact same matrix** $A$ from Section 3! Starting with $y(0) = 1, y'(0) = 0$ immediately gives $y(t) = 2e^{-t} - e^{-2t}$.

<div class="example">

<div class="example-title">
Example — The Harmonic Oscillator ($y'' + y = 0$)
</div>

<p>A frictionless mass on a spring obeys $y'' + y = 0$. Setting $\mathbf{u} = \begin{bmatrix} y \\ y' \end{bmatrix}$ gives:</p>

$$
\frac{d\mathbf{u}}{dt} =
\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
\mathbf{u}.
$$

<p>The characteristic equation is $\lambda^2 + 1 = 0$, so the eigenvalues are <strong>purely imaginary</strong>:</p>

$$
\lambda = \pm i.
$$

<p>Since $\operatorname{Re}(\lambda) = 0$ and $\operatorname{Im}(\lambda) = \pm 1$, the system neither decays nor explodes—it oscillates smoothly forever as combinations of $\cos t$ and $\sin t$!</p>

</div>

---

## 7. Practice Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — A Symmetric Decaying System
</div>

<p>Solve $\frac{d\mathbf{u}}{dt} = \begin{bmatrix} -3 & 1 \\ 1 & -3 \end{bmatrix}\mathbf{u}$ with initial condition $\mathbf{u}(0) = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$. Is the origin stable?</p>

<details>

<summary>Show solution</summary>

<p>Because $A$ is symmetric, its eigenvalues are real and its eigenvectors are orthogonal!</p>
<ul>
  <li>$\det(A - \lambda I) = (-3 - \lambda)^2 - 1 = \lambda^2 + 6\lambda + 8 = (\lambda + 2)(\lambda + 4) = 0$.</li>
  <li>Eigenvalues: $\lambda_1 = -2$ and $\lambda_2 = -4$.</li>
  <li>For $\lambda_1 = -2$: $A + 2I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \implies \mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = -4$: $A + 4I = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \implies \mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.</li>
</ul>

<p>General solution:</p>
$$\mathbf{u}(t) = c_1 e^{-2t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2 e^{-4t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.$$

<p>Match $\mathbf{u}(0) = \begin{bmatrix} 2 \\ 0 \end{bmatrix}$: $c_1 + c_2 = 2$ and $c_1 - c_2 = 0 \implies c_1 = 1, c_2 = 1$.</p>

<p>So:</p>
$$\mathbf{u}(t) = \begin{bmatrix} e^{-2t} + e^{-4t} \\ e^{-2t} - e^{-4t} \end{bmatrix}.$$

<p>Since both eigenvalues are strictly negative ($-2, -4 < 0$), the origin is <strong>stable</strong>—all solutions decay to $\mathbf{0}$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — A Saddle Point (Mixed Stability)
</div>

<p>Solve $\frac{d\mathbf{u}}{dt} = \begin{bmatrix} -1 & 2 \\ 2 & -1 \end{bmatrix}\mathbf{u}$ with $\mathbf{u}(0) = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$. What happens as $t \to \infty$?</p>

<details>

<summary>Show solution</summary>

<ul>
  <li>$\operatorname{tr}(A) = -2$, $\det(A) = 1 - 4 = -3$.</li>
  <li>Characteristic equation: $\lambda^2 + 2\lambda - 3 = (\lambda - 1)(\lambda + 3) = 0$.</li>
  <li>Eigenvalues: $\lambda_1 = 1$ (positive!) and $\lambda_2 = -3$ (negative!).</li>
  <li>Eigenvectors: $\mathbf{x}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ for $\lambda_1 = 1$, and $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$ for $\lambda_2 = -3$.</li>
</ul>

<p>Match $\mathbf{u}(0) = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$: $c_1 + c_2 = 3$ and $c_1 - c_2 = 1 \implies c_1 = 2, c_2 = 1$.</p>

<p>Solution:</p>
$$\mathbf{u}(t) = 2e^{t}\begin{bmatrix} 1 \\ 1 \end{bmatrix} + e^{-3t}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.$$

<p>Because $\lambda_1 = 1 > 0$, the system is <strong>unstable</strong> (a saddle): the $e^{-3t}$ piece dies away, while $2e^t\begin{bmatrix} 1 \\ 1 \end{bmatrix}$ shoots off to infinity along the line $u_1 = u_2$.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Classify Stability Without Solving
</div>

<p>Without computing eigenvectors, decide whether each matrix gives a <strong>stable</strong> (decaying), <strong>neutrally stable</strong>, or <strong>unstable</strong> system $\mathbf{u}' = A\mathbf{u}$:</p>

<ol>
  <li>$A_1 = \begin{bmatrix} -1 & 1 \\ -1 & -1 \end{bmatrix}$</li>
  <li>$A_2 = \begin{bmatrix} 2 & 1 \\ 0 & -5 \end{bmatrix}$</li>
  <li>$A_3 = \begin{bmatrix} 0 & 4 \\ -1 & 0 \end{bmatrix}$</li>
</ol>

<details>

<summary>Show solution</summary>

<ol>
  <li>$\operatorname{tr}(A_1) = -2$, $\det(A_1) = 1 - (-1) = 2$. Characteristic equation: $\lambda^2 + 2\lambda + 2 = 0 \implies \lambda = -1 \pm i$. Since $\operatorname{Re}(\lambda) = -1 < 0$, the system is <strong>stable</strong> (spirals inward to $\mathbf{0}$).</li>
  <li>$A_2$ is upper triangular, so its eigenvalues are on the diagonal: $\lambda = 2$ and $\lambda = -5$. Because $\lambda = 2 > 0$, it is <strong>unstable</strong>.</li>
  <li>$\operatorname{tr}(A_3) = 0$, $\det(A_3) = 4$. Characteristic equation: $\lambda^2 + 4 = 0 \implies \lambda = \pm 2i$. Since $\operatorname{Re}(\lambda) = 0$, it is <strong>neutrally stable</strong> (pure oscillation with angular frequency $2$).</li>
</ol>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — Second-Order ODE as a Matrix System
</div>

<p>Convert $y'' + 5y' + 6y = 0$ with $y(0) = 1, y'(0) = 0$ into a $2 \times 2$ first-order system and solve for $y(t)$.</p>

<details>

<summary>Show solution</summary>

<p>Let $\mathbf{u} = \begin{bmatrix} y \\ y' \end{bmatrix}$. Then:</p>
$$\frac{d\mathbf{u}}{dt} = \begin{bmatrix} 0 & 1 \\ -6 & -5 \end{bmatrix}\mathbf{u}, \qquad \mathbf{u}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}.$$

<p>Characteristic equation: $\lambda^2 + 5\lambda + 6 = (\lambda + 2)(\lambda + 3) = 0 \implies \lambda_1 = -2, \lambda_2 = -3$.</p>
<ul>
  <li>For $\lambda_1 = -2$: $\mathbf{x}_1 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$.</li>
  <li>For $\lambda_2 = -3$: $\mathbf{x}_2 = \begin{bmatrix} 1 \\ -3 \end{bmatrix}$.</li>
</ul>

<p>Match $\mathbf{u}(0) = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$: $c_1 + c_2 = 1$ and $-2c_1 - 3c_2 = 0$. From the first, $c_2 = 1 - c_1$, so $-2c_1 - 3(1 - c_1) = 0 \implies c_1 = 3$ and $c_2 = -2$.</p>

<p>Reading off the top component gives:</p>
$$y(t) = 3e^{-2t} - 2e^{-3t}.$$

<p>(Quick check: $y(0) = 1$, $y'(0) = -6 + 6 = 0$, and $y'' + 5y' + 6y = 0$.)</p>

</details>

</div>

---

## Summary

- Trying an exponential solution $\mathbf{u}(t) = e^{\lambda t}\mathbf{x}$ in $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$ leads directly to the eigenvalue problem **$A\mathbf{x} = \lambda\mathbf{x}$**.
- When $A$ has $n$ independent eigenvectors, the general solution is $\mathbf{u}(t) = \sum_{i=1}^n c_i e^{\lambda_i t}\mathbf{x}_i$, matching $\mathbf{u}(0)$ via $S\mathbf{c} = \mathbf{u}(0)$.
- **Stability** is decided by the real parts of the eigenvalues: $\operatorname{Re}(\lambda) < 0$ decays, $\operatorname{Re}(\lambda) = 0$ stays steady or oscillates, and $\operatorname{Re}(\lambda) > 0$ grows.
- The **matrix exponential** packages the whole solution as $\mathbf{u}(t) = e^{At}\mathbf{u}(0)$ with $e^{At} = S e^{\Lambda t} S^{-1}$.
- Any second-order ODE $y'' + by' + cy = 0$ becomes a $2 \times 2$ first-order system for $\mathbf{u} = \begin{bmatrix} y & y' \end{bmatrix}^T$.

---

## What comes next?

We just saw how complex eigenvalues turn matrices into sines and cosines. What if we take **any** periodic signal—a musical chord, a heart monitor trace, a digital image, or a jagged square wave—and break it into a sum of simple sines and cosines?

In the next lesson, **Fourier Ideas**, we bring back **vector spaces of functions, inner products, orthogonality, and projections** to discover one of the most celebrated ideas in human history!
