"""Render the PFAC figure and montage frames from Roman detector samples and TNS spectra."""
import argparse
import csv
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "pfac"
# Reported redshift and observed Si II feature (nm), in TNS report order.
TARGETS = {"2026anng": ("0.577", 968), "2026anne": ("0.49", 915)}
DATES = {"oct": "Oct 3 + 7", "nov": "Nov 6", "dec": "Dec 1"}
FOV = 6  # arcsec
SAMPLES = 120
# Both palettes encode the same single-band intensity. Preserve the published Figure 5.
PAPER_SKY = LinearSegmentedColormap.from_list("WFI", [
    "#000000", "#001220", "#003149", "#005b75", "#00889c",
    "#00b3bc", "#58d9d8", "#b8f3ef", "#ffffff"])
WEB_SKY = LinearSegmentedColormap.from_list("F129 gold", [
    "#000000", "#13110f", "#332d22", "#615236", "#927838",
    "#c19f47", "#edcc65", "#ffeb9a", "#fffce9"])


def project(flux, row):
    """Resample a masked, sky-subtracted detector stamp with north up, east left."""
    transform = np.array([float(row[k]) for k in
                          ("east_dx", "east_dy", "north_dx", "north_dy")]).reshape(2, 2)
    center = np.array([float(row[k]) for k in ("x_center", "y_center")])
    center = center - center.round() + flux.shape[0] // 2
    y, x = np.indices(flux.shape)
    sky = np.hypot(x - center[0], y - center[1]) > 36
    flux = flux - np.nanmedian(flux[sky])
    axis = (0.5 - (np.arange(SAMPLES) + 0.5) / SAMPLES) * FOV
    offsets = np.array(np.meshgrid(axis, axis)).reshape(2, -1)
    xy = np.linalg.solve(transform, offsets) + center[:, None]
    coords = xy[::-1].reshape(2, SAMPLES, SAMPLES)
    valid = map_coordinates(np.isfinite(flux).astype(float), coords, order=1)
    sampled = map_coordinates(np.nan_to_num(flux), coords, order=1)
    return np.divide(sampled, valid, out=np.full_like(valid, np.nan), where=valid >= .5)


def frames(name):
    with (DATA / "exposures.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r["object"] == name]
    groups = {date: [] for date in DATES}
    for stamp, row in zip(np.load(DATA / f"{name}.npz")["flux"], rows, strict=True):
        month = {"10": "oct", "11": "nov", "12": "dec"}[row["start_utc"][5:7]]
        groups[month].append(project(stamp, row))
    images = {}
    for date, stack in groups.items():
        # Use the median where at least one exposure contributes. Smooth for display only.
        covered = np.isfinite(stack).any(axis=0)
        median = np.zeros_like(stack[0])
        median[covered] = np.nanmedian(np.array(stack)[:, covered], axis=0)
        weight = gaussian_filter(covered.astype(float), 1.4)
        images[date] = gaussian_filter(median, 1.4) / weight
    images["diff"] = images["dec"] - images["oct"]
    return images


def stretch(arr):
    # One asinh scale across both objects and all epochs, in nJy per detector pixel.
    return np.clip((np.arcsinh(arr / 2.0) + .18) / 5.25, 0, 1)


def stamp(ax, arr, cmap, marks=True):
    ax.imshow(stretch(arr), cmap=cmap, vmin=0, vmax=1, interpolation="bilinear",
              extent=(-3, 3, -3, 3))
    ax.axis("off")
    if marks:
        for sign in (-1, 1):
            ax.plot(np.array([.36, .68]) * sign, [0, 0], color="white", lw=1.1)
        ax.plot([-2.65, -1.65], [-2.57, -2.57], color="white", lw=1)
        ax.text(-2.15, -2.37, '1″', color="white", fontsize=6.5, ha="center")


def spectrum(ax, name):
    wave, flux, err = np.loadtxt(DATA / f"{name}.txt", unpack=True)
    wave, flux, err = wave / 10, flux * 1e18, err * 1e18
    line = TARGETS[name][1]
    fg, trace, accent = "#152c46", "#175385", "#b54400"
    size = 7
    ax.fill_between(wave, flux - err, flux + err, color=trace, alpha=.2, lw=0)
    ax.plot(wave, flux, color=trace, lw=.72)
    ax.axvline(line, color=accent, linestyle="--", linewidth=.7)
    ax.text(line + 12, .94, f"Si II  {line} nm", color=accent, va="top",
            transform=ax.get_xaxis_transform(), size=size, weight="bold")
    ax.set(xlim=(780, 1300), ylim=(-.17, 3.3 if name == "2026anne" else 1.65))
    ax.set_xticks(range(800, 1301, 100))
    ax.tick_params(labelsize=size, colors=fg, length=2, pad=3)
    for key, spine in ax.spines.items():
        spine.set_visible(key in ("bottom", "left"))
        spine.set_color(fg)
        spine.set_linewidth(.6)
    ax.set_xlabel("Observed wavelength (nm)", color=fg, size=size, labelpad=2)
    ax.set_ylabel("Flux density", color=fg, size=size, labelpad=2)


def poster(series, output):
    """Guide the eye from each October field to the same 6 arcsec in all four views."""
    fig = plt.figure(figsize=(15.6, 7.6), facecolor="white")
    base = fig.add_axes([0, 0, 1, 1])
    base.set(xlim=(0, 1560), ylim=(0, 760))
    base.axis("off")

    navy = "#13294b"

    def label(x, y, text, size, color=navy, bold=False, align="left"):
        base.text(x, y, text, color=color, fontsize=size, ha=align,
                  va="center", weight="bold" if bold else "normal")

    def panel(x, y, w, h, img, extent):
        base.imshow(img, cmap=WEB_SKY, vmin=0, vmax=1, interpolation="bilinear",
                    extent=(x, x+w, y, y+h))
        if extent:
            base.plot([x+19, x+19+w/extent], [y+17]*2, color="white", lw=1.15)
            label(x+19+w/extent/2, y+32, '1″', 10, "white", align="center")

    for j, title in enumerate(("Oct. 3 and 7", "Nov. 6", "Dec. 1", "Dec. 1 minus Oct.")):
        label(555 + 278*j, 723, title, 17, bold=True, align="center")
    for i, (name, (z, _)) in enumerate(TARGETS.items()):
        y = 412 - i*292
        wide = field(name)
        # Use a 20 x 15 arcsec crop, including the star north of 2026anng.
        offset = (9, 50)[i]
        panel(30, y, 360, 270, wide[offset:offset+300], None)
        mid = y + (100+offset)*.9
        base.add_patch(plt.Rectangle((156, mid-54), 108, 108, fill=False, ec="white", lw=.75))
        # Switch contrast where the line leaves the field and crosses the white margin.
        edge_y = np.interp(390, [264, 420], [mid, y+135])
        base.plot([264, 390], [mid, edge_y], lw=.85, color="white")
        base.plot([390, 420], [edge_y, y+135], lw=.85, color=navy)
        for j, arr in enumerate(series[name].values()):
            x = 420+278*j
            panel(x, y, 270, 270, stretch(arr), 6 if j == 0 else None)
            for sign in (-1, 1):
                base.plot(x+135+sign*np.array([19,36]), [y+135]*2, lw=1.25, color="white")
        label(712, y+21, ("26.03" if i == 0 else "25.22") + " AB mag", 13, "white")
        label(44, y+21, "SN "+name, 15, "white", bold=True)
        label(376, y+21, "z = "+z, 13, "white", align="right")
    label(210, 723, "October field", 17, bold=True, align="center")
    label(30, 66, "Type Ia supernovae in the PFAC Deep Field", 21, bold=True)
    label(1530, 66, "Roman Space Telescope • WFI", 18, bold=True, align="right")
    label(30, 29, "NASA, STScI / MAST, IlliniSky", 14, "#454f5f")
    label(1530, 29, "Program 01084    F129 infrared (gold)    2026", 14, "#454f5f", align="right")
    fig.savefig(output, dpi=200)
    plt.close(fig)


def field(name):
    sky = np.load(DATA / f"{name}-ctx.npy")
    return np.clip((np.arcsinh(gaussian_filter(sky, 1.05) / .9) + .24) / 7.7, 0, 1)


def web_spectrum(paper_ax, name, output):
    """Use Figure 5's plotting area and typography, with space for the axis labels."""
    width, height = paper_ax.get_window_extent().size / paper_ax.figure.dpi
    plot = plt.figure(figsize=(3.1, 1.68), facecolor="white")
    w, h = plot.get_size_inches()
    spectrum(plot.add_axes([.41 / w, .37 / h, width / w, height / h]), name)
    title = f"SN {name} — flux density vs. observed wavelength (nm)"
    plot.savefig(output, metadata={"Title": title, "Date": None})
    plt.close(plot)
    # Let the viewBox fill the browser window when a reader opens the SVG directly.
    svg = re.sub(r' width="[\d.]+pt" height="[\d.]+pt"', '', output.read_text(), count=1)
    output.write_text("\n".join(line.rstrip() for line in svg.splitlines()) + "\n")


def render(out):
    out.mkdir(parents=True, exist_ok=True)
    web = out / "pfac"
    web.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42,
                         "pdf.compression": 9, "svg.fonttype": "path", "svg.hashsalt": "IlliniSky-PFAC"})
    series = {name: frames(name) for name in TARGETS}
    poster(series, web / "IlliniSky-PFAC.png")
    fig = plt.figure(figsize=(7.05, 3.74))
    for i, (name, (z, _)) in enumerate(TARGETS.items()):
        plt.imsave(web / f"{name}-field.png", field(name), cmap=WEB_SKY, vmin=0, vmax=1)
        y = .615 - i * .5
        fig.text(.005, y + .355, f"SN {name}     /     z = {z}", color="#13294b",
                 size=8.5, weight="bold", va="center")
        for j, (date, arr) in enumerate(series[name].items()):
            if date in DATES:
                ax = fig.add_axes([.005 + j * .18, y, .174, .328])
                stamp(ax, arr, PAPER_SKY)
                ax.text(.95, .95, DATES[date], size=6.7, weight="bold", color="white",
                        transform=ax.transAxes, ha="right", va="top")
            tile = plt.figure(figsize=(2, 2))
            stamp(tile.add_axes([0, 0, 1, 1]), arr, WEB_SKY, marks=False)
            tile.savefig(web / f"{name}-{date}.png", dpi=300)
            plt.close(tile)
        paper_ax = fig.add_axes([.624, y + .008, .35, .314])
        spectrum(paper_ax, name)
        web_spectrum(paper_ax, name, web / f"{name}-prism.svg")
    fig.savefig(out / "fig5_pfac.pdf", dpi=300, metadata={"CreationDate": None})
    fig.savefig(out / "fig5_pfac.png", dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "build" / "figures")
    render(parser.parse_args().out_dir)
