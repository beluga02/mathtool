"""Замеры времени сортировок (п. 3.2): python benchmark.py"""
import os
import re
import subprocess
import sys

SIZES = [1000, 3000, 10000]
METHODS = ["bubble", "selection", "insertion", "counting", "quick", "merge", "heap"]
RUNS = 3
SEED = 1
TIME_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?(?:[eE][-+]?[0-9]+)?)\s*$",
                     re.MULTILINE)


def run_mathtool(*args):
    """Запускает mathtool.py с аргументами; возвращает CompletedProcess."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, "mathtool.py", *args],
        capture_output=True, text=True, encoding="utf-8", env=env)


def make_input(n):
    """Создаёт файл data_<n>.txt командой fill с --seed 1."""
    path = f"data_{n}.txt"
    result = run_mathtool("fill", "-c", str(n), "--seed", str(SEED), "-o", path)
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    return path


def sort_once(method, input_path, output_path):
    """Один запуск sort; возвращает время сортировки из stdout (секунды)."""
    result = run_mathtool("sort", "-m", method, "-i", input_path,
                          "-o", output_path)
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    match = TIME_RE.search(result.stdout)
    if not match:
        raise RuntimeError(
            f"нет строки со временем\nSTDOUT: {result.stdout!r}\n"
            f"STDERR: {result.stderr!r}")
    return float(match.group(1))


def read_text(path):
    """Читает файл целиком для сравнения результатов."""
    with open(path, encoding="utf-8") as f:
        return f.read()


def results_match(paths):
    """True, если содержимое всех файлов совпадает."""
    texts = [read_text(p) for p in paths]
    return all(t == texts[0] for t in texts)


def benchmark_size(n):
    """Замеры всех методов для размера n; возвращает строки таблицы."""
    input_path = make_input(n)
    rows, outputs = [], []
    for method in METHODS:
        output_path = f"result_{n}_{method}.txt"
        outputs.append(output_path)
        times = [sort_once(method, input_path, output_path)
                 for _ in range(RUNS)]
        rows.append((n, method, times, sum(times) / len(times)))
    if not results_match(outputs):
        print(f"ВНИМАНИЕ: результаты для n={n} не совпадают!", file=sys.stderr)
    return rows


def format_table(rows):
    """Форматирует строки в текстовую таблицу (21 строка данных)."""
    header = ["Количество", "Метод"] + [f"t{i}" for i in range(1, RUNS + 1)]
    header.append("Среднее")
    lines = ["\t".join(header)]
    for n, method, times, mean in rows:
        cells = [str(n), method] + [f"{t:.6f}" for t in times] + [f"{mean:.6f}"]
        lines.append("\t".join(cells))
    return "\n".join(lines)


def append_to_tests(table, path="tests.txt"):
    """Дописывает таблицу в конец tests.txt."""
    with open(path, "a", encoding="utf-8") as f:
        f.write("\nТаблица замеров (секунды)\n" + table + "\n")


def main():
    rows = []
    for n in SIZES:
        rows.extend(benchmark_size(n))
    table = format_table(rows)
    print(table)
    append_to_tests(table)


if __name__ == "__main__":
    main()