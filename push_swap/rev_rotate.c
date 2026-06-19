/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rev_rotate.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:27 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist	**rev_rotate(llist **alist)
{
	llist	*new_head;
	llist	*first;
	llist	*last;

	if (!alist || !*alist || !(*alist)->next)
		return (alist);
	first = *alist;
	last = first;
	while (last->next)
		last = last->next;
	if (last->previous)
		last->previous->next = NULL;
	last->next = first;
	first->previous = last;
	last->previous = NULL;
	new_head = last;
	*alist = new_head;
	return (alist);
}

llist	**rev_ra(llist **alist)
{
	rev_rotate(alist);
	printf("rra\n");
	return (alist);
}

llist	**rev_rb(llist **blist)
{
	rev_rotate(blist);
	printf("rrb\n");
	return (blist);
}

void	rev_rr(llist **alist, llist **blist)
{
	rev_rotate(alist);
	rev_rotate(blist);
	printf("rrr\n");
}
