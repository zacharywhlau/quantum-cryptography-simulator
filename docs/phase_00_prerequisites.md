# Phase 0: Prerequisites

**Estimated time:** 5–10 hours

## Objective

Build the foundational mathematical vocabulary and Python skills you will need throughout every later phase of this project. By the end of this phase you should be comfortable multiplying matrices, working with complex numbers, reasoning about simple probabilities, and writing basic NumPy code.

## Prerequisites

None — this is the starting point. You only need basic high-school algebra (solving equations, order of operations).

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Scalar** | A single number, such as 3 or −2.5. |
| **Vector** | An ordered list of numbers. Think of it as a column of values that together describe a direction and length. |
| **Matrix** | A rectangular grid (table) of numbers arranged in rows and columns. |
| **Matrix multiplication** | A specific rule for combining two matrices to produce a third matrix. It is *not* simply multiplying matching entries. |
| **Inner product (dot product)** | A way of multiplying two same-length vectors to get a single number. It measures how much the two vectors "point in the same direction." |
| **Complex number** | A number that has two parts: a *real* part and an *imaginary* part. Written as *a + bi*, where *i* is defined by the property *i² = −1*. |
| **Real part** | The ordinary-number portion of a complex number. In 3 + 4i, the real part is 3. |
| **Imaginary part** | The coefficient of *i* in a complex number. In 3 + 4i, the imaginary part is 4. |
| **Magnitude (absolute value)** | The "distance from zero" of a number. For a complex number *a + bi*, the magnitude is √(a² + b²). |
| **Probability** | A number between 0 and 1 (inclusive) representing how likely an event is to happen. 0 means impossible; 1 means certain. |
| **Array** | The NumPy equivalent of a vector or matrix — a grid of numbers stored efficiently in computer memory. |
| **Element-wise operation** | An operation applied independently to each entry of an array (for example, doubling every element). |

---

## 1. Vectors

A vector is an ordered list of numbers. You can picture it as an arrow pointing from the origin to a point in space, or simply as a column of values. In this project we mostly use column vectors, meaning we write them vertically:

$$
\mathbf{v} = \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}
$$

Here, **v** (bold) is the name of the vector, and *v₁* and *v₂* are its entries (also called *components*). The subscripts just label which row the entry sits in.

Vectors let us package several related numbers into one mathematical object. In quantum computing, the *state* of a single quantum bit is described by a two-entry vector — but we will get to that in Phase 3 [1].

### Adding vectors

Two vectors of the same length are added entry-by-entry:

$$
\begin{pmatrix} 1 \\ 3 \end{pmatrix} + \begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 1+2 \\ 3+(-1) \end{pmatrix} = \begin{pmatrix} 3 \\ 2 \end{pmatrix}
$$

### Scaling a vector

Multiplying a vector by a scalar multiplies every entry:

$$
4 \cdot \begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 8 \\ -4 \end{pmatrix}
$$

---

## 2. Matrices

A matrix is a rectangular table of numbers. We describe its size as *rows × columns*. A 2×3 matrix has 2 rows and 3 columns:

$$
A = \begin{pmatrix} 1 & 0 & 4 \\ 2 & -1 & 3 \end{pmatrix}
$$

We refer to a single entry with two subscripts: *A₁₂* means "row 1, column 2" (in the matrix above, that entry is 0). Some textbooks start counting at 0; we will start at 1 in hand calculations and at 0 in Python.

### Matrix multiplication

Matrix multiplication is the most important operation you will use in this project, because quantum gates act on qubit states through matrix multiplication [1].

Two matrices can be multiplied — written *AB* — only when the number of **columns** of *A* equals the number of **rows** of *B*. If *A* is *m × n* and *B* is *n × p*, the result *C = AB* will be *m × p*.

The rule: to find the entry in row *i*, column *j* of the result, take the **dot product** (defined next) of row *i* of *A* with column *j* of *B*.

$$
C_{ij} = \sum_{k=1}^{n} A_{ik} \, B_{kj}
$$

The symbol Σ (capital Greek letter sigma) means "add up." The subscript *k = 1* and superscript *n* say "let *k* run from 1 to *n*, and add all the resulting terms together." So the formula says: multiply each entry in row *i* of *A* by the matching entry in column *j* of *B*, then sum those products.

An important warning: matrix multiplication is **not commutative** — in general *AB ≠ BA*. Order matters, which will be significant when we chain quantum gates in later phases.

---

## 3. Inner Product (Dot Product)

The inner product (also called the dot product) takes two vectors of the **same length** and returns a single number. For two real-valued vectors **u** and **v**, each of length *n*:

$$
\mathbf{u} \cdot \mathbf{v} = \sum_{k=1}^{n} u_k \, v_k = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n
$$

In plain English: multiply matching entries, then add the results.

**Example:**

$$
\begin{pmatrix} 2 \\ 3 \end{pmatrix} \cdot \begin{pmatrix} 4 \\ -1 \end{pmatrix} = (2)(4) + (3)(-1) = 8 - 3 = 5
$$

The inner product is central to quantum mechanics because the probability of measuring a particular outcome is computed using inner products of state vectors [1].

---

## 4. Complex Numbers

A complex number extends the idea of "number" beyond the real number line. Every complex number can be written as:

$$
z = a + bi
$$

where *a* and *b* are ordinary (real) numbers, and *i* is the **imaginary unit** defined by:

$$
i^2 = -1
$$

There is no real number whose square is negative, so *i* is a genuinely new kind of object. We call *a* the **real part** and *b* the **imaginary part** of *z*.

### Why do we need them?

Quantum states are described by vectors whose entries are complex numbers. The "extra dimension" provided by the imaginary part lets quantum states carry phase information — a concept we will explore from Phase 3 onward [1].

### Arithmetic with complex numbers

Adding and subtracting work just like combining like terms in algebra:

$$
(3 + 2i) + (1 - 5i) = 4 - 3i
$$

Multiplication uses the distributive property (FOIL), remembering that *i² = −1*:

$$
(3 + 2i)(1 - 5i) = 3 - 15i + 2i - 10i^2 = 3 - 13i - 10(-1) = 13 - 13i
$$

### Complex conjugate

The complex conjugate of *z = a + bi* is written *z\** (or sometimes *z̄*) and is obtained by flipping the sign of the imaginary part:

$$
z^* = a - bi
$$

You will encounter conjugates frequently when computing inner products for complex-valued vectors in quantum computing.

### Magnitude (absolute value) of a complex number

The magnitude, written |z|, tells you "how far *z* is from zero" in the complex plane. It is always a non-negative real number:

$$
|z| = \sqrt{a^2 + b^2}
$$

This is just the Pythagorean theorem applied to the point *(a, b)*.

---

## 5. Probability Basics

A probability is a number between 0 and 1 that expresses how likely an event is to occur. If you flip a fair coin, the probability of heads is 0.5 (or equivalently 50 %).

Two rules you will need repeatedly:

1. **The probabilities of all possible outcomes must sum to 1.** If a quantum bit can be measured as 0 or 1, and the probability of 0 is 0.36, then the probability of 1 must be 0.64.

2. **Probability of independent events both happening is the product of their individual probabilities.** If two fair coins are flipped, the probability both land heads is 0.5 × 0.5 = 0.25.

In quantum computing, the probability of measuring a state is the **square of the magnitude** of the corresponding entry in the state vector [1]. We will formalise this rule (called the Born rule) in Phase 3.

---

## 6. Python and NumPy Basics

NumPy is a Python library that provides fast operations on arrays (vectors, matrices, and higher-dimensional grids of numbers). All of the simulation code in this project is built on NumPy [2].

### Creating arrays

```python
import numpy as np

# A 1-D array (vector)
v = np.array([1, 2, 3])

# A 2-D array (matrix) with 2 rows and 3 columns
A = np.array([[1, 0, 4],
              [2, -1, 3]])
```

### Element-wise operations

When you add, subtract, multiply, or divide two arrays of the same shape, NumPy applies the operation to each pair of matching entries automatically:

```python
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)   # array([11, 22, 33])
print(a * b)   # array([10, 40, 90])  -- element-wise, NOT dot product
```

### Matrix multiplication

Use the `@` operator or `np.matmul` for true matrix multiplication (not element-wise):

```python
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

C = A @ B  # matrix multiplication
print(C)
# [[19 22]
#  [43 50]]
```

### Dot product

For 1-D arrays, `np.dot` computes the inner product:

```python
u = np.array([2, 3])
v = np.array([4, -1])
print(np.dot(u, v))  # 5
```

### Complex numbers in NumPy

Python uses `j` instead of *i* for the imaginary unit. NumPy handles complex arrays seamlessly:

```python
z = np.array([3 + 2j, 1 - 5j])
print(z.real)        # array([3., 1.])
print(z.imag)        # array([ 2., -5.])
print(np.abs(z))     # magnitudes: array([3.60555128, 5.09901951])
print(z.conj())      # conjugates: array([3.-2.j, 1.+5.j])
```

---

## 7. Worked Examples

### Example 1 — Multiply two 2×2 matrices by hand, then verify in NumPy

**By hand:**

Let

$$
A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}, \qquad
B = \begin{pmatrix} 5 & 6 \\ 7 & 8 \end{pmatrix}
$$

We compute *C = AB*. The result will also be 2×2.

**Step 1 — C₁₁ (row 1 of A · column 1 of B):**

$$
C_{11} = (1)(5) + (2)(7) = 5 + 14 = 19
$$

**Step 2 — C₁₂ (row 1 of A · column 2 of B):**

$$
C_{12} = (1)(6) + (2)(8) = 6 + 16 = 22
$$

**Step 3 — C₂₁ (row 2 of A · column 1 of B):**

$$
C_{21} = (3)(5) + (4)(7) = 15 + 28 = 43
$$

**Step 4 — C₂₂ (row 2 of A · column 2 of B):**

$$
C_{22} = (3)(6) + (4)(8) = 18 + 32 = 50
$$

**Result:**

$$
C = AB = \begin{pmatrix} 19 & 22 \\ 43 & 50 \end{pmatrix}
$$

**Verify in NumPy:**

```python
import numpy as np

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

C = A @ B
print(C)
# [[19 22]
#  [43 50]]
```

The hand calculation and the code agree.

### Example 2 — Compute the magnitude of a complex number

**Problem:** Find |z| for z = 3 + 4i.

**Step 1 — Identify real and imaginary parts:**
- Real part *a* = 3
- Imaginary part *b* = 4

**Step 2 — Apply the formula:**

$$
|z| = \sqrt{a^2 + b^2} = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5
$$

**Verify in NumPy:**

```python
import numpy as np

z = 3 + 4j
print(np.abs(z))  # 5.0
```

### Example 3 — Inner product of two complex vectors

When vectors have complex entries, the inner product uses the conjugate of the first vector:

$$
\langle \mathbf{u}, \mathbf{v} \rangle = \sum_k u_k^* \, v_k
$$

The notation ⟨**u**, **v**⟩ is just another way of writing the inner product, commonly used in physics and quantum computing. The star (*) on *u* means "take the complex conjugate."

**Problem:** Compute ⟨**u**, **v**⟩ for

$$
\mathbf{u} = \begin{pmatrix} 1+i \\ 2 \end{pmatrix}, \qquad
\mathbf{v} = \begin{pmatrix} 3 \\ 4-i \end{pmatrix}
$$

**Step 1 — Conjugate u:**

$$
\mathbf{u}^* = \begin{pmatrix} 1-i \\ 2 \end{pmatrix}
$$

**Step 2 — Multiply matching entries and sum:**

$$
\langle \mathbf{u}, \mathbf{v} \rangle = (1-i)(3) + (2)(4-i) = 3-3i + 8-2i = 11 - 5i
$$

**Verify in NumPy:**

```python
import numpy as np

u = np.array([1 + 1j, 2 + 0j])
v = np.array([3 + 0j, 4 - 1j])

print(np.vdot(u, v))  # (11-5j)
```

`np.vdot` automatically conjugates the first argument, which is exactly the convention used in quantum mechanics.

---

## Self-Check Questions

1. **Matrix dimensions:** You have a 3×2 matrix *A* and a 2×4 matrix *B*. Can you compute *AB*? If so, what are the dimensions of the result? Can you compute *BA*?

2. **Complex arithmetic:** Compute (2 + 3i)(1 − i) by hand, then check with Python.

3. **Magnitude:** What is the magnitude of z = −5 + 12i? (Hint: you should recognise a famous Pythagorean triple.)

4. **Probability:** A quantum measurement has three possible outcomes with probabilities 0.25, 0.50, and *p*. What is *p*?

5. **NumPy:** Write a short Python snippet that creates two 3×3 matrices of your choice, multiplies them using the `@` operator, and prints the result. Verify one entry by hand.

---

## References

- [1] M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press. (Chapters 1–2 cover vectors, matrices, and the postulates of quantum mechanics.)
- [2] NumPy Quickstart Tutorial. https://numpy.org/doc/stable/user/quickstart.html
- [3] Khan Academy — Linear Algebra. https://www.khanacademy.org/math/linear-algebra
- [4] Khan Academy — Imaginary and Complex Numbers. https://www.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89:complex

---

*Next phase: [Phase 1 — Orientation](phase_01_orientation.md)*
