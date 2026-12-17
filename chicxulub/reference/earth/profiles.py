"""Reference columns and PREM, using SI unless named otherwise."""
from math import pi, exp, sqrt, isfinite
from scipy.integrate import solve_ivp, quad

G = 9.80665
RD = 287.05287
LAYERS = [(11000,-.0065), (20000,0), (32000,.001), (47000,.0028),
          (51000,0), (71000,-.0028), (84852,-.002)]


def air(height_m, temperature_K=288.15, pressure_Pa=101325.):
    """Dry hydrostatic column. Height is geopotential above the column base."""
    h, t, p = height_m, temperature_K, pressure_Pa
    if not (0 <= h <= 84852 and 200 <= t <= 350 and 0 < p <= 2e5):
        raise ValueError("Outside reference column bounds")
    base = 0
    for top, lapse in LAYERS:
        dz = min(h, top)-base
        t1 = t+lapse*dz
        p *= (t1/t)**(-G/(RD*lapse)) if lapse else exp(-G*dz/(RD*t))
        t, base = t1, top
        if h <= top:
            break
    return dict(temperature_K=t, pressure_Pa=p, density_kg_m3=p/(RD*t),
                sound_m_s=sqrt(1.4*RD*t), column_below_kg_m2=(pressure_Pa-p)/G)


def seawater(s, t, bar):
    """UNESCO EOS-80. Practical salinity, IPTS-68 Celsius, gauge bar."""
    if not (0 <= s <= 42 and -2 <= t <= 40 and 0 <= bar <= 1000):
        raise ValueError("Outside EOS-80 benchmark bounds")
    w = 999.842594+t*(.06793952+t*(-.00909529+t*(.0001001685+t*(-1.120083e-6+t*6.536332e-9))))
    a = .824493+t*(-.0040899+t*(7.6438e-5+t*(-8.2467e-7+t*5.3875e-9)))
    b = -.00572466+t*(.00010227-t*1.6546e-6)
    rho = w+s*(a+b*sqrt(s)+.00048314*s)
    k0 = (19652.21+t*(148.4206+t*(-2.327105+t*(.01360477-t*5.155288e-5)))
          +s*(54.6746+t*(-.603459+t*(.0109987-t*6.167e-5)))
          +s**1.5*(.07944+t*(.016483-t*.00053009)))
    k1 = (3.239908+t*(.00143713+t*(.000116092-t*5.77905e-7))
          +s*(.0022838+t*(-1.0981e-5-t*1.6078e-6))+.000191075*s**1.5)
    k2 = (8.50935e-5+t*(-6.12293e-6+t*5.2787e-8)
          +s*(-9.9348e-7+t*(2.0816e-8+t*9.1697e-10)))
    return rho/(1-bar/(k0+bar*(k1+bar*k2)))


def water(depth_m, surface_C=25., deep_C=4., scale_m=700., salinity=35.):
    """Illustrative thermal stratification and pressure from dP/dz = rho*g."""
    if not (0 <= depth_m <= 8500 and 0 < scale_m and isfinite(scale_m)):
        raise ValueError("Invalid depth or decay scale")
    def temperature(z):
        return deep_C + (surface_C-deep_C)*exp(-z/scale_m)
    def gradient(z, p):
        return [G*seawater(salinity, temperature(z), p[0]/1e5)]
    sol = solve_ivp(gradient, (0,depth_m), [0.], rtol=1e-10, atol=1e-6)
    if not sol.success:
        raise ValueError(sol.message)
    p = float(sol.y[0,-1])
    return dict(temperature_C68=temperature(depth_m), practical_salinity=salinity,
                gauge_Pa=p, density_kg_m3=seawater(salinity,temperature(depth_m),p/1e5),
                column_kg_m2=p/G)


# PREM Table I, upper radius km, density g/cm³, Vp and Vs km/s.
# Polynomial coefficients in increasing powers of normalized radius.
LM = (7.9565,-6.4761,5.5283,-3.0807)
PREM = [
    (1221.5,(13.0885,0,-8.8381),(11.2622,0,-6.364),(3.6678,0,-4.4475)),
    (3480,(12.5815,-1.2638,-3.6426,-5.5281),(11.0487,-4.0362,4.8023,-13.5732),(0,)),
    (3630,LM,(15.3891,-5.3181,5.5242,-2.5514),(6.9254,1.4672,-2.0834,.9783)),
    (5600,LM,(24.952,-40.4673,51.4832,-26.6419),(11.1671,-13.7818,17.4575,-9.2777)),
    (5701,LM,(29.2766,-23.6027,5.5242,-2.5514),(22.3459,-17.2473,-2.0834,.9783)),
    (5771,(5.3197,-1.4836),(19.0957,-9.8672),(9.9839,-4.9324)),
    (5971,(11.2494,-8.0298),(39.7027,-32.6166),(22.3512,-18.5856)),
    (6151,(7.1089,-3.8045),(20.3926,-12.2569),(8.9496,-4.4597)),
    (6346.6,(2.691,.6924),(4.1875,3.9382),(2.1519,2.3481)),
    (6356,(2.9,),(6.8,),(3.9,)), (6368,(2.6,),(5.8,),(3.2,)),
    (6371,(1.02,),(1.45,),(0,))]


def prem(radius_km):
    if not 0 <= radius_km <= 6371:
        raise ValueError("Outside Earth")
    _, *coeffs = next(row for row in PREM if radius_km <= row[0])
    rho, vp, vs = [1000*sum(c*(radius_km/6371)**i for i,c in enumerate(poly))
                   for poly in coeffs]
    return dict(density_kg_m3=rho, vp_m_s=vp, vs_m_s=vs,
                shear_Pa=rho*vs**2, bulk_Pa=rho*(vp**2-4*vs**2/3))


def interior():
    def integrate(fn):
        return quad(fn,0,6371,points=[row[0] for row in PREM[:-1]])[0]
    return dict(mass_kg=4*pi*1e9*integrate(lambda r:r*r*prem(r)["density_kg_m3"]),
                radial_P_diameter_s=2000*integrate(lambda r:1/prem(r)["vp_m_s"]))
