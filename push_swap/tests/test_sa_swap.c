/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   test_sa_swap.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/05/28 16:20:36 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "../push_swap.h"
#include <stdio.h>
#include <stdlib.h>

static int assert_eq_long(long a, long b, const char *msg)
{
    if (a != b)
    {
        printf("FAIL: %s — expected %ld, got %ld\n", msg, b, a);
        return (0);
    }
    return (1);
}

static int test_sa_swap(void)
{
    llist *n1 = newlist(1);
    llist *n2 = newlist(2);
    n1->next = n2; n2->previous = n1; n1->previous = NULL; n2->next = NULL;

    sa_swap(&n1);
    int ok = 1;
    ok &= assert_eq_long(n1->content, 2, "sa_swap: top element");
    ok &= assert_eq_long(n1->next->content, 1, "sa_swap: second element");

    /* cleanup */
    free(n1->next);
    free(n1);
    return ok;
}

static int test_pa_swap(void)
{
    llist *a = NULL;
    llist *b = newlist(42);
    b->next = NULL; b->previous = NULL;

    pa_swap(&a, &b);
    int ok = 1;
    if (!a)
    {
        printf("FAIL: pa_swap: a is NULL after operation\n");
        ok = 0;
    }
    else
    ok &= assert_eq_long(a->content, 42, "pa_swap: moved value");

    /* cleanup */
    if (a)
        free(a);
    if (b)
        free(b);
    return ok;
}

static int test_rotate(void)
{
    llist *n1 = newlist(10);
    llist *n2 = newlist(20);
    llist *n3 = newlist(30);
    n1->next = n2; n2->previous = n1; n2->next = n3; n3->previous = n2; n3->next = NULL; n1->previous = n3;

    rotate(&n1);
    int ok = 1;
    ok &= assert_eq_long(n1->content, 20, "rotate: new top");
    ok &= assert_eq_long(n1->next->content, 30, "rotate: second");

    /* cleanup: walk and free 3 nodes */
    llist *cur = n1; for (int i = 0; i < 3 && cur; ++i){ llist *nx = cur->next; free(cur); cur = nx; }
    return ok;
}

static int test_rev_rotate(void)
{
    llist *n1 = newlist(100);
    llist *n2 = newlist(200);
    llist *n3 = newlist(300);
    n1->next = n2; n2->previous = n1; n2->next = n3; n3->previous = n2; n3->next = NULL; n1->previous = n3;

    rev_rotate(&n1);
    int ok = 1;
    ok &= assert_eq_long(n1->content, 300, "rev_rotate: new top");
    ok &= assert_eq_long(n1->next->content, 100, "rev_rotate: second");

    /* cleanup */
    llist *cur = n1; for (int i = 0; i < 3 && cur; ++i){ llist *nx = cur->next; free(cur); cur = nx; }
    return ok;
}

int main(void)
{
    int passed = 0;
    int total = 4;

    printf("Running unit tests for sa_swap operations...\n");
    passed += test_sa_swap();
    passed += test_pa_swap();
    passed += test_rotate();
    passed += test_rev_rotate();

    printf("%d/%d tests passed.\n", passed, total);
    return (passed == total) ? 0 : 1;
}
