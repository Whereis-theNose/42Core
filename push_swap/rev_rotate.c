#include "push_swap.h"

// rra (reverse rotate a): Shift down all elements of stack a by 1.
// The last element becomes the first one.
// rrb (reverse rotate b): Shift down all elements of stack b by 1.
// The last element becomes the first one.
// rrr : rra and rrb at the same time.

llist	**rev_rotate(llist **alist)
{
	llist	*new_head;
	llist	*first;
	llist	*last;

	if (!alist || !*alist || !(*alist)->next)
		return (alist);
	first = *alist;
	last = first->previous;
	if (!last)
	{
		last = first;
		while (last->next)
			last = last->next;
	}
	if (last->previous)
		last->previous->next = NULL;
	last->next = first;
	last->previous = NULL;
	new_head = last;
	*alist = new_head;
	return (alist);
}

llist   **rev_ra(llist **alist)
{
    alist = rev_rotate(alist);
    printf("rra\n");
    return (alist);
}

llist   **rev_rb(llist **blist)
{
    blist = rev_rotate(blist);
    printf("rrb\n");
    return (blist);
}

void   rev_rr(llist **alist, llist **blist)
{
    alist = rev_rotate(alist);
    blist = rev_rotate(blist);
    printf("rrr\n");
}
