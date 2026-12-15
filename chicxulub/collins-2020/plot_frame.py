from optparse import OptionParser
import numpy as np
import matplotlib.pyplot as plt

# Read the user options
parser = OptionParser()
parser.add_option("-V", "--vel", dest="vel", default=12, type=int,
                  help="Velocity")
parser.add_option("-a", "--angle", dest="angle", default=60, type=int,
                  help="Angle")
parser.add_option("-t", "--time", dest="time", default='0', type=str,
                  help="Time")
(options, args) = parser.parse_args()


class Timestep():
    '''
    An object to store all information read from the timestep datafile (.npz file)
    '''

    def __init__(self, angle, velocity, time):

        # Read the datafile into memory
        if time != 'final':
            time = '{:05d}'.format(int(time))
        self.fname = 'A{:2d}_v{:2d}_t{:5s}.npz'.format(angle, velocity, time)
        tstep = np.load(self.fname)

        # Some fields can be stored as they are
        self.cmc = tstep['cmc']  # Concentration of material in the cell
        self.Pre = tstep['Pre']  # Cell pressure
        self.Tmp = tstep['Tmp']  # Cell temperature
        self.Den = tstep['Den']  # Cell density
        self.Sie = tstep['Sie']  # Cell specific internal energy

        # Grid information: nodal coordinates
        self.x = tstep['x']
        self.y = tstep['y']
        self.z = tstep['z']
        # Grid information: cell centered coordinates
        self.xc = tstep['xc']
        self.yc = tstep['yc']
        self.zc = tstep['zc']

        # Tracer information
        self.xmark = tstep['xmark']  # Tracer x-location
        self.ymark = tstep['ymark']  # Tracer y-location
        self.zmark = tstep['zmark']  # Tracer z-location
        self.TrP = tstep['TrP']      # Tracer peak pressure
        self.TrPfinal = tstep['TrPfinal']  # Tracer peak pressure in final timestep of model

        # Tracer ID lists
        self.fftrPR = tstep['fftrPR'].astype(int)  # Peak ring tracers on the symmetry plane
        self.melttr = tstep['melttr'].astype(int)  # Melt tracers
        self.imptr = tstep['imptr'].astype(int)    # Impactor tracers

        fftr = tstep['fftr'].astype(int)           # Front face tracers
        sedtr = tstep['sedtr'].astype(int)         # Sediment tracers
        gridtr = tstep['gridtr'].astype(int)       # Grid tracers

        # Identify any tracers that are in empty cells:
        tracers_to_delete = []
        for i, j in enumerate(fftr):
            #Identify x-y-z cell index of tracer:
            [ii, jj, kk] = self.findTracerCell(j)
            # If this cell is empty, we need to delete this tracer from the lists
            if (self.cmc[0][ii, jj, kk] < 0.001):
                tracers_to_delete.append(j)

        # Now edit the tracer lists to remove stuck tracers. . .
        self.fftr = np.array([j for j in fftr if j not in tracers_to_delete]).astype(int)
        self.gridtr = np.array([j for j in gridtr if j not in tracers_to_delete]).astype(int)
        self.sedtr = np.array([j for j in sedtr if j not in tracers_to_delete]).astype(int)

    def findTracerCell(self, trID):
        '''
        Find the i, j, k indices of the cell containing the tracer with index trID
        '''
        i = np.argmin(abs(self.xc[:, 0, 0] - self.xmark[trID]))
        j = np.argmin(abs(self.yc[0, :, 0] - self.ymark[trID]))
        k = np.argmin(abs(self.zc[0, 0, :] - self.zmark[trID]))
        return [i, j, k]


# Read the data from the data file
step = Timestep(options.angle, options.vel, options.time)

# zorders - used for arranging elements on the plot
zgrid = -2
zprng = -3
zmelt = -4
zseds = -5
zcont = -6
zpmsh = -7

melt_pressure = 60.

# Set up the figure
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlabel('x [km]')
ax.set_ylabel('z [km]')
ax.set_ylim(-45, 25)
ax.set_xlim(-85, 80)

# Plot material colours
matshade = step.cmc[1][:, 0, :] * 2. + step.cmc[2][:, 0, :] * 3.
p1 = ax.pcolormesh(step.x[:, 0, :], step.z[:, 0, :],
                   matshade, cmap='gray_r', vmin=0., vmax=4., zorder=zpmsh)

# Plot material boundaries
for mat in (0, 1, 2):
    ax.contour(step.xc[:, 0, :], step.zc[:, 0, :], step.cmc[mat][:, 0, :],
               levels=[0.5], colors='k', linewidths=1, zorder=zcont)

# Plot the sediments
ax.plot(step.xmark[step.sedtr], step.zmark[step.sedtr],
        mfc='sandybrown', mec='None', marker='.', linestyle='None',
        markersize=2.5, zorder=zseds)

# Plot the peak ring tracers. Do not plot melted or impactor tracers
peakring = np.setdiff1d(step.fftrPR, step.melttr)
peakring = np.setdiff1d(peakring, step.imptr)
q = ax.scatter(step.xmark[peakring], step.zmark[peakring],
               c=step.TrPfinal[peakring]*1e-9, cmap='Blues',
               vmin=0, vmax=melt_pressure, s=2.5, linewidths=0, zorder=zprng)

# Plot the melted tracers. Do not plot impactor tracers
melted = np.intersect1d(step.fftr, step.melttr)
melted = np.setdiff1d(melted, step.imptr)
ax.plot(step.xmark[melted], step.zmark[melted],
        mfc='red', mec='None', marker='.',
        markersize=2, linestyle='None', zorder=zmelt)

# Plot the tracer grid
ax.plot(step.xmark[step.gridtr], step.zmark[step.gridtr],
        mfc='k', mec='None', marker='.',
        linestyle='None', markersize=1, zorder=zgrid)

# Add a colorbar
axcb = fig.add_axes((0.12, 0.94, 0.3, 0.02))
cb = plt.colorbar(q, cax=axcb, orientation='horizontal')
cb.set_label('Tracer Peak Pressure [GPa]')

# Rasterize tracer and grid to help keep filesize low
ax.set_rasterization_zorder(-1)

# Set margins
fig.subplots_adjust(left=0.12, right=0.95, bottom=0.06, top=0.98, hspace=0.12)

# Save figure
fig.savefig('{}.pdf'.format(step.fname[:-4]), dpi=600)
