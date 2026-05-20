import monte_carlo
import scipy.integrate as spi  # type: ignore


def f(x: float) -> float:
    '''Example function to calculate the area under the graph of.'''
    return x ** 2


N_LIST = [100, 1000, 10000, 100000, 1000000]

print("Estimated area under the curve:")
print("    n   | Area ")
print("-_------|-------")
for n in N_LIST:
    area = monte_carlo.area_under_graf(f, 0, 1, n)
    print(f"{n:7d} | {area:.6f}")

result, error = spi.quad(f, 0, 1) # type: ignore
print(f"Actual area under the curve: {result:.6f}, with error: {error:.2e}")