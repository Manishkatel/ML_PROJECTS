# Hidden Markov Model

A small example of training a hidden Markov model (HMM) with the Baum-Welch algorithm and scoring new sequences with
it, using `hmmlearn`.

## What the notebook does

1. Builds a categorical HMM with 2 hidden states and 2 symbols (0 and 1).
2. Starts from uniform probabilities: start probabilities 0.5 / 0.5, and a transition matrix (A) and emission matrix
   (B) with every entry 0.5.
3. Trains it with Baum-Welch (up to 100 iterations) on one sequence of 10 observations: `0 0 0 0 1 1 1 0 0 1`.
4. Prints the learned A and B.
5. Computes the log-likelihood of two test sequences, `0 0 0 0` and `1 1 1 1`, with the forward algorithm
   (`model.score`).

## Results

| | Learned values |
|---|---|
| Transition matrix A | [[0.5, 0.5], [0.5, 0.5]] |
| Emission matrix B | [[0.6, 0.4], [0.6, 0.4]] |
| Log-likelihood of `0 0 0 0` | -2.043 |
| Log-likelihood of `1 1 1 1` | -3.665 |

B now matches the training data, where 6 of the 10 symbols are 0, so the all-zero sequence is more likely. Because
both states start with exactly the same probabilities, Baum-Welch cannot tell them apart and they stay identical;
starting from different (for example random) values would let the two states learn different behaviour.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/Hidden_Markov_Model.ipynb
```

## Folder structure

```
Hidden_Markov_Model/
├── README.md
├── requirements.txt
└── notebooks/
    └── Hidden_Markov_Model.ipynb
```
