import sys, json, csv, numpy as np, h5py, scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.cluster.vq import kmeans2
d, out = sys.argv[1], sys.argv[2]
with h5py.File(d + "/V1_Adult_Mouse_Brain_filtered_feature_bc_matrix.h5") as f:
    m = f["matrix"]; X = sp.csc_matrix((m["data"][:], m["indices"][:], m["indptr"][:]), shape=m["shape"][:]).T.tocsr().astype(np.float32)
    bc = [b.decode() for b in m["barcodes"][:]]; genes = [g.decode() for g in m["features"]["name"][:]]
pos = {r[0]: r for r in csv.reader(open(d + "/x/spatial/tissue_positions_list.csv"))}
sf = json.load(open(d + "/x/spatial/scalefactors_json.json"))
img = plt.imread(d + "/x/spatial/tissue_hires_image.png"); s = sf["tissue_hires_scalef"]
xy = np.array([[float(pos[b][5]) * s, float(pos[b][4]) * s] for b in bc])
tot = np.asarray(X.sum(1)).ravel(); N = sp.diags(1e4 / tot) @ X; N.data = np.log1p(N.data)
mean = np.asarray(N.mean(0)).ravel(); var = np.asarray(N.multiply(N).mean(0)).ravel() - mean**2
hv = np.argsort(-(var / (mean + 0.05)))[:2000]
Z = N[:, hv].toarray(); Z -= Z.mean(0); Z /= Z.std(0) + 1e-6
U, S_, _ = np.linalg.svd(Z, full_matrices=False); P = U[:, :15] * S_[:15]
np.random.seed(3); _, lab = kmeans2(P, 9, minit="++", iter=60, seed=3)
r = sf["spot_diameter_fullres"] * s / 2
x0, x1, y0, y1 = xy[:, 0].min() - 25, xy[:, 0].max() + 25, xy[:, 1].min() - 25, xy[:, 1].max() + 25
bg = "#12191f"
fig, ax = plt.subplots(1, 4, figsize=(16, 4.4), facecolor=bg)
pal = ["#2a8c8c", "#e76f51", "#e9a23b", "#8f7fd0", "#8fd3a0", "#9db7e8", "#e6b3cc", "#c9d68a", "#d7b8a0"]
cm = LinearSegmentedColormap.from_list("g", ["#22303a", "#2a8c8c", "#e9a23b", "#fff3c4"])
def base(a, title):
    a.set_xlim(x0, x1); a.set_ylim(y1, y0); a.set_aspect("equal"); a.axis("off"); a.set_title(title, color="#e6ecef", fontsize=13, pad=6)
ax[0].imshow(img); base(ax[0], "Stained tissue section")
size = (r * 2 * 4.4 * 72 / (y1 - y0) * 0.78) ** 2
for a, g in ((ax[1], "Hpca"), (ax[2], "Mbp")):
    v = N[:, genes.index(g)].toarray().ravel()
    a.scatter(xy[:, 0], xy[:, 1], c=v, cmap=cm, s=size, linewidths=0); base(a, f"{g} expression")
ax[3].scatter(xy[:, 0], xy[:, 1], c=[pal[i] for i in lab], s=size, linewidths=0); base(ax[3], "Spots grouped by expression")
fig.subplots_adjust(left=0.005, right=0.995, top=0.92, bottom=0.01, wspace=0.03)
fig.savefig(out, dpi=150, facecolor=bg); print(X.shape, len(set(lab)))
