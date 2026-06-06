https://orcid.org/my-orcid?orcid=0009-0004-1872-1153
https://doi.org/10.5281/zenodo.20567636
--------------
# Drone War Distributed GRA / Распределённая дроновая война на основе GRA в тестовых исследовательских целях созданная 

[English](#english) | [Русский](#русский)

---

<a name="english"></a>
## English

### Overview
This repository implements a decentralized architecture for drone assembly, logistics, and swarm control based on **Geometric Recursive Analytics (GRA)** and the concept of **"nullification" (пеногашение)**. The system is designed to win a drone war by avoiding centralized stockpiles, distributing assembly to remote operators (apartments), and coordinating FPV drone operators via an AI that minimizes hierarchical **"foam" (Φ)** – instability, noise, and contradictions.

Key repositories this work builds upon:
- [GRA Repos Systematizer](https://github.com/qqewq/gra-repos-systematizer)
- [GRA Multiverse Final](https://github.com/qqewq/GRA-Multiverse-Final)
- [ALL-IN-BIT: The Foamless Landscape](https://github.com/qqewq/ALL-IN-BIT-The-Foamless-Landscape-of-Optimal-Rank-N)
- [Hierarchical Stability Rank-N](https://github.com/qqewq/Hierarchical-Stability-Rank-N)
- [GRA Hierarchical Stability](https://github.com/qqewq/GRA-Hierarchical-Stability)
- [Love Swarm Nullification Enhanced](https://github.com/qqewq/Love-Swarm-Nullification-Enhanced-)
- [GRA Love-Oriented Nullification](https://github.com/qqewq/GRA-Love-Oriented-Nullification)
- [GRA Swarm Subject](https://github.com/qqewq/GRA-Swarm-Subject)

### Mathematical Foundation

Let **Φ(x)** be the **foam** (local instability) at point x. The goal is to achieve **Φ → 0** across all hierarchical levels **L₀ (assemblers)**, **L₁ (logistics)**, **L₂ (drone operators)**, **L₃ (AI coordinator)**.

**Hierarchical stability condition:**

\[
\frac{d\Phi}{dh} = 0, \quad \frac{d^2\Phi}{dh^2} > 0
\]

where \(h\) is the hierarchical level index.

**Optimal rank N** (from ALL-IN-BIT): the system finds the minimal dimension N such that all relevant dynamics are captured and foam is below a threshold ε.

**Swarm Subject Theorem** (from GRA Swarm Subject): If at least one agent in a connected swarm has zero internal foam (a **subject**), then the whole swarm can reach global minimum foam, becoming a single distributed subject.

### Architecture Summary (Mermaid)

```mermaid
flowchart TD
    A[L₃: AI Coordinator<br>Global nullification strategy]
    B[L₂: Drone Operators<br>FPV control from apartments]
    C[L₁: Logistics<br>Component routing & balancing]
    D[L₀: Assemblers<br>Drone assembly from parts]

    A --> B & C & D
    A -- "Ψ(l+1) = N^(l)(Ψ(l))" --> A
    B -- "Leader = argmax S_i" --> B
    C -- "Φ_logistics = Σ φ(node)" --> C
    D -- "Local foam φ_local" --> D
```

### Quick Start
```bash
git clone https://github.com/yourname/drone-war-distributed-gra.git
cd drone-war-distributed-gra
docker-compose up --build
python -m pytest tests/
```

### Files
- docs/architecture.md – detailed formulas and schemas
- docs/protocols.md – level‑by‑level operational protocols
- src/gra_core.py – foam calculation, hierarchical stability, nullification operators
- src/logistics.py – distributed logistics algorithms
- src/swarm_control.py – LLM‑based swarm control with subject selection
- tests/ – unit tests for all core functions

### License
MIT

<a name="русский"></a>
## Русский

### Обзор
Этот репозиторий реализует децентрализованную архитектуру сборки дронов, логистики и управления роем на основе геометрического рекурсивного анализа (GRA) и концепции обнуления (пеногашения). Система спроектирована для победы в дроновой войне: отсутствие центральных складов, распределённая сборка (по квартирам) и координация FPV-дроноводов через ИИ, минимизирующий иерархическую «пену» (Φ) — нестабильность, шум и противоречия.

### Математическая основа
Φ(x) — мера пены (локальной нестабильности) в точке x. Цель: добиться Φ → 0 на всех иерархических уровнях L₀ (сборщики), L₁ (логисты), L₂ (дроноводы), L₃ (ИИ-координатор).

Условие иерархической стабильности:

\[
\frac{d\Phi}{dh} = 0, \quad \frac{d^2\Phi}{dh^2} > 0
\]

где \(h\) — индекс уровня иерархии.

Оптимальный ранг N (из ALL-IN-BIT): система находит минимальную размерность N, при которой вся динамика описывается, а пена ниже порога ε.

Теорема субъектности роя (из GRA Swarm Subject): если в связанном рое есть хотя бы один агент с нулевой внутренней пеной (субъект), то весь рой может достичь глобального минимума пены, став единым распределённым субъектом.

### Краткая схема (Mermaid)

```mermaid
flowchart TD
    A[L₃: AI Coordinator<br>Глобальная стратегия обнуления]
    B[L₂: Дроноводы<br>FPV-управление из квартир]
    C[L₁: Логисты<br>Маршрутизация и балансировка]
    D[L₀: Сборщики<br>Сборка дронов из компонентов]

    A --> B & C & D
    A -- "Ψ(l+1) = N^(l)(Ψ(l))" --> A
    B -- "Лидер = argmax S_i" --> B
    C -- "Φ_logistics = Σ φ(узел)" --> C
    D -- "Локальная пена φ_local" --> D
```

### Быстрый старт
```bash
git clone https://github.com/yourname/drone-war-distributed-gra.git
cd drone-war-distributed-gra
docker-compose up --build
python -m pytest tests/
```

### Файлы
- docs/architecture.md – детальные формулы и схемы
- docs/protocols.md – поуровневые протоколы работы
- src/gra_core.py – вычисление пены, иерархическая стабильность, операторы обнуления
- src/logistics.py – алгоритмы распределённой логистики
- src/swarm_control.py – управление роем через LLM и выбор субъекта
- tests/ – модульные тесты для всех основных функций

### Лицензия
MIT
