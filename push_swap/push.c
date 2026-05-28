/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/05/28 16:20:37 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

// pa (push a): Take the first element at the top of b and put it at the top of a.
// Do nothing if b is empty.
// pb (push b): Take the first element at the top of a and put it at the top of b.
// Do nothing if a is empty.
llist   **push_a(llist **astack, llist **bstack)
{
	llist   *node;

	if (!astack || !bstack || !*bstack)
		return (astack);
	node = *bstack;            /* take top of B */
	*bstack = node->next;      /* remove from B */
	if (*bstack)
		(*bstack)->previous = NULL;
	node->next = *astack;      /* push to A */
	if (*astack)
		(*astack)->previous = node;
	node->previous = NULL;
	*astack = node;
	/* print op for push_swap output */
	printf("pa\n");
	return (astack);
}

llist    **push_b(llist **astack, llist **bstack)
{
    llist   *node;

    if (!astack || !bstack || !*astack)
		return (bstack);
    node = *astack;
    *astack = node->next;
    if (*astack)
        (*astack)->previous = NULL;
    node->next = *bstack;
    if (*bstack)
        (*bstack)->previous = node;
    node->previous = NULL;
    *bstack = node;
	printf("pb\n");
	return (bstack);
}