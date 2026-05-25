import random
import matplotlib.pyplot as plt

def monte_carlo_dice(n=100000):
    counts = {i: 0 for i in range(2, 13)}
    for _ in range(n):
        counts[random.randint(1,6) + random.randint(1,6)] += 1
    return {k: v/n for k, v in counts.items()}

probs = monte_carlo_dice()
analytical = {2:1/36,3:2/36,4:3/36,5:4/36,6:5/36,7:6/36,8:5/36,9:4/36,10:3/36,11:2/36,12:1/36}

print(f"{'Сума':>5} {'Монте-Карло':>12} {'Аналітично':>12}")
for s in range(2, 13):
    print(f"{s:>5} {probs[s]:>12.4f} {analytical[s]:>12.4f}")

plt.bar([x-0.2 for x in probs.keys()], probs.values(), 0.4, label='Монте-Карло')
plt.bar([x+0.2 for x in analytical.keys()], analytical.values(), 0.4, label='Аналітично')
plt.legend()
plt.title('Ймовірності сум двох кубиків')
plt.show()
