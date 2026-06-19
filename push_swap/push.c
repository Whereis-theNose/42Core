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

llist	**push_a(llist **astack, llist **bstack)
{
	llist	*node;

	if (!astack || !bstack || !*bstack)
		return (astack);
	node = *bstack;
	*bstack = node->next;
	if (*bstack)
		(*bstack)->previous = NULL;
	node->next = *astack;
	if (*astack)
		(*astack)->previous = node;
	node->previous = NULL;
	*astack = node;
	printf("pa\n");
	return (astack);
}

llist	**push_b(llist **astack, llist **bstack)
{
	llist	*node;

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