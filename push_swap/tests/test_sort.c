/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   test_sort.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: deboiech <deboiech@student.42berlin.de>    +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/28 14:20:36 by marvin            #+#    #+#             */
/*   Updated: 2026/05/28 16:20:37 by deboiech         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "../push_swap.h"
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#include <fcntl.h>
#include <time.h>
#include <stdbool.h>

#define VALIDATE_MAX_100 700
#define VALIDATE_MAX_500 5500

static llist *build_list_from_array(int *arr, int n)
{
    llist *head = NULL;
    for (int i = n - 1; i >= 0; --i)
    {
        llist *node = newlist(arr[i]);
        if (!node) return NULL;
        node->next = head;
        if (head)
            head->previous = node;
        head = node;
    }
    return head;
}

/* file-scope wrapper to call quicksort_helper with computed size */
extern void quicksort_helper(llist **a, llist **b, int size);
static void quicksort_wrapper(llist **a, llist **b)
{
    int size = count_nodes(*a);
    quicksort_helper(a, b, size);
}

/* forward declarations for helpers used by validation */
static bool is_sorted_array(int *arr, int n);
static void shuffle_array(int *arr, int n);

static int is_sorted_llist(llist *head, int *expected, int n)
{
    int i = 0;
    while (head && i < n)
    {
        if (head->content != expected[i])
            return 0;
        head = head->next;
        i++;
    }
    return (i == n && head == NULL);
}

static void free_list(llist *head)
{
    while (head)
    {
        llist *tmp = head;
        head = head->next;
        free(tmp);
    }
}

/* Capture stdout while running a sort function and return number of non-empty lines */
/* Capture stdout while running a sort function and return number of non-empty lines */
static int capture_and_count_ops(llist **(*sort_fn)(llist **), llist **head)
{
    int saved_stdout = dup(STDOUT_FILENO);
    if (saved_stdout < 0)
        return -1;
    char tmpname[] = "/tmp/push_swap_tmpXXXXXX";
    int tmpfd = mkstemp(tmpname);
    if (tmpfd < 0)
    {
        close(saved_stdout);
        return -1;
    }
    FILE *tmpf = fdopen(tmpfd, "w+");
    if (!tmpf)
    {
        close(tmpfd);
        close(saved_stdout);
        unlink(tmpname);
        return -1;
    }
    fflush(stdout);
    if (dup2(tmpfd, STDOUT_FILENO) < 0)
    {
        fclose(tmpf);
        close(saved_stdout);
        unlink(tmpname);
        return -1;
    }

    /* run sort while stdout redirected */
    sort_fn(head);

    fflush(stdout);
    /* restore stdout */
    dup2(saved_stdout, STDOUT_FILENO);
    close(saved_stdout);

    /* count non-empty lines */
    int count = 0;
    char buf[256];
    rewind(tmpf);
    while (fgets(buf, sizeof buf, tmpf))
    {
        if (buf[0] != '\n' && buf[0] != '\0')
            count++;
    }
    fclose(tmpf);
    unlink(tmpname);
    return count;
}

/* Capture stdout while running a sort function and return the full captured output as a malloc'd string (caller must free) */
static char *capture_ops_to_string(llist **(*sort_fn)(llist **), llist **head)
{
    int saved_stdout = dup(STDOUT_FILENO);
    if (saved_stdout < 0)
        return NULL;
    char tmpname[] = "/tmp/push_swap_tmpXXXXXX";
    int tmpfd = mkstemp(tmpname);
    if (tmpfd < 0)
    {
        close(saved_stdout);
        return NULL;
    }
    FILE *tmpf = fdopen(tmpfd, "w+");
    if (!tmpf)
    {
        close(tmpfd);
        close(saved_stdout);
        unlink(tmpname);
        return NULL;
    }
    fflush(stdout);
    if (dup2(tmpfd, STDOUT_FILENO) < 0)
    {
        fclose(tmpf);
        close(saved_stdout);
        unlink(tmpname);
        return NULL;
    }

    sort_fn(head);

    fflush(stdout);
    dup2(saved_stdout, STDOUT_FILENO);
    close(saved_stdout);

    /* read whole file into string */
    rewind(tmpf);
    fseek(tmpf, 0, SEEK_END);
    long sz = ftell(tmpf);
    rewind(tmpf);
    char *buf = malloc((size_t)sz + 1);
    if (!buf)
    {
        fclose(tmpf);
        unlink(tmpname);
        return NULL;
    }
    size_t read = fread(buf, 1, (size_t)sz, tmpf);
    buf[read] = '\0';
    fclose(tmpf);
    unlink(tmpname);
    return buf;
}

/* Capture stdout for sort functions of signature void sort(llist **a, llist **b) */
static int capture_and_count_ops_void(void (*sort_fn)(llist **, llist **), llist **head)
{
    int saved_stdout = dup(STDOUT_FILENO);
    if (saved_stdout < 0)
        return -1;
    char tmpname[] = "/tmp/push_swap_tmpXXXXXX";
    int tmpfd = mkstemp(tmpname);
    if (tmpfd < 0)
    {
        close(saved_stdout);
        return -1;
    }
    FILE *tmpf = fdopen(tmpfd, "w+");
    if (!tmpf)
    {
        close(tmpfd);
        close(saved_stdout);
        unlink(tmpname);
        return -1;
    }
    fflush(stdout);
    if (dup2(tmpfd, STDOUT_FILENO) < 0)
    {
        fclose(tmpf);
        close(saved_stdout);
        unlink(tmpname);
        return -1;
    }

    llist *b = NULL;
    sort_fn(head, &b);

    fflush(stdout);
    dup2(saved_stdout, STDOUT_FILENO);
    close(saved_stdout);

    /* count non-empty lines */
    int count = 0;
    char buf[256];
    rewind(tmpf);
    while (fgets(buf, sizeof buf, tmpf))
    {
        if (buf[0] != '\n' && buf[0] != '\0')
            count++;
    }
    fclose(tmpf);
    unlink(tmpname);
    return count;
}

/* Run a single validation check for N elements using quicksort and compare to threshold */
static int run_validation_one(int n, int threshold)
{
    int *arr = malloc(sizeof(int) * n);
    if (!arr) return 0;
    for (int i = 0; i < n; ++i) arr[i] = i + 1;
    /* shuffle until not sorted */
    int attempts = 0;
    do {
        shuffle_array(arr, n);
        attempts++;
        if (attempts > 1000) break;
    } while (is_sorted_array(arr, n));
    printf("Validation %d-number permutation (first 10 shown):", n);
    for (int i = 0; i < n && i < 10; ++i) printf(" %d", arr[i]);
    if (n > 10) printf(" ...");
    printf("\n");

    llist *h = build_list_from_array(arr, n);
    llist *head = h;
    int ops = capture_and_count_ops_void(quicksort_wrapper, &head);
    if (ops < 0)
    {
        printf("Validation: failed to capture operations for n=%d\n", n);
        free(arr);
        free_list(head);
        return 0;
    }
    printf("Validation %d: %d operations (threshold %d)\n", n, ops, threshold);
    int ok = (ops <= threshold);
    if (!ok)
        printf("Validation FAILED for n=%d (ops=%d > %d)\n", n, ops, threshold);
    free(arr);
    free_list(head);
    return ok;
}

static int test_sort_three(void)
{
    int passed = 1;
    int perms[6][3] = {
        {1,2,3},
        {1,3,2},
        {2,1,3},
        {2,3,1},
        {3,1,2},
        {3,2,1}
    };
    int expected[3] = {1,2,3};
    int total_ops = 0;

    for (int i = 0; i < 6; ++i)
    {
        llist *h = build_list_from_array(perms[i], 3);
        llist *head = h;
        int ops = capture_and_count_ops(sort_three, &head);
        if (ops >= 0)
            total_ops += ops;
        if (!is_sorted_llist(head, expected, 3))
        {
            printf("FAIL sort_three on permutation %d\n", i);
            passed = 0;
        }
        free_list(head);
    }
    printf("sort_three total operations: %d\n", total_ops);
    return passed;
}

static int test_sort_five(void)
{
    int passed = 1;
    int sample_sets[4][5] = {
        {5,4,3,2,1},
        {2,5,3,1,4},
        {1,3,2,5,4},
        {4,2,5,1,3}
    };
    int expected[5] = {1,2,3,4,5};
    int total_ops = 0;

    for (int i = 0; i < 4; ++i)
    {
        llist *h = build_list_from_array(sample_sets[i], 5);
        llist *head = h;
        int ops = capture_and_count_ops(sort_five, &head);
        if (ops >= 0)
            total_ops += ops;
        if (!is_sorted_llist(head, expected, 5))
        {
            printf("FAIL sort_five on set %d\n", i);
            passed = 0;
        }
        free_list(head);
    }
    printf("sort_five total operations: %d\n", total_ops);
    return passed;
}

static bool is_sorted_array(int *arr, int n)
{
    for (int i = 1; i < n; ++i)
        if (arr[i-1] > arr[i])
            return false;
    return true;
}

static void shuffle_array(int *arr, int n)
{
    for (int i = n - 1; i > 0; --i)
    {
        int j = rand() % (i + 1);
        int t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
}

/* Test a single random permutation of size n (3 or 5), skipping already-sorted cases. */
static int test_random_one(int n, int visualize)
{
    int *arr = malloc(sizeof(int) * n);
    if (!arr) return 0;
    for (int i = 0; i < n; ++i) arr[i] = i + 1;

    /* shuffle until not sorted */
    int attempts = 0;
    do {
        shuffle_array(arr, n);
        attempts++;
        if (attempts > 1000) break; /* safety */
    } while (is_sorted_array(arr, n));

    printf("Random %d-number permutation:", n);
    for (int i = 0; i < n; ++i) printf(" %d", arr[i]);
    printf("\n");

    llist *h = build_list_from_array(arr, n);
    llist *head = h;
    int ops = -1;
    if (visualize)
    {
        char *out = capture_ops_to_string(n == 3 ? sort_three : sort_five, &head);
        if (out)
        {
            /* count lines */
            int count = 0;
            char *p = out;
            while (*p)
            {
                if (*p == '\n') count++;
                p++;
            }
            ops = count;
            printf("Operations (sequence):\n%s", out);
            free(out);
        }
        else
            ops = capture_and_count_ops(n == 3 ? sort_three : sort_five, &head);
    }
    else
    {
        ops = capture_and_count_ops(n == 3 ? sort_three : sort_five, &head);
    }

    /* verify sorted */
    int *expected = malloc(sizeof(int) * n);
    for (int i = 0; i < n; ++i) expected[i] = i + 1;
    if (is_sorted_llist(head, expected, n))
        printf("Sorted successfully in %d operations.\n", ops >= 0 ? ops : -1);
    else
        printf("SORT FAILED (ops=%d)\n", ops);

    free(expected);
    free_list(head);
    free(arr);
    return (ops >= 0) ? 1 : 0;
}

int main(int argc, char **argv)
{
    int run_three = 1;
    int run_five = 1;
    int visualize = 0;
    int random_one = 0;
    int validate = 0;
    if (argc > 1)
    {
        run_three = 0;
        run_five = 0;
        for (int i = 1; i < argc; ++i)
        {
            if (!strcmp(argv[i], "3")) run_three = 1;
            else if (!strcmp(argv[i], "5")) run_five = 1;
            else if (!strcmp(argv[i], "-v") || !strcmp(argv[i], "--visual")) visualize = 1;
            else if (!strcmp(argv[i], "-r") || !strcmp(argv[i], "--random")) random_one = 1;
            else if (!strcmp(argv[i], "--validate")) validate = 1;
        }
    }

    int total = run_three + run_five;
    int passed = 0;
    printf("Running sort tests...\n");
    if (run_three)
    {
        if (visualize)
        {
            /* Print per-permutation ops for 3-number cases */
            int perms[6][3] = {{1,2,3},{1,3,2},{2,1,3},{2,3,1},{3,1,2},{3,2,1}};
            for (int i = 0; i < 6; ++i)
            {
                llist *h = build_list_from_array(perms[i], 3);
                llist *head = h;
                char *out = capture_ops_to_string(sort_three, &head);
                printf("Permutation %d (", i);
                for (int j = 0; j < 3; ++j)
                {
                    if (j) printf(",");
                    printf("%d", perms[i][j]);
                }
                printf("):\n");
                if (out)
                {
                    printf("%s", out);
                    free(out);
                }
                else
                    printf("(no output)\n");
                free_list(head);
            }
        }
        passed += test_sort_three();
    }
    if (random_one)
    {
        srand((unsigned)time(NULL));
        printf("\nRandom single-case tests:\n");
        printf("3-number test:\n");
        test_random_one(3, visualize);
        printf("5-number test:\n");
        test_random_one(5, visualize);
    }
    if (validate)
    {
        srand((unsigned)time(NULL));
        printf("\nValidation mode: running quicksort on single random 100 and 500 cases\n");
        int ok100 = run_validation_one(100, VALIDATE_MAX_100);
        int ok500 = run_validation_one(500, VALIDATE_MAX_500);
        if (ok100 && ok500)
            printf("Validation OK (both thresholds met)\n");
        else
            printf("Validation NOT OK\n");
    }
    if (run_five)
        passed += test_sort_five();
    printf("%d/%d tests passed.\n", passed, total);
    return (passed == total) ? 0 : 1;
}
