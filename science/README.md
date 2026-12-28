# How resolution determines quantum memory

Two beams of spin-polarized particles can have the same individual spin lengths whether they are aligned, opposed or entangled. A detector that sees the beams at different times needs a way to compare them. For qubits, weak Schur sampling asks for the spin of the combined system. For more levels the corresponding label is a partition.

| Question | Where to look |
| --- | --- |
| Which inputs and which notion of error? | [Experiment and theorem](model.md) |
| How far can a single operator move a row? | [Weights, multiplicities and the Casimir](representations.md) |
| What is stored, and why taper the edges? | [The covariant filter](filter.md) |
| Could a decoder with arbitrary classical information do better? | [List bound and character completion](converse.md) |
| What if every arrival is separate? | [Streaming endpoints and fixed batch count](streaming.md) |
| Can the integral over frames be realized with finite data? | [Quadrature and circuit costs](implementation.md) |

## One calculation to keep in mind

Take a singlet of two spin-one systems, each encoded into two symmetric qubits. The true joint spin is zero. With filter width two the highest-to-lowest magnetic amplitudes are proportional to 2, 1, 0. In the frame of an outcome the normalized pair has coefficients 2, −1, 0 divided by the square root of five on the three opposite-magnetization basis states. Its overlap squared with the original singlet is 3/5. Its overlap squared with the antisymmetric spin-one state is 2/5. The spin-two amplitude cancels.

So this compressed branch makes an exact-label error with probability 2/5 yet never moves the spin by more than one. Singlet invariance gives the same law for every frame. This illustrates the distinction between the losses. It does not certify worst-case performance by itself.

## Why the exponents meet

The number of independent entries below a branching array's top row determines how many levels fit near its highest vector. Smoothing over twice the height approximately halves the bound on mean squared row motion. In the converse, fixing a weight removes one degree of freedom per row. The same number of free rows controls how many true labels can lie near a guess. Together these counts produce the inverse square in the tolerance.

[Project overview](../README.md) · [Reading guide](../learning/HARROW_BRIDGE.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)

## A second question about the same gap

[Returning the first block](return.md) gives a different task on independent copies. It tests the full purification after both returns. The [finite pointer](pointer.md) uses a short register with no extra record of its level.

## Independent copies that can be consumed

The [radial decision](iid.md) uses a classical mixture of spin states to study a quantum test. By varying the suffix in that representation we recover a necessary condition on the information retained halfway through the stream. The [fixed-dimension bound](information.md) rules it out for all adaptive instruments. The argument prices repeated compressions and does not need entangled inputs. The [sampler](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) gives the matching memory threshold.
