/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/03/17 12:50:34 by deboiech          #+#    #+#             */
/*   Updated: 2026/05/28 16:00:01 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

static void free_list_nodes(llist *head); // forward declaration for static helper defined later
static int is_token_valid(char *s)
{
    int j;

    j = 0;
    if ((s[j] == '+' || s[j] == '-') && s[j + 1] != '\0')
        j++;
    if (s[j] == '\0')
        return (0);
    while (s[j])
    {
        if (s[j] < '0' || s[j] > '9')
            return (0);
        j++;
    }
    return (1);
}

static void free_split(char **arr)
{
    int i = 0;
    if (!arr)
        return;
    while (arr[i])
    {
        free(arr[i]);
        i++;
    }
    free(arr);
}

/* parse_args: build head from argv or split tokens; returns head or NULL on error */
static llist *parse_args(int argc, char **argv)
{
    char **tokens;
    int token_count;
    llist *head;

    if (argc == 2)
    {
        tokens = ft_split(argv[1], ' ');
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
    if (!validator(argc, argv))
        return (NULL);
    head = atoilist(argc, argv);
    return (head);
}

int validator(int argc, char **argv)
{
    int i;

    i = 1;
    while (i < argc)
    {
        if (!argv[i] || !argv[i][0])
            return (0);
        if (!is_token_valid(argv[i]))
            return (0);
        i++;
    }
    return (1);
}

llist   *atoilist(int argc, char **argv)
{
    int     i;
    llist   *head = NULL;
    llist   *tail = NULL;
    llist   *node;

    i = 1;
    while (i < argc)
    {
        node = newlist(ft_atoi(argv[i]));
        if (!node)
        {
            free_list_nodes(head);   /* free already allocated nodes on OOM */
            return (NULL);
        }
        if (!head)
            head = node;
        else
        {
            tail->next = node;
            node->previous = tail;
        }
        tail = node;
        i++;
    }
    return (head);
}

/* validate tokens array of length n where tokens[0..n-1] are strings */
int validator_tokens(int n, char **tokens)
{
    int i;
    int j;

    i = 0;
    while (i < n)
    {
        if (!tokens[i] || !tokens[i][0])
            return (0);
        j = 0;
        if ((tokens[i][j] == '+' || tokens[i][j] == '-') && tokens[i][j + 1] != '\0')
            j++;
        if (tokens[i][j] == '\0')
            return (0);
        while (tokens[i][j])
        {
            if (tokens[i][j] < '0' || tokens[i][j] > '9')
                return (0);
            j++;
        }
        i++;
    }
    return (1);
}

/* build list from tokens array starting at index 0 with count n */
llist *atoilist_tokens(int n, char **tokens)
{
    int     i;
    llist   *head = NULL;
    llist   *tail = NULL;
    llist   *node;

    i = 0;
    while (i < n)
    {
        node = newlist(tokens[i] ? ft_atoi(tokens[i]) : 0);
        if (!node)
            return (NULL);
        if (!head)
            head = node;
        else
        {
            tail->next = node;
            node->previous = tail;
        }
        tail = node;
        i++;
    }
    return (head);
}

void	quicksort(llist **a, llist **b)
{
	int	size;

	if (!a || !*a)
		return ;
	size = count_nodes(*a);
	quicksort_helper(a, b, size);
}


static void free_list_nodes(llist *head)
{
    llist *tmp;

    while (head)
    {
        tmp = head;
        head = head->next;
        free(tmp);
    }
}

int main(int argc, char **argv)
{
    llist	*head;
    llist	*b;
    int		size;

    if (argc < 2)
        return (1);
    head = parse_args(argc, argv);
    if (!head)
    {
        write(2, "Error\n", 6);
        return (1);
    }
    size = count_nodes(head);
    b = NULL;
    if (size == 3)
        sort_three(&head);
    else if (size <= 5)
        sort_five(&head);
    else
        quicksort(&head, &b);        /* your large-N solver; ensure it prints ops */

    free_list_nodes(head);
    return (0);
}
// if argc < 2 = error
// if argc = 2 -> split
// if argc > 2 -> normal distribution