import ast
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import os
from pathlib import Path
import re
from shutil import copyfile
import subprocess
import sys
import tempfile
from textwrap import dedent, indent
import tokenize

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'Final Project Python'
DOWNLOADS = ROOT / 'downloads'


def build(path, work):
    folder = path.relative_to(SOURCE).parts[0]
    number, author = folder.split(' - ', 1)
    name = number + '-' + re.sub(r'[^a-z0-9]+', '-', author.lower()).strip('-')
    job = work / name
    job.mkdir()
    with tokenize.open(path) as source:
        code = source.read()

    # Fix startup and callback errors in the packaged copy.
    if number in {'33', '39'}:
        code = code.replace('    data = ( ', '    data = {', 1)
        start = code.index('    data = {')
        history = code.index('elif pilihan == "2":')
        items = code.index('        else:', history)
        exit_menu = code.index(' elif pilihan == "3":', items)
        code = (
            code[:start]
            + '        data = {\n'
            + '            "nama": nama,\n'
            + '            "tanggal": tanggal,\n'
            + '            "catatan": catatan,\n'
            + '        }\n'
            + '        riwayat.append(data)\n'
            + '        print("\\nData berhasil disimpan")\n\n'
            + indent(code[history:items], '    ')
            + code[items:exit_menu]
            + '    elif pilihan == "3":\n'
            + '        print("\\nTerima kasih telah merawat tanaman")\n'
            + '        break\n'
            + '    else:\n'
            + '        print("pilihan tidak valid!")\n'
        )
    if number == '16':
        code = dedent(code)
    if number == '08':
        code = code.replace('    buah = int(input3.get())',
                            '    buah = int(input3.get())\n    rata = buah / tanaman if tanaman > 0 else 0', 1)
    if number == '12':
        code = code.rstrip() + '\napp.mainloop()\n'

    tree = ast.parse(code, filename=path.name)
    compile(tree, path.name, 'exec')
    imports = {
        alias.name.split('.')[0]
        for node in ast.walk(tree) if isinstance(node, ast.Import)
        for alias in node.names
    }
    imports.update(
        node.module.split('.')[0] for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module
    )
    gui = bool(imports & {'tkinter', 'customtkinter', 'turtle'})
    entry = job / 'app.py'
    entry.write_text(code, encoding='utf-8')

    command = [
        sys.executable, '-m', 'PyInstaller', '--onefile', '--noconfirm', '--noupx',
        '--log-level', 'WARN', '--name', name, '--distpath', str(job / 'dist'),
        '--workpath', str(job / 'work'), '--specpath', str(job),
        '--windowed' if gui else '--console',
    ]
    if 'customtkinter' in imports:
        package = Path(importlib.util.find_spec('customtkinter').origin).parent
        command += ['--add-data', f'{package}:customtkinter']
    env = {**os.environ, 'PYINSTALLER_CONFIG_DIR': str(job / 'cache')}
    subprocess.run([*command, str(entry)], cwd=job, env=env, check=True)
    copyfile(job / 'dist' / f'{name}.exe', DOWNLOADS / f'{name}.exe')
    print(f'Built {name}.exe', flush=True)


if __name__ == '__main__':
    DOWNLOADS.mkdir(exist_ok=True)
    sources = sorted(path for path in SOURCE.rglob('*.py') if path.is_file())
    if sys.argv[1:]:
        sources = [path for path in sources if path.relative_to(SOURCE).parts[0].split(' - ', 1)[0] in sys.argv[1:]]
    with tempfile.TemporaryDirectory(prefix='.exe-build-', dir=ROOT) as folder:
        with ThreadPoolExecutor(max_workers=6) as pool:
            jobs = [pool.submit(build, path, Path(folder)) for path in sources]
            for job in jobs:
                job.result()
