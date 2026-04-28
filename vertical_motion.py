import matplotlib.pyplot as plt
import math


class VerticalMotion:
    def __init__(self, initial_height=0.0, initial_velocity=0.0, gravity=9.8):
        self.initial_height = initial_height
        self.initial_velocity = initial_velocity
        self.gravity = gravity

    def calculate_displacement(self, time):
        return self.initial_height + self.initial_velocity * time - 0.5 * self.gravity * time ** 2

    def calculate_velocity(self, time):
        return self.initial_velocity - self.gravity * time

    def calculate_total_time(self):
        if self.initial_velocity == 0:
            if self.initial_height <= 0:
                return 0
            return math.sqrt(2 * self.initial_height / self.gravity)
        else:
            discriminant = self.initial_velocity ** 2 + 2 * self.gravity * self.initial_height
            if discriminant < 0:
                return 0
            return (self.initial_velocity + math.sqrt(discriminant)) / self.gravity

    def calculate_max_height(self):
        if self.initial_velocity <= 0:
            return self.initial_height
        time_to_max = self.initial_velocity / self.gravity
        return self.calculate_displacement(time_to_max)

    def get_motion_type(self):
        if self.initial_velocity == 0:
            return "自由落体"
        elif self.initial_velocity > 0:
            return "竖直上抛"
        else:
            return "竖直下抛"


def print_calculation_steps(motion, time_steps):
    print(f"\n运动类型: {motion.get_motion_type()}")
    print(f"初始高度: {motion.initial_height} m")
    print(f"初速度: {motion.initial_velocity} m/s")
    print(f"重力系数: {motion.gravity} m/s²")
    print(f"总运动时间: {motion.calculate_total_time():.4f} s")
    print(f"最大高度: {motion.calculate_max_height():.4f} m")
    print("\n" + "=" * 80)
    print(f"{'时间(s)':<15}{'位移(m)':<20}{'速度(m/s)':<20}{'状态'}")
    print("=" * 80)

    prev_displacement = motion.initial_height
    for t in time_steps:
        displacement = motion.calculate_displacement(t)
        velocity = motion.calculate_velocity(t)

        if displacement < 0:
            status = "已落地"
        elif t == 0:
            status = "初始状态"
        elif abs(velocity) < 0.01:
            status = "最高点"
        elif velocity > 0:
            status = "上升阶段"
        else:
            status = "下降阶段"

        print(f"{t:<15.4f}{displacement:<20.4f}{velocity:<20.4f}{status}")
        prev_displacement = displacement


def plot_motion(motion, total_time, time_steps=None):
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
    plt.rcParams['axes.unicode_minus'] = False

    plot_time_points = 100
    time_list = [total_time * i / plot_time_points for i in range(plot_time_points + 1)]
    displacement_list = [motion.calculate_displacement(t) for t in time_list]
    velocity_list = [motion.calculate_velocity(t) for t in time_list]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

    ax1.plot(time_list, displacement_list, 'b-', linewidth=2, label='位移-时间曲线')
    ax1.set_xlabel('时间 (s)', fontsize=12)
    ax1.set_ylabel('位移 (m)', fontsize=12)
    ax1.set_title(f'{motion.get_motion_type()}运动 - 位移-时间曲线', fontsize=14, fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax1.legend(loc='best')

    if time_steps:
        step_displacements = [motion.calculate_displacement(t) for t in time_steps]
        ax1.scatter(time_steps, step_displacements, color='red', s=50, zorder=5, label='计算点')
        for t, d in zip(time_steps, step_displacements):
            ax1.annotate(f'({t:.2f}s, {d:.2f}m)', (t, d), textcoords="offset points", xytext=(0, 10), ha='center', fontsize=8, color='darkred')
        ax1.legend(loc='best')

    ax2.plot(time_list, velocity_list, 'g-', linewidth=2, label='速度-时间曲线')
    ax2.set_xlabel('时间 (s)', fontsize=12)
    ax2.set_ylabel('速度 (m/s)', fontsize=12)
    ax2.set_title(f'{motion.get_motion_type()}运动 - 速度-时间曲线', fontsize=14, fontweight='bold')
    ax2.grid(True, linestyle='--', alpha=0.7)
    ax2.legend(loc='best')

    if time_steps:
        step_velocities = [motion.calculate_velocity(t) for t in time_steps]
        ax2.scatter(time_steps, step_velocities, color='red', s=50, zorder=5, label='计算点')
        for t, v in zip(time_steps, step_velocities):
            ax2.annotate(f'({t:.2f}s, {v:.2f}m/s)', (t, v), textcoords="offset points", xytext=(0, 10), ha='center', fontsize=8, color='darkred')
        ax2.legend(loc='best')

    plt.tight_layout()
    plt.show()


def main():
    print("=" * 80)
    print("综合竖直运动计算程序")
    print("=" * 80)
    print("\n请输入运动参数:")

    try:
        initial_height = float(input("初始高度 (m, 默认为 0): ") or 0.0)
        initial_velocity = float(input("初速度 (m/s, 默认为 0): ") or 0.0)
        gravity = float(input("重力系数 (m/s², 默认为 9.8): ") or 9.8)

        motion = VerticalMotion(initial_height, initial_velocity, gravity)
        total_time = motion.calculate_total_time()

        print(f"\n总运动时间: {total_time:.4f} s")
        print("请输入时间点进行计算（用空格分隔，或输入 'auto' 自动生成时间点）:")
        time_input = input().strip()

        if time_input.lower() == 'auto':
            num_steps = int(input("请输入计算步数 (默认为 10): ") or 10)
            time_steps = [total_time * i / num_steps for i in range(num_steps + 1)]
        else:
            time_steps = [float(t) for t in time_input.split()]
            time_steps.sort()

        print_calculation_steps(motion, time_steps)

        print("\n" + "=" * 80)
        print("正在绘制运动曲线...")
        plot_motion(motion, total_time, time_steps)

    except ValueError as e:
        print(f"输入错误: {e}")
        print("请确保输入的是有效的数值。")
    except Exception as e:
        print(f"发生错误: {e}")


if __name__ == "__main__":
    main()
