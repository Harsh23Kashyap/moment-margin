"""Own formulas for a source-specific fixed-gradient audit."""
import math
import numpy as np

def weights(beta,steps):
    powers=beta**np.arange(steps-1,-1,-1,dtype=np.float64)
    return (1-beta)/(1-beta**steps)*powers

def source_radius(beta,steps,phi,alpha,factor=4):
    decay_sum=(1-beta**(2*steps))/(1-beta**2)
    nu=factor*phi*math.sqrt(decay_sum)
    scale=4*phi
    log=math.log(2/alpha)
    gaussian=math.sqrt(2*nu*nu*log)
    delta=gaussian if gaussian<=nu*nu/scale else 2*scale*log
    return (1-beta)/(1-beta**steps)*delta

def full_radius(w,phi,alpha,gradient_bound):
    log=math.log(4/alpha)
    squared=float(w@w)
    linear=math.sqrt(8*gradient_bound**2*phi*squared*log)
    quadratic=2*phi*math.sqrt(squared*log)+2*float(w.max())*phi*log
    return linear+quadratic

def normal_cdf(x):
    return .5*math.erfc(-x/math.sqrt(2))

def normal_interval(lo,hi):
    # Avoid subtracting two CDF values close to1.
    if lo>0:return .5*(math.erfc(lo/math.sqrt(2))-math.erfc(hi/math.sqrt(2)))
    return normal_cdf(hi)-normal_cdf(lo)

def single_step_tail(g,phi,radius):
    sd=math.sqrt(phi)
    upper=g*g+phi+radius
    root=math.sqrt(max(0,upper))
    outside=normal_cdf((-root-g)/sd)+.5*math.erfc((root-g)/(sd*math.sqrt(2)))
    lower=g*g+phi-radius
    inside=0.0 if lower<=0 else normal_interval((-math.sqrt(lower)-g)/sd,(math.sqrt(lower)-g)/sd)
    return outside+inside

def wilson(count,total,z=1.959963984540054):
    p=count/total;denom=1+z*z/total
    center=(p+z*z/(2*total))/denom
    width=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/denom
    return [max(0,center-width),min(1,center+width)]
