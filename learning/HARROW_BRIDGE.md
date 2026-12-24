# From the Schur transform to a memory bound

Use Aram Wettroth Harrow’s MIT doctoral thesis, [*Applications of coherent classical communication and the Schur transform to quantum information theory*](https://arxiv.org/pdf/quant-ph/0512255v1), arXiv version 1 (2005). It puts the two symmetry actions, the basis inside a representation and the actual process of adding particles in one account. This makes it possible to follow a register through the detector before asking whether a smaller register could work.

## Follow the register

| Read in the thesis | Translate into this project | Use it here |
| --- | --- | --- |
| [Sections 5.2–5.3, pp. 116–122](https://arxiv.org/pdf/quant-ph/0512255v1#page=116) | Harrow’s $`Q_\lambda^d`$ is our $`V_\lambda`$. His permutation space $`P_\lambda`$ is our $`M_\lambda`$. Here $`P_\nu`$ denotes a **projector**. | [M01–M06](MILESTONES.md) and the [model](../science/model.md) |
| [Section 6.2, pp. 128–130](https://arxiv.org/pdf/quant-ph/0512255v1#page=128) | An occupation vector is a weight $`a`$. A partition $`\lambda`$ is the highest weight of a full module. The same occupation can occur in different modules. | M07 and the [selection rule](../science/representations.md) |
| [Section 7.1, pp. 140–143](https://arxiv.org/pdf/quant-ph/0512255v1#page=140) | The subgroup basis gives the interlacing arrays used to count levels inside a filter. | M08–M09 and the [height calculation](../science/filter.md) |
| [Section 7.2, pp. 144–147](https://arxiv.org/pdf/quant-ph/0512255v1#page=144) | Adding a defining representation amounts to processing one new site. A measured branch becomes classical side information. | M10–M12 and the [exact stream](../science/streaming.md) |

## Work a small case

For two qubits the shapes are $`(2,0)`$ and $`(1,1)`$. The first is spin one, with three possible bottom entries in the array. The second is spin zero, with only one. Both sectors contain an occupation of one zero and one one. The occupation alone cannot tell a singlet from the zero-magnetization triplet.

Now place two symmetric qubits on each side of the gap. After the prefix label is known, the detector has a three-level spin register. The array has one free entry $`x`$, and its height is $`2-x`$. At width two the diagonal coefficients in descending order of $`x`$ are $`1,1/2,0`$. This saves a level. Read the [singlet calculation](../science/README.md) to see why the zero coefficient does not imply a catastrophic label error.

## What still has to be proved

The transform supplies the coordinates. The memory claim needs three further ideas.

1. **M13–M20.** A preferred axis could miss an input completely. Average a family of filters over frames and record the outcome. The commutator calculation translates variation along the array into a bound on the motion of the final label. The [circuit](../science/implementation.md) turns that average into finite data.
2. **M21–M27.** A decoder could ignore this design. The [list argument](../science/converse.md) tests arbitrary decoders on a different ensemble. Character orthogonality makes the prefix rank visible even after summing over every possible classical record.
3. **M28–M30.** A measurement of a single joint input is a different task from inferring a spectrum from identically prepared copies. In the [classical streaming construction](../science/streaming.md), distinct-site products measure swaps. This is where correlations enter the proof.

For a final check, explain why two spin-one blocks can always be assigned total spin one with tolerance one, yet the same constant estimate cannot work for two spin-two blocks. The endpoint labels of the latter are four steps apart.

[Milestones](MILESTONES.md) · [Project overview](../README.md)
