"""Une juego.html y PeerJS en un único index.html. Uso: python3 construir.py"""
from pathlib import Path
d=Path(__file__).parent
lib=(d/'peerjs.min.js').read_text().replace('</script','<\\/script')
lib='\n'.join(l for l in lib.splitlines() if not l.startswith('//# sourceMappingURL'))
s=(d/'juego.html').read_text(); assert s.count('<!--PEERJS-->')==1
(d.parent/'index.html').write_text(s.replace('<!--PEERJS-->','<script>'+lib+'</script>'))
