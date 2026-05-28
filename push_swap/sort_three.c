/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   sort_three.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/05/28 16:20:37 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist   **sort_three(llist **alist)
{
    long a;
    long b;
    long c;

    a = (*alist)->content;
    b = (*alist)->next->content;
    c = (*alist)->next->next->content;
    if (a > b && b < c && a < c)
        return (swap_a(alist));
    if (a > b && b > c)
    {
        alist = swap_a(alist);           
        return (rev_ra(alist));
    }
    if (a > b && b < c && a > c)
        return (rotate_a(alist));
    if (a < b && b > c && a < c)
    {
        alist = rev_ra(alist);            
        return (swap_a(alist));
    }
    if (a < b && b > c && a > c)
        return (rev_ra(alist));
    return (alist);
}

