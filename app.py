from src.data_loader import load_data
from src.features import build_features
from src.hmm_model import train_hmm

data = load_data("^NSEI")
X = build_features(data)
model, states = train_hmm(X)

print("Rows:", len(X))
print("Detected states:", len(set(states)))
print("Transition matrix:")
print(model.transmat_)
