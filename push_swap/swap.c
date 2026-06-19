/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   swap.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:27 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist	**swap(llist **node)
{
	long	tmp;

	if (!node || !*node || !(*node)->next)
		return (node);
	tmp = (*node)->content;
	(*node)->content = (*node)->next->content;
	(*node)->next->content = tmp;
	return (node);
}

llist	**swap_a(llist **node)
{
	node = swap(node);
	printf("sa\n");
	return (node);
}

llist	**swap_b(llist **node)
{
	node = swap(node);
	printf("sb\n");
	return (node);
}

void	swap_swap(llist **astack, llist **bstack)
{
	swap(astack);
	swap(bstack);
	printf("ss\n");
}