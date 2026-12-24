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
