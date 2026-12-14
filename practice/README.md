# General Python practice

Twenty short LeetCode-style problems. They test core Python more than DS&A:
strings, dicts, comprehensions, slicing, recursion, classes, decorators,
generators and parsing.

Each file has the problem in a docstring and a stub marked `# TODO`. Its
`check()` block of asserts runs when you execute the file:

```bash
python3 01_reverse_words.py   # one problem
python3 run_tests.py          # all of them: shows ✅ / ❌ / ⬜ (not started)
python3 run_tests.py 7        # just problem 07
```

Fill in the function body. Leave `check()` as it is.

## Checklist

Tick a box (`[x]`) once a problem passes.

| Done | #  | Problem | Level | Practises |
|------|----|---------|-------|-----------|
| [ ] | 01 | [Reverse Words](01_reverse_words.py) | Easy | strings / split & join |
| [ ] | 02 | [Valid Palindrome](02_valid_palindrome.py) | Easy | strings / str methods |
| [ ] | 03 | [Most Common Character](03_most_common_char.py) | Easy | dicts / counting |
| [ ] | 04 | [FizzBuzz (one-liner challenge)](04_fizzbuzz.py) | Easy | list comprehensions |
| [ ] | 05 | [Flatten Nested List](05_flatten.py) | Medium | recursion / isinstance |
| [ ] | 06 | [Chunk a List](06_chunk_list.py) | Easy | slicing / range step |
| [ ] | 07 | [Merge & Sum Dicts](07_merge_dicts.py) | Easy | dicts / iteration |
| [ ] | 08 | [Group Words by Length](08_group_by_length.py) | Easy | defaultdict / sorting |
| [ ] | 09 | [Run-Length Encoding](09_run_length_encoding.py) | Medium | strings / iteration |
| [ ] | 10 | [Caesar Cipher](10_caesar_cipher.py) | Easy | ord / chr / modulo |
| [ ] | 11 | [Transpose a Matrix](11_transpose_matrix.py) | Easy | zip / unpacking |
| [ ] | 12 | [Roman to Integer](12_roman_to_int.py) | Easy | dicts / lookahead |
| [ ] | 13 | [Valid Brackets](13_valid_brackets.py) | Easy | lists as stacks |
| [ ] | 14 | [Build a MinStack Class](14_stack_class.py) | Medium | classes / dunder methods |
| [ ] | 15 | [Write a Memoize Decorator](15_memoize_decorator.py) | Medium | decorators / closures |
| [ ] | 16 | [Fibonacci Generator](16_fib_generator.py) | Easy | generators / yield |
| [ ] | 17 | [Parse Log Lines](17_parse_logs.py) | Medium | string parsing / dicts |
| [ ] | 18 | [Second Largest Unique](18_second_largest.py) | Easy | sets / single pass |
| [ ] | 19 | [Rotate a List](19_rotate_list.py) | Easy | slicing / modulo |
| [ ] | 20 | [Top-K Frequent Words](20_word_frequency.py) | Medium | sorting with key= |
