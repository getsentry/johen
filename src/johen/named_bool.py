import dataclasses
from typing import overload


@dataclasses.dataclass
class NamedBool:
    message: str
    result: bool

    def __bool__(self):
        return self.result

    def __str__(self):
        return self.message

    @overload
    def __and__(self, other: "NamedBool") -> "NamedBool": ...

    @overload
    def __and__[T](self, other: T) -> bool | T: ...

    def __and__[T](self, other: "NamedBool | T") -> "NamedBool | bool | T":
        if not isinstance(other, NamedBool):
            return bool(self) and other
        return NamedBool(f"{self} and {other.message}", self.result and other.result)

    @overload
    def __or__(self, other: "NamedBool") -> "NamedBool": ...

    @overload
    def __or__[T](self, other: T) -> bool | T: ...

    def __or__[T](self, other: "NamedBool | T") -> "NamedBool | bool | T":
        if not isinstance(other, NamedBool):
            return bool(self) or other
        return NamedBool(f"{self} or {other.message}", self.result or other.result)

    def __neg__(self) -> "NamedBool":
        return NamedBool(f"not {self.message}", not self.result)

    def no(self) -> "NamedBool":
        return NamedBool(f"not {self.message}", not self.result)

    __repr__ = __str__
