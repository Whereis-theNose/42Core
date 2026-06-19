/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   helper_functions.c                                 :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:18:25 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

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
		if (*a && (*a)->content <= pivot)
		{
			push_b(a, b);
			pushed++;
		}
		else
			rotate(a);
		i++;
	}
	return (pushed);
}

void	quicksort_helper(llist **a, llist **b, int size)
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
	last = get_element_at(*a, size - 1);
	pivot = median3(first, mid, last);
	pushed = partition(a, b, pivot, size);
	if (pushed > 1)
		quicksort_helper(b, a, pushed);
	while (*b)
		push_a(a, b);
	if (size - pushed > 1)
		quicksort_helper(a, b, size - pushed);
}

int	find_min_index_quicksort(llist *a, int size)
{
	int		i;
	long	min_val;
	int		min_index;

	min_val = LONG_MAX;
	min_index = 0;
	i = 0;
	while (i < size)
	{
		if (get_element_at(a, i) < min_val)
		{
			min_val = get_element_at(a, i);
			min_index = i;
		}
		i++;
	}
	return (min_index);
}

void	move_min_to_top(llist **a, int min_index, int size)
{
	int	i;

	if (min_index <= size / 2)
	{
		i = 0;
		while (i < min_index)
		{
			rotate_a(a);
			i++;
		}
	}
	else
	{
		i = 0;
		while (i < size - min_index)
		{
			rev_ra(a);
			i++;
		}
	}
}

void	quicksort(llist **a, llist **b)
{
	int	size;
	int	min_index;

	if (!a || !*a)
		return ;
	size = count_nodes(*a);
	while (size > 3)
	{
		min_index = find_min_index_quicksort(*a, size);
		move_min_to_top(a, min_index, size);
		push_b(a, b);
		size--;
	}
	if (size == 3)
		sort_three(a);
	else if (size == 2 && (*a)->content > (*a)->next->content)
		swap_a(a);
	while (*b)
		push_a(a, b);
}
