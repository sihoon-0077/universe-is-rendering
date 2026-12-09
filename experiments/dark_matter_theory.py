# 프라이몬 가스에서 47보다 큰 소수가 담는 평균 에너지 비율 f(β) (이론값)
# f(β) = 1 - [Σ_{p≤47} ln p / (p^β - 1)] / [-ζ'(β)/ζ(β)]
import mpmath as m
S = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
def f(b):
    tot = -m.zeta(b, derivative=1) / m.zeta(b)
    small = sum(m.log(p) / (p**b - 1) for p in S)
    return (tot - small) / tot
for b in [2, 1.25, 1.1, 1.046]:
    print(b, f'{100*float(f(b)):.1f}%')
print('f(β)=0.85 at β =', f'{float(m.findroot(lambda b: f(b) - 0.85, 1.05)):.4f}')
