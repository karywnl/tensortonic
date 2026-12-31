# Vanilla Gradient Descent

Gradient descent uses the slope of a function to choose a direction that lowers its value. On a curved surface the slope changes as you move, so a direction that looks promising can still take you past the minimum.

## Two directions with different curvature

The surface $f(x,y)=x^2+3y^2$ has its only minimum at the origin. Moving one unit away from the origin along the $y$ axis costs three times as much as moving one unit along $x$. The contours of equal value are therefore narrower in the $y$ direction.

The **gradient** combines both slopes at a single point. Its negative points in the direction of steepest local decrease. The learning rate controls how far a given slope moves you.

## Crossing the minimum

At $(1,1)$ the gradient is $(2,6)$. With a learning rate of $0.2$, the two coordinates decrease by $0.4$ and $1.2$. The new point is $(0.6,-0.2)$ and the function value drops from $4$ to $0.48$.

The second coordinate changed sign, yet its distance from zero shrank. Repeated crossings can therefore be part of convergence. The trajectory makes those crossings visible even when the function values decrease smoothly.