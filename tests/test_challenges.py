"""Tests for Week 3 — The Royal Rail Ledger."""

from __future__ import annotations

from src.challenges import (
    DoublyLinkedList,
    DLLNode,
    SinglyLinkedList,
    build_sll_from_list,
    find_first_repeat_sll,
    is_train_palindrome,
    remove_all_from_dll,
    sll_to_list,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def make_dll(*values: int) -> DoublyLinkedList:
    """Build a DoublyLinkedList from positional int arguments."""
    dll = DoublyLinkedList()
    for v in values:
        node = DLLNode(v)
        if dll.head is None:
            dll.head = dll.tail = node
        else:
            assert dll.tail is not None
            node.prev = dll.tail
            dll.tail.next = node
            dll.tail = node
    return dll


def dll_to_list(dll: DoublyLinkedList) -> list[int]:
    """Collect DLL values front-to-back."""
    result: list[int] = []
    cur = dll.head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def dll_to_list_reverse(dll: DoublyLinkedList) -> list[int]:
    """Collect DLL values back-to-front (checks tail / prev links)."""
    result: list[int] = []
    cur = dll.tail
    while cur is not None:
        result.append(cur.value)
        cur = cur.prev
    return result


# ---------------------------------------------------------------------------
# Task 1 — build_sll_from_list
# ---------------------------------------------------------------------------

def test_build_sll_empty() -> None:
    sll = build_sll_from_list([])
    assert sll.head is None


def test_build_sll_single() -> None:
    sll = build_sll_from_list([42])
    assert sll.head is not None
    assert sll.head.value == 42
    assert sll.head.next is None


def test_build_sll_multiple() -> None:
    sll = build_sll_from_list([4, 7, 9])
    assert sll_to_list(sll) == [4, 7, 9]


def test_build_sll_preserves_order() -> None:
    values = [1, 2, 3, 4, 5]
    assert sll_to_list(build_sll_from_list(values)) == values


def test_build_sll_with_duplicates() -> None:
    assert sll_to_list(build_sll_from_list([3, 3, 3])) == [3, 3, 3]


# ---------------------------------------------------------------------------
# Task 2 — sll_to_list
# ---------------------------------------------------------------------------

def test_sll_to_list_empty() -> None:
    assert sll_to_list(SinglyLinkedList()) == []


def test_sll_to_list_single() -> None:
    assert sll_to_list(build_sll_from_list([99])) == [99]


def test_sll_to_list_multiple() -> None:
    assert sll_to_list(build_sll_from_list([1, 2, 3])) == [1, 2, 3]


def test_sll_to_list_roundtrip() -> None:
    values = [10, 20, 30, 40]
    assert sll_to_list(build_sll_from_list(values)) == values


# ---------------------------------------------------------------------------
# Task 3 — find_first_repeat_sll
# ---------------------------------------------------------------------------

def test_find_first_repeat_empty() -> None:
    assert find_first_repeat_sll(SinglyLinkedList()) is None


def test_find_first_repeat_no_repeats() -> None:
    assert find_first_repeat_sll(build_sll_from_list([1, 2, 3, 4])) is None


def test_find_first_repeat_basic() -> None:
    assert find_first_repeat_sll(build_sll_from_list([3, 5, 7, 5, 9])) == 5


def test_find_first_repeat_head_repeats() -> None:
    assert find_first_repeat_sll(build_sll_from_list([8, 2, 8, 3])) == 8


def test_find_first_repeat_first_wins() -> None:
    # 1 repeats before 2 does
    assert find_first_repeat_sll(build_sll_from_list([1, 2, 1, 2])) == 1


def test_find_first_repeat_single_node() -> None:
    assert find_first_repeat_sll(build_sll_from_list([7])) is None


def test_find_first_repeat_all_same() -> None:
    assert find_first_repeat_sll(build_sll_from_list([5, 5, 5])) == 5


# ---------------------------------------------------------------------------
# Task 4 — remove_all_from_dll
# ---------------------------------------------------------------------------

def test_remove_from_empty_dll() -> None:
    dll = DoublyLinkedList()
    remove_all_from_dll(dll, 1)
    assert dll.head is None
    assert dll.tail is None


def test_remove_missing_value() -> None:
    dll = make_dll(1, 2, 3)
    remove_all_from_dll(dll, 9)
    assert dll_to_list(dll) == [1, 2, 3]


def test_remove_middle() -> None:
    dll = make_dll(4, 2, 2, 5)
    remove_all_from_dll(dll, 2)
    assert dll_to_list(dll) == [4, 5]
    assert dll_to_list_reverse(dll) == [5, 4]


def test_remove_head() -> None:
    dll = make_dll(7, 3, 5)
    remove_all_from_dll(dll, 7)
    assert dll_to_list(dll) == [3, 5]
    assert dll.head is not None and dll.head.value == 3
    assert dll.head.prev is None


def test_remove_tail() -> None:
    dll = make_dll(3, 5, 7)
    remove_all_from_dll(dll, 7)
    assert dll_to_list(dll) == [3, 5]
    assert dll.tail is not None and dll.tail.value == 5
    assert dll.tail.next is None


def test_remove_all_nodes() -> None:
    dll = make_dll(7, 7, 7)
    remove_all_from_dll(dll, 7)
    assert dll.head is None
    assert dll.tail is None


def test_remove_single_node_match() -> None:
    dll = make_dll(42)
    remove_all_from_dll(dll, 42)
    assert dll.head is None
    assert dll.tail is None


def test_remove_single_node_no_match() -> None:
    dll = make_dll(42)
    remove_all_from_dll(dll, 99)
    assert dll_to_list(dll) == [42]


def test_remove_consecutive_matches() -> None:
    dll = make_dll(1, 3, 3, 3, 2)
    remove_all_from_dll(dll, 3)
    assert dll_to_list(dll) == [1, 2]
    assert dll_to_list_reverse(dll) == [2, 1]


def test_remove_prev_links_intact() -> None:
    dll = make_dll(4, 2, 2, 5)
    remove_all_from_dll(dll, 2)
    assert dll_to_list_reverse(dll) == [5, 4]


# ---------------------------------------------------------------------------
# Stretch — is_train_palindrome
# ---------------------------------------------------------------------------

def test_palindrome_empty() -> None:
    assert is_train_palindrome(DoublyLinkedList()) is True


def test_palindrome_single() -> None:
    assert is_train_palindrome(make_dll(1)) is True


def test_palindrome_odd_true() -> None:
    assert is_train_palindrome(make_dll(1, 2, 3, 2, 1)) is True


def test_palindrome_even_true() -> None:
    assert is_train_palindrome(make_dll(4, 9, 9, 4)) is True


def test_palindrome_false() -> None:
    assert is_train_palindrome(make_dll(1, 2, 3, 4)) is False


def test_palindrome_two_same() -> None:
    assert is_train_palindrome(make_dll(5, 5)) is True


def test_palindrome_two_diff() -> None:
    assert is_train_palindrome(make_dll(5, 6)) is False
