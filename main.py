import os

IN = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
OUT = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'


def count_line(line):
    parts = line.split(b'"')
    total = 1
    for i in range(0, len(parts), 2):
        total += parts[i].count(b',')
    return total


def run():
    name = os.listdir(IN)[0]
    with open(IN + '/' + name, 'rb') as f:
        data = f.read()
    if data.endswith(b'\n'):
        data = data[:-1]
    answers = b'\n'.join(str(count_line(l)).encode() for l in data.split(b'\n'))
    stem = name[:name.rfind('.')] if '.' in name else name
    with open(OUT + '/' + stem + '.out', 'wb') as f:
        f.write(answers + b'\n')


run()
