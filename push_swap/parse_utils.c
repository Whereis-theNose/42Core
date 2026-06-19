/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   parse_utils.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/06/11 00:00:00 by deboiech          #+#    #+#             */
/*   Updated: 2026/06/11 00:00:00 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

void	free_split(char **arr)
{
	int	i;

	i = 0;
	if (!arr)
		return ;
	while (arr[i])
	{
		free(arr[i]);
		i++;
	}
	free(arr);
}

int	validator(int argc, char **argv)
{
	int	i;

	i = 1;
	while (i < argc)
	{
		if (!argv[i] || !argv[i][0])
			return (0);
		if (!check_overflow(argv[i]))
			return (0);
		i++;
	}
	return (1);
}

int	validator_tokens(int n, char **tokens)
{
	int	i;

	i = 0;
	while (i < n)
	{
		if (!tokens[i] || !tokens[i][0])
			return (0);
		if (!check_overflow(tokens[i]))
			return (0);
		i++;
	}
	return (1);
}

llist	*parse_single_arg(char *arg)
{
	char	**tokens;
	int		token_count;
	llist	*head;

	tokens = ft_split(arg, ' ');
	if (!tokens)
		return (NULL);
	token_count = 0;
	while (tokens[token_count])
		token_count++;
	if (!validator_tokens(token_count, tokens))
	{
		free_split(tokens);
		return (NULL);
	}
	head = atoilist_tokens(token_count, tokens);
	free_split(tokens);
	return (head);
}

llist	*parse_args(int argc, char **argv)
{
	llist	*head;

	if (argc == 2)
		return (parse_single_arg(argv[1]));
	if (!validator(argc, argv))
		return (NULL);
	head = atoilist(argc, argv);
	return (head);
}
