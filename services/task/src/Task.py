class Task:
    id: int
    title: str
    description: str
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.id = id(self)  # Simple unique ID assignment for illustration