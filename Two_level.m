% 二能级系统与经典场相互作用 ODE45数值求解
clear; clc;  % 清除变量+清空命令行，比单独clear更规范
omega = 5;    % 经典场角频率
for R = [0,1] % 遍历调控参数R=0和R=1，对比演化结果
    % 定义匿名函数：对应二能级系统布居幅微分动力学方程，替代inline（更稳定）
    % 输入：t(时间)、x(布居幅向量，x(1)=ce, x(2)=cg)
    % 额外参数：omega, R（通过Matlab的函数嵌套传递）
    f1 = @(t,x) [-0.5*i*(1+R*exp(2*i*omega*t))*x(2); 
                 -0.5*i*(1+R*exp(-2*i*omega*t))*x(1)];
    t_final = 8*pi;  % 求解时间终值
    x0 = [1,0];      % 初始条件：t=0时粒子完全处于上能级ce=1, cg=0
    % 配置ODE求解器参数，设置相对容差
    hopt = odeset;
    hopt.RelTol = 1e-4;
    % 调用ode45求解：时间区间[0,t_final]，初始条件x0，参数hopt
    [t,x] = ode45(f1, [0,t_final], x0, hopt);
    % 绘制归一化时间(t/π)与上能级布居概率|ce|^2的关系
    plot(t/pi, abs(x(:,1)).^2, 'LineWidth',1.5);  % 加粗曲线，便于区分
    hold on;  % 保留绘图窗口，同图绘制R=0和R=1的曲线
end
% 图形标注
xlabel('t/\pi'); ylabel('上能级布居概率 P_e=|c_e|^2');
legend('R=0','R=1','Location','best');
title('二能级系统上能级布居概率随时间演化');
grid on;  % 添加网格，便于读取数据