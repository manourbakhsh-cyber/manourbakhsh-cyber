# ⚙️ Posithron Protocol — Consensus Specification

**Version:** 1.1  
**Status:** Technical Specification  
**Last Updated:** December 2026

---

## 1. Overview

Posithron Protocol is a Cosmos SDK-based blockchain application that uses CometBFT for Byzantine Fault Tolerant (BFT) consensus.

The architecture separates two distinct responsibilities:

- **Blockchain Consensus:** CometBFT is responsible for block proposal, validator voting, block commitment, and finality.
- **Application-Level Economic Logic:** The Cosmos SDK application executes transactions, updates application state, and applies Posithron's contribution and economic mechanisms.

Posithron's Proof of Useful Observation (PoUO) is an application-level economic framework. It describes the protocol's approach to evaluating and connecting useful AI-related activity and renewable energy contributions.

**PoUO does not replace CometBFT, select the winning block, or independently provide blockchain consensus.** The underlying consensus and finality mechanism remains CometBFT.

The protocol's economic architecture includes contribution calculations, deterministic hash-based derivation in the identified implementation path, conditional task-bounty allocation, and specialized economic modules.

## 2. Task Submission and Economic Execution Flow

### 2.1 Application-Level Execution

The current updated acquisition-source implementation processes AI task results through the `SubmitResult` message handler.

There is no separate application-level cryptographic Commit-Reveal protocol implemented in this workflow. Previously used terms such as Commit Phase, Observation Phase, Reveal Phase, and Collapse Phase should therefore not be interpreted as independent execution stages in the current code.

The documented `SubmitResult` processing sequence is:

1. **Task Retrieval:** The application retrieves the relevant task record.
2. **Authorization:** The handler checks applicable assigned-agent and signer authorization conditions.
3. **Input Validation:** The submitted `ai_quality` value is parsed and validated according to the implemented rules.
4. **Energy Data Retrieval:** Relevant energy records are traversed through application state using the applicable `Walk` operation.
5. **Economic Calculation:** The application processes the contribution inputs and calculates the economic score.
6. **Heisenberg Processing:** The documented conditional cross-dampening rules are applied to the relevant contribution inputs.
7. **Value Separation:** The calculated economic score (`rewardInt`) remains distinct from the predefined task payment (`task.Bounty`).
8. **Entanglement Processing:** When the applicable Energy Node association is present, the task bounty is allocated according to the implemented 70/30 arrangement.
9. **Bank Transfer:** The corresponding task-bounty transfers are executed through the Cosmos SDK bank functionality.
10. **State Updates and Finalization:** Relevant application state changes are committed through the normal block-finalization lifecycle.

The exact operations performed depend on the task and applicable application-state conditions. Not every economic mechanism necessarily executes for every submission.

**Important:** The economic score does not determine the transferable task payment. `rewardInt` and `task.Bounty` are separate application values.

### 2.2 Relationship with CometBFT

The application-level sequence above operates within the normal Cosmos SDK and CometBFT transaction lifecycle.

CometBFT is responsible for consensus on the block containing the transaction. The Cosmos SDK application executes the transaction's message handler and applies the resulting state transitions.

The application-level task and economic workflow is therefore distinct from CometBFT's internal Propose, Prevote, Precommit, and Commit consensus steps.

## 3. Randomness Generation and Determinism

### 3.1 Deterministic Hash-Based Derivation

The identified updated implementation path documents a hash-based derivation using the following expression:

```text
seedData = TaskID + AppHash + BlockHeight
seed = SHA256(seedData)
```

The implementation constructs the input from the task identifier, block application hash, and block height, then derives a deterministic hash value.

Given identical inputs and identical input encoding, the SHA-256 operation produces the same output. This supports reproducibility of the derived value wherever the same inputs are available.

### 3.2 Scope and Security Properties

This mechanism must be described accurately:

- It is a deterministic hash-based derivation.
- It is not a standard Verifiable Random Function (VRF).
- It does not, by itself, provide a cryptographic VRF proof.
- It does not establish guaranteed unpredictability, unbiased randomness, or resistance to manipulation.
- Its security properties depend on the origin, timing, encoding, and potential controllability of its input values.

Accordingly, the mechanism should not be described as a cryptographically verified random beacon or as a guarantee of unpredictable randomness.

### 3.3 Phase Derivation

In the identified updated implementation path, the phase input is derived from the hash-based value using a bounded integer range.

The phase is not derived from energy-production timestamps, solar-generation peaks, or an observed temporal alignment between AI activity and energy production.

The phase derivation should be understood as a deterministic computational input to the cosine term, not as proof of physical synchronization between AI computation and renewable-energy generation.

### 3.4 QRNG Module

The project includes a module named `QRNG`.

In the current documented implementation, the relevant derivation uses blockchain-related data and block-hash-based inputs. The name reflects the project's quantum-inspired terminology and does not indicate the presence of a physical quantum random number generator or dedicated quantum hardware.

Further analysis of randomness quality, input manipulation, and adversarial conditions remains part of future security validation.

## 4. Economic Score Calculation and Determinism

### 4.1 Interference-Based Economic Score Model

Posithron's economic model uses an interference-based expression connecting AI-related and renewable-energy-related contribution inputs:

\[
R = (\alpha A + \beta B) + \gamma \cdot 2\sqrt{AB}\cos(\phi)
\]

Where:

| Symbol | Meaning |
|---|---|
| \(R\) | Mathematical expression used to derive the economic score |
| \(A\) | AI-related contribution input |
| \(B\) | Renewable-energy-related contribution input |
| \(\alpha\) | AI contribution weighting parameter |
| \(\beta\) | Energy contribution weighting parameter |
| \(\gamma\) | Interference coefficient |
| \(\phi\) | Deterministic phase input used in the cosine term |

The first component represents weighted individual contribution inputs. The second introduces an interaction term between the two contribution categories.

In the updated acquisition source, the calculation is processed into an integer economic score (`rewardInt`), with the applicable score modifiers.

**The calculated economic score is not the transferable task payment.**

The actual payment is determined separately by the predefined `task.Bounty`. The `rewardInt` value does not directly set, increase, or replace that bounty.

The independent Interference `ComputeReward` message path also maintains its own calculation and RewardRecord. It should not be described as the payment mechanism used by `SubmitResult`.

The current implementation does not establish a shared normalization scale or a physical measurement unit for both contribution inputs. The interpretation and comparability of these inputs remain subjects for further economic design and validation.

### 4.2 Deterministic Arithmetic

The updated acquisition-ready source incorporates deterministic arithmetic improvements in the identified consensus-critical economic calculation path.

The relevant implementation uses:

- `cosmossdk.io/math.LegacyDec` for fixed-point decimal arithmetic.
- `ApproxSqrt()` for square-root calculations, with error handling.
- A custom `deterministicCos()` implementation based on a five-term Taylor-series approximation.

These changes replace the earlier floating-point implementation in the identified economic calculation path.

The implementation is designed to provide deterministic results in that identified path and to reduce the risk of floating-point-related validator divergence.

This is a scoped implementation improvement. It is not a claim that every floating-point operation throughout the entire codebase has been eliminated or that all possible sources of validator divergence have been removed.

Repository-wide inspection and cross-architecture testing remain part of the future validation process.

### 4.3 Entanglement and Conditional Task-Bounty Allocation

The Entanglement mechanism supports the association of AI Agents and Energy Nodes within the application-level economic workflow.

In the documented updated `SubmitResult` implementation, when an Energy Node address is associated with the applicable submission, the predefined task bounty is allocated as follows:

- 70% of `task.Bounty` to the Agent.
- 30% of `task.Bounty` to the associated Energy Node.

This allocation is conditional on the relevant implementation and participant-association conditions.

**The 70/30 allocation applies to the transferable task bounty, not to `rewardInt`.**

The economic score and the task-bounty payment are separate values and must not be presented as the same calculation or accounting operation.

### 4.4 Complementary Economic Mechanisms

The broader economic architecture includes additional mechanisms:

| Mechanism | Documented Role |
|---|---|
| Interference | Calculates an economic score from AI and Energy contribution inputs |
| Entanglement | Supports participant association and conditional 70/30 task-bounty allocation |
| Heisenberg | Applies conditional cross-dampening to contribution inputs |
| Hawking | Implements stake-management functionality, including a separate stake-burning operation in the updated acquisition source |
| Casimir | Applies a 5% adjustment to the economic score when the relevant PresenceRecord is active |
| Tunneling | Supports trust and reputation-related functionality |

The Tunneling, Hawking, and Casimir score adjustments must be distinguished from actual task-bounty transfers.

In particular, the score adjustments applied in the economic calculation do not themselves increase or decrease the transferable `task.Bounty`.

The long-term incentive effectiveness of these mechanisms requires further economic simulation, stress testing, adversarial evaluation, and real-world validation.

## 5. Finality

### 5.1 CometBFT Finality

Posithron uses CometBFT's BFT consensus mechanism for block commitment and finality.

Under the standard CometBFT consensus protocol, a block is committed when validators representing **more than two-thirds of the total validator voting power** precommit the same block at the same height and round.

The threshold is based on voting power, not simply on the number of validator processes or signatures.

For a validator set in which four validators have equal voting power, more than two-thirds corresponds to at least three of the four validators. This numerical example must not be interpreted as proof that the historical testnet validators had equal voting power.

### 5.2 Finality and Application State

CometBFT establishes block commitment. The Cosmos SDK application executes the transactions and maintains the corresponding application state.

PoUO and the associated economic mechanisms operate within this application layer. They do not independently determine block finality.

### 5.3 BFT Security Assumptions

CometBFT's standard BFT safety and liveness properties rely on the protocol's validator voting-power assumptions and network conditions.

The historical single-server testnet deployment does not demonstrate geographically distributed validator resilience, even though it uses the CometBFT BFT consensus engine.

## 6. Threat Model

The following threat model is aligned with `SECURITY_ROADMAP.md`.

The mitigations listed describe documented controls and implementation improvements. They should not be interpreted as proof that every associated risk has been eliminated or independently audited.

| ID | Threat | Potential Impact | Documented Mitigation / Status |
|---|---|---|---|
| T1 | Non-deterministic computation causing validator state divergence or chain halt | Critical | `LegacyDec` and custom deterministic trigonometric calculations in the updated economic calculation path |
| T2 | Unauthorized bounty claim or front-running | High | `AssignedAgent` task assignment and signer authorization in `SubmitResult` |
| T3 | Unauthorized stake burning | High | Ownership verification in `EvaporateStake` |
| T4 | Parameter spoofing, including fake network stake or trust scores | High | Relevant economic inputs are derived from on-chain state rather than trusted directly from user messages |
| T5 | Invalid numeric input, including negative or non-finite values | High | Decimal parsing and numeric validation in relevant input paths; broader edge-case testing remains necessary |
| T6 | Malicious governance proposal or invalid economic parameters | Medium to High | Formula-parameter range validation and restricted parameter-update authority |
| T7 | State bloat through arbitrary record creation | Medium | Deterministic record-index generation for task creation |
| T8 | Silent failure during state reads | Medium | Error propagation for relevant `Walk` operations in `SubmitResult` |
| T9 | Inconsistent economic calculations between modules | Medium to High | Shared economic rules and consistent application of documented conditional cross-dampening logic across relevant execution paths |

### 6.1 Threat Model Scope

The controls above are based on the documented acquisition-ready source and the current security review.

Some areas still require broader testing, including:

- Boundary-value and malformed-input testing.
- Adversarial reward-distribution testing.
- Cross-architecture execution testing.
- Broader module integration and invariant testing.
- Independent review of the complete consensus-critical execution surface.

The threat model is intended to guide implementation, testing, and future security review. It does not constitute an independent security audit.

## 7. Validator Set and Deployment Separation

### 7.1 Earlier Public Testnet

The earlier public testnet operated with:

- Four validator processes.
- A single-server deployment.
- No geographical distribution across independent validator servers.

This configuration was used for functional validation and historical network operation.

The single-server arrangement creates a single point of failure and does not demonstrate production-grade validator decentralization.

Historical testnet performance belongs to the earlier deployed software version. It does not independently validate the updated acquisition-ready source.

### 7.2 Updated Acquisition-Ready Source

The updated acquisition-ready source is maintained separately from the earlier public testnet deployment.

It has been executed in a controlled development environment, where the following were demonstrated:

- Block proposal processing.
- Block finalization.
- Application state commitment.

This controlled execution demonstrates that the updated source has been built and executed. It does not represent a geographically distributed production deployment or an independently audited network.

### 7.3 Deployment Separation

The updated acquisition-ready source has intentionally not been deployed to the publicly accessible testnet server.

The public testnet continues to run the earlier software version.

This separation is a deliberate security and confidentiality decision. It does not indicate that the updated source is unbuilt or unexecuted.

Any future public testnet upgrade should be performed through an appropriately coordinated deployment and validation process.

## 8. Consensus Parameters

This section distinguishes documented protocol properties from configuration values that belong specifically to the earlier testnet.

| Parameter | Documented Value or Status | Scope |
|---|---|---|
| Consensus Engine | CometBFT BFT | Underlying blockchain consensus |
| Block Commit Threshold | More than two-thirds of total validator voting power | Standard CometBFT rule |
| Earlier Testnet Validator Processes | 4 processes on 1 server | Historical public testnet configuration |
| `min_self_delegation` | `1 stake` | Earlier testnet genesis configuration only |
| Mainnet Validator Configuration | Not established | Future deployment configuration |
| Mainnet Minimum Self-Delegation | Not established | Must be defined in a future network configuration |

**Important clarification about `min_self_delegation`:**

The value `1 stake` refers to the `min_self_delegation` setting in the earlier testnet genesis configuration. It describes the minimum self-delegation parameter for validators in that configuration.

It must not be interpreted as a universal minimum delegation requirement, a confirmed Mainnet stake requirement, or a finalized production consensus parameter.

Other configuration values, including block timing, validator limits, consensus timeouts, and block-size settings, must be verified against the relevant genesis and node configuration files before being presented as active network parameters.

No unverified testnet configuration value is presented here as a fixed Mainnet requirement.

## 9. Future Work

The following development activities are aligned with the security and deployment roadmap. They describe future work and are not claims of currently implemented functionality.

### Phase 2 — Testnet and Integration Hardening

- Deploy validators across three or more geographically distributed servers.
- Plan and execute any public testnet software upgrade through an appropriate coordinated process.
- Implement automated invariant checks, including total-supply consistency.
- Add fuzz testing for message handlers and relevant numeric inputs.
- Expand integration testing across all custom modules.
- Validate task-bounty distribution and participant authorization under adversarial conditions.
- Test deterministic execution across supported architectures.
- Formalize the threat model for external technical review.
- Complete the planned price-oracle architecture and manipulation-resistance design.
- Evaluate contribution input normalization, explicit units, upper bounds, and overflow protections.
- Further evaluate the economic effects of Heisenberg cross-dampening and the Lambda computational floor.

### Phase 3 — Independent Security Validation

- Commission a third-party security audit by a Cosmos SDK-specialized security firm.
- Establish a formal vulnerability disclosure process.
- Launch a public bug bounty program.
- Publish audit reports and remediation notes where appropriate.
- Resolve identified critical and high-severity findings before production deployment.

### Phase 4 — Mainnet Readiness

- Implement and validate on-chain governance for protocol parameter changes.
- Establish secure validator key-management policies, including HSM or multisignature options where appropriate.
- Complete a legal review of token classification and related regulatory requirements.
- Establish production monitoring, incident response, and operational continuity procedures.
- Complete distributed validator testing and economic stress testing.
- Conduct a final production-readiness review.

Completion of these phases is necessary before representing the system as a production-ready Mainnet network.

## 10. Known Limitations

The current state of the project includes the following limitations:

1. **Single-Server Public Testnet:** The earlier public testnet operates four validator processes on one server. It does not demonstrate geographically distributed validator decentralization.

2. **Deployment Separation:** The updated acquisition-ready source has been executed in a controlled development environment but has not been deployed to the public testnet. The public testnet remains on the earlier software version.

3. **No Independent Security Audit:** A third-party security audit has not yet been completed.

4. **No Formal Bug Bounty:** A formal public bug bounty program has not yet been established.

5. **Scoped Deterministic Arithmetic Improvements:** Deterministic arithmetic improvements apply to the identified economic calculation path. Repository-wide verification and cross-architecture testing remain necessary.

6. **Hash-Based Derivation Limitations:** The current hash-based derivation is not a standard VRF and does not establish guaranteed unpredictability or manipulation resistance.

7. **Economic Validation:** The economic model requires further simulation, stress testing, adversarial evaluation, and real-world validation before a real-value token economy or production deployment.

8. **Contribution Input Limitations:** A shared normalization scale and physical measurement unit for AI and Energy inputs are not established in the current implementation. Explicit upper bounds and additional overflow protections remain subjects for future engineering work.

9. **Economic Score and Payment Separation:** The calculated `rewardInt` is distinct from the predefined transferable `task.Bounty`. The economic relationship between the score and actual task payment may be evaluated as part of future design work, but it should not be represented as an implemented payment dependency.

10. **Oracle Dependency:** The planned price oracle for discount-based valuation has not yet been implemented and requires dedicated design and testing.

11. **Mainnet Readiness:** The project is not represented as a production-ready Mainnet. Distributed infrastructure, independent security validation, operational hardening, and further ecosystem development remain necessary.

These disclosures describe the current project scope and do not negate the implementation work already completed in the acquisition-ready source.

## 11. Security Principles

The protocol's security approach is based on the following principles.

### 11.1 Determinism First

Consensus-critical application calculations should produce consistent results across supported validator architectures.

The updated source introduces deterministic decimal arithmetic in the identified economic calculation path. Broader verification remains part of future testing.

### 11.2 Zero Trust in User Input

User-provided parameters, addresses, and economic values must be validated or derived from trusted application state before affecting state transitions.

### 11.3 Least Privilege

State-mutating operations, including bounty distribution, stake evaporation, and task modification, must be restricted to authorized signers.

### 11.4 Fail-Safe, Not Fail-Open

Errors in security-sensitive state reads or calculations should be propagated rather than silently replaced with default values.

### 11.5 Security Through Separation

The publicly accessible testnet, controlled development environment, and acquisition-ready source should remain appropriately separated to reduce unnecessary exposure of updated software and sensitive infrastructure.

### 11.6 Operational Security

Operational security practices include:

- Protecting private keys, credentials, and secrets.
- Never committing sensitive credentials to public repositories.
- Restricting RPC and administrative access.
- Using appropriate authentication and secure communication channels.
- Avoiding unnecessary disclosure of sensitive deployment configurations.
- Controlling access to acquisition-ready source code and development infrastructure.
- Maintaining separation between public testnet infrastructure and confidential development environments.

These principles guide future development and deployment practices. They do not replace independent security validation.

## 12. References

The following documents provide supporting technical and security information:

- [SECURITY_ROADMAP.md](SECURITY_ROADMAP.md) — Security architecture, threat model, implemented protections, known limitations, and development roadmap.
- [ARCHITECTURE.md](ARCHITECTURE.md) — System architecture, module responsibilities, application transaction flow, and economic design.
- [README.md](README.md) — Project overview and documentation index.
- [CometBFT Consensus Specification](https://github.com/cometbft/cometbft/blob/main/spec/consensus/consensus.md) — Official description of the CometBFT BFT consensus algorithm.
- [CometBFT Core Data Structures](https://github.com/cometbft/cometbft/blob/main/spec/core/data_structures.md) — Block, validator, voting, and commit data structures.

---

**POSITHRON PROTOCOL**

*Where Intelligence Meets Energy.*
