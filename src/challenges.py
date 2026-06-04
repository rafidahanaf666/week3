"""Week 3 — The Royal Rail Ledger: linked-list inspection and repair."""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Node and list classes (do not rename)
# ---------------------------------------------------------------------------

class SLLNode:
    """Node for a singly linked list."""

    def __init__(self, value: int, next: "SLLNode | None" = None) -> None:
        self.value = value
        self.next = next


class SinglyLinkedList:
    """Simple singly linked list with a head reference."""

    def __init__(self) -> None:
        self.head: SLLNode | None = None


class DLLNode:
    """Node for a doubly linked list."""

    def __init__(
        self,
        value: int,
        prev: "DLLNode | None" = None,
        next: "DLLNode | None" = None,
    ) -> None:
        self.value = value
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    """Simple doubly linked list with head and tail references."""

    def __init__(self) -> None:
        self.head: DLLNode | None = None
        self.tail: DLLNode | None = None


# ---------------------------------------------------------------------------
# Task 1 — Build a singly linked list from a Python list
# ---------------------------------------------------------------------------

def build_sll_from_list(values: list[int]) -> SinglyLinkedList:
    """Build and return a SinglyLinkedList from a Python list of integers.

    Args:
        values: A list of integer cargo codes.

    Returns:
        A SinglyLinkedList containing the same values in the same order.
        Returns an empty list when ``values`` is empty.

    Examples:
        >>> sll_to_list(build_sll_from_list([4, 7, 9]))
        [4, 7, 9]
        >>> sll_to_list(build_sll_from_list([]))
        []
    """
    sll = SinglyLinkedList()

    if not values:
        return sll

    sll.head = SLLNode(values[0])
    current = sll.head

    for value in values[1:]:
        current.next = SLLNode(value)
        current = current.next

    return sll


# ---------------------------------------------------------------------------
# Task 2 — Convert a singly linked list back to a Python list
# ---------------------------------------------------------------------------

def sll_to_list(sll: SinglyLinkedList) -> list[int]:
    """Return all values from a SinglyLinkedList as a Python list.

    Args:
        sll: A SinglyLinkedList of integer cargo codes.

    Returns:
        A Python list with the values in head-to-tail order.
        Returns [] for an empty linked list.

    Examples:
        >>> sll_to_list(build_sll_from_list([4, 7, 9]))
        [4, 7, 9]
        >>> sll_to_list(SinglyLinkedList())
        []
    """
    result: list[int] = []
    current = sll.head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result


# ---------------------------------------------------------------------------
# Task 3 — Find the first repeated cargo code
# ---------------------------------------------------------------------------

def find_first_repeat_sll(sll: SinglyLinkedList) -> int | None:
    """Return the first value that appears more than once during traversal.

    Scans from head to tail and returns the first value that has already
    been seen. Does not return the most-common value.

    Args:
        sll: A SinglyLinkedList of integer cargo codes.

    Returns:
        The first repeated integer value, or None if no repeats exist.

    Examples:
        >>> find_first_repeat_sll(build_sll_from_list([3, 5, 7, 5, 9]))
        5
        >>> find_first_repeat_sll(build_sll_from_list([1, 2, 3]))
        None
    """
    seen: set[int] = set()
    current = sll.head

    while current is not None:
        if current.value in seen:
            return current.value
        seen.add(current.value)
        current = current.next

    return None


# ---------------------------------------------------------------------------
# Task 4 — Remove all banned cargo nodes from a doubly linked list
# ---------------------------------------------------------------------------

def remove_all_from_dll(dll: DoublyLinkedList, target: int) -> None:
    """Remove every node whose value equals ``target`` from the DLL.

    Updates dll.head, dll.tail, and all necessary prev/next pointers.
    Mutates the list in place; returns None.

    Args:
        dll: A DoublyLinkedList to repair.
        target: The cargo code to remove.

    Examples:
        After remove_all_from_dll on 4 <-> 2 <-> 2 <-> 5 with target=2:
        the list becomes 4 <-> 5.
    """
    current = dll.head

    while current is not None:
        next_node = current.next  # save before any pointer change

        if current.value == target:
            # Detach from previous neighbour
            if current.prev is not None:
                current.prev.next = current.next
            else:
                # Removing the head
                dll.head = current.next
                if dll.head is not None:
                    dll.head.prev = None

            # Detach from next neighbour
            if current.next is not None:
                current.next.prev = current.prev
            else:
                # Removing the tail
                dll.tail = current.prev
                if dll.tail is not None:
                    dll.tail.next = None

        current = next_node

    # Guard: if head was cleared, tail must also be cleared
    if dll.head is None:
        dll.tail = None


# ---------------------------------------------------------------------------
# Stretch — Palindrome inspection
# ---------------------------------------------------------------------------

def is_train_palindrome(dll: DoublyLinkedList) -> bool:
    """Return True if the DLL reads the same from front to back and back to front.

    Uses two pointers (one from head, one from tail) that walk toward
    each other, comparing values until they meet or cross.

    Args:
        dll: A DoublyLinkedList of integer cargo codes.

    Returns:
        True if palindrome, False otherwise.
        An empty or single-node list is considered a palindrome.

    Examples:
        >>> # 1 <-> 2 <-> 3 <-> 2 <-> 1  →  True
        >>> # 1 <-> 2 <-> 3 <-> 4        →  False
    """
    left = dll.head
    right = dll.tail

    while left is not None and right is not None:
        if left.value != right.value:
            return False

        # Pointers have met (odd length) or crossed (even length)
        if left is right or left.next is right:
            break

        left = left.next
        right = right.prev

    return True
