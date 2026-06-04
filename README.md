[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/TeyGQAqr)

# Week 3 — The Royal Rail Ledger

## Summary

This assignment simulates a railway cargo inspection system for the Kingdom of Velora.
I implemented functions to build and read a singly linked list, find the first repeated
cargo code during traversal, remove all banned cargo nodes from a doubly linked list, and
check whether a train is a palindrome.
The assignment uses both singly linked lists (one-direction inspection) and doubly linked
lists (two-direction inspection and repair).
The hardest part was correctly updating all four pointers (prev and next on both
neighbours) when removing nodes from the doubly linked list, especially for consecutive
matches and head/tail edge cases.

---

## Approach

### `build_sll_from_list(values)`
- Started with an empty `SinglyLinkedList`.
- Created the head node from `values[0]`, then iterated through the remaining values,
  attaching each as the next node and advancing the `current` pointer.
- Returned the list early if `values` was empty, so the head stays `None`.

### `sll_to_list(sll)`
- Started at `sll.head`.
- Traversed the list by following `.next` until reaching `None`.
- Appended each node's value to a Python list and returned it at the end.

### `find_first_repeat_sll(sll)`
- Tracked values already visited with a `set`.
- When a value was already in the set, returned it immediately — that is the first
  repeated value encountered during traversal, not necessarily the most common.
- Returned `None` if the loop completed without finding any repeat.

### `remove_all_from_dll(dll, target)`
- Traversed the list with a `current` pointer, saving `next_node` before any changes.
- When `current.value == target`, updated the previous node's `.next` and the next
  node's `.prev`. Separately handled the case where the removed node was the head
  (updating `dll.head`) or the tail (updating `dll.tail`).
- After the loop, set `dll.tail = None` when `dll.head` had become `None`.

### `is_train_palindrome(dll)`
- Used two pointers: `left` starting at `dll.head` and `right` starting at `dll.tail`.
- Compared values and moved the pointers toward each other each iteration.
- Stopped early when the pointers met (odd-length list) or crossed (even-length list).
- Returned `False` on the first mismatch, `True` if all pairs matched.

---

## Complexity

### `build_sll_from_list(values)`
- **Time complexity:** O(n)
- **Space complexity:** O(n)
- **Why:** Each value in the input list is visited once to create one node. The linked
  list stores n nodes total.

### `sll_to_list(sll)`
- **Time complexity:** O(n)
- **Space complexity:** O(n)
- **Why:** Every node is visited exactly once. The output Python list holds n values.

### `find_first_repeat_sll(sll)`
- **Time complexity:** O(n)
- **Space complexity:** O(n)
- **Why:** At most n nodes are visited. The `seen` set holds at most n values.
  Set membership checks are O(1) on average.

### `remove_all_from_dll(dll, target)`
- **Time complexity:** O(n)
- **Space complexity:** O(1)
- **Why:** Every node is visited once. Pointer updates are O(1) each; no extra
  data structures are used. Linked lists allow efficient removal because there is no
  need to shift elements as in a Python list.

### `is_train_palindrome(dll)` *(stretch)*
- **Time complexity:** O(n)
- **Space complexity:** O(1)
- **Why:** The two pointers together traverse at most n/2 pairs. No extra storage
  is needed beyond the two pointer variables.

---

## Edge-Case Checklist

- [x] empty SLL
- [x] empty DLL
- [x] single-node SLL
- [x] single-node DLL
- [x] no repeated values in SLL
- [x] repeated value appears later in SLL
- [x] repeated value includes the head value
- [x] removing from DLL when target is at head
- [x] removing from DLL when target is at tail
- [x] removing consecutive target values in DLL
- [x] removing all nodes from DLL
- [x] palindrome with odd length
- [x] palindrome with even length
- [x] non-palindrome DLL

---

## Assistance & Sources

### AI use
- I used AI: **Yes**
- Claude (claude.ai) generated the implementations of all five functions, the complete
  test suite, and this README based on the assignment specification. It also explained
  the pointer-update logic for the DLL removal function and reviewed edge-case coverage.

### Other sources
- Class notes: linked-list traversal patterns and pointer diagrams
- Assignment specification: function contracts, examples, and edge-case requirements

---

## Debugging Notes

- The trickiest part was the DLL removal: forgetting to null out `.prev` on the new
  head caused reverse-traversal tests to fail.
- Saving `next_node = current.next` before modifying any pointers was essential —
  without it the loop could not advance after a removal.
- The `dll.tail = None` guard at the end of `remove_all_from_dll` was needed for
  the "remove all nodes" case, where the loop clears `dll.head` but `dll.tail` still
  pointed to the old last node.
- One mistake to avoid: checking `left == right` before `left.next == right` in the
  palindrome function — both conditions are needed to stop at the right time for odd
  and even lengths respectively.

---

## Final Reflection

This assignment made clear how much more careful pointer management is in linked lists
compared to plain Python lists, where slicing and indexing are straightforward.
The DLL was harder than the SLL because every removal touches up to four pointers
instead of one, and missing even one update silently breaks the structure.
The edge case that surprised me most was removing consecutive matching values —
the loop must save `next_node` before the removal or it loses its place entirely.
Before the next assignment I would review how to insert nodes at arbitrary positions
in a doubly linked list, since removal and insertion share the same pointer logic.
