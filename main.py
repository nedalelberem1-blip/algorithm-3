"""Order courses by prerequisites (topological sort) and report cycles."""

# course: list of its prerequisites. Edit this to use your own courses.
COURSES = {
    "Programming 1": [],
    "Math 1": [],
    "Programming 2": ["Programming 1"],
    "Data Structures": ["Programming 2"],
    "Algorithms": ["Data Structures", "Math 1"],
    "Databases": ["Data Structures"],
    "Big Data": ["Databases", "Algorithms"],
}


def plan(courses):
    """Return (order, None), or (None, cycle) if no valid order exists.

    Depth-first search, O(V + E). A course is added after all of its
    prerequisites. Reaching a course already on the current path is a cycle.
    """
    order, done, path = [], set(), []

    def visit(course):
        if course in done:
            return None
        if course in path:
            return path[path.index(course):] + [course]
        path.append(course)
        for prerequisite in courses.get(course, []):
            cycle = visit(prerequisite)
            if cycle:
                return cycle
        path.pop()
        done.add(course)
        order.append(course)
        return None

    for course in courses:
        cycle = visit(course)
        if cycle:
            return None, cycle[::-1]  # show as: take this -> before that
    return order, None


def show(courses):
    order, cycle = plan(courses)
    if cycle:
        print("No valid order. Cycle found:")
        print("  " + " -> ".join(cycle))
    else:
        for number, course in enumerate(order, 1):
            print(f"{number}. {course}")


if __name__ == "__main__":
    print("Study order:")
    show(COURSES)
    print("\nExample with a cycle:")
    show({"A": ["C"], "B": ["A"], "C": ["B"]})
