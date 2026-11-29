from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    username: str
    password: str

    def __str__(self) -> str:
        return f"{self.username}:{self.password}"

STANDARD_USER = User("standard_user", "secret_sauce")
LOCKED_USER = User("locked_out_user", "secret_sauce")