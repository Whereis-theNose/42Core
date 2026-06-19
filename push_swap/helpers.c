/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   helpers.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/06/11 15:31:27 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

llist	*newlist(long content)
{
	llist	*node;

	node = malloc(sizeof(llist));
	if (!node)
		return (NULL);
	node->content = content;
	node->next = NULL;
	node->previous = NULL;
	return (node);
}

void	free_list_nodes(llist *head)
{
	llist	*tmp;

	while (head)
	{
		tmp = head;
		head = head->next;
		free(tmp);
	}
}

int	check_all_duplicates(llist *head)
{
	llist	*current;
	llist	*rest;

	current = head;
	while (current && current->next)
	{
		rest = current->next;
		while (rest)
		{
			if (current->content == rest->content)
				return (1);
			rest = rest->next;
		}
		current = current->next;
	}
	return (0);
}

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
