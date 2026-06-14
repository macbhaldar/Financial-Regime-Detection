from hmmlearn.hmm import GaussianHMM

def train_hmm(X, n_states=4):
    model = GaussianHMM(
        n_components=n_states,
        covariance_type='full',
        n_iter=500,
        random_state=42
    )
    model.fit(X)
    states = model.predict(X)
    return model, states
