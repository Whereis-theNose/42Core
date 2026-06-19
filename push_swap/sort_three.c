/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   sort_three.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:24 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist	**sort_three(llist **alist)
{
	long	a;
	long	b;
	long	c;
	a = (*alist)->content;
	b = (*alist)->next->content;
	c = (*alist)->next->next->content;
	if (a > b && b < c && a < c)
		swap_a(alist);
	else if (a > b && b > c)
	{
		swap_a(alist);
		rev_ra(alist);
	}
	else if (a > b && b < c && a > c)
		rotate_a(alist);
	else if (a < b && b > c)
	{
		rev_ra(alist);
		if ((*alist)->content > (*alist)->next->content)
			swap_a(alist);
	}
	return (alist);
}
