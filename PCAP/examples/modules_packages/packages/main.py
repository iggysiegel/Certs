# from sys import path
# path.append("../packages")

# Import a nested module using its full package path.
import extra.good.best.sigma

# Import one name directly from another module in the same package tree.
from extra.good.best.tau import FunT

print(extra.good.best.sigma.FunS())
print(FunT())
