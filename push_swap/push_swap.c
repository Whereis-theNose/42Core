/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/03/17 12:50:34 by deboiech          #+#    #+#             */
/*   Updated: 2026/06/11 00:00:00 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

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

llist	*init_stack(int argc, char **argv)
{
	llist	*head;

	head = parse_args(argc, argv);
	if (!head)
		return (NULL);
	if (check_all_duplicates(head))
	{
		free_list_nodes(head);
		return (NULL);
	}
	return (head);
}

void	sort_stack(llist **head, llist **b, int size)
{
	if (size == 2 && (*head)->content > (*head)->next->content)
		swap_a(head);
	else if (size == 3)
		sort_three(head);
	else if (size <= 5)
		sort_five(head);
	else
		quicksort(head, b);
}

int	main(int argc, char **argv)
{
	llist	*head;
	llist	*b;
	int		size;

	if (argc < 2)
		return (1);
	head = init_stack(argc, argv);
	if (!head)
	{
		write(2, "Error\n", 6);
		return (1);
	}
	size = count_nodes(head);
	b = NULL;
	if (size > 1 && !sort_check(head))
		sort_stack(&head, &b, size);
	free_list_nodes(head);
	if (b)
		free_list_nodes(b);
	return (0);
}
