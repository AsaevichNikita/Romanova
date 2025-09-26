from ortools.sat.python import cp_model

# Таблицы доходов
profit_A = {1: 45, 2: 70, 3: 90, 4: 105, 5: 120}
profit_B = {1: 40, 2: 45, 3: 75, 4: 110, 5: 150}
profit_C = {1: 50, 2: 70, 3: 80, 4: 100, 5: 130}

model = cp_model.CpModel()

# Переменные: количество команд на проекты
xA = model.NewIntVar(1, 5, "xA")
xB = model.NewIntVar(1, 5, "xB")
xC = model.NewIntVar(1, 5, "xC")

# Ограничение: всего 8 команд
model.Add(xA + xB + xC == 8)

# Переменные доходов
pA = model.NewIntVar(0, 200, "pA")
pB = model.NewIntVar(0, 200, "pB")
pC = model.NewIntVar(0, 200, "pC")

# Ограничения через element (табличное соответствие)
model.AddElement(xA - 1, [profit_A[i] for i in range(1, 6)], pA)
model.AddElement(xB - 1, [profit_B[i] for i in range(1, 6)], pB)
model.AddElement(xC - 1, [profit_C[i] for i in range(1, 6)], pC)

# Цель
model.Maximize(pA + pB + pC)

# Решатель
solver = cp_model.CpSolver()
status = solver.Solve(model)

if status == cp_model.OPTIMAL:
    print(f"Лучшее распределение:")
    print(f"  A = {solver.Value(xA)} команды, доход {solver.Value(pA)}")
    print(f"  B = {solver.Value(xB)} команды, доход {solver.Value(pB)}")
    print(f"  C = {solver.Value(xC)} команды, доход {solver.Value(pC)}")
    print(f"Суммарный доход = {solver.ObjectiveValue()}")
else:
    print("Решение не найдено")
