import timeit

def read_file(filename):
    with open(filename, "r", encoding="latin-1") as f:
        return f.read()



def boyer_moore(text, pattern):
    m = len(pattern)
    n = len(text)

    if m == 0:
        return 0

    last = {}
    for i in range(m):
        last[pattern[i]] = i

    i = m - 1
    j = m - 1

    while i < n:
        if text[i] == pattern[j]:
            if j == 0:
                return i
            i -= 1
            j -= 1
        else:
            l = last.get(text[i], -1)
            i = i + m - min(j, l + 1)
            j = m - 1

    return -1


def kmp(text, pattern):
    m = len(pattern)
    n = len(text)

    lps = [0] * m
    j = 0

    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j

    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                return i - j
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


def rabin_karp(text, pattern):
    d = 256
    q = 101
    m = len(pattern)
    n = len(text)

    h = pow(d, m - 1) % q
    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t += q

    return -1


def measure_time(func, text, pattern):
    return timeit.timeit(lambda: func(text, pattern), number=10)


if __name__ == "__main__":
    text1 = read_file("article1.txt")
    text2 = read_file("article2.txt")

    real_pattern = "рекомендаційної системи"
    fake_pattern = "abcdefghxyz"

    algorithms = [
        ("Boyer-Moore", boyer_moore),
        ("KMP", kmp),
        ("Rabin-Karp", rabin_karp)
    ]

    for name, text in [("Article 1", text1), ("Article 2", text2)]:
        print(f"\n{name}")
        for algo_name, algo in algorithms:
            t_real = measure_time(algo, text, real_pattern)
            t_fake = measure_time(algo, text, fake_pattern)
            print(f"{algo_name}: real={t_real:.6f}s, fake={t_fake:.6f}s")
