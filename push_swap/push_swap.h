/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.h                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/03/18 15:18:20 by deboiech          #+#    #+#             */
/*   Updated: 2026/06/01 20:48:23 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef PUSH_SWAP_H
# define PUSH_SWAP_H

# include <stdio.h>
# include "ft_printf/libft/libft.h"
# include <limits.h>

typedef struct llist
{
	long			content;
	struct llist	*next;
	struct llist	*previous;
}			llist;

/* function prototypes for list operations */
llist	*newlist(long content);
llist	**swap(llist **node);
llist	**swap_a(llist **node);
llist	**swap_b(llist **node);
void	swap_swap(llist **astack, llist **bstack);
llist	**push_a(llist **astack, llist **bstack);
llist	**push_b(llist **astack, llist **bstack);
llist	**rotate(llist **alist);
llist	**rev_rotate(llist **alist);
llist	**rotate_a(llist **a);
llist	**rotate_b(llist **b);
void	rotate_rotate(llist **a, llist **b);
llist	**rev_ra(llist **alist);
llist	**rev_rb(llist **blist);
void	rev_rr(llist **alist, llist **blist);
llist	**sort_three(llist **alist);
llist	**sort_five(llist **alist);
int		find_min_index(llist *head);
void	toprotate(llist **alist, int index, int size);

/* helper / utility prototypes */
int		count_nodes(llist *head);
long	get_element_at(llist *head, int index);
long	median3(long a, long b, long c);
int		sort_check(llist *head);
int		partition(llist **a, llist **b, long pivot, int size);
void	quicksort_helper(llist **a, llist **b, int size);
int		find_min_index_quicksort(llist *a, int size);
void	move_min_to_top(llist **a, int min_index, int size);
void	quicksort(llist **a, llist **b);

/* main / validator helpers */
int		validator(int argc, char **argv);
int		validator_tokens(int n, char **tokens);
llist	*parse_args(int argc, char **argv);
llist	*parse_single_arg(char *arg);
llist	*atoilist(int argc, char **argv);
llist	*atoilist_tokens(int n, char **tokens);
llist	*init_stack(int argc, char **argv);

/* list/memory management prototypes */
void	free_list_nodes(llist *head);
int		check_all_duplicates(llist *head);
void	append_node(llist **head, llist **tail, llist *node);
void	sort_stack(llist **head, llist **b, int size);

/* overflow/validation prototypes */
int		is_token_valid(char *s);
int		parse_sign_and_start(char *s, int *sign, int *i);
int		check_digit_overflow(char c, long *result, int sign);
int		check_overflow(char *s);
void	free_split(char **arr);

#endif
