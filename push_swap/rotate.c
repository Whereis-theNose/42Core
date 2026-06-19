/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rotate.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:27 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist	**rotate(llist **stack)
{
	llist	*first;
	llist	*last;
	llist	*new_head;

	if (!stack || !*stack || !(*stack)->next)
		return (stack);
	first = *stack;
	new_head = first->next;
	last = first;
	while (last->next)
		last = last->next;
	new_head->previous = NULL;
	first->next = NULL;
	first->previous = last;
	last->next = first;
	*stack = new_head;
	return (stack);
}

llist	**rotate_a(llist **a)
{
	rotate(a);
	printf("ra\n");
	return (a);
}

llist	**rotate_b(llist **b)
{
	rotate(b);
	printf("rb\n");
	return (b);
}

void	rotate_rotate(llist **a, llist **b)
{
	rotate(a);
	rotate(b);
	printf("rr\n");
}
