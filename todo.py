""" Todo-modul

todo -> {"done": bool, "task": str, "priority": int}

priority -> 1..5
"""

g_todos:list[dict] = []


def find_todo(task:str) -> bool:
    """returns true if task exist"""
    for todo in g_todos:
        if todo["task"] == task:
            return True

    return False

def create_todo(task:str, priority:int) -> bool:
    if find_todo(task): return False

    new_todo = {"done":False,
                "task":task,
                "priority":priority}

    g_todos.append(new_todo)

    return True

def remove_todo(task:str) -> bool:
    for index, todo in enumerate(g_todos):
        if todo["task"] == task:
            g_todos.pop(index)
            return True    
    
    return False

def serialize_todos(todos:list[dict]) -> str:
    # konstruerar en sträng som representerar en utskrift av en lista med todos
    if not todos: return "No TODOS\n"

    string_todos = "TODOS:\n\n"
    
    for todo in todos:
        string_todos += f"Task: {todo["task"]}\n"
        string_todos += f"Compelete:{"Done" if todo["done"] else "Not done"}\n"
        string_todos += f"Priority: {todo["priority"]}\n\n"

    return string_todos

def print_all_todos() -> str:
    return serialize_todos(g_todos)

def filter_by_done(done:bool) -> str:
    list_done = []

    for todo in g_todos:
        if todo["done"] == done:
            list_done.append(todo)

    return serialize_todos(list_done)


def filter_by_priority(priority:int, above:bool) -> str:
    if above:
        return serialize_todos(filter(lambda t: t["priority"] > priority, g_todos))
    
    else:
        return serialize_todos(filter(lambda t: t["priority"] <= priority, g_todos))

        

def mark_todo_done(task:str) -> bool:
    for todo in g_todos:
        if todo["task"] == task and not todo["done"]:
            todo["done"] == True
            return True

    return False


def seed_todos() -> None:
    global g_todos
    g_todos = [
        {"done": False, "task": "Debugga varför ormen vägrar sluta äta sina egna svansar", "priority": 3},
        {"done": True, "task": "Skriv en funktion som skriver 'Hello, world!' utan att få existentiell kris", "priority": 1},
        {"done": False, "task": "Bygg en AI som vägrar köra om man använder 'from x import *'", "priority": 5},
        {"done": True, "task": "Få studenterna att förstå skillnaden mellan '==' och 'is'", "priority": 4},
        {"done": False, "task": "Träna en modell som känner igen när man glömmer kolon efter en if-sats", "priority": 2},
        {"done": True, "task": "Förklara varför list comprehensions är livets mening", "priority": 1},
        {"done": False, "task": "Skriv en Python-bot som komplimenterar bra kodstil", "priority": 3},
        {"done": True, "task": "Radera alla print-satser innan deadline (haha, nej)", "priority": 2},
        {"done": False, "task": "Optimera en oändlig loop så den går snabbare", "priority": 5},
        {"done": True, "task": "Importera antigravity och känna sig upplyst", "priority": 1},
        {"done": False, "task": "Bygg ett script som letar bortglömda 'TODO:'-kommentarer", "priority": 4},
        {"done": True, "task": "Skapa en decorator som automatiskt kokar kaffe", "priority": 2},
        {"done": False, "task": "Använd regex utan att börja gråta", "priority": 5},
        {"done": True, "task": "Försök förklara GIL för tredje gången idag", "priority": 3},
        {"done": False, "task": "Bygg en chatbot som bara svarar med 'SyntaxError'", "priority": 2},
        {"done": True, "task": "Köra koden med 'python3' istället för 'python' och känna sig modern", "priority": 1},
        {"done": False, "task": "Testa 'import this' och meditera över The Zen of Python", "priority": 1},
        {"done": False, "task": "Skriv en generator som genererar ursäkter för buggar", "priority": 4},
        {"done": True, "task": "Kasta en exception med stil", "priority": 2},
        {"done": False, "task": "Hitta en bugg som försvinner när någon tittar", "priority": 3}
    ]

