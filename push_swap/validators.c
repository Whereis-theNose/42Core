/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   validators.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 18:00:00 by deboiech         #+#    #+#             */
/*   Updated: 2026/05/28 18:00:00 by deboiech        ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

int	is_token_valid(char *s)
{
	int	j;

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

int	parse_sign_and_start(char *s, int *sign, int *i)
{
	*i = 0;
	*sign = 1;
	if (s[0] == '-' || s[0] == '+')
	{
		if (s[0] == '-')
			*sign = -1;
		(*i)++;
	}
	if (s[*i] == '\0')
		return (0);
	return (1);
}

int	check_digit_overflow(char c, long *result, int sign)
{
	if (*result > INT_MAX / 10 || (*result == INT_MAX / 10 && (c - '0') > 7))
		return (0);
	*result = *result * 10 + (c - '0');
	if (sign == -1 && *result > 2147483648)
		return (0);
	return (1);
}

int	check_overflow(char *s)
{
	int		i;
	int		sign;
	long	result;

	if (!s || !is_token_valid(s))
		return (0);
	if (!parse_sign_and_start(s, &sign, &i))
		return (0);
	result = 0;
	while (s[i] >= '0' && s[i] <= '9')
	{
		if (!check_digit_overflow(s[i], &result, sign))
			return (0);
		i++;
	}
	return (1);
}
