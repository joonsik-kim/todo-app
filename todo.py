# Todo App - Simple Todo List
todos = []

def add_todo(task):
    """할일 추가"""
    todos.append({"task": task, "done": False})
    print(f"✅ '{task}' 추가됨!")

def show_todos():
    """할일 목록 보기"""
    if not todos:
        print("할일이 없습니다.")
        return
    
    print("\n📝 할일 목록:")
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo["done"] else " "
        print(f"{i}. [{status}] {todo['task']}")

# 테스트
if __name__ == "__main__":
    add_todo("Git 배우기")
    add_todo("프로젝트 시작하기")
    show_todos()