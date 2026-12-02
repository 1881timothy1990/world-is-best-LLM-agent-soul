"""Small educational quantum/physics models; not a hardware simulator or research-grade solver."""
import math, cmath, json
H=6.62607015e-34  # exact SI Planck constant
HBAR=H/(2*math.pi)
C=299792458.0

def probabilities(state):
    state=tuple(complex(a) for a in state)
    if not state or len(state)&(len(state)-1): raise ValueError('state length must be power of two')
    p=[abs(a)**2 for a in state]
    if not all(math.isfinite(x) for x in p) or not math.isclose(sum(p),1,abs_tol=1e-10,rel_tol=0): raise ValueError('normalized finite state required')
    return p

def gate(state, matrix, target):
    probabilities(state); n=len(state).bit_length()-1
    if not 0<=target<n: raise ValueError('target outside state')
    if len(matrix)!=2 or any(len(row)!=2 for row in matrix): raise ValueError('2x2 matrix required')
    for i in range(2):
        for j in range(2):
            if abs(sum(complex(matrix[k][i]).conjugate()*matrix[k][j] for k in range(2))-(i==j))>1e-10: raise ValueError('unitary gate required')
    result=list(map(complex,state)); mask=1<<target
    for i in range(len(state)):
        if not i&mask:
            j=i|mask; a,b=state[i],state[j]
            result[i]=matrix[0][0]*a+matrix[0][1]*b
            result[j]=matrix[1][0]*a+matrix[1][1]*b
    probabilities(result); return tuple(result)

def cnot(state, control, target):
    probabilities(state); n=len(state).bit_length()-1
    if control==target or not 0<=control<n or not 0<=target<n: raise ValueError('distinct valid qubit indices required')
    out=[0j]*len(state)
    for i,a in enumerate(state):out[i^((1<<target) if i&(1<<control) else 0)]=a
    return tuple(out)

HADAMARD=((1/math.sqrt(2),1/math.sqrt(2)),(1/math.sqrt(2),-1/math.sqrt(2)))
X=((0,1),(1,0))
def bell_state(): return cnot(gate((1,0,0,0),HADAMARD,1),1,0)

def marginal(state,target):
    p=probabilities(state); n=len(state).bit_length()-1
    if not 0<=target<n:raise ValueError('invalid target')
    return [sum(x for i,x in enumerate(p) if bool(i&(1<<target))==bool(k)) for k in (0,1)]

def binary_entropy(p):
    if not math.isfinite(p) or not 0<=p<=1:raise ValueError('p in [0,1] required')
    return -sum(x*math.log2(x) for x in (p,1-p) if x)

def well_energy(n,mass,length):
    if not isinstance(n,int) or isinstance(n,bool) or n<1 or not math.isfinite(mass) or not math.isfinite(length) or mass<=0 or length<=0:raise ValueError('positive n, mass and length required')
    return n*n*math.pi**2*HBAR**2/(2*mass*length**2)

def lorentz_gamma(v):
    if not math.isfinite(v) or abs(v)>=C:raise ValueError('subluminal finite speed required')
    return 1/math.sqrt(1-(v/C)**2)

def flat_lcdm_distance(z,h0=70.,omega_m=.3,steps=1000):
    """Comoving radial distance (Mpc); flat matter+Lambda, ignores radiation. Illustrative parameters, not latest observational fit."""
    if not all(math.isfinite(x) for x in (z,h0,omega_m)) or z<0 or h0<=0 or not 0<=omega_m<=1 or not isinstance(steps,int) or steps<2 or steps%2:raise ValueError('invalid model parameters or Simpson step count')
    def f(x):return 1/math.sqrt(omega_m*(1+x)**3+1-omega_m)
    d=z/steps; total=f(0)+f(z)+sum((4 if i%2 else 2)*f(i*d) for i in range(1,steps))
    return (C/1000)/h0*d*total/3

if __name__=='__main__':
    b=bell_state();print(json.dumps({'scope':'educational ideal models, not hardware data','bell_probabilities':probabilities(b),'qubit0_marginal':marginal(b,0),'qubit1_marginal':marginal(b,1),'local_binary_entropy_bits':binary_entropy(.5),'flat_lcdm_z1_distance_mpc':flat_lcdm_distance(1)},indent=2))
