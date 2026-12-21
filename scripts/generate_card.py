#!/usr/bin/env python3
"""Generate a dark Japanese card with mora-aware pitch geometry."""
from __future__ import annotations
import argparse, html
from pathlib import Path
SMALL=set('ゃゅょぁぃぅぇぉゎャュョァィゥェォヮ')
def morae(s):
    out=[]
    for ch in s.strip():
        if out and (ch in SMALL or ch=='ー'): out[-1]+=ch
        else: out.append(ch)
    return out
def esc(s): return html.escape(s,quote=True)
def gold(cells,a):
    if a is None: return ''.join(cells)
    if a==0: return cells[0]+'↗'+''.join(cells[1:])
    n=min(a,len(cells)); return ''.join(cells[:n])+'↘'+''.join(cells[n:])
def make(word,reading,pron,meaning,jlpt,accent,out):
    cells=morae(reading); w=86; start=450-len(cells)*w/2; contour=''
    if accent is not None and cells:
        b=start+(w if accent==0 else min(accent,len(cells))*w)
        path=(f'M {start:.1f} 520 H {b:.1f} V 390 H {start+len(cells)*w:.1f}' if accent==0 else f'M {start:.1f} 390 H {b:.1f} V 520 H {start+len(cells)*w:.1f}')
        contour=f'<path d="{path}" fill="none" stroke="#ff4d5a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    at='정보 없음' if accent is None else str(accent); typ='정보 없음' if accent is None else ('平板' if accent==0 else '頭高' if accent==1 else '中高/尾高')
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1125"><rect width="900" height="1125" fill="#17191f"/><rect x="34" y="34" width="832" height="1057" rx="28" fill="#20242c" stroke="#4d5666" stroke-width="5"/><text x="450" y="270" text-anchor="middle" fill="#69a7ff" font-family="Hiragino Sans GB, sans-serif" font-size="180" font-weight="700">{esc(word)}</text><text x="450" y="475" text-anchor="middle" fill="#e6e9ef" font-family="Hiragino Sans GB, sans-serif" font-size="86">{esc(reading)}</text>{contour}<text x="450" y="585" text-anchor="middle" fill="#aeb7c6" font-family="Hiragino Sans GB, sans-serif" font-size="48">{esc(pron)}</text><rect x="242" y="655" width="416" height="84" rx="42" fill="#4b5565"/><text x="450" y="713" text-anchor="middle" fill="#fff" font-family="Arial, sans-serif" font-size="42" font-weight="700">JLPT {esc(jlpt)}</text><text x="450" y="840" text-anchor="middle" fill="#f3c969" font-family="Hiragino Sans GB, sans-serif" font-size="52">{esc(gold(cells,accent))}</text><text x="450" y="905" text-anchor="middle" fill="#c7ceda" font-family="Hiragino Sans GB, sans-serif" font-size="32">고저 악센트 {at} · {typ}</text><line x1="225" y1="960" x2="675" y2="960" stroke="#4d5666" stroke-width="3"/><text x="450" y="1040" text-anchor="middle" fill="#f0f2f5" font-family="Hiragino Sans GB, sans-serif" font-size="54">{esc(meaning)}</text></svg>'''
    Path(out).write_text(svg,encoding='utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('word'); p.add_argument('reading'); p.add_argument('pron'); p.add_argument('meaning'); p.add_argument('--jlpt',default='정보 없음'); p.add_argument('--accent',type=int); p.add_argument('--out',default='card.svg'); a=p.parse_args(); make(a.word,a.reading,a.pron,a.meaning,a.jlpt,a.accent,a.out)
