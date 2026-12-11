"""Reproduce the original teaching figures used in the Lesson 1.2 visual inventory."""
from argparse import ArgumentParser
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.colors import LightSource
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Rectangle
import numpy as np


BLUE, BRICK, OCHRE, NAVY = "#244fab", "#b74134", "#966000", "#17273a"
TEAL, GRID, PAPER = "#087e8b", "#d7e1eb", "#f7fbfd"
X = np.linspace(0, 1, 401)


def chart(ylabel="", xlabel="", rows=1):
    fig, axes = plt.subplots(rows, 1, figsize=(7.1, 2.85 + .8 * (rows - 1)), layout="constrained")
    fig.set_facecolor(PAPER)
    for ax in np.atleast_1d(axes):
        ax.set_facecolor(PAPER)
        ax.set_xlabel(xlabel, color=NAVY)
        ax.set_ylabel(ylabel, color=NAVY)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#63798b")
        ax.tick_params(colors=NAVY, labelsize=9)
        ax.grid(color=GRID, linewidth=.85)
        ax.set_axisbelow(True)
    return fig, axes


def legend(ax, **kwargs):
    ax.legend(frameon=False, labelcolor=NAVY, fontsize=9, **kwargs)


def wavefronts():
    fig = plt.figure(figsize=(8, 3.65), facecolor="#e8f4f6", layout="constrained")
    columns = fig.add_gridspec(1, 2, width_ratios=(1.1, 1))
    ax = fig.add_subplot(columns[0])
    grid = np.linspace(-1, 1, 440)
    u, v = np.meshgrid(grid, grid)
    r = np.hypot(u + .13, v - .11)
    height = .052 * np.sin(28 * r) * np.exp(-1.36*r)
    rgb = LightSource(azdeg=318, altdeg=28).shade(height, cmap=plt.cm.ocean, vert_exag=5)
    ax.imshow(rgb, extent=(-1, 1, -1, 1), interpolation="bilinear")
    ax.set_title("Circular wavefronts · top view", color=NAVY, fontsize=12, loc="left")
    ax.set_axis_off()
    ax = fig.add_subplot(columns[1])
    ax.set_axis_off()
    ax.set(xlim=(0, 1), ylim=(0, 1))
    for i, t in enumerate(np.linspace(.12, .9, 8)):
        ax.plot([t,t],[.56,.86], color=TEAL, linewidth=1.4, alpha=.42+.07*i)
    ax.annotate("", xy=(.89,.48), xytext=(.15,.48), arrowprops={"arrowstyle":"->","color":NAVY})
    ax.text(.05,.96,"Plane wavefronts · top view",color=NAVY,fontsize=12,va="top")
    ax.plot(X, .18 + .09*np.cos(5*np.pi*X), color=BLUE, linewidth=2)
    ax.axhline(.18, color=GRID, linewidth=.9)
    ax.text(.05,.34,"Surface displacement · side view",color=NAVY,fontsize=12)
    return fig


def particle_motion():
    fig, axes = chart(rows=2)
    x = np.linspace(.035,.965,40)
    for ax, kind in zip(axes, ("Transverse", "Longitudinal"), strict=True):
        ax.set(xlim=(0,1), ylim=(-.66,.72), yticks=[])
        ax.axhline(0,color=GRID)
        ax.set_title(kind, loc="left", color=NAVY, fontsize=12)
        if kind == "Transverse":
            ax.plot(X,.46*np.sin(4*np.pi*X), color=BLUE)
            ax.scatter(x,.46*np.sin(4*np.pi*x),s=16,color=BLUE)
            ax.annotate("",xy=(.375,.5),xytext=(.375,-.56),
                        arrowprops={"arrowstyle":"<->","color":BRICK,"lw":1.5})
        else:
            ax.scatter(x+.039*np.sin(4*np.pi*x),np.zeros_like(x),s=25,color=TEAL)
            ax.annotate("",xy=(.43,.37),xytext=(.25,.37),
                        arrowprops={"arrowstyle":"<->","color":BRICK,"lw":1.5})
        ax.annotate("",xy=(.92,.52),xytext=(.66,.52),arrowprops={"arrowstyle":"->","color":NAVY})
    axes[-1].set_xlabel("Position")
    return fig


def surface():
    fig, ax = chart("Surface height", "Position")
    for shift, color, label in ((0,BLUE,"Earlier profile"),(.35,TEAL,"Later profile")):
        ax.plot(X, np.cos(4*np.pi*(X-shift)), color=color,
                ls="--" if shift else "-", label=label, linewidth=2.3)
    ax.set_yticks([-1,0,1])
    legend(ax, loc="upper right")
    return fig


def travelling():
    fig, ax = chart("Relative displacement", "Position")
    for center, color, label in ((.22,BLUE,"Earlier"),(.52,TEAL,"Later"),(.8,BRICK,"Latest")):
        ax.plot(X,np.exp(-((X-center)/.09)**2),color=color,label=label, linewidth=2.2)
    legend(ax)
    return fig


def springs():
    fig, ax = chart()
    ax.set(xlim=(0,1), ylim=(.1,.95), xticks=[], yticks=[])
    ax.set_axis_off()
    positions = [.08,.24,.425,.62,.80,.95]
    for left,right in zip(positions,positions[1:]):
        b = np.linspace(left+.021,right-.021,120)
        ax.plot(b,.5+.071*np.sin(8*np.pi*np.linspace(0,1,120)),color=NAVY, linewidth=1.6)
    ax.scatter(positions,[.5]*len(positions),s=195,color=[TEAL,TEAL,BRICK,TEAL,TEAL,TEAL],zorder=3)
    ax.annotate("Propagation",xy=(.89,.77),xytext=(.54,.77),color=NAVY,
                arrowprops={"arrowstyle":"->","color":NAVY},va="center")
    ax.text(.425,.29,"Local displacement",ha="center",color=BRICK)
    ax.annotate("",xy=(.52,.39),xytext=(.34,.39),arrowprops={"arrowstyle":"<->","color":BRICK})
    return fig


def standing():
    fig, axes = chart("Displacement", rows=3)
    for n, ax in enumerate(axes,1):
        field=np.sin(n*np.pi*X)
        ax.plot(X,field,color=BLUE,linewidth=2.2)
        ax.plot(X,-field,color=TEAL,linewidth=1.5,ls="--")
        nodes=np.arange(n+1)/n
        ax.scatter(nodes,np.zeros(n+1),color=BRICK,s=25,zorder=3)
        ax.text(.04,.77,f"n = {n}",transform=ax.transAxes,color=NAVY)
        ax.set(ylim=(-1.12,1.12),yticks=[],xticks=[])
    axes[-1].set_xlabel("Position along fixed string")
    return fig


def interference():
    fig, axes = chart(rows=2)
    for ax, deg in zip(axes,(0,180),strict=True):
        y = np.sin(4*np.pi*X)
        z = np.sin(4*np.pi*X+np.deg2rad(deg))
        ax.plot(X,y,color=BLUE,label="Wave A",lw=1.8)
        ax.plot(X,z,color=BRICK,ls="--",label="Wave B",lw=1.7)
        ax.plot(X,y+z,color=NAVY,label="Sum",lw=2.4,alpha=.86)
        ax.set(ylim=(-2.2,2.2),ylabel=f"Δφ = {deg}°")
    legend(axes[0],ncols=3,loc="upper right")
    axes[-1].set_xlabel("Position")
    return fig


def plane_wave():
    fig, ax = chart()
    ax.set_axis_off()
    ax.set(xlim=(-.13,1.12),ylim=(-.31,.33))
    e=.17*np.sin(4*np.pi*X)
    ax.annotate("",xy=(1.08,0),xytext=(-.02,0),arrowprops={"arrowstyle":"->","color":NAVY})
    ax.plot(X,e,color=BLUE,linewidth=2.5,label="E · electric field")
    ax.plot(X+.44*e,-.43*e,color=BRICK,linewidth=2.3,ls="--",label="H · magnetic field")
    for i in np.linspace(.04,.95,17):
        field=.17*np.sin(4*np.pi*i)
        ax.plot([i,i],[0,field],color=BLUE,alpha=.24)
        ax.plot([i,i+.44*field],[0,-.43*field],color=BRICK,alpha=.33)
    ax.text(1.09,-.038,"z",color=NAVY,ha="right")
    legend(ax,loc="upper right")
    return fig


def resonance():
    fig, ax = chart("Transmission", "Round-trip phase / 2π")
    ax.plot(3*X, 1/(1+12*np.sin(np.pi*3*X)**2), color=BLUE, lw=2.5)
    ax.fill_between(3*X,0,1/(1+12*np.sin(np.pi*3*X)**2),color=BLUE,alpha=.12)
    ax.set_xticks([0,1,2,3])
    ax.set_ylim(0,1.1)
    return fig


def dispersion():
    fig, ax=chart("Angular frequency ω", "Wavenumber k")
    q=3*X
    slope=2.0
    ax.plot(q,q+.25*q*q,color=BLUE,lw=2.2,label="ω = k + 0.25 k²")
    ax.plot(q,(2+.25*4)/2*q,color=BRICK,ls="--",lw=1.8,label="Phase slope")
    ax.plot(q,3+slope*(q-2),color=OCHRE,ls=":",lw=2.2,label="Group slope")
    ax.scatter([2],[3],color=NAVY,zorder=3)
    ax.set_ylim(0,5.4)
    legend(ax)
    return fig


def scatter():
    fig, ax=chart()
    ax.set_axis_off()
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.add_patch(Rectangle((.5,.1),.18,.79,facecolor="#d9e8ef",edgecolor="#b2c9d6"))
    for label, start, end, color in (
        ("Incident",(.10,.52),(.49,.52),BLUE), ("Transmitted",(.68,.52),(.94,.52),TEAL),
        ("Reflected",(.48,.57),(.16,.78),BRICK), ("Scattered",(.62,.54),(.90,.83),OCHRE)
    ):
        ax.add_patch(FancyArrowPatch(start,end,arrowstyle="->",color=color,lw=2,mutation_scale=12))
        ax.text(end[0],end[1]+.05,label,color=color,ha="center")
    ax.text(.59,.24,"Storage /\nabsorption",ha="center",color=NAVY)
    return fig


def evanescent():
    fig,ax=chart("Field amplitude (relative)","Distance from interface")
    ax.plot(X,np.exp(-4.4*X),color=BLUE,lw=2.4,label="Evanescent decay")
    ax.fill_between(X,0,np.exp(-4.4*X),color=BLUE,alpha=.12)
    ax.axvline(0,color=NAVY,ls=":")
    ax.text(.065,.88,"amplitude ∝ exp(−κz)", transform=ax.transAxes,color=NAVY)
    ax.set_xlim(0,1)
    return fig


def optical_interface():
    fig,ax=chart()
    ax.set_axis_off()
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.axhspan(.08,.38,color="#d8eaf2")
    ax.axhline(.38,color=NAVY,linewidth=1.6)
    ax.annotate("",xy=(.5,.38),xytext=(.18,.12),arrowprops={"arrowstyle":"->","color":BLUE,"lw":2.2})
    ax.annotate("",xy=(.83,.12),xytext=(.5,.38),arrowprops={"arrowstyle":"->","color":BLUE,"lw":2.2})
    field=.45*np.exp(-4*(X-.5))
    ax.fill_between(X,.38,.38+field,where=X>=.5,color=TEAL,alpha=.22)
    ax.annotate("Parallel phase",xy=(.91,.51),xytext=(.56,.51),
                arrowprops={"arrowstyle":"->","color":TEAL},color=NAVY)
    ax.text(.06,.27,"Optical guide",color=NAVY)
    ax.text(.06,.68,"Sensing medium",color=NAVY)
    return fig


def retinal_oct():
    fig,ax=chart()
    ax.set_axis_off()
    ax.set(xlim=(0,1),ylim=(0,1))
    for color, base, width in ((TEAL,.49,.06),(BLUE,.39,.075),(NAVY,.25,.07),(OCHRE,.16,.03)):
        y=base+.12*(X-.50)**2+.035*np.cos(2*np.pi*X)
        ax.fill_between(X,y,y-width,color=color,alpha=.55)
    for i in (.27,.44,.61,.78):
        ax.annotate("",xy=(i,.48),xytext=(i,.83),arrowprops={"arrowstyle":"->","color":BRICK,"ls":"--"})
    ax.text(.05,.87,"Depth-resolved optical backscatter",color=NAVY)
    ax.text(.05,.055,"Layered sample · OCT concept diagram",color=NAVY,fontsize=9)
    return fig


def action_potential():
    fig,ax=chart("Membrane signal (relative)", "Time")
    sigmoid = lambda x, center, sharpness: 1 / (1 + np.exp(-sharpness*(x-center)))
    trace = 1.1*(sigmoid(X,.36,65)-sigmoid(X,.48,32))-.22*(sigmoid(X,.50,30)-sigmoid(X,.71,22))
    ax.plot(X,trace,color=BRICK,lw=2.4)
    ax.axhline(0,color=NAVY,ls=":")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(.61,.84,"Schematic action potential",transform=ax.transAxes,color=NAVY)
    return fig


def shear():
    fig,ax=chart()
    ax.set_axis_off()
    ax.set(xlim=(0,1),ylim=(0,1))
    for j in np.linspace(.25,.68,5):
        curve=j+.075*np.exp(-((X-.53)/.22)**2)*np.sin(10*np.pi*(X-.53))
        ax.plot(X,curve,color=BLUE,lw=1.8,alpha=.76)
        pts=np.arange(1,18)/18
        ax.scatter(pts,np.interp(pts,X,curve),color=TEAL,s=17)
    ax.annotate("Shear-wave propagation",xy=(.9,.84),xytext=(.30,.84),
                arrowprops={"arrowstyle":"->","color":NAVY},color=NAVY)
    return fig


def eeg():
    fig,ax=chart("Relative voltage", "Time (s)")
    time=2*X
    trace=.62*np.sin(2*np.pi*10*time)+.22*np.sin(2*np.pi*4*time+.28)
    ax.plot(time,trace,color=TEAL,lw=2)
    ax.set_yticks([])
    ax.set_title("Illustrative electrical recording",loc="left",color=NAVY)
    return fig


def cable_attenuation():
    fig,ax=chart("Normalized voltage", "Distance along fibre")
    for rate,c,style,label in ((1.5,BLUE,"-","Longer length constant"),(3.2,BRICK,"--","Shorter length constant")):
        ax.plot(X,np.exp(-rate*X),color=c,ls=style,lw=2.3,label=label)
    legend(ax)
    return fig


def echo():
    fig,ax=chart("Signal (relative)","Time (µs)")
    t=np.linspace(0,80,1500)
    for center, peak, color, label in ((7,1,BLUE,"Transmit"),(57,.52,BRICK,"Echo")):
        pulse=peak*np.exp(-((t-center)/3)**2)*np.cos(8*(t-center))
        ax.plot(t,pulse,color=color,lw=1.7,label=label)
    ax.annotate("Round-trip delay",xy=(57,.72),xytext=(9,.72),color=NAVY,
                arrowprops={"arrowstyle":"<->","color":NAVY})
    legend(ax,loc="lower right")
    return fig


def pulse_echo_path():
    fig,ax=chart()
    ax.set_axis_off()
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.add_patch(Rectangle((.14,.29),.1,.42,facecolor="#c5dbe5",edgecolor=NAVY))
    ax.add_patch(Rectangle((.79,.16),.15,.65,facecolor="#e7d4be",edgecolor=OCHRE))
    for start,end,y,txt,c in ((.24,.79,.60,"Incident pulse",BLUE),(.79,.24,.40,"Returning echo",BRICK)):
        ax.annotate("",xy=(end,y),xytext=(start,y),arrowprops={"arrowstyle":"->","color":c,"lw":2})
        ax.text(.51,y+.055,txt,ha="center",color=c)
    ax.text(.19,.19,"Transducer",ha="center",color=NAVY)
    ax.text(.86,.06,"Reflector",ha="center",color=NAVY)
    return fig


def air_column():
    fig,axes=chart(rows=2)
    for i,ax in enumerate(axes):
        ax.set_axis_off()
        ax.set(xlim=(-.07,1.08),ylim=(-.56,.56))
        ax.plot([0,1],[.47,.47],color=NAVY)
        ax.plot([0,1],[-.47,-.47],color=NAVY)
        ax.plot([0,0],[-.47,.47],color=NAVY,lw=4)
        curve=.33*np.sin((i+.5)*np.pi*X)
        ax.plot(X,curve,color=BLUE,lw=2.2)
        ax.plot(X,-curve,color=BRICK,ls="--",lw=1.9)
        ax.text(1.025,.01,"Open",color=NAVY,va="center")
        ax.text(.05,.51,"Displacement · " + ("fundamental" if i==0 else "next mode"),color=NAVY)
    return fig


FIGURES = {
    "water-wavefronts": wavefronts, "particle-motion": particle_motion, "surface-profile": surface,
    "travelling-pulse": travelling, "coupled-oscillators": springs, "standing-modes": standing,
    "interference": interference, "plane-wave": plane_wave, "cavity-transmission": resonance,
    "dispersion-slopes": dispersion, "energy-paths": scatter, "evanescent-decay": evanescent,
    "optical-interface": optical_interface, "oct-principle": retinal_oct, "action-potential": action_potential,
    "shear-propagation": shear, "eeg-illustration": eeg, "cable-attenuation": cable_attenuation,
    "echo-signal": echo, "pulse-echo-path": pulse_echo_path, "air-column": air_column,
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    for name, draw in FIGURES.items():
        figure = draw()
        figure.savefig(args.destination / f"{name}.webp", dpi=155, pil_kwargs={"quality": 89})
        plt.close(figure)


if __name__ == "__main__":
    main()
