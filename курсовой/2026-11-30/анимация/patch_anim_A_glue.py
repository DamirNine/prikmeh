# -*- coding: utf-8 -*-
"""30.11 (пользователь): анимация обратно — головка ползуна на клею и направляющая с верхними планками (деталь 5, вариант А).
Шаблон — исходный anim_template.html из 2026-11-21 (клей + планки), build_anim.py — из 2026-11-23 (пути к 2026-11-21),
здесь в нём: направляющая 5 вместо 5Б, ползун и головка — STL под клей из git (до коммита 86252f6, папка «детали под клей»).
Запуск: python patch_anim_A_glue.py && python build_anim.py"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
fn = os.path.join(HERE, "build_anim.py")
s = io.open(fn, encoding="utf-8").read()
pairs = [
    ('("guide", "5Б Направляющая без планок (вариант Б)", "Направляющая", "#5b7896")', '("guide", "5 Направляющая", "Направляющая", "#5b7896")'),
    ('"guide": (43.0, 32.753, 61.0)', '"guide": (43.0, 97.0, 61.0)'),
    ('    tri = read_stl(os.path.join(STL, fname + ".stl"))',
     '    glue = os.path.join(HERE, "детали под клей", fname + ".stl")          # ползун и головка — под клей, не на резьбе\n'
     '    tri = read_stl(glue if os.path.exists(glue) else os.path.join(STL, fname + ".stl"))'),
]
for a, b in pairs:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
io.open(fn, "w", encoding="utf-8").write(s)
print("ok")
