#include "push_swap.h"

// ra (rotate a): Shift up all elements of stack a by 1.
// The first element becomes the last one.
// rb (rotate b): Shift up all elements of stack b by 1.
// The first element becomes the last one.
// rr : ra and rb at the same time.
llist   **rotate(llist **stack)
{
    llist   *first;
    llist   *last;
	llist	*new_head;

	if(!stack || !*stack || !(*stack)->next)
		return (stack);
    first = *stack;
    new_head = first->next;
	last = first->previous;
	if (!last)
	{
		last = first;
		while (last->next)
			last = last->next;
	}
	new_head->previous = NULL;
	first->next = NULL;
	first->previous = last;
	last->next = first;
    *stack = new_head;
	return (stack);
}

llist   **rotate_a(llist **a)
{
    a = rotate(a);
    printf("ra\n");
    return (a);
}

llist	**rotate_b(llist **b)
{
	b = rotate(b);
	printf("rb\n");
	return (b);
}

void	rotate_rotate(llist **a, llist **b)
{
	a = rotate(a);
	b = rotate(b);
	printf("rr\n");
}
