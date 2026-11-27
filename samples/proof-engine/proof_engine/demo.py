from dataclasses import dataclass
from pathlib import Path
import sympy as s

a,b,c,x,y=s.symbols('a b c x y', real=True)
@dataclass(frozen=True)
class Eq:
    lhs: s.Expr
    rhs: s.Expr
    def latex(self): return s.latex(self.lhs)+' = '+s.latex(self.rhs)
    def lean(self): return f'{emit(self.lhs)} = {emit(self.rhs)}'
def emit(e):
    if e.is_Symbol or e.is_Integer: return str(e)
    if e.is_Add: return '('+' + '.join(map(emit,e.args))+')'
    if e.is_Mul: return '('+' * '.join(map(emit,e.args))+')'
    raise ValueError(f'Unsupported expression: {e}')
def sub(e,t): return s.Add(e,s.Mul(-1,t,evaluate=False),evaluate=False)
class Proof:
    def __init__(self,name,variables,hyp,nonzero=()):
        self.name,self.variables,self.hyp,self.nonzero=name,variables,hyp,nonzero
        self.steps=[(hyp,'Hypothesis','')]
    def subtract(self,t):
        e=self.steps[-1][0]; self.steps.append((Eq(sub(e.lhs,t),sub(e.rhs,t)),f'Subtract {t} from both sides',f'by linear_combination h{len(self.steps)-1}'))
    def simplify(self):
        e=self.steps[-1][0]; self.steps.append((Eq(s.simplify(e.lhs),s.simplify(e.rhs)),'Polynomial normalization',f'by linear_combination h{len(self.steps)-1}'))
    def cancel(self,f):
        if f not in self.nonzero: raise ValueError(f'Missing assumption: {f} ≠ 0')
        e=self.steps[-1][0]; l,r=map(s.expand,(e.lhs,e.rhs)); ql,rl=s.div(l,f,f); qr,rr=s.div(r,f,f)
        if rl!=0 or rr!=0: raise ValueError('Not an exact polynomial factor')
        if l!=f*ql or r!=f*qr: raise ValueError('Unsupported factorization')
        self.steps.append((Eq(ql,qr),f'Cancel nonzero {f}',f'by\n    apply mul_left_cancel₀ hnz{self.nonzero.index(f)}\n    linear_combination h{len(self.steps)-1}'))
    def lean(self):
        assumptions=' '.join(f'(hnz{i} : {emit(f)} ≠ 0)' for i,f in enumerate(self.nonzero))
        out=[f'theorem {self.name} ({" ".join(map(str,self.variables))} : ℝ) (h0 : {self.hyp.lean()}) {assumptions} : {self.steps[-1][0].lean()} := by']
        for i,(e,_,p) in enumerate(self.steps[1:],1): out.append(f'  have h{i} : {e.lean()} := {p}')
        return '\n'.join(out+[f'  exact h{len(self.steps)-1}'])
    def markdown(self):
        return '\n'.join([f'## {self.name}', 'Domain: real numbers.', 'Nonzero assumptions: '+(', '.join(map(str,self.nonzero)) or 'none')]+[f'{i}. {rule}: $${e.latex()}$$' for i,(e,rule,_) in enumerate(self.steps)])

def main():
    p=Proof('subtract_example',(a,b,c),Eq(a+b,c)); p.subtract(b); p.simplify(); assert p.steps[-1][0]==Eq(a,c-b)
    bad=Proof('invalid_cancel',(a,x,y),Eq(a*x,a*y))
    try: bad.cancel(a)
    except ValueError as e: print('PASS rejected invalid cancellation:',e)
    else: raise AssertionError('Unsound cancellation accepted')
    assert (a*x-a*y).subs({a:0,x:2,y:7})==0 and (x-y).subs({x:2,y:7})!=0
    q=Proof('cancel_example',(a,x,y),Eq(a*x,a*y),(a,)); q.cancel(a); assert q.steps[-1][0]==Eq(x,y)
    root=Path(__file__).parent
    (root/'Generated.lean').write_text('import Mathlib\n\n'+'\n\n'.join(z.lean() for z in (p,q))+'\n\n#print axioms subtract_example\n#print axioms cancel_example\n')
    (root/'proof.md').write_text('# Generated mathematical record\n\nLean certification pending.\n\n'+'\n\n'.join(z.markdown() for z in (p,q)))
    print('PASS subtraction, normalization, guarded cancellation, counterexample; Lean source emitted (not compiled).')
if __name__=='__main__': main()
