import random

# ---- Datos de entrada: tareas, sus modos y sus precedencias ----
tasks = {
    "task1": {
        "modes": {
            "mode1": {"resources": 1, "duration": 4},
            "mode2": {"resources": 2, "duration": 2},
        },
        "precedences": set(),
    },

    "task2": {
        "modes": {
            "mode1": {"resources": 1, "duration": 6},
            "mode2": {"resources": 2, "duration": 4},
        },
        "precedences": {"task1"},
    },

    "task3": {
        "modes": {
            "mode1": {"resources": 2, "duration": 4},
            "mode2": {"resources": 3, "duration": 3},
        },
        "precedences": {"task1"},
    },

    "task4": {
        "modes": {
            "mode1": {"resources": 1, "duration": 5},
            "mode2": {"resources": 2, "duration": 3},
        },
        "precedences": {"task2"},
    },
}



def generate_schedule(tasks):
    schedule = {}            # tareas ya programadas (con inicio, fin, etc.)
    scheduled = set()        # nombres de las tareas ya programadas

    # 1) Candidatas iniciales: las tareas SIN precedencias
    candidates = []
    for t, info in tasks.items():
        if len(info["precedences"]) == 0:
            candidates.append(t)

    # Versión mejorada:
    # candidates = [t for t, info in tasks.items() if len(info["precedences"]) == 0]

    # 2) Repetimos hasta que no quede ninguna candidata
    while candidates:
        # 2a) Elegimos una candidata AL AZAR
        task_name = random.choice(candidates)
        candidates.remove(task_name)

        # 2b) Elegimos un modo AL AZAR (define duracion y recursos)
        mode_name = random.choice(list(tasks[task_name]["modes"].keys()))
        mode = tasks[task_name]["modes"][mode_name]

        # 2c) Cuando puede empezar: cuando hayan terminado TODAS sus predecesoras
        preds = tasks[task_name]["precedences"]
        start = max((schedule[p]["end"] for p in preds), default=0)
        end = start + mode["duration"]

        # 2d) Guardamos la tarea en el calendario
        schedule[task_name] = {
            "mode": mode_name,
            "start": start,
            "end": end,
            "resources": mode["resources"],
        }
        scheduled.add(task_name)

        # 2e) Nuevas candidatas: tareas cuyas predecesoras YA esten todas programadas
        for t, info in tasks.items():
            if t not in scheduled and t not in candidates:
                if info["precedences"].issubset(scheduled):
                    candidates.append(t)

    return schedule

#Recursos usados en cada instante de tiempo (para ver el pico).
def resource_timeline(schedule):
    horizon = max(t["end"] for t in schedule.values())
    timeline = [0] * horizon
    for t in schedule.values():
        for instant in range(t["start"], t["end"]):
            timeline[instant] += t["resources"]
    return timeline


if __name__ == "__main__":
    sched = generate_schedule(tasks)
    for name, info in sched.items():
        print(name, info)
    timeline = resource_timeline(sched)
    print("Recursos por instante:", timeline)
    print("Pico de recursos:", max(timeline))
