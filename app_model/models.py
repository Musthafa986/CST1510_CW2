class User:
    def __init__(self, id, username, password_hash, role="user"):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.role = role

    @classmethod
    def from_row(cls, row):
        return cls(row[0], row[1], row[2], row[3])

    def is_admin(self):
        return self.role == "admin"
