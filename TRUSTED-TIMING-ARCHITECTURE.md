# LS Mesh hardware-backed time attestation

Consider an AI accelerator enrolled at an approved data center. A verifier has three questions. Is this the hardware we enrolled? Is its signed report fresh? Can trusted on-site ranging establish proximity?

LS Mesh explores how a verifier can decide whether a timestamp is trustworthy enough to act on. A valid signature can establish message integrity and identify the signing key. A verifier needs separate evidence to assess whether the signed data is recent and whether the key is authorized for the operation.

## Where the design fits

The architecture brief describes three applications of a hardware trust anchor: network-edge verification, mesh coordination using evidence about time, and binding data or protected operations to verified conditions. LS Mesh focuses on the mesh and its trust decisions. The sections below describe how the same evidence could support other systems.

| Engineering question | Design under evaluation |
| --- | --- |
| Can I trust the timestamp on this signed message? | Evaluate evidence from a hardware-backed time reference before applying a freshness policy. |
| Is this signer associated with enrolled hardware? | Bind a credential to enrolled hardware and check its authorization status. |
| Should the system allow a sensitive operation now? | Evaluate time, identity, and component integrity before allowing a protected operation, such as use of a wrapped key. |
| Is the network time feed drifting? | Compare network timestamps with an independent clock at a gateway and flag discrepancies for investigation. |
| Could this help authenticate surveillance broadcasts? | Explore fresh authenticated messages and enrolled signer identity in ADS-B research. Separate evidence is needed for aircraft position. |

## When GPS or network time becomes unreliable

If a drone, communications node, or network gateway normally gets time from GPS or another satellite system, what can it trust when that signal is jammed, spoofed, or unavailable? The same question applies when a device relies on NTP or PTP for network time.

The proposed design gives the verifier an independent hardware time reference. It can compare incoming timestamps against that reference and flag disagreement that exceeds the expected drift and measurement uncertainty. If the external source disappears, the local reference can support temporary timekeeping, called holdover, within a measured error limit. A discrepancy shows that the sources disagree. Further evidence is needed to determine whether the cause was interference, a faulty clock, or an attack. Holdover does not establish absolute UTC indefinitely.

## Freshness of remote attestation evidence

A device can present signed evidence about its firmware or configuration before a service admits it to a network. The service needs to decide whether that evidence is recent enough to use. The IETF RATS architecture describes freshness approaches based on timestamps, verifier challenges called nonces, and epoch identifiers.

The timestamp approach in RFC 9334 relies on synchronized, trustworthy clocks. That leaves an implementation question: what evidence should a verifier use to decide whether its time reference is trustworthy? LS Mesh explores hardware-backed evidence for deployments that use timestamp-based freshness. Nonces and epoch identifiers can support freshness checks without synchronized clocks.

[IETF RATS architecture, RFC 9334, Section 10](https://www.rfc-editor.org/rfc/rfc9334.html#section-10)

## Hardware attestation for AI accelerator fleets

Can an operator verify that an accelerator reporting in today is the hardware it enrolled and that its status report is fresh? A candidate design would bind a signed report to enrolled hardware and give the verifier evidence about the time reference used to assess that report. Potential applications include inventory audits, device substitution checks, and investigation of unexpected changes.

For post-shipment verification and chip-diversion research, consider an AMD accelerator enrolled at an approved data center. A trusted on-site verifier could ask whether the enrolled accelerator is present now and within a defined range. Authenticated distance bounding would add proximity evidence if the ranging hardware were securely bound to the accelerator and the verifier location were independently established. A blockchain could record the signed result for audit. A round trip over the public internet cannot establish a chip's country.

A hardware identity and a trustworthy timestamp can support an audit trail. Verifying physical location would also require independently validated location evidence. This is a proposed use case, with no claim of integration with AMD or NVIDIA products.

## Trusted time for blockchain audit records

A blockchain can establish the order in which records were accepted under its consensus rules. For an event that happened outside the chain, a verifier still needs evidence of when the source measured or signed it. For example, a ledger can record a signed accelerator inventory report while the verifier uses hardware-backed time evidence to assess whether the report was fresh when submitted.

Bitcoin is one example of a protocol that constrains block timestamps through consensus rules, including comparison with the median time of prior blocks. Protocols differ. The proposed LS Mesh use case adds evidence about the time of an external event for ledger-based audit and application decisions.

[Bitcoin block header reference](https://developer.bitcoin.org/reference/block_chain.html#block-headers)

## Authenticated time of flight and distance bounding

Can a verifier check whether an enrolled device is close enough to act on its response? A dedicated ranging exchange can bind an unpredictable challenge and its timed reply to an enrolled identity. Under the protocol's assumptions, the verifier can use a calibrated round-trip measurement to estimate a conservative upper bound on separation. A late reply can result from processing, transport, or relaying, and by itself does not identify the device's distance.

The public simulation illustrates identity and freshness decisions. It does not measure physical time of flight or validate distance. A hardware demonstration would require calibrated timing and a ranging protocol that binds the measured reply to the authenticated device.

[RF distance-bounding research](https://www.cs.ox.ac.uk/files/6491/freqdb.pdf)

The public Python demo uses a simulated clock and synthetic identities. Run it to see how a verifier handles an enrolled identity, an identity mismatch, stale or future timestamps, and revocation. Hardware validation, spoof-resistance measurements, secure element integration, and operational aviation use are outside the demo's scope.

For questions or to discuss licensing and collaboration, contact [James Matsumoto, Kairoshield](mailto:james@kairoshield.com).
