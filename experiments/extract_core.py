# index.html의 시뮬레이션 코어(DOM 없는 부분)를 core.js로 뽑아 Node.js에서 실험할 수 있게 한다.
import pathlib
s = (pathlib.Path(__file__).parent.parent / 'index.html').read_text(encoding='utf-8')
a = s.index('const N=64'); b = s.index("const cv=$('cv')")
core = s[a:b].replace("const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;", "const reduce=true;")
(pathlib.Path(__file__).parent / 'core.js').write_text(core, encoding='utf-8')
print('core.js written')
