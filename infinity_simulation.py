# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
# pyrefly: ignore [missing-import]
import matplotlib.animation as animation

# ==============================================================================
# НАЛАШТУВАННЯ СИМУЛЯЦІЇ
# ==============================================================================

# Фізичні параметри
X_ATTACKER = 0.0      # Початкова координата нападника / атаки
X_GOJO = 1.0          # Координата Ґоджьо Сатору
V_INITIAL = 3.0       # Початкова швидкість атаки
DT = 0.005            # Крок інтегрування часу

# Параметри метрики Безмежності (Сингулярна модель)
A = 5.0               # Амплітуда Гауссового ядра
SIGMA = 0.15          # Радіус дії техніки
EPSILON = 1e-5        # Параметр регуляризації для запобігання діленню на нуль у точці x=1

# Налаштування анімації
MAX_FRAMES = 500
INTERVAL = 20

# ==============================================================================
# МАТЕМАТИЧНИЙ АПАРАТ (СИНГУЛЯРНА РІМАНИВА МЕТРИКА)
# ==============================================================================

def g_xx(x):
    """
    Метричний тензор g_xx(x) із СИНГУЛЯРНІСТЮ в точці x = 1.0.
    Формула: g_xx(x) = 1 + (A * exp(-d^2/sigma^2)) / ((x - 1)^2 + epsilon)
    Оскільки знаменник прямує до 0 при наближенні до Gojo, g_xx прямує до нескінченності.
    Це створює нескінченну фізичну відстань до Gojo.
    """
    dist_sq = (x - X_GOJO) ** 2
    # Додаємо epsilon, щоб уникнути ділення на 0 при побудові статичних графіків
    return 1.0 + (A * np.exp(-dist_sq / (SIGMA ** 2))) / (dist_sq + EPSILON)

def omega(x):
    """Конформний множник Omega(x) = sqrt(g_xx)"""
    return np.sqrt(g_xx(x))

def get_coordinate_velocity(x, mode='normal'):
    """
    Координатна швидкість dx/dt.
    У нормальному режимі вона ділиться на конформний множник Omega(x).
    Оскільки Omega(x) -> inf при x -> 1, координатна швидкість прямує до 0,
    і куля НІКОЛИ не досягає x = 1.
    """
    if mode == 'slash':
        return np.ones_like(x) * V_INITIAL
    return V_INITIAL / omega(x)

# ==============================================================================
# НАЛАШТУВАННЯ ГРАФІКІВ (3 ПІДГРАФІКИ: ЗАГАЛЬНИЙ, ЗБІЛЬШЕНИЙ ТА ШВИДКІСТЬ)
# ==============================================================================

plt.rcParams['text.color'] = '#E2E8F0'
plt.rcParams['axes.labelcolor'] = '#94A3B8'
plt.rcParams['xtick.color'] = '#64748B'
plt.rcParams['ytick.color'] = '#64748B'
plt.rcParams['grid.color'] = '#1E293B'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.linewidth'] = 0.5

# Створюємо 3 підграфіки: загальний вигляд, мікро-вигляд біля Gojo та графік швидкості
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 10), facecolor='#0B0F19')
fig.suptitle("СИМУЛЯЦІЯ АБСОЛЮТНОЇ БЕЗМЕЖНОСТІ ҐОДЖЬО САТОРУ\n"
             "Математична модель із просторовою сингулярністю ($g_{xx} \\to \\infty$)", 
             fontsize=13, fontweight='bold', color='#F8FAFC', y=0.97)

# Розрахунок статичних кривих
x_vals = np.linspace(-0.1, 1.2, 800)
omega_vals = omega(x_vals)
v_normal_vals = get_coordinate_velocity(x_vals, mode='normal')
v_slash_vals = get_coordinate_velocity(x_vals, mode='slash')

# Нормована інтенсивність поля для візуалізації аури
aura_intensity = (omega_vals - 1.0) / (np.max(omega_vals) - 1.0)

# --- 1. ВЕРХНІЙ ГРАФІК: Загальний вигляд 1D простору ---
ax1.set_facecolor('#111827')
ax1.set_xlim(-0.05, 1.15)
ax1.set_ylim(-0.2, 1.4)
ax1.grid(True)
ax1.set_title("Загальний вигляд 1D простору та Аура", fontsize=10, fontweight='semibold', color='#38BDF8')

# Аура Безмежності (Звичайна та Розірвана для Світового Розсікача)
# Обчислюємо форму аури заздалегідь для уникнення важких розрахунків у кожному кадрі
broken_intensity = aura_intensity.copy()
cut_idx = np.argmin(np.abs(x_vals - 0.6))
broken_intensity[cut_idx-30 : cut_idx+30] = 0.0

aura_normal = ax1.fill_between(x_vals, 0, aura_intensity, color='#8B5CF6', alpha=0.2, label='Поле Безмежності (Аура)')
aura_severed = ax1.fill_between(x_vals, 0, broken_intensity, color='#8B5CF6', alpha=0.12, visible=False)
aura_line, = ax1.plot(x_vals, aura_intensity, color='#A78BFA', linestyle=':', linewidth=1.5)

# Нападник та Gojo
ax1.scatter(X_ATTACKER, 0.5, color='#EF4444', s=100, zorder=5, edgecolors='white', label='Нападник (x = 0)')
gojo_scatter = ax1.scatter(X_GOJO, 0.5, color='#3B82F6', s=140, zorder=5, edgecolors='#60A5FA', linewidth=1.5, label='Ґоджьо (x = 1)')

# Куля
bullet_dot_g, = ax1.plot([], [], 'o', color='#10B981', markersize=9, markeredgecolor='white', zorder=6, label='Атака')
bullet_trail_g, = ax1.plot([], [], color='#34D399', alpha=0.4, linewidth=2.5, zorder=5)

ax1.legend(loc='upper left', facecolor='#1F2937', edgecolor='#374151', fontsize=8)
ax1.set_yticks([])

# --- 2. СЕРЕДНІЙ ГРАФІК: Мікро-вигляд біля кордону (Збільшення) ---
ax2.set_facecolor('#0F172A')
ax2.set_xlim(-0.05, 1.05)  # Початковий широкий діапазон, що масштабується
ax2.set_ylim(-0.2, 1.2)
ax2.grid(True)
ax2.set_title("Динамічне масштабування межі Безмежності (Камера наближення)", fontsize=10, fontweight='semibold', color='#38BDF8')

# Вертикальна лінія фізичного кордону Ґоджьо
ax2.axvline(X_GOJO, color='#3B82F6', linestyle='-', linewidth=2.5, label='Тіло Ґоджьо (x = 1.0)')
ax2.axvspan(X_GOJO, 1.005, color='#3B82F6', alpha=0.15, label='Захищена зона')

# Куля на мікро-графіку
bullet_dot_m, = ax2.plot([], [], 'o', color='#10B981', markersize=12, markeredgecolor='white', zorder=6)
bullet_trail_m, = ax2.plot([], [], color='#34D399', alpha=0.4, linewidth=4, zorder=5)

# Ефект розрізу простору
space_cut_line = ax2.axvline(x=-1.0, color='#F43F5E', linestyle='-', linewidth=2.5, alpha=0, zorder=4)

ax2.legend(loc='upper left', facecolor='#1F2937', edgecolor='#374151', fontsize=8)
ax2.set_yticks([])
ax2.set_xlabel("Точна координата (x)", fontsize=9)

# --- 3. НИЖНІЙ ГРАФІК: Координатна швидкість ---
ax3.set_facecolor('#111827')
ax3.set_xlim(-0.05, 1.15)
ax3.set_ylim(-0.2, V_INITIAL + 0.5)
ax3.grid(True)
ax3.set_title("Координатна швидкість атаки $v(x) = dx/dt$ (Згасає до 0)", fontsize=10, fontweight='semibold', color='#38BDF8')

# Теоретичні криві
v_curve_normal, = ax3.plot(x_vals, v_normal_vals, color='#A78BFA', linewidth=2, label='Звичайна атака ($v \\to 0$)')
v_curve_slash, = ax3.plot(x_vals, v_slash_vals, color='#F43F5E', linewidth=2, linestyle='--', alpha=0.1, label='Світовий Розсікач ($v = const$)')
ax3.axhline(0, color='#EF4444', linestyle=':', linewidth=1, alpha=0.5)

# Рухома точка швидкості
velocity_dot, = ax3.plot([], [], 'o', color='#10B981', markersize=8, markeredgecolor='white', zorder=6)
velocity_trail, = ax3.plot([], [], color='#34D399', alpha=0.3, linewidth=2)

ax3.legend(loc='upper right', facecolor='#1F2937', edgecolor='#374151', fontsize=8)
ax3.set_xlabel("Просторова координата (x)", fontsize=9)
ax3.set_ylabel("Швидкість", fontsize=9)

# Текстова панель телеметрії
stats_text = fig.text(0.15, 0.015, '', fontsize=9, fontfamily='monospace', 
                      color='#F1F5F9', bbox=dict(facecolor='#1E293B', alpha=0.8, edgecolor='#334155', boxstyle='round,pad=0.5'))

# ==============================================================================
# ЛОГІКА ДИНАМІЧНОЇ АНІМАЦІЇ (З СИНГУЛЯРНІСТЮ)
# ==============================================================================

state = {
    'x': X_ATTACKER,
    't': 0.0,
    'x_history': [],
    'v_history': [],
    'mode': 'normal',
    'flash_frame': 0,
    'pause_counter': 0
}

def init():
    state['x'] = X_ATTACKER
    state['t'] = 0.0
    state['x_history'] = [X_ATTACKER]
    state['v_history'] = [get_coordinate_velocity(X_ATTACKER, state['mode'])]
    state['flash_frame'] = 0
    state['pause_counter'] = 0
    
    bullet_dot_g.set_data([], [])
    bullet_trail_g.set_data([], [])
    bullet_dot_m.set_data([], [])
    bullet_trail_m.set_data([], [])
    velocity_dot.set_data([], [])
    velocity_trail.set_data([], [])
    space_cut_line.set_xdata([-1.0])
    space_cut_line.set_alpha(0)
    
    # Скидаємо зум середнього графіка до початкового стану
    ax2.set_xlim(-0.05, 1.05)
    
    gojo_scatter.set_color('#3B82F6')
    gojo_scatter.set_edgecolor('#60A5FA')
    
    if state['mode'] == 'normal':
        v_curve_normal.set_alpha(1.0)
        v_curve_slash.set_alpha(0.1)
        # Встановлюємо видимість звичайної аури
        aura_normal.set_visible(True)
        aura_severed.set_visible(False)
        aura_line.set_ydata(aura_intensity)
        # Зелений колір для звичайної атаки
        bullet_dot_g.set_color('#10B981')
        bullet_trail_g.set_color('#34D399')
        bullet_dot_m.set_color('#10B981')
        bullet_trail_m.set_color('#34D399')
        velocity_dot.set_color('#10B981')
    else:
        v_curve_normal.set_alpha(0.1)
        v_curve_slash.set_alpha(1.0)
        # Встановлюємо видимість розірваної аури
        aura_normal.set_visible(False)
        aura_severed.set_visible(True)
        aura_line.set_ydata(broken_intensity)
        # Червоний колір для Світового Розсікача
        bullet_dot_g.set_color('#F43F5E')
        bullet_trail_g.set_color('#FB7185')
        bullet_dot_m.set_color('#F43F5E')
        bullet_trail_m.set_color('#FB7185')
        velocity_dot.set_color('#F43F5E')
        
    stats_text.set_text('')
    return bullet_dot_g, bullet_trail_g, bullet_dot_m, bullet_trail_m, velocity_dot, velocity_trail, stats_text

def update(frame):
    x = state['x']
    t = state['t']
    mode = state['mode']
    
    # Робота ефекту спалаху при ураженні Ґоджьо (лише в режимі розсікача)
    if state['flash_frame'] > 0:
        state['flash_frame'] += 1
        if state['flash_frame'] % 2 == 0:
            gojo_scatter.set_color('#EF4444')
            gojo_scatter.set_edgecolor('#FFFFFF')
        else:
            gojo_scatter.set_color('#F43F5E')
            gojo_scatter.set_edgecolor('#FDA4AF')
            
        if state['flash_frame'] > 30:
            state['flash_frame'] = 0
            state['mode'] = 'normal'
            init()
        return bullet_dot_g, bullet_trail_g, bullet_dot_m, bullet_trail_m, velocity_dot, velocity_trail, stats_text, gojo_scatter

    # Обчислення швидкості
    v = get_coordinate_velocity(x, mode)
    dx = v * DT
    x_new = x + dx
    
    # Умова влучання для розсікача
    if mode == 'slash' and x_new >= X_GOJO:
        x_new = X_GOJO
        v = 0.0
        state['flash_frame'] = 1
        bullet_dot_g.set_data([X_GOJO], [0.5])
        bullet_dot_m.set_data([X_GOJO], [0.5])
        stats_text.set_text(
            "РЕЖИМ АТАКИ   : СВІТОВИЙ РОЗСІКАЧ (БЕЗМЕЖНІСТЬ ОБІЙДЕНО)\n"
            "ЧАС СИМУЛЯЦІЇ : ВЛУЧАННЯ!\n"
            "КООРДИНАТА x  : 1.000000\n"
            "СТАТУС        : ПРОСТІР РОЗІРВАНО СВІТОВИМ РОЗСІКАЧЕМ!"
        )
        return bullet_dot_g, bullet_trail_g, bullet_dot_m, bullet_trail_m, velocity_dot, velocity_trail, stats_text, gojo_scatter

    # Оновлення стану
    state['x'] = x_new
    state['t'] = t + DT
    state['x_history'].append(x_new)
    state['v_history'].append(v)
    
    max_trail_len = 50
    trail_x = state['x_history'][-max_trail_len:]
    
    # 1. Оновлення загального графіка
    bullet_dot_g.set_data([x_new], [0.5])
    bullet_trail_g.set_data(trail_x, [0.5] * len(trail_x))
    
    # 2. Оновлення мікро-графіка з ефектом динамічного наближення камери
    zoom_left = x_new * 0.96
    ax2.set_xlim(zoom_left, 1.005)
    bullet_dot_m.set_data([x_new], [0.5])
    bullet_trail_m.set_data(trail_x, [0.5] * len(trail_x))
    
    # 3. Оновлення графіка швидкості
    velocity_dot.set_data([x_new], [v])
    velocity_trail.set_data(trail_x, state['v_history'][-max_trail_len:])
    
    distance_to_gojo = X_GOJO - x_new
    
    # Візуалізація розрізу простору
    if mode == 'slash':
        space_cut_line.set_xdata([0.6])
        space_cut_line.set_alpha(0.8)
        
        # Просто перемикаємо видимість заздалегідь створених колекцій
        aura_normal.set_visible(False)
        aura_severed.set_visible(True)
        aura_line.set_ydata(broken_intensity)
    else:
        # У звичайному режимі аура ціла
        aura_normal.set_visible(True)
        aura_severed.set_visible(False)
        aura_line.set_ydata(aura_intensity)
        space_cut_line.set_alpha(0)

    # Виведення телеметрії
    mode_title = "ЗВИЧАЙНА АТАКА (КУЛЯ)" if mode == 'normal' else "СВІТОВИЙ РОЗСІКАЧ (SUKUNA'S SLASH)"
    telemetry = (
        f"РЕЖИМ АТАКИ   : {mode_title}\n"
        f"ЧАС СИМУЛЯЦІЇ : {state['t']:6.3f} сек\n"
        f"КООРДИНАТА x  : {x_new:8.7f}\n"
        f"КОНФОРМНИЙ МН.: {omega(x_new):11.3f} (Розтяг лінійки)\n"
        f"ШВИДКІСТЬ v(x): {v:8.7f} од/с\n"
        f"ВІДСТАНЬ ДО x1: {distance_to_gojo:8.7f}"
    )
    
    # У звичайному режимі швидкість падає експоненціально, куля візуально зупиняється на мікро-графіку
    if mode == 'normal' and distance_to_gojo < 1e-3:
        telemetry += "\nСТАТУС        : ЗАБЛОКОВАНО БЕЗМЕЖНІСТЮ (Швидкість -> 0)"
    else:
        telemetry += "\nСТАТУС        : Атака наближається..."
        
    stats_text.set_text(telemetry)
    
    # Умова перемикання для нормального режиму: коли швидкість стає практично нульовою
    # При сингулярній моделі координата x "застигає" і швидкість падає нижче 0.005
    if mode == 'normal' and (v < 0.005 or frame == MAX_FRAMES - 1):
        state['pause_counter'] += 1
        if state['pause_counter'] > 60:  # Робимо паузу, щоб показати застигання
            state['mode'] = 'slash'
            init()
            
    return bullet_dot_g, bullet_trail_g, bullet_dot_m, bullet_trail_m, velocity_dot, velocity_trail, stats_text

# Створення анімації
ani = animation.FuncAnimation(
    fig, update, init_func=init, frames=MAX_FRAMES,
    interval=INTERVAL, blit=False, cache_frame_data=False
)

plt.tight_layout(rect=[0, 0.04, 1, 0.95])
plt.show()
