# push_swap

*Created as part of the 42 curriculum by deboiech*

---

## What it does

`push_swap` takes a list of integers and prints the steps needed to sort them using only two stacks: **stack A** (where the numbers start) and **stack B** (a helper stack, starts empty). The goal is to get everything sorted in A using as few steps as possible.

---

## Allowed operations

| Operation | Effect |
|-----------|--------|
| `sa` | Swap the top two elements of A |
| `sb` | Swap the top two elements of B |
| `ss` | `sa` and `sb` at the same time |
| `pa` | Move the top of B to the top of A |
| `pb` | Move the top of A to the top of B |
| `ra` | Rotate A — top element goes to the bottom |
| `rb` | Rotate B — top element goes to the bottom |
| `rr` | `ra` and `rb` at the same time |
| `rra` | Reverse rotate A — bottom element comes to the top |
| `rrb` | Reverse rotate B — bottom element comes to the top |
| `rrr` | `rra` and `rrb` at the same time |

---

## Sorting logic

The approach changes depending on how many numbers there are. Small inputs are solved with hand-crafted(hard-coded) patterns. Larger inputs use a recursive strategy.

### 2 elements
One `sa` if they are out of order. Done.

### 3 elements

Only 6 possible orderings exist for 3 distinct values. Each one is identified by comparing `a` (top), `b` (middle), `c` (bottom), and fixed with at most 2 moves:

| Order (top → bottom) | Fix |
|----------------------|-----|
| a < b < c | already sorted — do nothing |
| b < a < c | `sa` |
| c < b < a | `sa` then `rra` |
| b < c < a | `ra` |
| a < c < b | `rra` then `sa` |
| c < a < b | `rra` |

The last two cases (`a < c < b` and `c < a < b`) share the same start: both need `rra` first. After that rotation, we just check whether the new top two are still out of order — if yes, one more `sa` finishes the job.

### 4–5 elements (`sort_five`)

The idea: get the smallest numbers out of the way, sort what's left, then bring them back.

1. Find the smallest number in A and rotate it to the top (the shortest way — forwards or backwards).
2. Push it to B. Repeat until only 3 numbers remain in A.
3. Sort those 3 with `sort_three`.
4. Push both numbers back from B to A — they are the two smallest so they land on top in the right order.

### 6+ elements (`quicksort`)

For larger inputs, hand-crafting patterns is not realistic. Instead, the program uses a recursive split-and-sort strategy built around a **pivot** — a reference value used to divide the numbers into two groups: those smaller than it, and those larger.

#### Step 1 — Pick a pivot (median of three)

Picking a bad pivot — like always using the smallest number — would mean one group has everything and the other has nothing, which is no better than doing nothing. To avoid this, the pivot is chosen as the **middle value** among three positions: the first number, the middle number, and the last number in the current portion of A.

```
A = [7, 2, 9, 4, 1, 6]
first = 7,  middle = 4,  last = 6
middle value of (7, 4, 6) → pivot = 6
```

This gives a reasonable split most of the time without needing to look at every element.

#### Step 2 — Partition (split into two groups)

Now every number needs to go to the right side. The problem is we can only ever touch the top of a stack. The trick: walk through all `size` elements one by one.
- If the top of A is **≤ pivot** → send it to B with `pb`.
- If the top of A is **> pivot** → move it to the bottom of A with `ra` (it will come back around).

After exactly `size` steps, every number has been seen once. A holds the large numbers (> pivot), B holds the small ones (≤ pivot).

```
Before:  A = [7, 2, 9, 4, 1, 6]   B = []   pivot = 6
After:   A = [7, 9]                B = [1, 4, 2, 6]
```

#### Step 3 — Sort the small group (B)

Call `quicksort_helper` again, but this time with B as the main stack and A as the helper. The function does not care about the letters — it only needs a "working stack" and a "spare stack". After this call, the small numbers are sorted inside B.

#### Step 4 — Put B back into A

Push everything from B back to A one by one. Now the sorted small numbers sit on top of A, with the unsorted large numbers waiting below them.

#### Step 5 — Sort the large group

Call `quicksort_helper` again on the large numbers still in A. They get sorted the same way — pick a pivot, split, recurse.

#### When does it stop?

Each recursive call works on a smaller and smaller group. It stops when:
- There is only 1 (or 0) numbers left — nothing to sort.
- The numbers in the current group happen to already be in order — checked with `sort_check` to skip unnecessary work.

#### Example

```
A = [5, 3, 8, 1, 7, 2, 6, 4]   B = []

pivot = middle of (5, 7, 4) = 5
partition → A = [8, 7, 6]   B = [3, 1, 2, 5, 4]   (5 numbers sent to B)

sort B recursively → B = [1, 2, 3, 4, 5]
push B back to A  → A = [1, 2, 3, 4, 5,  8, 7, 6]
                                          ↑ still unsorted

sort that tail recursively → [6, 7, 8]

final A = [1, 2, 3, 4, 5, 6, 7, 8]
```

---

## File overview

### `push_swap.c`
| Function | Description |
|----------|-------------|
| `get_element_at` | Returns the value at a given index in the list |
| `init_stack` *(static)* | Parses input, checks for duplicates, returns the list or NULL |
| `sort_stack` *(static)* | Picks the right sort function based on how many numbers there are |
| `main` | Entry point — builds stack A, sorts it, frees memory |

### `parse_utils.c`
| Function | Description |
|----------|-------------|
| `free_split` | Frees the array of strings produced by `ft_split` |
| `validator` | Checks that every argument is a valid integer within int range |
| `validator_tokens` | Same check but on a pre-split string array |
| `parse_single_arg` *(static)* | Handles the `"1 2 3"` one-string form: splits it, validates, builds the list |
| `parse_args` | Decides between single-string and normal multi-argument input |

### `list_utils.c`
| Function | Description |
|----------|-------------|
| `append_node` *(static)* | Links a new node to the end of the list |
| `atoilist` | Turns the program arguments into a linked list of numbers |
| `atoilist_tokens` | Same, but from a pre-split string array |

### `helpers.c`
| Function | Description |
|----------|-------------|
| `newlist` | Creates and returns a new list node |
| `free_list_nodes` | Frees every node in a list |
| `check_all_duplicates` | Returns 1 if any two numbers are the same |
| `count_nodes` | Counts how many nodes are in a list |

### `validators.c`
| Function | Description |
|----------|-------------|
| `is_token_valid` | Returns 1 if a string looks like an integer (digits, optional sign) |
| `parse_sign_and_start` | Reads the sign (+/-) and moves past it |
| `check_digit_overflow` | Builds up the number digit by digit, stops if it would overflow int |
| `check_overflow` | Full overflow check for one string token |

### `helper_functions.c`
| Function | Description |
|----------|-------------|
| `median3` | Returns the middle value of three numbers (used to pick the pivot) |
| `sort_check` | Returns 1 if the list is already sorted smallest to largest |
| `partition` | Sends numbers ≤ pivot to B, keeps numbers > pivot in A |
| `quicksort_helper` | The recursive sort — picks pivot, splits, recurses, merges |
| `quicksort` | Starting point for quicksort — counts the list and calls the helper |

### `sort_three.c`
| Function | Description |
|----------|-------------|
| `sort_three` | Sorts exactly 3 numbers using the hard-coded if/else pattern above |

### `sort_five.c`
| Function | Description |
|----------|-------------|
| `find_min_index` *(static)* | Finds which position holds the smallest number |
| `toprotate` *(static)* | Rotates the smallest to the top, choosing the shorter direction |
| `sort_five` | Sorts 4–5 numbers by removing the two smallest, sorting 3, then merging back |

### `swap.c`
| Function | Description |
|----------|-------------|
| `swap` | Swaps the values of the top two nodes |
| `swap_a` | Calls `swap` on A and prints `sa` |
| `swap_b` | Calls `swap` on B and prints `sb` |
| `swap_swap` | Swaps both at once and prints `ss` |

### `push.c`
| Function | Description |
|----------|-------------|
| `push_a` | Moves the top of B to the top of A, prints `pa` |
| `push_b` | Moves the top of A to the top of B, prints `pb` |

### `rotate.c`
| Function | Description |
|----------|-------------|
| `rotate` | Moves the top node to the bottom |
| `rotate_a` | Calls `rotate` on A and prints `ra` |
| `rotate_b` | Calls `rotate` on B and prints `rb` |
| `rotate_rotate` | Rotates both at once and prints `rr` |

### `rev_rotate.c`
| Function | Description |
|----------|-------------|
| `rev_rotate` | Moves the bottom node to the top |
| `rev_ra` | Calls `rev_rotate` on A and prints `rra` |
| `rev_rb` | Calls `rev_rotate` on B and prints `rrb` |
| `rev_rr` | Reverse-rotates both at once and prints `rrr` |

---

## Data structure

Each stack is stored as a **doubly-linked list** — a chain of nodes where each node knows both the next node and the previous one:

```c
typedef struct llist
{
    long            content;
    struct llist    *next;
    struct llist    *previous;
} llist;
```

**Why a linked list and not an array?**
We never need random access — every operation only touches the top or the bottom. A linked list lets us move nodes around by just changing a couple of pointers, without shifting anything.

**Why keep a `previous` pointer?**
Most operations only touch the top, so `next` alone would be enough. The exception is `rev_rotate`, which needs to reach the *bottom* node and unlink it. The `previous` pointer lets us do that cleanly in one pass.

**Why store numbers as `long` instead of `int`?**
During input parsing, a string like `"2147483648"` is one above `INT_MAX`. Storing it temporarily as a `long` lets the code catch that overflow and print `Error`, instead of silently wrapping it to a wrong negative value.

---

## Usage

```bash
make
./push_swap 3 1 4 1 5          # numbers as separate arguments
./push_swap "3 1 4 1 5"        # or as one quoted string
./push_swap 3 1 4 | ./checker_Mac 3 1 4
```
