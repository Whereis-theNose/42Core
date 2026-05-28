/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   helper_functions.c                                 :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/05/28 16:20:37 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

int	count_nodes(llist *head)
{
	int	count;

	count = 0;
	while (head)
	{
		count++;
		head = head->next;
	}
	return (count);
}

long	get_element_at(llist *head, int index)
{
	int	i;

	i = 0;
	while (head && i < index)
	{
		head = head->next;
		i++;
	}
	if (head)
		return (head->content);
	return (0);
}

long	median3(long a, long b, long c)
{
	if ((a >= b && a <= c) || (a >= c && a <= b))
		return (a);
	else if ((b >= a && b <= c) || (b >= c && b <= a))
		return (b);
	else
		return (c);
}

int	sort_check(llist *head)
{
	while (head && head->next)
	{
		if (head->content > head->next->content)
			return (0);
		head = head->next;
	}
	return (1);
}

int	partition(llist **a, llist **b, long pivot, int size)
{
	int	i;
	int	pushed;
	i = 0;
	pushed = 0;
    while (i < size)
	{
		if (*a && (*a)->content < pivot)
		{
			b = push_b(a,b);
			pushed++;
		}
		else if (*a && (*a)->content >= pivot)
			a = rotate(a);
		i++;
	}
	return (pushed);
}

void	quicksort_helper(llist	**a, llist **b, int size)
{
	long	pivot;
	long	first;
	long	mid;
	long	last;
	int		pushed;

	if (size <= 1)
		return ;
	if (sort_check(*a))
		return ;
	first = get_element_at(*a, 0);
	mid = get_element_at(*a, size / 2);
	last = get_element_at(*a, size -1);
	pivot = median3(first, mid, last);
	pushed = partition(a, b, pivot, size);
	if (pushed > 0)
		quicksort_helper(b, a, pushed);
	if (size - pushed > 0)
		quicksort_helper(a, b, size - pushed);
	while (*b)
		push_a(a,b);
}

