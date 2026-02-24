import numpy as np
import matplotlib.pyplot as plt
from qutip import *
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 设置参数
ħ = 1.0        # 约化普朗克常数 (设为1)
ω_0 = 1.0       # 原子跃迁频率
Ω_R = 0.5      # Rabi频率
ω = 1.0        # 光场频率 (共振情况)
φ = 0.0        # 光场初相位
delta_values = [0, 0.3]  # 失谐量: 0(共振), 0.3(非共振)

# 时间范围
t = np.linspace(0, 10*np.pi, 1000)

# 创建基态和算符
g = basis(2, 0)  # 基态 |g⟩
e = basis(2, 1)  # 激发态 |e⟩
sigma_z = sigmaz()   # Pauli Z算符
sigma_p = sigmap()   # 上升算符 σ⁺
sigma_m = sigmam()   # 下降算符 σ

# 创建投影算符
P_e = e * e.dag()  # 激发态投影算符
P_g = g * g.dag()  # 基态投影算符

# 初始化图形
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

for i, delta in enumerate(delta_values):
    # 设置光场频率 ω = ω₀ - Δ
    ω = ω_0 - delta
    
    # 构建薛定谔绘景哈密顿量: H = (ħω₀/2)σ_z - ħΩ_R(σ⁺ + σ)cos(ωt + φ)
    # 由于ħ=1，简化为: H = (ω₀/2)σ_z - Ω_R(σ⁺ + σ)cos(ωt + φ)
    
    # 常数部分
    H0 = (ω_0/2) * sigma_z
    
    # 含时部分
    def H1_coeff(t, args):
        return -Ω_R * np.cos(ω * t + φ)
    
    H1 = sigma_p + sigma_m  # σ⁺ + σ
    
    # 总哈密顿量
    H = [H0, [H1, H1_coeff]]
    
    # 初始态：激发态
    psi0 = e
    
    # 演化并计算期望值 
    result = mesolve(H, psi0, t, c_ops=[], e_ops=[P_e, P_g])
    
    # 期望值
    P_e_values = result.expect[0]  # 激发态概率
    P_g_values = result.expect[1]  # 基态概率
    inversion = P_e_values - P_g_values  # 粒子数反转
    
    # 绘制布居概率
    axes[0,i].plot(t, P_e_values, 'r-', label='$P_e(t)$', linewidth=2)
    axes[0,i].plot(t, P_g_values, 'b-', label='$P_g(t)$', linewidth=2)
    axes[0,i].set_xlabel('时间')
    axes[0,i].set_ylabel('布居概率')
    axes[0,i].legend()
    axes[0,i].grid(True, alpha=0.3)
    axes[0,i].set_title(f'Δ={delta}: 布居概率演化')
    
    # 绘制粒子数反转
    axes[1,i].plot(t, inversion, 'g-', linewidth=2)
    axes[1,i].set_xlabel('时间')
    axes[1,i].set_ylabel('粒子数反转')
    axes[1,i].grid(True, alpha=0.3)
    axes[1,i].set_title(f'Δ={delta}: 粒子数反转')
    axes[1,i].set_ylim(-1.1, 1.1)

plt.tight_layout()
plt.show()