/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   sort_five.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:27 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

int	find_min_index(llist *head)
{
	int		index;
	long	min;
	int		min_index;

	if (!head)
		return (0);
	min = head->content;
	min_index = 0;
	index = 0;
	while (head)
	{
		if (head->content < min)
		{
			min = head->content;
			min_index = index;
		}
		head = head->next;
		index++;
	}
	return (min_index);
}

void	toprotate(llist **alist, int index, int size)
{
	int	i;

	if (index <= size / 2)
	{
		i = 0;
		while (i < index)
		{
			rotate_a(alist);
			i++;
		}
	}
	else
	{
		i = 0;
		while (i < (size - index))
		{
			rev_ra(alist);
			i++;
		}
	}
}

llist	**sort_five(llist **alist)
{
	llist	*blist;
	int		index;
	int		size;

	if (!alist || !*alist)
		return (alist);
	blist = NULL;
	size = count_nodes(*alist);
	while (size > 3)
	{
		index = find_min_index(*alist);
		if (index > 0)
			toprotate(alist, index, size);
		push_b(alist, &blist);
		size--;
	}
	alist = sort_three(alist);
	while (blist)
		push_a(alist, &blist);
	return (alist);
}
