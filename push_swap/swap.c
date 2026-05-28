#include "push_swap.h"

// sa (swap a): Swap the first 2 elements at the top of stack a.
// Do nothing if there is only one element or none.
// sb (swap b): Swap the first 2 elements at the top of stack b.
// Do nothing if there is only one element or none.
// ss : sa and sb at the same time.
llist   **swap(llist **node)
{
    long    tmp;

    if (!node || !*node || !(*node)->next)
        return (node);
    tmp = (*node)->content;
    (*node)->content = (*node)->next->content;
    (*node)->next->content = tmp;
    return (node);
}

llist   **swap_a(llist **node)
{
    node = swap(node);
    printf("sa\n");
    return (node);
}

llist   **swap_b(llist **node)
{
    node = swap(node);
    printf("sb\n");
    return (node);
}

void    swap_swap(llist **astack, llist **bstack)
{
    astack = swap(astack);
    bstack = swap(bstack);
    printf("ss\n");
}