# Operational Protocols / Протоколы работы

[English](#english-prot) | [Русский](#russian-prot)

<a name="english-prot"></a>
## English

### L₀ – Assembler Protocol
- **Input**: Request for drone type X, quantity q.
- **Local stock**: components C1..Cm.
- **Missing components** → request from L₁ with `priority = f(Φ_local, urgency)`.
- **Assembly** occurs in batch size `b = min(q, N_opt)` where N_opt is the optimal rank from ALL-IN-BIT.
- After assembly, drone is tested (short flight simulation). If foam φ_test < θ, drone passed to L₂ via secure channel.

### L₁ – Logistics Protocol
- Maintains a **distributed hash table** of component inventories across L₀ nodes.
- Runs **just‑in‑time routing** using a modified ant colony optimization with foam penalty:
  \[
  P_{ij} = \frac{(\tau_{ij})^\beta \cdot (1/\Phi_{ij})^\gamma}{\sum_{k} (\tau_{ik})^\beta \cdot (1/\Phi_{ik})^\gamma}
  \]
- Periodically reports aggregated foam `Φ_log = average(Φ(node))` to L₃.

### L₂ – Drone Operator Protocol
- Each operator has a **subjectivity score S_i** (updated every 10 seconds).
- When a mission is assigned, the operator with highest S_i becomes **tactical leader** for that swarm.
- Control commands are fused via **weighted consensus**:
  \[
  u_{\text{swarm}} = \frac{\sum_i S_i \cdot u_i}{\sum_i S_i}
  \]
- Operators report **control foam** = variance of their predictions vs actual drone telemetry.

### L₃ – AI Coordinator Protocol
- Implements **multiverse nullification**:
  1. Generate M candidate world models (strategies for logistics, assembly, attack).
  2. Compute total foam for each candidate using `Φ_total = Σ Φ(level)`.
  3. Select candidate with minimum Φ_total.
  4. Apply nullification operator `N(·)` to reduce foam further.
- Uses a lightweight LLM (e.g., Phi-3 mini) to interpret high‑level goals and break them into tasks.

<a name="russian-prot"></a>
## Русский

### L₀ – Протокол сборщика
- **Вход**: запрос на дрон типа X, количество q.
- **Локальный запас**: компоненты C1..Cm.
- **Недостающие компоненты** → запрос к L₁ с `priority = f(Φ_local, срочность)`.
- **Сборка** выполняется партиями размера `b = min(q, N_opt)`, где N_opt — оптимальный ранг из ALL-IN-BIT.
- После сборки дрон тестируется (короткая симуляция полёта). Если пена φ_test < θ, дрон передаётся L₂ через защищённый канал.

### L₁ – Протокол логиста
- Поддерживает **распределённую хеш‑таблицу** запасов компонентов по узлам L₀.
- Реализует **маршрутизацию just‑in‑time** с помощью модифицированной колонии муравьёв со штрафом за пену:
  \[
  P_{ij} = \frac{(\tau_{ij})^\beta \cdot (1/\Phi_{ij})^\gamma}{\sum_{k} (\tau_{ik})^\beta \cdot (1/\Phi_{ik})^\gamma}
  \]
- Периодически сообщает агрегированную пену `Φ_log = среднее(Φ(узел))` в L₃.

### L₂ – Протокол дроновода
- Каждый оператор имеет **оценку субъектности S_i** (обновляется каждые 10 секунд).
- При назначении миссии оператор с наивысшим S_i становится **тактическим лидером** этого роя.
- Команды управления объединяются через **взвешенный консенсус**:
  \[
  u_{\text{роя}} = \frac{\sum_i S_i \cdot u_i}{\sum_i S_i}
  \]
- Операторы сообщают **пену управления** = дисперсия их предсказаний и реальной телеметрии дрона.

### L₃ – Протокол ИИ-координатора
- Реализует **мультивселенное обнуление**:
  1. Генерирует M моделей мира (стратегии логистики, сборки, атаки).
  2. Вычисляет суммарную пену для каждой модели: `Φ_total = Σ Φ(уровень)`.
  3. Выбирает модель с минимальной Φ_total.
  4. Применяет оператор обнуления `N(·)` для дальнейшего снижения пены.
- Использует легковесную LLM (например, Phi‑3 mini) для интерпретации высокоуровневых целей и разбиения их на задачи.
