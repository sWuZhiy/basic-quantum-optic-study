import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 设置参数
Omega_R = 0.5  # Rabi频率
omega0 = 1.0   # 原子跃迁频率
mu = 1.0       # 电偶极矩矩阵元

# 时间范围
t = np.linspace(0, 10*np.pi, 1000)

def plot_resonance():
    """绘制共振情况(Δ=0)"""
    delta = 0  # 共振情况
    
    # 计算
    c_e = np.cos(Omega_R * t / 2)
    c_g = -1j * np.sin(Omega_R * t / 2)
    
    P_e = np.abs(c_e)**2  # 激发态概率
    P_g = np.abs(c_g)**2  # 基态概率
    inversion = P_e - P_g  # 粒子数反转
    
    # 电偶极矩期望值
    dipole_exp = 2*mu * (np.conj(c_e) * c_g * np.exp(1j*omega0*t))
    dipole_real = np.real(dipole_exp)
    
    # 绘制图像 - 使用gridspec创建自定义布局
    fig = plt.figure(figsize=(12, 8))
    gs = fig.add_gridspec(2, 2)
    fig.suptitle('共振情况 (Δ=0)', fontsize=16)
    
    # 布居概率
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(t, P_e, 'r-', label='$P_e(t)$', linewidth=2)
    ax1.plot(t, P_g, 'b-', label='$P_g(t)$', linewidth=2)
    ax1.set_xlabel('时间')
    ax1.set_ylabel('布居概率')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_title('布居概率演化')
    
    # 粒子数反转 
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.plot(t, inversion, 'g-', linewidth=2)
    ax2.set_xlabel('时间')
    ax2.set_ylabel('粒子数反转')
    ax2.grid(True, alpha=0.3)
    ax2.set_title('粒子数反转')
    ax2.set_ylim(-1.1, 1.1)
    
    # 电偶极矩期望
    ax3 = fig.add_subplot(gs[1, :])
    ax3.plot(t, dipole_real, 'm-', linewidth=2)
    ax3.set_xlabel('时间')
    ax3.set_ylabel('电偶极矩实部')
    ax3.grid(True, alpha=0.3)
    ax3.set_title('电偶极矩实部演化')
    
    plt.tight_layout()
    plt.show()

def plot_detuned(delta=0.3):
    """绘制非共振情况(Δ≠0)"""
    # 根据文档公式计算
    Omega_eff = np.sqrt(delta**2 + Omega_R**2)
    
    c_e = (np.cos(Omega_eff*t/2) - 
           1j*(delta/Omega_eff)*np.sin(Omega_eff*t/2)) * np.exp(1j*delta*t/2)
    c_g = -1j*(Omega_R/Omega_eff)*np.sin(Omega_eff*t/2) * np.exp(-1j*delta*t/2)
    
    P_e = np.abs(c_e)**2
    P_g = np.abs(c_g)**2
    inversion = P_e - P_g
    
    # 电偶极矩期望值
    omega = omega0 - delta  # 光场频率
    dipole_exp = 2*mu * (np.conj(c_e) * c_g * np.exp(1j*omega0*t))
    dipole_real = np.real(dipole_exp)
    
    # 绘制图像 - 使用gridspec创建自定义布局
    fig = plt.figure(figsize=(12, 8))
    gs = fig.add_gridspec(2, 2)
    fig.suptitle(f'非共振情况 (Δ={delta})', fontsize=16)
    
    # 布居概率 (左上)
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(t, P_e, 'r-', label='$P_e(t)$', linewidth=2)
    ax1.plot(t, P_g, 'b-', label='$P_g(t)$', linewidth=2)
    ax1.set_xlabel('时间')
    ax1.set_ylabel('布居概率')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_title('布居概率演化')
    
    # 粒子数反转 (右上)
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.plot(t, inversion, 'g-', linewidth=2)
    ax2.set_xlabel('时间')
    ax2.set_ylabel('粒子数反转')
    ax2.grid(True, alpha=0.3)
    ax2.set_title('粒子数反转')
    ax2.set_ylim(-1.1, 1.1)
    
    # 电偶极矩实部 (底部横跨两列)
    ax3 = fig.add_subplot(gs[1, :])
    ax3.plot(t, dipole_real, 'm-', linewidth=2)
    ax3.set_xlabel('时间')
    ax3.set_ylabel('电偶极矩实部')
    ax3.grid(True, alpha=0.3)
    ax3.set_title('电偶极矩实部演化')
    
    plt.tight_layout()
    plt.show()
    
    return Omega_eff

def compare_delta():
    """比较不同失谐量"""
    delta_values = [0, 0.1, 0.3, 0.5]
    colors = ['red', 'blue', 'green', 'purple']
    
    plt.figure(figsize=(12, 8))
    
    for i, delta in enumerate(delta_values):
        if delta == 0:  # 共振情况
            P_e = np.cos(Omega_R * t / 2)**2
        else:  # 非共振情况
            Omega_eff = np.sqrt(delta**2 + Omega_R**2)
            c_e = (np.cos(Omega_eff*t/2) - 
                   1j*(delta/Omega_eff)*np.sin(Omega_eff*t/2)) * np.exp(1j*delta*t/2)
            P_e = np.abs(c_e)**2
        
        plt.plot(t, P_e, color=colors[i], label=f'Δ={delta}', linewidth=2)
    
    plt.xlabel('时间')
    plt.ylabel('激发态概率 $P_e(t)$')
    plt.title('不同失谐量对Rabi振荡的影响')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

# 主程序
if __name__ == "__main__":
    print("单模电磁场与二能级原子相互作用")
    
    # 1. 共振情况
    print("1. 共振情况 (Δ=0)")
    plot_resonance()
    
    # 2. 非共振情况
    print("2. 非共振情况 (Δ=0.3)")
    Omega_eff = plot_detuned(delta=0.3)
    print(f"有效Rabi频率: Ω = √(Δ²+Ω_R²) = {Omega_eff:.3f}")
    
    # 3. 比较不同失谐量
    print("3. 不同失谐量比较")
    compare_delta()