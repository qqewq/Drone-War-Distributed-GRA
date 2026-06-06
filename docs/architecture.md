# Architecture / Архитектура

[English](#english-arch) | [Русский](#russian-arch)

<a name="english-arch"></a>
## English

### 1. Hierarchical Levels

| Level | Role | Foam variable | Nullification operator |
|-------|------|---------------|------------------------|
| L₃ | AI Coordinator | Φ_global | Meta‑nullification across multiverse |
| L₂ | Drone operators | Φ_control | Subject selection (argmax S_i) |
| L₁ | Logistics | Φ_log | Load balancing, just‑in‑time routing |
| L₀ | Assemblers | Φ_assembly | Local JIT component requests |

### 2. Core Mathematical Definitions

**Foam Φ at a node** is defined as:

\[
\Phi(x) = \sum_{k=1}^{K} \alpha_k \cdot \sigma_k(x)
\]

where σ_k are local variance metrics (supply delay, communication jitter, assembly error rate) and α_k are weights.

**Hierarchical foam gradient**:

\[
\frac{d\Phi}{dh} = \lim_{\Delta h \to 0} \frac{\Phi(h+\Delta h) - \Phi(h)}{\Delta h}
\]

Stability requires \(d\Phi/dh = 0\) and \(d^2\Phi/dh^2 > 0\).

**Optimal rank N** (from ALL-IN-BIT): For each hierarchy level, we search for minimal N such that:

\[
\| \Psi^{(N+1)} - \Psi^{(N)} \| < \varepsilon
\]

where Ψ(N) is the system state projected onto N principal dimensions.

**Swarm Subject Index** for operator i:

\[
S_i = \exp\left( -\frac{\Phi_{\text{internal},i}}{T} \right) \cdot \left(1 - \frac{\|M_i - M_{\text{cons}}\|}{\max_j \|M_j - M_{\text{cons}}\|}\right)
\]

Leader = argmax_i S_i

### 3. Operational Flow (Mermaid sequence)

```mermaid
sequenceDiagram
    participant A as L₃ AI
    participant L1 as L₁ Logistics
    participant L0 as L₀ Assembler
    participant L2 as L₂ Operator
    participant Drone

    A->>L1: Global demand forecast
    L1->>L0: Component request (optimal batch)
    L0->>L1: Ack + local foam φ
    L1->>A: Aggregate foam report
    A->>L2: Attack order (target coordinates)
    L2->>Drone: Low‑level control commands
    Drone-->>L2: Telemetry
    L2-->>A: Tactical foam
    A-->>L2: Adjust nullification parameters
```

<a name="russian-arch"></a>
## Русский

### 1. Иерархические уровни

| Уровень | Роль | Переменная пены | Оператор обнуления |
|---------|------|-----------------|-------------------|
| L₃ | ИИ-координатор | Φ_global | Мета-обнуление через мультивселенную |
| L₂ | Дроноводы | Φ_control | Выбор субъекта (argmax S_i) |
| L₁ | Логисты | Φ_log | Балансировка нагрузки, маршрутизация just‑in‑time |
| L₀ | Сборщики | Φ_assembly | Локальный JIT-запрос компонентов |

### 2. Основные математические определения

Пена Φ в узле:

\[
\Phi(x) = \sum_{k=1}^{K} \alpha_k \cdot \sigma_k(x)
\]

где σ_k — метрики локальной вариации (задержка поставки, джиттер связи, частота ошибок сборки), α_k — веса.

Градиент пены по иерархии:

\[
\frac{d\Phi}{dh} = \lim_{\Delta h \to 0} \frac{\Phi(h+\Delta h) - \Phi(h)}{\Delta h}
\]

Стабильность требует \(d\Phi/dh = 0\) и \(d^2\Phi/dh^2 > 0\).

Оптимальный ранг N (из ALL-IN-BIT): Для каждого уровня иерархии ищем минимальное N, такое что:

\[
\| \Psi^{(N+1)} - \Psi^{(N)} \| < \varepsilon
\]

Ψ(N) — состояние системы, спроецированное на N главных размерностей.

Индекс субъектности роя для оператора i:

\[
S_i = \exp\left( -\frac{\Phi_{\text{internal},i}}{T} \right) \cdot \left(1 - \frac{\|M_i - M_{\text{cons}}\|}{\max_j \|M_j - M_{\text{cons}}\|}\right)
\]

Лидер = argmax_i S_i

### 3. Схема работы (Mermaid sequence)

```mermaid
sequenceDiagram
    participant A as L₃ ИИ
    participant L1 as L₁ Логисты
    participant L0 as L₀ Сборщик
    participant L2 as L₂ Оператор
    participant Drone as Дрон

    A->>L1: Прогноз глобального спроса
    L1->>L0: Запрос компонентов (оптимальная партия)
    L0->>L1: Подтверждение + локальная пена φ
    L1->>A: Агрегированный отчёт о пене
    A->>L2: Приказ на атаку (координаты цели)
    L2->>Drone: Команды низкоуровневого управления
    Drone-->>L2: Телеметрия
    L2-->>A: Тактическая пена
    A-->>L2: Корректировка параметров обнуления
```
