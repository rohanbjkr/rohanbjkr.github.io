---
layout: linear-algebra-lesson
title: "Fourier Ideas"
lesson_number: 42
module: "Module 9 · Applications"
description: "Decomposing complicated signals into simpler components."
permalink: /linear-algebra/fourier/
---

When you hear a piano chord, your ear does something astonishing: it takes one messy wiggle of air pressure and instantly hears the individual notes inside it.

In 1807, Joseph Fourier proposed an equally astonishing mathematical idea: **almost any periodic signal—even one with sharp jumps and corners—can be built by adding together simple sines and cosines.**

You might think this belongs strictly to calculus or signal processing. In fact, **Fourier analysis is pure linear algebra!** Every piece of it is an idea you have already mastered:

- **Vector spaces of functions** (Lesson 12),
- **Inner products and orthogonality** (Lesson 20),
- **Projections onto orthogonal basis vectors** (Lesson 21),
- **Change of basis** (Lesson 36).

Let us watch all four click together like clockwork.

---

## 1. Functions as Vectors and the Inner Product

For ordinary vectors $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$, the dot product multiplies matching entries and adds them up:

$$
\mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n.
$$

Now treat a function $f(x)$ on an interval of length $2\pi$—such as $[0, 2\pi]$ or $[-\pi, \pi]$—as a vector with infinitely many entries (one value $f(x)$ at every point $x$). The continuous version of "multiply and add" is an **integral**:

$$
\langle f, g \rangle = \int_0^{2\pi} f(x)\,g(x)\,dx
\qquad
\left(\text{or } \int_{-\pi}^{\pi} f(x)\,g(x)\,dx\right).
$$

(For any $2\pi$-periodic functions, integrating over $[0, 2\pi]$ and integrating over $[-\pi, \pi]$ give the exact same answer!)

With this **inner product**:
- The **squared length** (energy!) of a function is $\|f\|^2 = \langle f, f \rangle = \int_0^{2\pi} [f(x)]^2\,dx$.
- Two functions are **orthogonal** (perpendicular!) when $\langle f, g \rangle = 0$.

---

## 2. Sines and Cosines Are Mutually Orthogonal

Consider the infinite family of functions:

$$
1, \quad \cos x, \quad \sin x, \quad \cos 2x, \quad \sin 2x, \quad \cos 3x, \quad \sin 3x, \quad \dots
$$

Amazingly, **every single pair of distinct functions in this list is orthogonal!**

$$
\begin{aligned}
\int_0^{2\pi} \sin(nx)\sin(mx)\,dx &= 0 \qquad (n \neq m), \\
\int_0^{2\pi} \cos(nx)\cos(mx)\,dx &= 0 \qquad (n \neq m), \\
\int_0^{2\pi} \sin(nx)\cos(mx)\,dx &= 0 \qquad (\text{for all } n, m).
\end{aligned}
$$

And what are their squared lengths?

$$
\int_0^{2\pi} 1^2\,dx = 2\pi,
\qquad
\int_0^{2\pi} \cos^2(nx)\,dx = \pi,
\qquad
\int_0^{2\pi} \sin^2(nx)\,dx = \pi \quad (n \ge 1).
$$

<div class="example">

<div class="example-title">
Example — Checking Orthogonality and Length Directly
</div>

<ol>
  <li><strong>Check $\langle \sin x, \sin 2x \rangle = 0$:</strong> Use the identity $\sin A \sin B = \frac{1}{2}[\cos(A - B) - \cos(A + B)]$:</li>
</ol>
   $$\int_0^{2\pi} \sin x \sin 2x\,dx = \frac{1}{2}\int_0^{2\pi} (\cos x - \cos 3x)\,dx = \frac{1}{2}\left[\sin x - \frac{\sin 3x}{3}\right]_0^{2\pi} = 0.$$
<p>They are perfectly perpendicular!</p>

<ol>
  <li><strong>Check $\|\sin x\|^2 = \pi$:</strong> Use $\sin^2 x = \frac{1 - \cos 2x}{2}$:</li>
</ol>
   $$\int_0^{2\pi} \sin^2 x\,dx = \int_0^{2\pi} \frac{1 - \cos 2x}{2}\,dx = \left[\frac{x}{2} - \frac{\sin 2x}{4}\right]_0^{2\pi} = \pi - 0 = \pi.$$
<p>(Intuitively, $\sin^2 x$ has average value $\frac{1}{2}$ across an interval of length $2\pi$, so its area is $\frac{1}{2}\cdot 2\pi = \pi$!)</p>

</div>

---

## 3. Fourier Series Are Just Orthogonal Projections!

Remember Lesson 21 (**Projections**)? If $\{\mathbf{v}_0, \mathbf{v}_1, \mathbf{v}_2, \dots\}$ is an **orthogonal basis**, then finding the coordinates of a vector $\mathbf{f} = \sum c_k \mathbf{v}_k$ requires **no matrix inversion and no elimination**. You just project onto each basis vector one by one:

$$
c_k = \frac{\langle \mathbf{f}, \mathbf{v}_k \rangle}{\langle \mathbf{v}_k, \mathbf{v}_k \rangle}.
$$

Now write a $2\pi$-periodic function $f(x)$ in our orthogonal sine-and-cosine basis:

$$
f(x) = \frac{a_0}{2} + \sum_{n=1}^{\infty} \big(a_n \cos(nx) + b_n \sin(nx)\big).
$$

Take the inner product of both sides with one basis function at a time—every cross-term vanishes because of orthogonality! Dividing by the squared length ($\pi$ for sines/cosines, $2\pi$ for the constant $1$) immediately hands us the famous **Euler–Fourier formulas**:

<div class="key-idea">

<div class="key-idea-title">
💡 Key Idea — Fourier Coefficients by Projection
</div>

<p>Using the exact same projection formula $\dfrac{\langle f, v \rangle}{\langle v, v \rangle}$ from Lesson 21:</p>

$$
a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\,dx,
\qquad
a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\cos(nx)\,dx,
\qquad
b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\sin(nx)\,dx.
$$

<p><em>(Why the $\frac{a_0}{2}$ out front? So that $a_0$ uses the exact same $\frac{1}{\pi}$ factor as $a_n$ and $b_n$, and $\frac{a_0}{2} = \frac{1}{2\pi}\int_{-\pi}^{\pi} f(x)\,dx$ is simply the <strong>average value</strong> of $f$!)</em></p>

</div>

Even better: the **partial sum** stopping at $n = N$ is the **best least-squares approximation** to $f(x)$ using frequencies up to $N$—just like Lesson 22!

---

## 4. Worked Example: The Square Wave

Consider the sharp, jagged **square wave** on $[-\pi, \pi]$, repeated every $2\pi$:

$$
f(x) =
\begin{cases}
-1 & \text{if } -\pi < x < 0, \\
+1 & \text{if } 0 < x < \pi.
\end{cases}
$$

It has flat shelves and vertical cliffs—it looks *nothing* like a smooth sine wave! Let us project it onto our basis.

- **Average ($a_0$):** The wave spends half the time at $-1$ and half at $+1$, so $a_0 = 0$.
- **Cosine terms ($a_n$):** $f(x)$ is **odd** ($f(-x) = -f(x)$), while $\cos(nx)$ is **even**. Their product is odd, so its integral over the symmetric interval $[-\pi, \pi]$ is automatically **$a_n = 0$**!
- **Sine terms ($b_n$):** Both $f(x)$ and $\sin(nx)$ are odd, so their product is **even**. Double the integral on $[0, \pi]$:

$$
b_n = \frac{2}{\pi}\int_0^{\pi} 1 \cdot \sin(nx)\,dx
= \frac{2}{\pi}\left[-\frac{\cos(nx)}{n}\right]_0^{\pi}
= \frac{2}{n\pi}\big(1 - \cos(n\pi)\big).
$$

Since $\cos(n\pi) = (-1)^n$:
- When $n$ is **even**: $1 - 1 = 0 \implies b_n = 0$.
- When $n$ is **odd**: $1 - (-1) = 2 \implies b_n = \dfrac{4}{n\pi}$.

So smooth **odd sine waves** build a sharp square wave:

$$
f(x) = \frac{4}{\pi}\left(\sin x + \frac{1}{3}\sin 3x + \frac{1}{5}\sin 5x + \cdots\right).
$$

<div style="display:flex;justify-content:center;margin:35px 0;">

<svg
  width="500"
  height="250"
  viewBox="0 0 500 250"
  style="max-width:100%;background:white;border:1px solid #e5e7eb;border-radius:12px;">

  <!-- Axes -->
  <line x1="45" y1="120" x2="475" y2="120" stroke="#94a3b8" stroke-width="1.3"/>
  <line x1="260" y1="25" x2="260" y2="215" stroke="#94a3b8" stroke-width="1.3"/>

  <!-- Ideal square wave (dashed dark) -->
  <polyline
    points="60,120 60,180 260,180 260,60 460,60 460,120"
    fill="none"
    stroke="#cbd5e1"
    stroke-width="2.5"
    stroke-dasharray="6,4"/>

  <!-- 1-term approximation S1 (light slate) -->
  <polyline
    points="60.0,120.0 65.0,126.0 70.0,132.0 75.0,137.8 80.0,143.6 85.0,149.2 90.0,154.7 95.0,159.9 100.0,164.9 105.0,169.6 110.0,174.0 115.0,178.1 120.0,181.8 125.0,185.1 130.0,188.1 135.0,190.6 140.0,192.7 145.0,194.3 150.0,195.5 155.0,196.2 160.0,196.4 165.0,196.2 170.0,195.5 175.0,194.3 180.0,192.7 185.0,190.6 190.0,188.1 195.0,185.1 200.0,181.8 205.0,178.1 210.0,174.0 215.0,169.6 220.0,164.9 225.0,159.9 230.0,154.7 235.0,149.2 240.0,143.6 245.0,137.8 250.0,132.0 255.0,126.0 260.0,120.0 265.0,114.0 270.0,108.0 275.0,102.2 280.0,96.4 285.0,90.8 290.0,85.3 295.0,80.1 300.0,75.1 305.0,70.4 310.0,66.0 315.0,61.9 320.0,58.2 325.0,54.9 330.0,51.9 335.0,49.4 340.0,47.3 345.0,45.7 350.0,44.5 355.0,43.8 360.0,43.6 365.0,43.8 370.0,44.5 375.0,45.7 380.0,47.3 385.0,49.4 390.0,51.9 395.0,54.9 400.0,58.2 405.0,61.9 410.0,66.0 415.0,70.4 420.0,75.1 425.0,80.1 430.0,85.3 435.0,90.8 440.0,96.4 445.0,102.2 450.0,108.0 455.0,114.0 460.0,120.0"
    fill="none"
    stroke="#94a3b8"
    stroke-width="1.8"/>

  <!-- 3-term approximation S5 (up to sin 5x, charcoal) -->
  <polyline
    points="60.0,120.0 65.0,137.8 70.0,154.3 75.0,168.5 80.0,179.5 85.0,186.9 90.0,190.6 95.0,191.1 100.0,189.1 105.0,185.5 110.0,181.2 115.0,177.3 120.0,174.4 125.0,173.0 130.0,173.3 135.0,175.0 140.0,177.7 145.0,180.8 150.0,183.6 155.0,185.5 160.0,186.2 165.0,185.5 170.0,183.6 175.0,180.8 180.0,177.7 185.0,175.0 190.0,173.3 195.0,173.0 200.0,174.4 205.0,177.3 210.0,181.2 215.0,185.5 220.0,189.1 225.0,191.1 230.0,190.6 235.0,186.9 240.0,179.5 245.0,168.5 250.0,154.3 255.0,137.8 260.0,120.0 265.0,102.2 270.0,85.7 275.0,71.5 280.0,60.5 285.0,53.1 290.0,49.4 295.0,48.9 300.0,50.9 305.0,54.5 310.0,58.8 315.0,62.7 320.0,65.6 325.0,67.0 330.0,66.7 335.0,65.0 340.0,62.3 345.0,59.2 350.0,56.4 355.0,54.5 360.0,53.8 365.0,54.5 370.0,56.4 375.0,59.2 380.0,62.3 385.0,65.0 390.0,66.7 395.0,67.0 400.0,65.6 405.0,62.7 410.0,58.8 415.0,54.5 420.0,50.9 425.0,48.9 430.0,49.4 435.0,53.1 440.0,60.5 445.0,71.5 450.0,85.7 455.0,102.2 460.0,120.0"
    fill="none"
    stroke="#0f172a"
    stroke-width="2.2"/>

  <!-- Axis tick labels -->
  <text x="60" y="136" text-anchor="middle" font-size="11" fill="#64748b">−π</text>
  <text x="252" y="136" text-anchor="end" font-size="11" fill="#64748b">0</text>
  <text x="460" y="136" text-anchor="middle" font-size="11" fill="#64748b">π</text>
  <text x="252" y="64" text-anchor="end" font-size="11" fill="#64748b">+1</text>
  <text x="252" y="184" text-anchor="end" font-size="11" fill="#64748b">−1</text>

  <!-- Legend -->
  <line x1="78" y1="232" x2="100" y2="232" stroke="#cbd5e1" stroke-width="2.5" stroke-dasharray="6,4"/>
  <text x="106" y="236" font-size="11.5" fill="#475569">Square wave</text>

  <line x1="205" y1="232" x2="227" y2="232" stroke="#94a3b8" stroke-width="1.8"/>
  <text x="233" y="236" font-size="11.5" fill="#475569">1 term (sin x)</text>

  <line x1="330" y1="232" x2="352" y2="232" stroke="#0f172a" stroke-width="2.2"/>
  <text x="358" y="236" font-size="11.5" fill="#0f172a">3 terms (sin x, 3x, 5x)</text>

</svg>

</div>

With just **three** sine terms, the wave is already flattening out on top and bottom and dropping steeply at $x = 0$! Plugging in $x = \pi/2$ (where $f(\pi/2) = 1$) even reveals Leibniz's famous formula for $\pi$:

$$
1 = \frac{4}{\pi}\left(1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \cdots\right).
$$

---

## 5. Parseval's Identity: Pythagoras for Functions

For an orthogonal basis in $\mathbb{R}^n$, the Pythagorean theorem says the squared length of a vector equals the sum of the squared lengths of its perpendicular components:

$$
\|\mathbf{f}\|^2 = \sum \|c_k \mathbf{v}_k\|^2 = \sum c_k^2 \|\mathbf{v}_k\|^2.
$$

For a Fourier series, remember $\|1\|^2 = 2\pi$ and $\|\cos nx\|^2 = \|\sin nx\|^2 = \pi$. So Pythagoras becomes **Parseval's identity**:

$$
\int_{-\pi}^{\pi} [f(x)]^2\,dx = \pi\left(\frac{a_0^2}{2} + \sum_{n=1}^{\infty} (a_n^2 + b_n^2)\right).
$$

Physically, the **total energy** of a signal in time (left side) equals the **sum of energies** across every frequency (right side)! Switching to the Fourier basis is a pure rotation in function space—it preserves length and energy completely.

*(Fun bonus: apply Parseval's identity to our square wave! The left side is $\int_{-\pi}^{\pi} 1\,dx = 2\pi$, and the right side is $\pi \sum_{\text{odd } n} \frac{16}{n^2\pi^2}$, which instantly proves $1 + \frac{1}{9} + \frac{1}{25} + \cdots = \frac{\pi^2}{8}$!)*

---

## 6. From Continuous to Digital: The Discrete Fourier Transform (DFT)

Computers do not store continuous curves—they store **finite lists of $N$ samples**, $\mathbf{x} = \begin{bmatrix} x_0 & x_1 & \cdots & x_{N-1} \end{bmatrix}^T$ (like $44{,}100$ audio readings per second).

Instead of real sines and cosines, digital signal processing uses complex exponentials $e^{-2\pi i jk / N}$ (which package cosine and sine together via Euler's formula!). Putting them in an $N \times N$ matrix gives the **Discrete Fourier Transform (DFT) matrix** $F_N$:

$$
(F_N)_{jk} = w^{jk}, \qquad w = e^{-2\pi i / N}.
$$

Look at the $4 \times 4$ Fourier matrix ($N = 4$, where $w = e^{-i\pi/2} = -i$):

$$
F_4 =
\begin{bmatrix}
1 &  1 &  1 &  1 \\
1 & -i & -1 &  i \\
1 & -1 &  1 & -1 \\
1 &  i & -1 & -i
\end{bmatrix}.
$$

Check its columns using the complex conjugate transpose $F_4^H$:

$$
F_4^H F_4 = 4I.
$$

Its columns are **mutually orthogonal** (making $\frac{1}{\sqrt{N}} F_N$ a **unitary** matrix—the complex twin of an orthogonal matrix $Q$)!

So computing the frequency spectrum of a signal is just **one matrix–vector multiplication**, $\hat{\mathbf{x}} = F_N \mathbf{x}$! For example:
- A constant signal $\begin{bmatrix} 1 & 1 & 1 & 1 \end{bmatrix}^T$ gives $F_4 \mathbf{x} = \begin{bmatrix} 4 & 0 & 0 & 0 \end{bmatrix}^T$ (100% frequency $0$).
- An alternating signal $\begin{bmatrix} 1 & -1 & 1 & -1 \end{bmatrix}^T$ gives $F_4 \mathbf{x} = \begin{bmatrix} 0 & 0 & 4 & 0 \end{bmatrix}^T$ (100% highest frequency).

And thanks to the **Fast Fourier Transform (FFT)** algorithm—which factors $F_N$ into sparse matrices—multiplying by $F_N$ takes roughly $N \log_2 N$ operations instead of $N^2$. That single linear algebra trick powers audio compression (MP3), image compression (JPEG), Wi-Fi, MRI scanners, and noise-canceling headphones!

---

## 7. Practice Exercises

<div class="exercise">

<div class="exercise-title">
Exercise 1 — Check Orthogonality of $\cos x$ and $\cos 2x$
</div>

<p>Show directly by integrating that $\cos x$ and $\cos 2x$ are orthogonal on $[0, 2\pi]$.</p>

<details>

<summary>Show solution</summary>

<p>Use the product-to-sum identity $\cos A \cos B = \frac{1}{2}[\cos(A - B) + \cos(A + B)]$:</p>

$$
\int_0^{2\pi} \cos x \cos 2x\,dx
= \frac{1}{2}\int_0^{2\pi} (\cos x + \cos 3x)\,dx
= \frac{1}{2}\left[\sin x + \frac{\sin 3x}{3}\right]_0^{2\pi}
= 0.
$$

<p>Because their inner product is $0$, $\cos x$ and $\cos 2x$ are orthogonal.</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 2 — Compute Energy With Parseval's Identity
</div>

<p>Let $f(x) = 3 + 2\cos x - 5\sin 2x$. Use Parseval's identity (without squaring out and integrating $f(x)^2$!) to compute $\int_{-\pi}^{\pi} [f(x)]^2\,dx$.</p>

<details>

<summary>Show solution</summary>

<p>Read off the Fourier coefficients directly by matching terms with $\frac{a_0}{2} + a_1\cos x + b_2\sin 2x$:</p>
<ul>
  <li>$\frac{a_0}{2} = 3 \implies a_0 = 6$ (so $\frac{a_0^2}{2} = 18$),</li>
  <li>$a_1 = 2$,</li>
  <li>$b_2 = -5$,</li>
  <li>All other $a_n, b_n = 0$.</li>
</ul>

<p>Apply Parseval's identity:</p>
$$
\int_{-\pi}^{\pi} [f(x)]^2\,dx
= \pi\left(\frac{a_0^2}{2} + a_1^2 + b_2^2\right)
= \pi\big(18 + 4 + 25\big)
= 47\pi.
$$

<p>(Notice how effortless that was compared to expanding $(3 + 2\cos x - 5\sin 2x)^2$ into six terms!)</p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 3 — Fourier Series of the Sawtooth $f(x) = x$
</div>

<p>Find the Fourier series of $f(x) = x$ on $[-\pi, \pi]$ (extended $2\pi$-periodically). <em>(Hint: use symmetry to eliminate $a_n$, and integrate by parts for $b_n$.)</em></p>

<details>

<summary>Show solution</summary>

<p>Since $f(x) = x$ is an <strong>odd</strong> function, $a_0 = 0$ and $a_n = 0$ for every $n \ge 1$.</p>

<p>For $b_n$, double the integral over $[0, \pi]$ and integrate by parts ($u = x$, $dv = \sin(nx)\,dx$):</p>

$$
\begin{aligned}
b_n &= \frac{2}{\pi}\int_0^{\pi} x\sin(nx)\,dx \\
&= \frac{2}{\pi}\left(\left[-\frac{x\cos(nx)}{n}\right]_0^{\pi} + \frac{1}{n}\int_0^{\pi} \cos(nx)\,dx\right) \\
&= \frac{2}{\pi}\left(-\frac{\pi(-1)^n}{n} + 0\right)
= \frac{2(-1)^{n+1}}{n}.
\end{aligned}
$$

<p>So the first few terms are:</p>
$$
x = 2\left(\sin x - \frac{1}{2}\sin 2x + \frac{1}{3}\sin 3x - \frac{1}{4}\sin 4x + \cdots\right).
$$

<p><em>(Bonus: applying Parseval's identity here gives $\frac{2\pi^3}{3} = \pi \sum \frac{4}{n^2}$, proving Euler's famous Basel identity $\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$!)</em></p>

</details>

</div>

<div class="exercise">

<div class="exercise-title">
Exercise 4 — A $4$-Point DFT
</div>

<p>Using the $4 \times 4$ Fourier matrix $F_4$ from Section 6, compute the DFT $\hat{\mathbf{x}} = F_4\mathbf{x}$ of the signal $\mathbf{x} = \begin{bmatrix} 1 & 0 & -1 & 0 \end{bmatrix}^T$.</p>

<details>

<summary>Show solution</summary>

$$
F_4 \begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix}
=
\begin{bmatrix}
1 &  1 &  1 &  1 \\
1 & -i & -1 &  i \\
1 & -1 &  1 & -1 \\
1 &  i & -1 & -i
\end{bmatrix}
\begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix}
=
\begin{bmatrix}
1 - 1 \\
1 - (-1) \\
1 - 1 \\
1 - (-1)
\end{bmatrix}
=
\begin{bmatrix} 0 \\ 2 \\ 0 \\ 2 \end{bmatrix}.
$$

<p>Notice that $\mathbf{x} = \begin{bmatrix} 1 & 0 & -1 & 0 \end{bmatrix}^T$ is literally $\cos(\pi k / 2)$ sampled at $k = 0, 1, 2, 3$—a pure wave of frequency $1$, which shows up cleanly at indices $1$ and $3$ ($N - 1$, its negative-frequency mirror)!</p>

</details>

</div>

---

## Summary

- Functions on $[0, 2\pi]$ (or $[-\pi, \pi]$) form a **vector space** with inner product $\langle f, g \rangle = \int f(x)g(x)\,dx$.
- The functions $1, \cos(nx), \sin(nx)$ form an **orthogonal basis** with squared lengths $2\pi$, $\pi$, and $\pi$.
- **Fourier coefficients** $a_0, a_n, b_n$ are computed directly by the **projection formula** $\langle f, v\rangle / \langle v, v\rangle$—no system to solve!
- **Parseval's identity** is the Pythagorean theorem in function space: signal energy equals the sum of squared frequency energies.
- For sampled data, the **Discrete Fourier Transform** is simply multiplication by the orthogonal (unitary up to scaling) matrix $F_N$.

---

## What comes next?

We have arrived at the final lesson of our journey! Across 9 modules and 42 lessons, we went from two crossing lines in the plane to networks, probabilities, differential equations, and Fourier waves.

Next, in **Putting It All Together**, we step back to see the entire map of linear algebra at a single glance—the Invertible Matrix Theorem, the five great matrix factorizations, and a capstone exercise that shines *every* lens of the course onto one single matrix.
