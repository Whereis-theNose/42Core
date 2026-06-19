/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   list_utils.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/06/11 00:00:00 by deboiech          #+#    #+#             */
/*   Updated: 2026/06/11 00:00:00 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

void	append_node(llist **head, llist **tail, llist *node)
{
	if (!*head)
		*head = node;
	else
	{
		(*tail)->next = node;
		node->previous = *tail;
	}
	*tail = node;
}

llist	*atoilist(int argc, char **argv)
{
	int		i;
	llist	*head;
	llist	*tail;
	llist	*node;

	i = 1;
	head = NULL;
	tail = NULL;
	while (i < argc)
	{
		node = newlist(ft_atoi(argv[i]));
		if (!node)
		{
			free_list_nodes(head);
			return (NULL);
		}
		append_node(&head, &tail, node);
		i++;
	}
	return (head);
}

llist	*atoilist_tokens(int n, char **tokens)
{
	int		i;
	llist	*head;
	llist	*tail;
	llist	*node;

	i = 0;
	head = NULL;
	tail = NULL;
	while (i < n)
	{
		node = newlist(ft_atoi(tokens[i]));
		if (!node)
		{
			free_list_nodes(head);
			return (NULL);
		}
		append_node(&head, &tail, node);
		i++;
	}
	return (head);
}
