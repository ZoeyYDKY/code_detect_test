from dataclasses import dataclass


@dataclass
class User:
    name: str
    age: int

    def as_payload(self) -> dict:
        return {"name": self.name, "age": self.age}
