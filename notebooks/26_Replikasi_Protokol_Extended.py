"""
Extended Protocol Replication & Leakage Isolation Experiment
Uses the exact extracted Original features (mean a*, b*, G) of the 520 clean Palm images
from results/csv/large/fitur_ablasi.csv.gz (90/270-deg rotations and H/V flips preserve
pixel histograms, so all 5 augmented versions have identical mean a*, b*, G features).

Addresses Reviewer 3 (R3-P6c, R3-P7, R3-O2, R3-O4, R3-O5):
  - Protocol A: Augment (x5) -> Random stratified 70:10:20 split (as in [12])
  - Protocol A-grouped: Augment (x5) -> Group-aware 70:10:20 split (same 520-row augmented
    test set as A, zero source-image overlap; isolates pure leakage from test-set construction)
  - Protocol B: Split 70:10:20 -> Augment training set only (proposed)
  - Protocol C: Split 70:10:20 -> No augmentation
  - Evaluated on all classical algorithms + capacity probes (1-NN, unconstrained Decision Tree)
  - Single split (seed=42, matching NB19) + 30 repeated splits (mean +/- SD)
"""
import os, warnings
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GroupKFold
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier

warnings.filterwarnings("ignore")

REPO = r"C:\Users\elhas\.gemini\antigravity\brain\68254fd3-1220-4eca-9d44-26f6ede5de3a\scratch\repo\dl-deteksi-anemia-main"
OUT_DIR = r"C:\Users\elhas\.gemini\antigravity\brain\68254fd3-1220-4eca-9d44-26f6ede5de3a\scratch"

df = pd.read_csv(os.path.join(REPO, "results", "csv", "large", "fitur_ablasi.csv.gz"))
palm = df[df["site"] == "Palm"].sort_values("file").reset_index(drop=True)
cols = [
    "Tanpa segmentasi + filter (Original)|a",
    "Tanpa segmentasi + filter (Original)|b",
    "Tanpa segmentasi + filter (Original)|G",
]
X0 = palm[cols].to_numpy(dtype=float)
y0 = palm["label"].to_numpy(dtype=int)
n0 = len(y0)
print(f"Loaded Palm clean features: n={n0}, anemic={y0.sum()}, non-anemic={(y0==0).sum()}")


def split_idx_70_10_20(y, seed=42):
    idx = np.arange(len(y))
    trva, te = train_test_split(idx, test_size=0.20, stratify=y, random_state=seed)
    tr, va = train_test_split(trva, test_size=0.125, stratify=y[trva], random_state=seed)
    return tr, va, te


def make_models(seed=42, include_stacking=False, Xtr=None, ytr=None, grp=None):
    models = {
        "Naive Bayes [12]": GaussianNB(),
        "k-NN (k=100) [12]": KNeighborsClassifier(n_neighbors=100, metric="euclidean", weights="uniform"),
        "SVM (sigmoid, [12])": SVC(kernel="sigmoid", C=100, max_iter=100, tol=0.1, random_state=seed),
        "SVM (sigmoid, max_iter=5000)": SVC(kernel="sigmoid", C=100, max_iter=5000, coef0=0.1, random_state=seed),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=seed),
        "Decision Tree (leaf>=10) [12]": DecisionTreeClassifier(min_samples_leaf=10, min_samples_split=5, random_state=seed),
        "Random Forest (leaf>=10)": RandomForestClassifier(n_estimators=100, min_samples_leaf=10, random_state=seed, n_jobs=-1),
        "AdaBoost": AdaBoostClassifier(n_estimators=100, random_state=seed),
        "MLP (64-32)": MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=200, random_state=seed),
        "LightGBM (100)": LGBMClassifier(n_estimators=100, random_state=seed, verbose=-1, n_jobs=-1),
        "XGBoost (100)": XGBClassifier(n_estimators=100, random_state=seed, eval_metric="logloss", n_jobs=-1),
        # Capacity probes (R3-P7 / R3-O5)
        "1-NN (capacity probe)": KNeighborsClassifier(n_neighbors=1, metric="euclidean"),
        "Decision Tree (unconstrained probe)": DecisionTreeClassifier(min_samples_leaf=1, random_state=seed),
    }
    if include_stacking and Xtr is not None:
        cv = list(GroupKFold(n_splits=5).split(Xtr, ytr, grp)) if grp is not None else 5
        est = [
            ("rf", RandomForestClassifier(n_estimators=100, min_samples_leaf=10, random_state=seed)),
            ("xgb", XGBClassifier(n_estimators=100, random_state=seed, eval_metric="logloss")),
            ("svm", SVC(kernel="sigmoid", C=100, max_iter=5000, coef0=0.1, probability=True, random_state=seed)),
        ]
        models["Stacking Ensemble"] = StackingClassifier(
            estimators=est, final_estimator=LogisticRegression(), cv=cv
        )
    return models


def run_one_seed(seed=42, include_stacking=False):
    # 5x identical feature copies (exact for 90/270 rot + H/V flips)
    XA = np.vstack([X0] * 5)
    yA = np.concatenate([y0] * 5)
    grpA = np.concatenate([np.arange(n0)] * 5)

    # Protocol A: augment -> random split
    trA, vaA, teA = split_idx_70_10_20(yA, seed=seed)
    trA_src = set(grpA[trA])
    teA_row_overlap = 100.0 * np.mean([g in trA_src for g in grpA[teA]])
    teA_src_overlap = 100.0 * len(set(grpA[teA]) & trA_src) / len(set(grpA[teA]))

    # Original-image split for A-grouped, B, C
    tr0, va0, te0 = split_idx_70_10_20(y0, seed=seed)

    # Protocol A-grouped: 5x augmented train & 5x augmented test, zero source overlap
    XAg_tr = np.vstack([X0[tr0]] * 5)
    yAg_tr = np.concatenate([y0[tr0]] * 5)
    gAg_tr = np.concatenate([tr0] * 5)
    XAg_te = np.vstack([X0[te0]] * 5)
    yAg_te = np.concatenate([y0[te0]] * 5)

    # Protocol B: 5x augmented train, original test
    XB_tr, yB_tr, gB_tr = XAg_tr, yAg_tr, gAg_tr
    XB_te, yB_te = X0[te0], y0[te0]

    # Protocol C: no augmentation
    XC_tr, yC_tr, gC_tr = X0[tr0], y0[tr0], tr0
    XC_te, yC_te = X0[te0], y0[te0]

    protocols = {
        "A (Aug->Split)": (XA[trA], yA[trA], None, XA[teA], yA[teA]),
        "A-grouped (Aug->GrpSplit)": (XAg_tr, yAg_tr, gAg_tr, XAg_te, yAg_te),
        "B (Split->AugTrain)": (XB_tr, yB_tr, gB_tr, XB_te, yB_te),
        "C (No Aug)": (XC_tr, yC_tr, gC_tr, XC_te, yC_te),
    }

    res = {}
    for pname, (Xtr, ytr, gtr, Xte, yte) in protocols.items():
        sc = StandardScaler().fit(Xtr)
        Xtr_s, Xte_s = sc.transform(Xtr), sc.transform(Xte)
        mdls = make_models(seed=seed, include_stacking=include_stacking, Xtr=Xtr_s, ytr=ytr, grp=gtr)
        res[pname] = {}
        for nm, mdl in mdls.items():
            mdl.fit(Xtr_s, ytr)
            res[pname][nm] = 100.0 * (mdl.predict(Xte_s) == yte).mean()
    return res, teA_row_overlap, teA_src_overlap


# 1) Single split (seed=42) - verify against NB19!
res42, row_ov, src_ov = run_one_seed(seed=42, include_stacking=True)
df42 = pd.DataFrame(res42).round(2)
df42["Delta(A-B)"] = (df42["A (Aug->Split)"] - df42["B (Split->AugTrain)"]).round(2)
df42["Delta(A-Ag)"] = (df42["A (Aug->Split)"] - df42["A-grouped (Aug->GrpSplit)"]).round(2)
print(f"\n=== SINGLE SPLIT (seed=42) ===")
print(f"Protocol A test-row overlap with training: {row_ov:.2f}% | unique test-source overlap: {src_ov:.2f}%")
print(df42.to_string())
df42.to_csv(os.path.join(OUT_DIR, "extended_protocol_seed42.csv"))

# 2) 30 repeated splits (seeds 0..29) for all non-stacking models
all_runs = []
overlaps = []
for s in range(30):
    if s % 10 == 0:
        print(f"Running repeated split seed {s}...", flush=True)
    r, rov, sov = run_one_seed(seed=s, include_stacking=False)
    overlaps.append(rov)
    for pname, d in r.items():
        for nm, acc in d.items():
            all_runs.append({"seed": s, "protocol": pname, "algorithm": nm, "acc": acc})

df_runs = pd.DataFrame(all_runs)
piv = df_runs.pivot_table(index=["seed", "algorithm"], columns="protocol", values="acc").reset_index()
piv["Delta(A-B)"] = piv["A (Aug->Split)"] - piv["B (Split->AugTrain)"]
piv["Delta(A-Ag)"] = piv["A (Aug->Split)"] - piv["A-grouped (Aug->GrpSplit)"]

summary = piv.groupby("algorithm")[
    ["A (Aug->Split)", "A-grouped (Aug->GrpSplit)", "B (Split->AugTrain)", "C (No Aug)", "Delta(A-B)", "Delta(A-Ag)"]
].agg(["mean", "std"]).round(2)

print(f"\n=== 30 REPEATED SPLITS (seeds 0..29) | mean test-row overlap = {np.mean(overlaps):.2f}% +/- {np.std(overlaps):.2f}% ===")
# Pretty print
rows_out = []
order = list(df42.index)
for nm in order:
    if nm not in summary.index:
        continue
    row = {"Algorithm": nm}
    for col in ["A (Aug->Split)", "A-grouped (Aug->GrpSplit)", "B (Split->AugTrain)", "C (No Aug)", "Delta(A-B)", "Delta(A-Ag)"]:
        m = summary.loc[nm, (col, "mean")]
        sd = summary.loc[nm, (col, "std")]
        row[col] = f"{m:.2f} +/- {sd:.2f}"
    rows_out.append(row)
df_sum = pd.DataFrame(rows_out)
print(df_sum.to_string(index=False))
df_sum.to_csv(os.path.join(OUT_DIR, "extended_protocol_30splits.csv"), index=False)
