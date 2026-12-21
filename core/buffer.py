from typing import Generic, TypeVar

T = TypeVar('T')


class QueueBuffer(Generic[T]):
    def __init__(self) -> None:
        self._storage: list[T] = []

    def push(self, data: T) -> None:
        self._storage.append(data)

    def pop(self) -> T:
        if not self._storage:
            raise IndexError("No Value to pop [Buffer empty]")
        return self._storage.pop(0)

    def peek(self) -> T:
        if not self._storage:
            raise IndexError("not Value to peek [Buffer empty]")
        return self._storage[0]

    def __len__(self) -> int:
        return len(self._storage)

    def __add__(self, other: "QueueBuffer[T]") -> "QueueBuffer[T]":
        if not isinstance(other, QueueBuffer):
            return NotImplemented
        new_buffer: QueueBuffer[T] = QueueBuffer[T]()
        new_buffer._storage = [*self._storage, *other._storage]
        return new_buffer

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QueueBuffer):
            return NotImplemented
        return self._storage == other._storage


def testing_queue_buffer(instance: QueueBuffer[int]) -> None:
    print("--- Empty buffer checks ---")
    try:
        print(instance.peek())
    except IndexError as e:
        print(f"peek error: {e}")

    try:
        print(instance.pop())
    except IndexError as e:
        print(f"pop error: {e}")

    print("\n--- Push, peek, and FIFO pop ---")
    instance.push(10)
    instance.push(20)
    print(f"len after pushes: {len(instance)}")
    print(f"peek: {instance.peek()} (len still {len(instance)})")
    print(f"pop 1: {instance.pop()}, pop 2: {instance.pop()}")
    print(f"len after draining: {len(instance)}")

    print("\n--- Second generic type (3D coord tuple) ---")
    coord_buf: QueueBuffer[tuple[float, float, float]] = QueueBuffer()
    coord_buf.push((1.0, 2.5, 3.0))
    print(f"coord peek: {coord_buf.peek()}, pop: {coord_buf.pop()}")

    print("\n--- __add__ non-mutation & TypeError ---")
    left: QueueBuffer[int] = QueueBuffer()
    right: QueueBuffer[int] = QueueBuffer()
    for val in [100, 200]:
        left.push(val)
    for val in [300, 400]:
        right.push(val)
    combined: QueueBuffer[int] = left + right
    drained: list[int] = [combined.pop() for _ in range(len(combined))]
    print(f"combined drained: {drained}")
    print(f"left len: {len(left)}, peek: {left.peek()}")
    print(f"right len: {len(right)}, peek: {right.peek()}")
    try:
        print(left + 42)  # type: ignore[operator]
    except TypeError as e:
        print(f"left + 42 TypeError: {e}")

    print("\n--- __eq__ checks ---")
    same_buf: QueueBuffer[int] = QueueBuffer()
    diff_buf: QueueBuffer[int] = QueueBuffer()
    for val in [100, 200]:
        same_buf.push(val)
    for val in [200, 100]:
        diff_buf.push(val)
    plain_list: object = [100, 200]
    print(f"left == same_buf: {left == same_buf}")
    print(f"left == diff_buf: {left == diff_buf}")
    print(f"left == plain_list: {left == plain_list}")


if __name__ == "__main__":
    buffer: QueueBuffer[int] = QueueBuffer[int]()
    testing_queue_buffer(buffer)
