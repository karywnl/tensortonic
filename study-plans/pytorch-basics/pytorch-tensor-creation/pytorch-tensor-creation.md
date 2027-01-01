# Tensor Factory

A **tensor** is an array of numbers. When you create one, you choose how to arrange the numbers, what values to start with, and how to store each value. In PyTorch, these choices determine the tensor's **shape**, **initial contents**, and **data type**.

## From a single score to a matrix

Imagine recording quiz scores for a class. The number of indices you need to locate a score tells you how many dimensions the tensor has.

- A **scalar** holds a single score, such as $8$. It has no axes, so its shape is $()$.
- A **vector** holds one student's scores across three quizzes. Its shape is $(3,)$, and you need only the quiz number to find a score.
- A **matrix** holds the scores of two students across three quizzes. Its shape is $(2, 3)$, and you need both the student and the quiz to find a score.

$$
\begin{bmatrix}
8 & 6 & 9 \\
7 & 9 & 5
\end{bmatrix}
$$

Each **axis** describes one direction in the data. Moving down the first column changes the student while keeping the quiz fixed. Moving across the first row changes the quiz while keeping the student fixed.

## Reading a shape

The **shape** lists the size of each axis in order. Its length tells you the number of dimensions, also called the **rank**. Multiplying the sizes gives the total number of elements.

Suppose we collect scores from four classes, each with two students taking three quizzes. We can stack four score sheets like the one above. The three axes now represent class, student, and quiz.

$$
\text{Shape} = (4, 2, 3)
$$

$$
4 \times 2 \times 3 = 24 \text{ scores}
$$

An axis of size one still counts. A vector of shape $(3,)$ and a matrix of shape $(1, 3)$ both hold three scores. The matrix keeps a separate axis for the student, even when there is only one.

## Choosing an initial value

Often you know the shape before you have any data. A **fill value** is the number placed in every position when the tensor is created.

- **Zero** is useful for a running total because adding the first score to zero gives the score itself.
- **One** is useful for a set of weights because multiplying each score by one leaves it unchanged.
- **A chosen constant** can mark missing data. If valid scores range from $0$ to $10$, a fill value of $-1$ distinguishes an unrecorded score from a real zero.

Before either student has taken a quiz, the score sheet could look like this.

$$
\begin{bmatrix}
-1 & -1 & -1 \\
-1 & -1 & -1
\end{bmatrix}
$$

The fill value determines the initial contents. The two rows and three columns come from the shape.

## Why the data type matters

The **data type**, or **dtype**, tells PyTorch how to represent each element in memory. Every element in a tensor shares the same dtype.

An integer type can store whole numbers such as $-1$ and $8$. A floating-point type can also store fractional scores such as $8.5$. In **float32**, each element uses 32 bits, or four bytes. The six scores in our matrix therefore occupy $6 \times 4 = 24$ bytes of data.

PyTorch can infer an integer dtype from a whole-number fill value. That would work for the initial $-1$ entries, but the first score of $8.5$ would lose its fractional part in an integer tensor. A float32 tensor can hold both the initial marker and the later score without changing shape.