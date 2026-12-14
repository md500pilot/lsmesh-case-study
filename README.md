# LSMesh: Self-healing sub-GHz wireless mesh

## Hardware root of trust for time

[Explore the architecture and use cases](TRUSTED-TIMING-ARCHITECTURE.md), including remote attestation, GPS and network timing, accelerator verification, blockchain audit, and authenticated ranging.

Kairoshield is researching hardware-backed time attestation, also called a temporal root of trust. A valid cryptographic signature establishes integrity and signing-key provenance. A verifier still needs a basis for deciding whether signed evidence is recent enough to use.

| Problem | Proposed application |
| --- | --- |
| How can I verify the freshness of signed evidence? | Evaluate the clock evidence behind a timestamp before accepting an attestation, sensor reading, or signed event. |
| How can I detect replayed messages or stale commands? | Combine attested time with a nonce or sequence number to detect repeats, including repeats within the allowed time window. |
| How can I gate key use on trusted time? | Explore secure-element policies that require fresh, verified time evidence before allowing a key operation or releasing a wrapped key. |
| How could this support ADS-B authentication research? | Explore whether a verifier can assess the freshness of authenticated surveillance broadcasts and check whether the signing identity is bound to enrolled hardware on an allowlist. |

The ADS-B concept would require authenticated messages, trusted enrollment, and a way to revoke entries. A hardware allowlist would help answer which enrolled hardware the verifier recognizes. Independent evidence would still be needed to validate reported position. This is research, with no operational aviation or certification claim.

The proposed hardware layer uses time-varying hardware evidence. Resistance to cloning or spoofing depends on the threat model and needs validation. A future evaluation framework could specify how to test clock accuracy, freshness, enrollment, revocation, and spoof resistance.

The [Python demo](trusted-timing-demo/README.md) models decisions using synthetic identities and a simulated clock. Its results cover simulated acceptance, freshness, identity mismatch, and revocation. Physical clock validation, cryptographic signing, secure-element integration, and ADS-B operation are outside the demo's scope.


**LSMesh recovered from a physical keeper power cut in under four seconds.** In the bench test, the successor took over in about 3.5 seconds, with no competing keeper observed. When power returned, the original keeper rejoined automatically as a member.

LSMesh is designed to share position and status among mobile teams and robots in places where network infrastructure is limited or unreliable. Nodes coordinate radio airtime, relay traffic across hops, and recover automatically when the keeper drops offline. The mesh protocol is designed to be frequency-agnostic. The current validation platform is Heltec V2 hardware using sub-GHz LoRa, where tight airtime budgets make multi-hop scheduling and recovery demanding to verify.

## Experimental firmware update

The [November 19 experimental update](EXPERIMENTAL-UPDATE-2026-11-19.md) includes the aggregate forwarding depth correction and per-board V2 source and images. The two-relay bench test carried return traffic but exposed later schedule loss and a mesh split. End-to-end delivery remains unverified. See the update before using the firmware.

## Verified engineering checkpoints

| Checkpoint | What we observed |
| --- | --- |
| Physical power-loss recovery | The successor took over in about 3.5 seconds. The original keeper rejoined when power returned. |
| Controlled failover in both directions | Each of two boards took over as keeper in a separate bootloader-hold trial. In the later trial, the restarted keeper rejoined and all nine member seats were restored. |
| Ten-board fleet agreement | All ten attached boards reported the same keeper across eight observations over about 73 seconds. The keeper consistently showed nine members. |
| Bluetooth dashboard transport | An earlier 90-second SF6 bench capture received 169 complete reports, with zero fragment timeouts, abandoned fragments, or offset errors. |
| Reduced admission airtime | A scheduler change shortened a quiet admission frame from 960 ms to 690 ms, a reduction of about 28%. |

```mermaid
flowchart LR
    A[Keeper schedules the mesh] --> B[Keeper loses power]
    B --> C[Successor takes over]
    C --> D[Original keeper returns as a member]
```

## Position sharing and device trust

The firmware exchanges GNSS position offsets, confidence, and freshness information. Nodes cache peer updates, and the dashboard reads position and reference records over Bluetooth Low Energy (BLE). Earlier project tests observed GPS fixes and relay hops.

The secured firmware uses AES-256-GCM authenticated encryption. Hardware-rooted device identity is a separate design track.

## Data security in the firmware

The experimental V2 firmware combines mesh coordination with AES-256-GCM authenticated encryption, epoch-and-counter replay protection and a configured node allowlist. It also includes experimental oscillator-derived token checks using stored enrollment baselines and frame sequence values. No enrolled mesh keys or NVS backups are published.

The stored baseline is not a fresh physical-time proof. This build does not establish physically unclonable behavior, a live oscillator-gated hardware root of trust or a quantified security multiplier. See [Security scope](SECURITY-SCOPE.md) for the implemented controls and limitations.

## Related projects

[LoRaMesher](https://github.com/LoRaMesher/LoRaMesher), [MeshCore](https://github.com/meshcore-dev/MeshCore) and [Meshtastic](https://github.com/meshtastic/firmware) are related public mesh projects. LoRaMesher is a particularly relevant architectural comparison because it documents TDMA coordination and network manager election. The [related projects comparison](RELATED-PROJECTS.md) explains the design focus without claiming an unmeasured performance advantage.

## Next validation

The next milestone is to verify that each node gets fresh peer positions within two seconds. A keeper USB capture saw reports from every member. Median arrival gaps at that output ranged from 3.05 to 4.06 seconds, and that particular indoor run had no valid GPS fixes. The follow-up will measure valid position updates at the receiving nodes.

This repository presents the engineering case study and the experimental V2 firmware checkpoint. The source includes authenticated encryption code but no enrolled device keys or NVS backups. The experimental upload does not establish production readiness.

## Trusted timing demonstration

[Run the synthetic Python demo](trusted-timing-demo/README.md) to see how a receiver evaluates identity, freshness, and revocation.

Project contact: [James Matsumoto, Kairoshield](https://github.com/md500pilot) by email at [james@kairoshield.com](mailto:james@kairoshield.com).
